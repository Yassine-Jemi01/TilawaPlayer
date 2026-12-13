#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "$(readlink -f "$0")")" && pwd)"
PYTHON=python3
VENV_DIR="$ROOT_DIR/.venv"

if ! command -v "$PYTHON" >/dev/null 2>&1; then
    echo "Python 3 is required. Install Python 3.11 or newer first."
    exit 1
fi

if ! "$PYTHON" -m venv "$VENV_DIR"; then
    echo "Could not create a virtual environment."
    echo "On some distributions, install the python3-venv package and try again."
    exit 1
fi

"$VENV_DIR/bin/python" -m pip install --upgrade pip
"$VENV_DIR/bin/python" -m pip install -e "$ROOT_DIR"

echo
echo "TilawaPlayer is ready."
exec "$VENV_DIR/bin/tilawa-player"
