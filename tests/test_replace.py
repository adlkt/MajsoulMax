"""plugin/replace.py 配置加载测试：只合并已知键，不被部分配置整块覆盖。"""

from pathlib import Path

import pytest

from plugin import replace as replace_module


def _write_config(tmp_path: Path, text: str) -> None:
    config_dir = tmp_path / 'config'
    config_dir.mkdir(exist_ok=True)
    (config_dir / 'settings.replace.yaml').write_text(text, encoding='utf-8')


def test_missing_config_generates_default(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(replace_module, 'BASE_DIR', tmp_path)
    plugin = replace_module.replace()
    assert plugin.settings['config']['http'] == []
    assert (tmp_path / 'config' / 'settings.replace.yaml').is_file()


def test_partial_config_keeps_default_keys(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(replace_module, 'BASE_DIR', tmp_path)
    _write_config(tmp_path, 'config:\n  http: [/img/a.png]\n  unknown: 1\nextra: true\n')
    plugin = replace_module.replace()
    assert plugin.settings['config']['http'] == ['/img/a.png']
    assert 'extra' not in plugin.settings
    assert 'unknown' not in plugin.settings['config']


def test_non_dict_config_keeps_default(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(replace_module, 'BASE_DIR', tmp_path)
    _write_config(tmp_path, 'config: null\n')
    plugin = replace_module.replace()
    assert plugin.settings['config']['http'] == []
