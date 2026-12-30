from pathlib import Path
from typing import Any

from loguru import logger
from mitmproxy import http
from ruamel.yaml import YAML

from plugin.storage import save_yaml

BASE_DIR = Path(__file__).resolve().parent.parent

class replace:
    yaml: YAML
    settings: dict[str, Any]

    def __init__(self) -> None:
        self.yaml = YAML()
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
        if isinstance(local, dict) and isinstance(local.get('config'), dict):
            if 'http' in local['config']:
                self.settings['config']['http'] = local['config']['http']

    def SaveSettings(self) -> None:
        save_yaml(BASE_DIR / 'config' / 'settings.replace.yaml', self.settings, self.yaml)

    def main(self, request: http.Request) -> str:
        for path in self.settings['config']['http']:
            if path in request.path:
                return path 
        return ''