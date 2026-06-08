#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p build

if command -v kmc >/dev/null 2>&1; then
  KMC=(kmc)
else
  KMC=(npx -y @keymanapp/kmc)
fi

"${KMC[@]}" build source/cuc_translit.kmn -o build/cuc_translit.js
"${KMC[@]}" build source/cuc_translit.kps -o build/cuc_translit.kmp
