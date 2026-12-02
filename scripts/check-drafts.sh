#!/usr/bin/env bash
# Run the local YouTube checks on every video package in a drafts folder. No network, no Claude needed.
# Exits non-zero if any check reports a FIX line, so it can gate CI.
#
# Usage:
#   scripts/check-drafts.sh [drafts/2026-11-17]      (default: newest folder under drafts/)
#   WPM=150 SCRIPT_MAX_SECONDS=900 scripts/check-drafts.sh
set -uo pipefail
cd "$(dirname "$0")/.."

DIR="${1:-$(ls -d drafts/*/ 2>/dev/null | sort | tail -1)}"
WPM="${WPM:-150}"
[ -n "${DIR:-}" ] && [ -d "$DIR" ] || { echo "no drafts folder found"; exit 1; }

status=0
for v in "$DIR"/video-*/; do
  [ -d "$v" ] || continue
  echo "=== $v"
  if [ -f "$v/titles.txt" ]; then
    echo "-- titles"; python3 skills/yt-title/titlescore.py "$v/titles.txt" | sed -n '1,3p'
  fi
  if [ -f "$v/script.txt" ]; then
    args=(--wpm "$WPM"); [ -n "${SCRIPT_MAX_SECONDS:-}" ] && args+=(--max-seconds "$SCRIPT_MAX_SECONDS")
    echo "-- script"; out=$(python3 skills/yt-script/beats.py "$v/script.txt" "${args[@]}")
    echo "$out" | grep -E "spoken words|FIX|ok " || true
    echo "$out" | grep -q "FIX" && status=1
    echo "-- slop"; python3 skills/yt-human/detect.py "$v/script.txt" | head -1
  fi
  if [ -f "$v/description.txt" ]; then
    echo "-- description"; out=$(python3 skills/yt-description/desc.py "$v/description.txt")
    echo "$out" | grep -E "FIX|ok " || true
    # placeholders like [00:00] are expected until you fill them in; report other problems
    echo "$out" | grep -q "FIX" && status=1
  fi
done

[ $status -eq 0 ] && echo "All packages passed." || echo "Some packages need work (see FIX lines)."
exit $status
