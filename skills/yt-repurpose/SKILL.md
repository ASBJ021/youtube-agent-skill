---
name: yt-repurpose
description: Turn one long YouTube video, podcast, livestream, or article into a package of Shorts, a follow-up video, community posts, and chaptered description, picking the best self-contained moments. Use whenever the user wants to get more out of an existing video, clip a long video into Shorts, or convert a blog post or podcast into YouTube content.
---

# yt-repurpose

One long piece holds many short ones. The job is to find the moments that stand alone and re-package them, not to chop the original into fragments that need context.

## Before you start

Read the channel voice profile (`voice.md` in the project root, else `~/.claude/youtube-voice.md`). Get the source as a transcript with timestamps (YouTube's auto-transcript is fine, as is a pasted article). Ask who owns the content: only the creator's own material (or material they have explicit permission to use) should be clipped. Do not suggest re-uploading someone else's video.

## Workflow

1. **Mine the transcript.** List every moment that works alone: a surprising claim, a story with an ending, a tip with a visible result, a funny exchange, a strong opinion, a before/after. Record timestamps. Aim for 10-15 candidates.
2. **Score each** on: opens on something interesting within 2 seconds, one clear idea, a complete arc in 20-60 seconds, no required context, and a payoff. Keep the best 5-8.
3. **For each Short**, give: start and end timestamps, the exact cut-in line (which sentence opens it, trimming any warm-up), a hook alternative if the original opening is weak, on-screen text (max 7 words per card), a title under about 40 characters, and a loop-friendly last line. Use `yt-shorts` conventions and check long ones with `skills/yt-script/beats.py`.
4. **Long-form follow-ups:** identify any thread viewers will want more of (a topic mentioned for 90 seconds that deserves a full video) and give each a title/promise via `yt-title`.
5. **Community posts and descriptions:** 2-3 community post ideas (a poll on the next topic, a behind-the-scenes still, a question from the video), and a chaptered description for the long video via `yt-description`.
6. **Sequence:** stagger Shorts over 1-2 weeks, starting with the strongest and linking back to the full video where it is relevant (use the related-video link, not "link in bio" bait).
7. Run on-screen text and hooks through `yt-human`.

## Output format

```
SOURCE: <title, length>
MOMENTS FOUND: <list with timestamps; picked ones marked>

SHORT 1  mm:ss-mm:ss | title
  Opens with: "..."  | On-screen: ...  | Ends on: "..."
...
FOLLOW-UP VIDEOS: ...
COMMUNITY POSTS: ...
SCHEDULE: ...
```

Quote only what is in the transcript; do not add facts or lines the creator did not say.
