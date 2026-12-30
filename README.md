# 雀魂 MAX

基于 mitmproxy 的雀魂角色、皮肤和装扮改包工具，工作分支为 `main`。

## 功能

- `mod`：解锁全部角色、皮肤、称号、装扮页和加载 CG，支持看板娘、对局随机角色皮肤、自定义昵称/称号、服务器标识、地铁模式等；在游戏内修改的设置会自动保存。
- 对局表情：按服务器上实际解锁的表情过滤并映射表情编号，同时适配 Unity 对局表情面板，不会凭空解锁未拥有的表情。
- `helper`：将对局数据转发给雀魂小助手（默认关闭）。
- `replace`：用 `replace/` 下的本地文件替换指定 HTTP 资源（默认关闭）。
- 自动更新 liqi 协议数据，并在有游戏流量时输出流量和 RPC 延迟汇总。

流量接管和出站路由统一由 Clash Verge 负责；`start.sh` 只启动本地改包服务（mitmproxy 监听 `127.0.0.1:23410`）。

## 环境要求

- Python >= 3.12
- [uv](https://docs.astral.sh/uv/)
- Clash Verge（启用 TUN 并加载本项目的扩展脚本）

## 快速开始

```sh
uv sync
./start.sh             # 默认端口 23410
./start.sh 23411       # 自定义端口，需同步修改 clash/clash-verge.js 中的 port

# 也可以直接启动改包服务
uv run python addons.py 23410
```

1. 在 Clash Verge 中启用 TUN，并加载 `clash/clash-verge.js` 扩展脚本；`clash/clash-verge.yaml` 是等价的静态配置参考（同样跳过证书校验与回退分流，但不含对机场自动选择分组的自动探测，fallback 只回退到 `DIRECT`）。
2. 确认 `🀄 雀魂麻将` 分组选中了 `雀魂Max-故障转移`（优先 `MajsoulMax`，失败后回退到自动选择或 `DIRECT`）或直接选中 `MajsoulMax`。
3. 首次启动会检查并下载 `config/max_data.yaml`、`proto/liqi.desc`，并生成 `proto/liqi.json`；启动所需数据缺失且下载失败时会退出。本地数据齐全时，更新检查在后台进行，不阻塞启动。
4. 启动后进入游戏，查看角色、皮肤和装扮是否已解锁。

## 配置

主配置为 `config/settings.yaml`，默认值内嵌在源码中，本地文件只覆盖已存在的键，缺失键使用默认值：

```yaml
plugin_enable:
  mod: true      # 解锁角色、皮肤、装扮等
  helper: false  # 转发对局到雀魂小助手，不使用请勿开启
  replace: false # 替换雀魂的游戏内容

liqi:
  auto_update: true  # 启动时自动检查 liqi 协议数据更新
  github_token: ''   # 仅自己使用，请勿泄漏或提交真实 token
  liqi_version: '0.16.307-4.0.52'  # 本地 liqi 文件版本，由启动更新流程维护
```

插件配置按需生成，位于 `config/` 下：

- `settings.mod.yaml`：mod 的看板娘、角色皮肤、昵称、称号、装扮页、随机角色、安全模式等配置；多数项在游戏内修改即可，无需手动编辑。
- `settings.helper.yaml`：小助手地址，默认 `config.api_url: https://localhost:12121/`。
- `settings.replace.yaml`：`config.http` 为需要替换的请求路径列表；命中的请求会读取 `replace/` 下同路径的本地文件返回。

以上 `settings*.yaml` 都属于本机用户配置（游戏内修改会自动写回），已加入 `.gitignore` 不进入版本库；首次启动或缺失时会按源码内嵌默认值自动生成。`config/max_data.yaml`、`config/emoji_catalog.json` 与 `proto/liqi.desc`、`proto/liqi.json` 是随仓库提供的默认协议/资源数据，更新后可以正常提交。

## 日志与流量统计

启动时显示更新检查、版本、插件及配置加载结果和监听地址；实际更新、新版本、警告和错误仍会显示。逐条游戏消息、小助手发送成功、资源替换及牌谱玩家详情仅在 DEBUG 级别显示。消息日志只记录方向、方法名、处理状态和长度，不输出完整数据。

有游戏流量时约每 10 秒输出一条汇总，例如 `延迟 86ms | ↑2包 ↓2包 | 80B`，显示 RPC 平均延迟、收发包数和区间总流量。统计覆盖捕获到的非注入 WebSocket 消息，大小为改包前的消息内容字节数，不含协议开销。延迟包含服务器处理时间，没有匹配响应时显示 `--`。空闲期间不刷屏，下一条游戏消息到达时汇总累计区间。

排查问题时可临时开启调试日志：

```sh
MAJSOUL_LOG_LEVEL=DEBUG ./start.sh
```

## 项目结构

| 路径 | 说明 |
|---|---|
| `addons.py` | mitmproxy addon 入口：WebSocket 消息分发、HTTP 请求/响应处理、启动准备 |
| `liqi_new.py` | protobuf 协议帧解析与请求/响应类型匹配 |
| `plugin/mod.py` | 角色、皮肤、装扮、称号等核心改包逻辑 |
| `plugin/emoji.py`、`plugin/unity_emoji.py`、`plugin/unity_emoji_bootstrap.js` | 对局表情映射与 Unity 表情面板适配 |
| `plugin/helper.py` | 小助手转发（异步队列） |
| `plugin/replace.py` | HTTP 资源替换 |
| `plugin/update.py` | liqi 协议数据与程序版本检查、下载校验 |
| `plugin/storage.py`、`plugin/traffic.py`、`plugin/results.py` | 原子配置写入、流量统计、处理结果类型 |
| `proto/` | `liqi.desc`、动态生成的 `liqi_pb2.py`、RPC 映射 `liqi.json`、静态 `basic_pb2.py` |
| `config/` | 主配置、mod 配置、协议数据与表情目录 |
| `clash/` | Clash Verge 扩展脚本与静态规则参考 |
| `replace/` | HTTP 资源替换的本地文件目录 |
| `userscript/` | 可选用户脚本：F9 全屏切换、西瓜鼠标指针 |
| `tests/` | pytest 测试（不访问网络、不写真实配置） |

## 测试

```sh
uv run pytest
# 或
.venv/bin/python -m pytest

# 静态检查（E4/E7/E9/F/B；proto 生成代码不参与）
uv run ruff check

# 类型检查（strict 模式；proto 动态生成类的类型来自 proto/*.pyi）
uv run pyright
```

`proto/liqi_pb2.pyi`、`proto/basic_pb2.pyi` 由 `tools/gen_proto_stubs.py` 生成，协议数据（`proto/liqi.desc`）更新后需要重跑：

```sh
uv run python tools/gen_proto_stubs.py
```

`tests/test_unity_emoji.py` 中执行前端脚本的用例需要 Node.js，没有 Node 时会自动跳过。

## 免责声明

本项目仅供学习研究 mitmproxy 与 protobuf 协议解析使用。修改游戏数据存在账号封禁风险，请勿用于作弊、牟利或商业用途，使用后果自负。
