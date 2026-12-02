---
name: yt-shorts
description: Plan and script a YouTube Short from one idea: a first-two-seconds hook, a tight vertical script with on-screen text, a timed beat sheet, and a loop-friendly ending. Use whenever the user wants a YouTube Short, a vertical video, a short-form clip from a long video, or asks how to get more viewers from Shorts.
---

# yt-shorts

Shorts are decided in the first seconds and judged by whether people stay and rewatch. Keep one idea, cut everything that does not serve it, and make the end flow back to the start.

## Before you write

Read the channel voice profile (`voice.md` in the project root, else `~/.claude/youtube-voice.md`). Get the idea in one line (what the viewer learns, sees, or feels), the source (an existing long video to clip, or a fresh idea), and the length target. Shorts can run up to 3 minutes now; shorter is usually better for one-idea content, so default to 20-45 seconds unless the idea needs more, and say why.

## Workflow

1. **Hook (0-2s):** one of: the result first, a visual that raises a question, a bold claim the viewer wants proven, or a "wait for it" with a real payoff. The hook is both spoken and on screen; many people watch muted, so on-screen text must carry it alone. No greeting, no logo sting.
2. **Three hook options** with different openings. Pick one with a reason.
3. **Script:** 60-110 spoken words for a 30-45s Short (at about 150 wpm), short lines, one idea. Add a cut or new visual every 2-4 seconds, marked in `[brackets]`, and on-screen text (max about 7 words at a time) for key beats.
4. **Ending:** pay off the promise, then end on a line or visual that flows into the first frame so a rewatch feels natural. One light call to action at most (a follow-up Short, the long video). Avoid "like and subscribe".
5. **Check:** save as `short.txt` and run `python skills/yt-script/beats.py short.txt --max-seconds 60` (use `--max-seconds 45` or the chosen limit). Fix slow-start and long-stretch flags.
6. **Package:** a title under about 40 characters that works as on-screen context, a first-line description, and 2-3 hashtags (`#Shorts` is not required). Suggest a vertical 9:16 export and keep key content out of the bottom area where UI covers it.
7. If clipping from a long video, point to the most self-contained 20-45 seconds, say where to cut so it opens on the strongest moment, and what text to overlay. Do not suggest re-uploading others' content.

## Rules

- Do not invent facts, results, or demos. Mark claims to check with `[VERIFY]`.
- Do not use copyrighted music or footage unless the creator has rights; suggest the platform's licensed audio where appropriate.
- No misleading hooks: if the payoff is not in the video, change the hook.
- The creator records and publishes.
