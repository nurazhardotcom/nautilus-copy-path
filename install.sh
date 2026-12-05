#!/usr/bin/env bash
set -euo pipefail

EXT_DIR="${HOME}/.local/share/nautilus-python/extensions"
mkdir -p "${EXT_DIR}"
cp -f "$(dirname "$0")/copy_path.py" "${EXT_DIR}/copy_path.py"
nautilus -q || true
echo "Installed copy_path.py to ${EXT_DIR} and restarted Nautilus."
