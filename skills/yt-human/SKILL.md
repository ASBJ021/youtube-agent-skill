---
name: yt-human
description: Humanize a YouTube script, description, or comment so it sounds like the creator speaking, not like AI or generic YouTube boilerplate. Strips invisible characters and stock phrases, scores the text on five checks, and rewrites flagged lines. Use on any draft before it ships, or when the user says a script sounds robotic, written, or fake.
---

# yt-human

Clean a draft and make it sound like one specific person talking. Two stages: a mechanical pass (scripts) and a voice pass (you).

## Workflow

1. Read the channel voice profile (`voice.md` in the project root, else `~/.claude/youtube-voice.md`). Without one, ask for a transcript of the creator's best 30 seconds so you have a voice to aim at.
2. **Mechanical pass.** Save the draft and run:
   - `python skills/yt-human/humanize.py draft.txt > clean.txt` strips invisible characters, straightens curly quotes, turns em dashes into commas, and swaps or removes stock phrases (including YouTube ones such as "smash that like button", "welcome back to the channel", "without further ado"). The report on stderr lists what changed.
   - `python skills/yt-human/detect.py clean.txt` returns a 0-100 slop score from five local heuristics: stock phrases, dash/label density, flat sentence rhythm, triplet and "not X but Y" frames, and repeated openers.
3. **Voice pass for spoken text.** Scripts are heard, not read, so check by reading aloud:
   - Replace abstractions with the specific thing that happened: a name, a number, a shot of the actual screen.
   - Use contractions and sentence fragments the creator uses; vary rhythm with a three-word line after a long one.
   - Cut sentences that announce what is coming ("In this video we're going to...") unless the creator really says them.
   - Break the habit of three-item lists and "not X, but Y" reveals.
   - Keep the creator's catchphrases and quirks. Do not add fake stumbles.
4. Re-run `detect.py`. Aim under 20, and stop when it sounds right, not only when the score drops.
5. Report the score before and after, a one-line summary of changes, and the final text. Never change facts, numbers, or claims. If a line only works because it is vague, ask the creator for the real detail.

## Notes

- The scripts are local heuristics, not calls to a detector service. A low score does not prove a person wrote the text; the goal is writing that is specific and in the creator's voice.
- `humanize.py --keep-dashes` leaves em dashes alone for creators who use them on purpose.
- Add the creator's own pet peeves to `slop.json`.
