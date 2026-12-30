from pathlib import Path
from typing import Any, cast

from loguru import logger
from mitmproxy import http

from plugin.storage import new_yaml, save_yaml

BASE_DIR = Path(__file__).resolve().parent.parent

class replace:
    yaml: Any
    settings: dict[str, Any]

    def __init__(self) -> None:
        self.yaml = new_yaml()
        self.LoadSettings()
        logger.success('已载入replace')

    def LoadSettings(self) -> None:
        self.settings = self.yaml.load('''\
config:
  http: []
''')
        try:
            with open(BASE_DIR / 'config' / 'settings.replace.yaml', 'r', encoding='utf8') as f:
                local = self.yaml.load(f)
        except FileNotFoundError:
            logger.warning(
                '未检测到replace配置文件，已生成默认配置，如需自定义replace配置请手动修改 ./config/settings.replace.yaml')
            self.SaveSettings()
            return
        # 只合并已知键（与 addons.py / mod.py 的覆盖语义一致）：用户只写部分键时，
        # 其余默认值保留，不会被整块覆盖。
        if isinstance(local, dict):
            known = cast(dict[str, Any], local)
            if isinstance(known.get('config'), dict):
                config = cast(dict[str, Any], known['config'])
                if 'http' in config:
                    self.settings['config']['http'] = config['http']

    def SaveSettings(self) -> None:
        save_yaml(BASE_DIR / 'config' / 'settings.replace.yaml', self.settings, self.yaml)

    def main(self, request: http.Request) -> str:
        for path in self.settings['config']['http']:
            if path in request.path:
                return path 
        return ''