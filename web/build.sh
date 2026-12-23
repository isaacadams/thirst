#!/bin/sh
# Builds the browser demo into a folder: web/build.sh [FOLDER], or web/dist without one.
# Needs Blood and wasm-ld (on Ubuntu: sudo apt install lld).
set -eu
cd "$(dirname "$0")/.."
out="${1:-web/dist}"
mkdir -p "$out"
blood build thirst --target wasm32-unknown-unknown --emit cdylib -o "$out/thirst.wasm"
cp web/index.html web/thirst.js "$out/"
# The font's license asks to travel with it.
sed -n '1,/^namespace/{/^\/\//s/^\/\/\/* *//p}' font.blood > "$out/font-license.txt"
# Keeps GitHub Pages from running the files through Jekyll.
touch "$out/.nojekyll"
