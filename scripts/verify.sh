#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
if [[ ! -f "$ROOT/.venv/Scripts/python.exe" ]]; then
    echo "Run bash scripts/setup.sh first." >&2
    exit 1
fi
export PYTHONUTF8=1
exec "$ROOT/.venv/Scripts/python.exe" "$ROOT/tools/tool.py" verify "$@"
