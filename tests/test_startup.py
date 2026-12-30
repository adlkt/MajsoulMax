"""启动流程测试：导入无副作用，数据先准备、插件后创建。"""

# 测试直接驱动私有钩子与内部表，关闭「私有成员访问」规则
# pyright: reportPrivateUsage=false
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest

import addons


def _flow(flow_id: str) -> Any:
    """伪 HTTPFlow：addon._connection 只读 flow.id。"""
    return SimpleNamespace(id=flow_id)


def _sigint_deliverable() -> bool:
    """探测当前环境能否向自身进程投递 SIGINT（部分沙箱会吞掉信号）。"""
    probe = (
        'import os, signal, sys\n'
        'try:\n'
        '    os.kill(os.getpid(), signal.SIGINT)\n'
        'except KeyboardInterrupt:\n'
        '    sys.exit(0)\n'
        'sys.exit(1)\n'
    )
    try:
        return subprocess.run([sys.executable, '-c', probe], timeout=5).returncode == 0
    except subprocess.TimeoutExpired:
        return False


def test_ctrl_c_exits_without_traceback_and_runs_cleanup() -> None:
    if not _sigint_deliverable():
        pytest.skip('当前环境屏蔽 SIGINT 投递，无法验证 Ctrl-C 退出流程')
    script = '''
import asyncio
import os
import signal
import addons

addons.create_addon = lambda: object()
async def service(*args):
    loop = asyncio.get_running_loop()
    loop.call_later(0.05, os.kill, os.getpid(), signal.SIGINT)
    try:
        await asyncio.Event().wait()
    finally:
        print("CLEANED")
addons.start_mitm = service
addons.main()
'''
    result = subprocess.run([sys.executable, '-c', script], cwd=Path(addons.__file__).parent,
                            capture_output=True, text=True, timeout=10)
    assert 'CLEANED' in result.stdout
    assert result.returncode == 0, result.stderr
    assert 'Traceback' not in result.stderr
    assert '改包服务已停止' in result.stdout


def test_import_does_not_initialize_runtime() -> None:
    script = '''
import sys
import builtins
from pathlib import Path
from loguru import logger
from plugin import update

def forbidden(*args, **kwargs):
    raise AssertionError("import initialized runtime")

logger.remove = forbidden
logger.add = forbidden
update.missing_local_files = forbidden
update.update = forbidden
original_open = builtins.open
runtime_dirs = (Path.cwd() / "config", Path.cwd() / "proto")
def guarded_open(file, *args, **kwargs):
    if isinstance(file, (str, Path)) and any(Path(file).resolve().is_relative_to(directory) for directory in runtime_dirs):
        raise AssertionError("import accessed runtime files")
    return original_open(file, *args, **kwargs)
builtins.open = guarded_open
import addons
assert "liqi_new" not in sys.modules
assert "plugin.mod" not in sys.modules
assert "plugin.helper" not in sys.modules
assert "plugin.replace" not in sys.modules
assert not hasattr(addons, "SETTINGS")
assert not hasattr(addons, "liqi_proto")
'''
    result = subprocess.run([sys.executable, '-c', script], cwd=Path(addons.__file__).parent,
                            capture_output=True, text=True, timeout=10)
    assert result.returncode == 0, result.stderr


def test_partial_settings_keep_defaults(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(addons, 'BASE_DIR', tmp_path)
    (tmp_path / 'config').mkdir()
    (tmp_path / 'config/settings.yaml').write_text('plugin_enable:\n  mod: false\n')
    settings = addons.load_settings()
    assert settings['plugin_enable'] == {'mod': False, 'helper': False, 'replace': False}
    assert settings['liqi']['auto_update'] is True
    settings['plugin_enable']['helper'] = True
    assert addons.load_settings()['plugin_enable']['helper'] is False


def test_prepare_missing_files_even_if_update_disabled(monkeypatch: pytest.MonkeyPatch) -> None:
    settings = {'liqi': {'auto_update': False, 'liqi_version': 'test', 'github_token': ''}}
    calls: list[tuple[Any, ...]] = []
    missing = iter([[addons.BASE_DIR / 'proto/liqi.desc'], []])

    def missing_files() -> list[Path]:
        return next(missing)

    def fake_update(*args: Any) -> Any:
        calls.append(args)
        return args[1]

    monkeypatch.setattr(addons.update, 'missing_local_files', missing_files)
    monkeypatch.setattr(addons.update, 'update', fake_update)
    addons.prepare_protocol(settings)
    assert len(calls) == 1


def test_missing_files_stop_startup_after_update_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    settings = {'liqi': {'auto_update': True, 'liqi_version': 'test', 'github_token': ''}}
    def missing_files() -> list[Path]:
        return [addons.BASE_DIR / 'proto/liqi.desc']

    monkeypatch.setattr(addons.update, 'missing_local_files', missing_files)

    def fail_update(*args: Any) -> None:
        raise RuntimeError('offline')

    monkeypatch.setattr(addons.update, 'update', fail_update)
    with pytest.raises(SystemExit, match='1'):
        addons.prepare_protocol(settings)


def test_update_failure_can_use_existing_files(monkeypatch: pytest.MonkeyPatch) -> None:
    settings = {'liqi': {'auto_update': True, 'liqi_version': 'test', 'github_token': ''}}
    def missing_files() -> list[Path]:
        return []

    monkeypatch.setattr(addons.update, 'missing_local_files', missing_files)
    calls: list[tuple[Any, ...]] = []

    def fail_update(*args: Any) -> None:
        calls.append(args)
        raise RuntimeError('offline')

    monkeypatch.setattr(addons.update, 'update', fail_update)
    # 文件齐全时启动阶段不联网，只标记由 create_addon 在就绪后后台检查
    assert addons.prepare_protocol(settings) is True
    assert calls == []
    thread = addons.start_update_check(settings)
    thread.join(timeout=5)
    assert not thread.is_alive()
    assert len(calls) == 1


def test_background_update_saves_new_version(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(addons, 'BASE_DIR', tmp_path)
    (tmp_path / 'config').mkdir()
    settings = {'liqi': {'auto_update': True, 'liqi_version': 'old', 'github_token': ''}}

    def fake_update(*args: Any) -> str:
        return 'new'

    monkeypatch.setattr(addons.update, 'update', fake_update)
    thread = addons.start_update_check(settings)
    thread.join(timeout=5)
    assert settings['liqi']['liqi_version'] == 'new'
    assert 'new' in (tmp_path / 'config/settings.yaml').read_text()


def test_create_addon_prepares_data_before_constructing_plugins(monkeypatch: pytest.MonkeyPatch) -> None:
    events: list[str] = []
    settings = {'plugin_enable': {'mod': True, 'helper': False, 'replace': False}}

    def load_settings() -> dict[str, Any]:
        return settings

    def prepare_protocol(settings: dict[str, Any]) -> None:
        events.append('prepare')

    def make_mod(version: str) -> object:
        events.append('mod')
        return object()

    def make_proto(**kwargs: Any) -> object:
        return object()

    def load_rpc_map() -> dict[str, Any]:
        return {}

    monkeypatch.setattr(addons, 'load_settings', load_settings)
    monkeypatch.setattr(addons, 'prepare_protocol', prepare_protocol)
    monkeypatch.setitem(sys.modules, 'plugin.mod', SimpleNamespace(mod=make_mod))
    monkeypatch.setitem(sys.modules, 'liqi_new', SimpleNamespace(
        LiqiProto=make_proto, load_rpc_map=load_rpc_map))
    addon = addons.create_addon()
    assert events == ['prepare', 'mod']
    assert addon.mod_plugin is not None
    assert addon.helper_plugin is None
    assert addon.replace_plugin is None
    assert addon.connections == {}


def test_start_mitm_registers_prepared_addon(monkeypatch: pytest.MonkeyPatch) -> None:
    import asyncio

    addon: Any = object()
    registered: list[Any] = []
    options: list[dict[str, Any]] = []
    ran: list[bool] = []

    def record_options(**kwargs: Any) -> None:
        options.append(kwargs)

    def record_addon(instance: Any) -> None:
        registered.append(instance)

    class Master:
        def __init__(self, opts: Any) -> None:
            assert opts.listen_host == '127.0.0.1'
            assert opts.listen_port == 23411
            self.options = SimpleNamespace(update=record_options)
            self.addons = SimpleNamespace(add=record_addon)

        def shutdown(self) -> None:
            pass

        async def run(self) -> None:
            ran.append(True)

    def fail_create_addon() -> Any:
        pytest.fail('addon initialized twice')

    def ignore_signal(*args: Any) -> None:
        pass

    monkeypatch.setattr(addons, 'DumpMaster', Master)
    monkeypatch.setattr(addons, 'create_addon', fail_create_addon)

    async def start() -> None:
        loop = asyncio.get_running_loop()
        monkeypatch.setattr(loop, 'add_signal_handler', ignore_signal)
        await addons.start_mitm(23411, addon)

    asyncio.run(start())
    assert registered == [addon]
    assert ran == [True]
    assert options[0]['flow_detail'] == 0


def test_service_loads_rpc_map_once_and_shares_only_mapping(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    import json
    import liqi_new

    def load_settings() -> dict[str, Any]:
        return {'plugin_enable': {'mod': False, 'helper': False, 'replace': False}}

    def prepare_protocol(settings: dict[str, Any]) -> None:
        pass

    monkeypatch.setattr(addons, 'load_settings', load_settings)
    monkeypatch.setattr(addons, 'prepare_protocol', prepare_protocol)
    monkeypatch.setattr(liqi_new, 'BASE_DIR', tmp_path)
    (tmp_path / 'proto').mkdir()
    target = tmp_path / 'proto/liqi.json'
    target.write_text(json.dumps({'.lq.Test.call': {'req': '.lq.ReqCommon', 'resp': '.lq.ResCommon'}}))
    original_load = liqi_new.json.load
    loads: list[Any] = []

    def load(file: Any) -> Any:
        loads.append(file.name)
        return original_load(file)

    monkeypatch.setattr(liqi_new.json, 'load', load)
    addon = addons.create_addon()
    first, _ = addon._connection(_flow('first'))
    second, _ = addon._connection(_flow('second'))
    assert len(loads) == 1
    assert first.rpc_map is second.rpc_map
    assert first.res_type is not second.res_type
    first.res_type[1] = ('example', object())
    assert second.res_type == {}
    # rpc_map 是只读 MappingProxyType，故意写入验证共享映射不可被修改
    with pytest.raises(TypeError):
        first.rpc_map['new'] = {}  # pyright: ignore[reportIndexIssue]
    with pytest.raises(TypeError):
        first.rpc_map['.lq.Test.call']['req'] = 'new'  # pyright: ignore[reportIndexIssue]

    # 再启动服务读取新映射，不沿用上次运行的缓存。
    target.write_text('{}')
    restarted = addons.create_addon()
    third, _ = restarted._connection(_flow('third'))
    assert third.rpc_map == {}
    assert '.lq.Test.call' in first.rpc_map
    assert len(loads) == 2
