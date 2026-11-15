#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)"
if [[ -f "$ROOT/.venv/bin/python" ]]; then
    VENV_PYTHON="$ROOT/.venv/bin/python"
elif [[ -f "$ROOT/.venv/Scripts/python.exe" ]]; then
    VENV_PYTHON="$ROOT/.venv/Scripts/python.exe"
else
    echo "Run bash scripts/setup.sh first." >&2
    exit 1
fi
export PYTHONUTF8=1
exec "$VENV_PYTHON" "$ROOT/tools/tool.py" verify "$@"
