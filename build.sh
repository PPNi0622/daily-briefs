#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
export PATH="${HOME}/bin:${PATH}"
python3 gen.py
hugo --minify
