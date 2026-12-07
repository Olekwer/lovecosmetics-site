#!/bin/bash
# Usage: tools/shot.sh <page> [width] [height] — screenshot from local server to tools/shots/
D=$(cd "$(dirname "$0")" && pwd); mkdir -p "$D/shots"; U=$(mktemp -d)
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu --hide-scrollbars --no-first-run --user-data-dir="$U" \
  --force-device-scale-factor=1 --virtual-time-budget=5000 --window-size=${2:-1440},${3:-4000} \
  --screenshot="$D/shots/$1-${2:-1440}.png" "http://localhost:8765/$1.html" >/dev/null 2>&1
rm -rf "$U"; echo "$D/shots/$1-${2:-1440}.png"
