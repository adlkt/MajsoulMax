#!/usr/bin/env bash
# 只启动本地改包服务；流量接管和路由由 Clash Verge 负责。
# 用法: ./start.sh [端口]，默认 23410；自定义端口需同步 clash/clash-verge.js 与 clash/clash-verge.yaml 中的 port。
set -euo pipefail
cd "$(dirname "$0")"

PORT="${1:-23410}"
unset VIRTUAL_ENV

if ! [[ "$PORT" =~ ^[0-9]+$ ]] || [ "${#PORT}" -gt 5 ]; then
    echo "✗ 端口必须是 1–65535 的整数"
    exit 1
fi
PORT=$((10#$PORT))
if [ "$PORT" -lt 1 ] || [ "$PORT" -gt 65535 ]; then
    echo "✗ 端口必须是 1–65535 的整数"
    exit 1
fi

if ! command -v uv >/dev/null 2>&1; then
    echo "✗ 未找到 uv，请先安装 uv"
    exit 1
fi

if lsof -nP -iTCP:"$PORT" -sTCP:LISTEN >/dev/null 2>&1; then
    echo "✗ 端口 $PORT 已被占用，请关闭占用进程或指定其他端口："
    lsof -nP -iTCP:"$PORT" -sTCP:LISTEN
    exit 1
fi

uv sync --quiet

exec uv run python addons.py "$PORT"
