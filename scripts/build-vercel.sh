#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."

if command -v uv >/dev/null 2>&1; then
  exec uv run --no-project --python 3.12 --with-requirements requirements.txt python build.py
fi

deps="$(mktemp -d)"
trap 'rm -rf "$deps"' EXIT
python3 -m pip install --disable-pip-version-check --target "$deps" -r requirements.txt
PYTHONPATH="$deps${PYTHONPATH:+:$PYTHONPATH}" python3 build.py
