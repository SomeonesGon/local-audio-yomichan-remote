#!/bin/bash

# Usage:
# ./package.sh
# OR
# ./package.sh --dev

set -euo pipefail

mkdir -p dist
rm -f dist/localaudio.ankiaddon localaudio.ankiaddon

cd plugin
# Build the .ankiaddon from the plugin contents (no top-level folder).
# manifest.json is always included so the add-on can be installed outside AnkiWeb.
zip -r ../dist/localaudio.ankiaddon \
    *.py source/*.py version.txt user_files/.placeholder \
    default_config.json config.json config.md manifest.json \
    -x "*.pyc" "*/__pycache__/*"

if [[ "${1:-}" == "--dev" ]]; then
    # Dev builds keep the manifest as-is; nothing extra to do.
    :
fi

cd ..
cp dist/localaudio.ankiaddon localaudio.ankiaddon 2>/dev/null || true