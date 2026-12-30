# AGENTS.md — MajsoulMax 协作约定

雀魂 MAX：基于 mitmproxy 的雀魂改包工具（解锁角色/皮肤/装扮，可选转发小助手、替换 HTTP 资源、适配 Unity 表情面板）。

## 运行与测试

```sh
./start.sh              # 校验端口 → uv sync → 启动 addons.py，默认端口 23410
./start.sh 23411        # 自定义端口，需同步 clash/clash-verge.js 中的 port
uv run python addons.py # 仅启动改包服务
uv run pytest           # 全量测试（等价于 .venv/bin/python -m pytest）
uv run ruff check       # 静态检查（E4/E7/E9/F/B；proto 生成代码已在配置里排除）
uv run pyright          # 类型检查（strict；proto 动态生成类的类型来自同名 .pyi）
./tools/check.sh        # 一键门禁：ruff → pyright → pytest；尾部参数透传给 pytest
git config core.hooksPath .githooks  # 新克隆后执行一次，启用仓库内 pre-commit 门禁（等价于 ./tools/check.sh）
# CI：.github/workflows/ci.yml 在 push main / PR 时跑同样的 uv sync --frozen + ruff + pyright + pytest
uv run python tools/gen_proto_stubs.py  # liqi.desc 更新后重建 proto/*.pyi
```

- 依赖用 `uv` 管理，虚拟环境在项目根 `.venv`；不要用系统 Python 或其他 venv 跑。
- 依赖变更只改 `pyproject.toml`，不新建 requirements.txt；Python >= 3.12。
- 流量接管和路由由 Clash Verge TUN + `clash/clash-verge.js` 负责；mitmproxy 只监听 `127.0.0.1`，不要再引入 PAC/系统代理逻辑。

## 架构地图

| 路径 | 职责 |
|---|---|
| `addons.py` | addon 入口与启动流程。`load_settings()` 读取默认配置并深合并 `config/settings.yaml`；`prepare_protocol()` 准备/更新协议数据；`create_addon()` 按开关创建插件；`MajsoulMaxAddon` 处理 WebSocket 与 HTTP |
| `liqi_new.py` | 协议帧解析：`parse_frame()` 校验类型与方向，`LiqiProto.parse()` 解析 Notify/Req/Res 并维护每连接的 `res_type` |
| `plugin/mod.py` | 核心改包逻辑，用 `_NOTIFY_HANDLERS` / `_REQ_HANDLERS` / `_RES_HANDLERS` 分发到 handler，统一返回 `HandlerResult` |
| `plugin/emoji.py` | 基于 `config/emoji_catalog.json` 和服务器返回的 `enabled_emoji` 生成表情映射 |
| `plugin/unity_emoji.py`、`plugin/unity_emoji_bootstrap.js` | 修改 Unity 表情面板 Bundle，并通过追加到 loader 的脚本刷新 IndexedDB 缓存 |
| `plugin/helper.py` | 小助手转发：事件深拷贝入队，后台线程按序发送，默认关闭 |
| `plugin/replace.py` | HTTP 资源替换配置匹配，默认关闭 |
| `plugin/update.py` | 启动检查 GitHub Release：下载并校验 `liqi.desc` / `max_data.yaml`，原子写入，重建 `liqi.json` |
| `plugin/storage.py` | YAML 原子写入：内容未变跳过、保留权限、临时文件 + rename |
| `plugin/traffic.py` | WebSocket 流量与 RPC 往返延迟汇总（10 秒区间、60 秒超时、pending 上限） |
| `plugin/results.py` | `HandlerResult` / `ModResult` 数据类，不依赖协议或运行配置 |
| `proto/` | `liqi_pb2.py` 从 `liqi.desc` 动态构建；`liqi.json` 由 `liqi.desc` 生成；`basic_pb2.py` 为静态生成代码；`liqi_pb2.pyi` / `basic_pb2.pyi` 是给类型检查用的存根（由 `tools/gen_proto_stubs.py` 生成） |
| `tools/` | 开发期脚本：`gen_proto_stubs.py` 从协议数据生成 `proto/*.pyi`；`bench.py` 热路径微基准（不参与门禁）；`check.sh` 一键串跑 ruff / pyright / pytest |
| `config/` | 运行配置、`max_data.yaml`、`emoji_catalog.json` |
| `clash/` | Clash Verge 扩展脚本与静态规则参考 |
| `tests/` | 单元/集成测试，全部无网络 I/O、不写真实配置文件 |

## 启动与消息处理顺序

### 导入与启动

- **导入无副作用**：`addons.py` 顶层不要导入 `liqi_new` 或 `plugin.mod/helper/replace`，不要在 import 时读配置/协议文件；`create_addon()` 中先 `prepare_protocol()` 准备好数据，再延迟导入。`tests/test_startup.py::test_import_does_not_initialize_runtime` 会检查。
- 协议数据（`config/max_data.yaml`、`proto/liqi.desc`、`proto/liqi.json`）任一缺失时，即使 `auto_update: false` 也会在 `prepare_protocol()` 中同步下载；下载后仍缺失则 `SystemExit(1)`。本地文件齐全且 `auto_update: true` 时，`prepare_protocol()` 只返回 True，由 `create_addon()` 在插件与协议加载完成后调用 `start_update_check()` 用守护线程后台检查，不阻塞启动；后台更新失败只记录错误，新下载的协议数据下一次启动生效，版本号写入走 `save_yaml` 原子写。
- `load_rpc_map()` 的只读映射由各连接共享（`MappingProxyType`），每个连接的 `LiqiProto` 实例独立持有 `res_type`。

### WebSocket 链路（`addons.py:websocket_message`）

按顺序执行，不要随意调换：

1. 域名过滤（`_hosts`）。
2. 非注入消息计入流量（改包前大小）。
3. `/ob` 观战消息不解析、不改包，只输出 DEBUG 摘要后返回。
4. 按 `flow.id` 取/建连接状态：`LiqiProto` + `mod.for_connection()`。
5. 非注入消息先走 `mod_plugin.main(message, liqi_proto)`，处理 `drop`、`inject.websocket`、`modify`。
6. 再调用 `liqi_proto.parse(message)`。
   - **顺序耦合**：`mod.main()` 的 Res 分支依赖 `liqi_proto.res_type[msg_id]` 反查方法名，而 `parse()` 会在成功解析 Res 后删除该条目。必须保持「mod 先、parse 后」，且 Req 先被 parse 过。
   - mod 异常被捕获后跳过该帧；parse 异常只记录方向和长度，不崩溃；helper 异常同样只警告。不要移除这些异常边界。
7. 解析成功后，非注入且未丢弃的消息计入 RPC 统计；服务器方向消息交给 helper（若启用）。
8. `traffic.report()` 按区间输出汇总。

### 连接状态

- `MajsoulMaxAddon.connections` 按 `flow.id` 隔离；`websocket_end()` 清理连接和 traffic pending，`done()` 清空全部并关闭 helper。
- `mod.for_connection()` 用 `type(self).__new__` 复制实例：共享 `settings` / `max_data` / `yaml`，但 `safe` 和 `contract` 必须每连接独立。对局 WebSocket 是独立连接，`_req_auth_game` 会写入该连接的 `account_id` 并清除旧表情映射。

### HTTP 链路（`request` / `response`）

- 仅处理雀魂域名。mod 开启时：
  - `/_majsoulmax/emoji-panel-assets` 返回表情面板资源清单。
  - 面板资源请求、`.loader.js`、`bundle_info_so.majset` 会去掉条件缓存头，保证拿到新内容。
  - `response` 只处理 200 的 `/Build/*.loader.js`（追加 `unity_emoji_bootstrap.js`）、`/assetbundles/.../bundle_info_so.majset`（记录面板 Bundle）、以及面板 Bundle（调用 `patch_bundle`），修改后清理 `etag`/`last-modified` 并设为 `no-store`。无关响应不要读取或解压 body（测试会检查）。
  - 表情面板修改失败必须保留原响应，只记录警告。
- `replace` 在 mod 之后处理：`_safe_replace_path()` 校验路径不能越出 `replace/`，读取失败、空文件、路径穿越都保留原请求。

## 硬约定

- **路径必须基于 `BASE_DIR = Path(__file__).resolve().parent(.parent)` 定位**，禁止依赖当前工作目录的相对路径。
- **配置加载**：默认配置以字符串内嵌在各插件源码/`addons.py` 中，本地 yaml 只做覆盖。新增默认键时要同时改内嵌默认模板；已有本地文件不会自动出现新键。mod 的 `views` 有旧格式迁移（`_migrate_views_format`）和越界回退 0 页（`_current_views`），不要破坏。
- **SaveSettings 纪律**：只有修改 `self.settings` 的 handler 才调用 `SaveSettings()`；高频 Notify 路径不得触发写盘。写配置统一走 `plugin/storage.py:save_yaml()`（原子写、内容未变跳过）。
- **mod 分发**：新增功能时加 handler 并注册到对应分发表，返回 `HandlerResult`，不要在 `main()` 里堆 if/elif。`tests/test_mod_dispatch.py` 会检查分发表中的方法都存在。
- **`fake=True`**：表示请求不发给服务器，`mod.main()` 会用 `self.contract` 构造 `ReqLoginBeat` 并替换 `method_name` 为 `.lq.Lobby.loginBeat`；`self.contract` 先以空串兜底。
- **`mod._req_auth_game` / `_res_auth_game` 表情逻辑**：必须使用服务器返回的 `enabled_emoji` 和原始 `server_character` 计算映射；不能用本地配置推断服务器权限；重新认证时清除旧 `emoji_mapping`。
- **日志脱敏与级别**：默认 INFO。逐条游戏消息、`/ob`、资源替换、牌谱详情只在 DEBUG 输出，且只记录方向、方法名、状态、长度，不打印 payload/凭证（`tests/test_addon_integration.py` 会检查 INFO 安静、DEBUG 不含密文数据）。不要在消息高频路径新增 INFO 日志。
- **协议数据更新**：`plugin/update.py` 下载后先校验（`liqi.desc` 必须可解析出 FileDescriptorSet，`max_data.yaml` 必须是 YAML dict），再原子写入；不要绕过校验直接把响应写盘。`proto/liqi_pb2.py` 是从 `liqi.desc` 动态构建的，更新流程不会覆盖它；`proto/basic_pb2.py` 不要手改。
- **类型检查是 strict 且必须保持 0 错误**：无类型存根的第三方库（`ruamel.yaml`、`UnityPy`、`mitmproxy` 的泛型容器等）在边界处显式收敛为 `Any`（如 `plugin.storage.new_yaml()`），不要让 Unknown 往业务代码里扩散；遇到 `isinstance(x, dict)` 收窄出的 `dict[Unknown, Unknown]` 用 `cast(dict[str, Any], x)` 收口。
- **类型存根**：`proto/liqi_pb2.pyi` 与 `proto/basic_pb2.pyi` 由 `tools/gen_proto_stubs.py` 生成，是 pyright 能看到 `liqi_pb2.*` 字段的唯一来源。改了 `liqi.desc` 或 `basic.proto` 后必须重跑生成脚本，否则存根与实际协议脱节（运行时不报错，但类型检查会给出错误的字段信息）。两份 `.pyi` 不要手改。
- **`liqi_pb2.py`** 已做 protobuf 3.x/4-6.x/7.x+ 三态兼容；`liqi_new.to_dict()` 通过检测转换函数参数兼容 protobuf 新旧版本，不要在调用处硬编码版本参数。
- **版本号两处同步**：`addons.py:VERSION`（带 `v` 前缀，用于与 GitHub tag 比较）与 `pyproject.toml:version`（不带前缀）。
- **`config/settings.yaml` 可能含 GitHub token**：绝不要提交真实 token。
- **start.sh**：保留 `unset VIRTUAL_ENV`、端口范围校验、端口占用检查；启动前先 `uv sync`，最后 `exec uv run python addons.py "$PORT"`。

## 测试约定

- 禁止网络 I/O、禁止写真实配置文件。已有 fixture 会替换 `ctx.master`，测试用临时 `tmp_path` 并 monkeypatch `BASE_DIR` 或 `SaveSettings`。
- 构造 `mod` 实例可用 `mod.__new__(mod)` 绕过会读写 yaml 的 `__init__`，再手动注入 `safe` / `settings`；集成测试也可用临时目录构造真实实例。
- flow/message 用 `types.SimpleNamespace` 或测试内的 Fake 对象模拟，不用真实 mitmproxy 连接。这类伪对象与 `HTTPFlow` 结构不同，helper 返回类型标 `Any` 并在 docstring 说明，不要 `cast` 成 `HTTPFlow`（会让 pyright 按真实类型检查 Optional 分支，噪音更大）。
- 测试函数要写全参数与返回注解（fixture 参数写 `pytest.MonkeyPatch` / `Path`，fixture 返回标真实类型或用 `Iterator[...]`）。`monkeypatch.setattr` 传回调时用带注解的 `def`，不要用 `lambda *args`（strict 下 lambda 形参推不出类型会被判 Unknown）。
- 测试刻意访问私有钩子时，在文件头写 `# pyright: reportPrivateUsage=false`，不要逐行 `ignore`。
- 改动对应测试位置：
  - 启动/配置合并/更新流程：`tests/test_startup.py`、`tests/test_update.py`
  - addon 消息链、域名过滤、`/ob`、连接隔离、日志、替换、表情集成：`tests/test_addon_integration.py`
  - 协议解析：`tests/test_liqi_new.py`
  - mod 分发与纯函数：`tests/test_mod_dispatch.py`、`tests/test_mod_utils.py`
  - 表情映射/Unity 面板：`tests/test_emoji.py`、`tests/test_unity_emoji.py`
  - helper、traffic、storage：`tests/test_helper.py`、`tests/test_traffic.py`、`tests/test_storage.py`
- `tests/test_unity_emoji.py` 的前端脚本用例通过 `tests/fixtures/unity_emoji_bootstrap.cjs` 用 Node.js 执行；没有 Node 时跳过。修改 `plugin/unity_emoji_bootstrap.js` 需同步跑该测试。
