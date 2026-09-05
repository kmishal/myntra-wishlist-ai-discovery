#!/bin/bash
# Render deck/deck.html to deck/deck.pdf at 13.333in x 7.5in, then copy it to
# the submission filename the brief asks for ("NL <Company>").
set -e
D="$(cd "$(dirname "$0")" && pwd)"
CHROME="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
"$CHROME" --headless --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$D/deck.pdf" "file://$D/deck.html"
cp "$D/deck.pdf" "$D/NL Myntra.pdf"
echo "wrote $D/deck.pdf and $D/NL Myntra.pdf"
