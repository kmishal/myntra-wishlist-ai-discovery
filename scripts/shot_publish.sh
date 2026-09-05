#!/bin/bash
# Screenshot the published results page so the JS is proven to have run.
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"
OUT="${1:-/tmp/publish-shot.png}"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless --disable-gpu --hide-scrollbars \
  --window-size=1500,2600 --virtual-time-budget=6000 \
  --screenshot="$OUT" "file://$R/docs/publish/saved-not-bought-v2.html"
echo "wrote $OUT"
