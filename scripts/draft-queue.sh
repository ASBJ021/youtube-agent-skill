#!/usr/bin/env bash
# Prepare a YouTube video package per idea in a queue file, headless: titles + thumbnail concept,
# script + beat sheet, and description + chapters placeholders. Nothing is uploaded or published.
# Output goes to drafts/<date>/video-NN/ for you to review.
#
# Usage:
#   scripts/draft-queue.sh [queue/ideas.txt]
#
# Requirements: Claude Code installed and logged in (or ANTHROPIC_API_KEY), python3,
# skills installed in ./.claude/skills or ~/.claude/skills, and voice.md in the repo root
# (or ~/.claude/youtube-voice.md). Check `claude --help` if a flag has changed.
#
# Queue line format:  idea text | optional target minutes | optional wpm
set -euo pipefail
cd "$(dirname "$0")/.."

QUEUE="${1:-queue/ideas.txt}"
OUT="drafts/$(date +%F)"
MAX_TURNS="${MAX_TURNS:-25}"
mkdir -p "$OUT"

command -v claude >/dev/null || { echo "claude CLI not found"; exit 1; }
[ -f "$QUEUE" ] || { echo "queue file not found: $QUEUE"; exit 1; }
[ -f voice.md ] || [ -f "$HOME/.claude/youtube-voice.md" ] || { echo "no voice profile: copy templates/voice.md to voice.md"; exit 1; }

n=0
while IFS= read -r line || [ -n "$line" ]; do
  case "$line" in ""|\#*) continue ;; esac
  n=$((n + 1))
  id=$(printf '%02d' "$n")
  idea=$(echo "$line" | awk -F'|' '{gsub(/^ +| +$/,"",$1); print $1}')
  mins=$(echo "$line" | awk -F'|' '{gsub(/^ +| +$/,"",$2); print ($2==""?"10":$2)}')
  wpm=$(echo "$line" | awk -F'|' '{gsub(/^ +| +$/,"",$3); print ($3==""?"150":$3)}')
  dir="${OUT}/video-${id}"
  mkdir -p "$dir"
  echo "[$id] $idea (${mins} min, ${wpm} wpm)"
  claude -p "Prepare a YouTube video package for this idea: ${idea}
Target length: ${mins} minutes at ${wpm} words per minute.

Read my voice profile first. Then:
1. Use the yt-title skill. Save the scored candidates to ${dir}/titles.txt (one per line, thumbnail text after a |) and the pick plus thumbnail concept and promise check to ${dir}/packaging.md.
2. Use the yt-script skill. Save the script to ${dir}/script.txt and the timed beat sheet to ${dir}/beats.md. Run the local checks with python3 and fix every FIX line.
3. Use the yt-description skill. Save the description with bracketed placeholders for timestamps and links you do not have to ${dir}/description.txt.
Do not upload, publish, or contact anyone. Do not invent results, demos, sources or numbers not in the voice profile or the idea; mark claims to verify with [VERIFY]." \
    --allowedTools "Read" "Write" "Bash(python3:*)" \
    --max-turns "$MAX_TURNS" \
    > "${dir}/run.log" 2>&1 \
    || echo "  run failed for idea $id; see ${dir}/run.log"
done < "$QUEUE"

echo "Prepared $n video package(s) in $OUT"
echo "Next: scripts/check-drafts.sh $OUT"
