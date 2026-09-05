#!/bin/bash
# Dump the published page's DOM after its JS has run, so the rendered
# sections can be checked without eyeballing a screenshot.
set -e
R="$(cd "$(dirname "$0")/.." && pwd)"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless --disable-gpu --virtual-time-budget=8000 --dump-dom \
  "file://$R/docs/publish/saved-not-bought-v2.html" 2>/dev/null
