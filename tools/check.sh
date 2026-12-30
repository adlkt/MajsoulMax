#!/bin/sh
# 一键门禁：ruff → pyright（strict）→ pytest，任一步失败立即退出。
# 用法：./tools/check.sh [pytest 额外参数，如具体测试文件]
set -eu

ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
cd "$ROOT"

if [ ! -x .venv/bin/python ]; then
    echo "未找到 .venv，请先运行：uv sync" >&2
    exit 1
fi

.venv/bin/ruff check .
.venv/bin/pyright
.venv/bin/python -m pytest "$@"
