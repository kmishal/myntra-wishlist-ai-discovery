#!/bin/bash
# Status of the Reddit collection. Run:  bash check.sh
cd "$(dirname "$0")"
F="data/raw/reddit-deep-$(date +%F).csv"
if pgrep -f collect_reddit_deep >/dev/null; then
  echo "STILL RUNNING"
else
  echo "FINISHED (or stopped)"
fi
[ -f "$F" ] && echo "comments collected: $(($(wc -l < "$F") - 1))"
echo "---- progress ----"
cat data/raw/reddit-deep.log 2>/dev/null | tail -8
