import json
from pathlib import Path
from typing import Any

import requests
from google.protobuf import descriptor_pb2, descriptor_pool
from loguru import logger

from plugin.storage import new_yaml

BASE_DIR = Path(__file__).resolve().parent.parent
LIQI_FILES = {"max_data.yaml": "config", "liqi.desc": "proto"}

def missing_local_files() -> list[Path]:
    required = [BASE_DIR / directory / name for name, directory in LIQI_FILES.items()]
    required.append(BASE_DIR / 'proto' / 'liqi.json')
    return [path for path in required if not path.is_file()]

def _auth_headers(token: str) -> dict[str, str]:
    headers = {"X-GitHub-Api-Version": "2022-11-28"}
    if token != "":
        headers["Authorization"] = f"Bearer {token}"
    return headers


def _download_liqi_latest_release(token: str) -> requests.Response:
    req = requests.get(
        "https://api.github.com/repos/Avenshy/MajsoulData/releases/latest",
        timeout=10,
        headers=_auth_headers(token),
    )
    return req

def _download_max_latest_release(token: str) -> requests.Response:
    req = requests.get(
        "https://api.github.com/repos/Avenshy/MajsoulMax/releases/latest",
        timeout=10,
        headers=_auth_headers(token),
    )
    return req

def _download_liqi_assets(release: dict[str, Any], token: str) -> dict[str, bytes]:
    assets = {
        item["name"]: item
        for item in release.get("assets", [])
        if item["name"] in LIQI_FILES.keys()
    }
    if len(assets) != len(LIQI_FILES.keys()):
        missing = {name for name in LIQI_FILES.keys() if name not in assets}
        raise FileNotFoundError(f"发布页缺少文件: {missing}")

    blobs: dict[str, bytes] = {}
    for name in LIQI_FILES.keys():
        item = assets[name]
        logger.warning(f"下载 {name} 中……")
        req = requests.get(
            item["browser_download_url"], timeout=10, headers=_auth_headers(token)
        )
        # 不校验状态码会把 403/404 错误页写进本地文件，破坏原本可用的 liqi.desc
        req.raise_for_status()
        blobs[name] = req.content
        logger.success(f"下载 {name} 成功！")
    _validate_blobs(blobs)
    return blobs


def _validate_blobs(blobs: dict[str, bytes]) -> None:
    """写盘前校验内容合法性：desc 必须是可解析的 FileDescriptorSet，
    max_data 必须是合法 YAML dict。校验失败抛异常，本地旧文件保持不动。"""
    fds = descriptor_pb2.FileDescriptorSet()
    try:
        fds.ParseFromString(blobs["liqi.desc"])
        if not fds.file:
            raise ValueError("无 file 条目")
    except Exception as e:
        raise ValueError(f"liqi.desc 内容校验失败（非 FileDescriptorSet？）: {e}") from e
    try:
        data = new_yaml().load(blobs["max_data.yaml"])
        if not isinstance(data, dict):
            raise ValueError("顶层不是 dict")
    except Exception as e:
        raise ValueError(f"max_data.yaml 内容校验失败（非合法 YAML？）: {e}") from e


def _atomic_write(name: str, content: bytes) -> None:
    """tmp 写入 + rename 原子替换：中途失败不会留下半截/损坏的目标文件。"""
    target = BASE_DIR / LIQI_FILES[name] / name
    target.parent.mkdir(parents=True, exist_ok=True)
    tmp = target.with_suffix(target.suffix + ".tmp")
    tmp.write_bytes(content)
    tmp.replace(target)

def _generate_liqi_json() -> None:
    fds = descriptor_pb2.FileDescriptorSet()
    with open(BASE_DIR / "proto" / "liqi.desc", "rb") as f:
        fds.ParseFromString(f.read())

    pool = descriptor_pool.DescriptorPool()
    for file in fds.file:
        pool.Add(file)
    rpc_map = {}
    for file in fds.file:
        package = file.package  # lq

        for service in file.service:
            service_name = service.name  # Lobby

            for method in service.method:
                method_name = method.name

                full_method = f".{package}.{service_name}.{method_name}"

                rpc_map[full_method] = {
                    "req": method.input_type,
                    "resp": method.output_type
                }
    output = json.dumps(rpc_map, separators=(',', ':'), indent=None).encode('utf-8')
    target = BASE_DIR / 'proto' / 'liqi.json'
    tmp = target.with_suffix(target.suffix + '.tmp')
    tmp.write_bytes(output)
    tmp.replace(target)


def update(max_version: str, liqi_version: str, token: str) -> str:
    # RPC 映射可由本地描述文件重建，无需联网下载。
    if (BASE_DIR / 'proto' / 'liqi.desc').is_file() and not (BASE_DIR / 'proto' / 'liqi.json').is_file():
        _generate_liqi_json()
    req = _download_liqi_latest_release(token)
    if req.headers.get("X-RateLimit-Remaining") == "0":
        if missing_local_files():
            raise RuntimeError("GitHub API 额度已用完，无法下载首次启动所需数据；请稍后重试或配置 liqi.github_token")
        # 匿名 API 额度(60次/h)耗尽：无法确认远端版本，跳过本次检查。
        # 本地文件可能已是最新，不应误报"无法更新"。
        logger.warning("GitHub API 额度已用完，跳过 liqi 更新检查（本地版本：{}）。", liqi_version)
        logger.warning("如需手动更新：前往 https://github.com/Avenshy/MajsoulData/releases/latest 下载 "
                       "max_data.yaml 放入 ./config/、liqi.desc 放入 ./proto/（均覆盖同名文件），"
                       "并将 ./config/settings.yaml 的 liqi.liqi_version 改为最新版本号")
        return liqi_version
    req.raise_for_status()
    liqi = req.json()
    new_version = liqi["tag_name"]

    if liqi_version == new_version and not missing_local_files():
        logger.success(f"liqi文件无需更新，当前版本：{new_version}")
    else:
        blobs = _download_liqi_assets(liqi, token)
        for name in LIQI_FILES:
            _atomic_write(name, blobs[name])
        _generate_liqi_json()
        logger.success(f"liqi文件更新成功：{new_version}")
    
    req = _download_max_latest_release(token)
    if req.headers.get("X-RateLimit-Remaining") != "0":
        req.raise_for_status()
        max = req.json()
        new_max_version = max["tag_name"]
        if max_version == new_max_version:
            logger.success(f"雀魂MAX无需更新，当前版本：{new_max_version}")
        else:
            logger.warning(f"雀魂MAX有新版本：{new_max_version}，请前往 {max['html_url']} 下载更新！")
        
    return new_version
