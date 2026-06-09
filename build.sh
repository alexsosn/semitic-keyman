#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")"
mkdir -p build

if command -v kmc >/dev/null 2>&1; then
  KMC=(kmc)
else
  KMC=(npx -y @keymanapp/kmc)
fi

"${KMC[@]}" build source/ugaritic_translit.kmn -o build/ugaritic_translit.js
"${KMC[@]}" build source/dulat.uga.wordlist.model.ts -o build/dulat.uga.wordlist.model.js
"${KMC[@]}" build source/ugaritic_translit.kps -o build/ugaritic_translit.kmp
"${KMC[@]}" build source/dulat.uga.wordlist.model.kps -o build/dulat.uga.wordlist.model.kmp
