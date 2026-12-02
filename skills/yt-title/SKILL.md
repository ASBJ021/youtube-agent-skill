---
name: yt-title
description: Generate and score YouTube titles and thumbnail text for a video idea, with a click-versus-promise check so the packaging matches the content. Use whenever the user wants YouTube title ideas, thumbnail concepts, to improve a weak title, to rename an underperforming video, or asks "what should I call this video".
---

# yt-title

Title and thumbnail are one unit: together they decide whether a viewer clicks, and the video has to pay off what they promise or watch time collapses. Write packaging that is both compelling and honest.

## Before you write

1. Read the channel voice profile (`voice.md` in the project root, else `~/.claude/youtube-voice.md`).
2. Pin down the video in three lines: **who** it is for, the **one promise** (what the viewer will know, have, or feel by the end), and the **proof** (what in the video makes the promise believable: a result, a demo, a story). If the video does not exist yet, say that packaging should be settled before scripting and use this as the input to `yt-script`.

## Workflow

1. **Titles.** Write 10 candidates across formulas from `titles.json` (how-to, number list, experiment, versus, mistake, story, time box...). Keep the strongest idea in the first ~60 characters, since feeds truncate. Prefer the viewer's own words (what they would type or say) over cleverness.
2. **Thumbnail text.** For the best 5, add 1-4 words of thumbnail text after a `|`. It should add a second angle (the emotion, the number, the stakes), not repeat the title.
3. **Score.** Save to `titles.txt` and run `python skills/yt-title/titlescore.py titles.txt`. Show the top 5 with scores and the formula used. The scorer filters vague, bloated, or bait-heavy titles well and cannot choose between good ones, so give your pick with reasoning and let the user decide.
4. **Thumbnail concept** for the pick: describe the one idea the image shows (a face with a clear emotion, the before/after, the object at the centre of the story), the focal point, 2-3 colors for contrast, and what to leave out. Aim for something readable at small size on a phone. Describe it; do not generate images unless asked. Do not use real people's likenesses or others' brand assets without permission.
5. **Click-versus-promise check.** For each finalist, state what a viewer expects when they click, and whether the video delivers it in the first 30 seconds. If the title promises more than the video delivers, rewrite the title or flag the gap to fix in the script. Packaging that overpromises raises CTR and lowers retention, and YouTube's recommendations follow viewer satisfaction, not clicks alone.
6. **Test plan.** Recommend publishing with one pack and, once the video is live, using YouTube Studio's title and thumbnail testing ("Test & compare") where available to split-test two variants. Say what to look at (watch time share, not only CTR).
7. Run the finalists through `yt-human` if they read stiff.

## Output format

```
VIDEO: <promise in one line> | PROOF: <what backs it>

TOP 5 (scored)
1. [score] Title | THUMB TEXT   - formula, why it works
...
PICK: #N because ...

THUMBNAIL CONCEPT
<description>

PROMISE CHECK
<what the viewer expects vs what the first 30s delivers>

A/B TEST: <variant B and what to measure>
```

Never invent results or claims the user cannot show. No misleading thumbnails, fake play buttons, or fake urgency.
