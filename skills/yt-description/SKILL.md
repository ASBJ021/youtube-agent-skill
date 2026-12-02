---
name: yt-description
description: Write a YouTube description with a search-friendly opening, chapters, links, disclosure lines, hashtags, and a pinned comment, then lint it. Use whenever the user wants a YouTube description, chapters or timestamps, a pinned comment pack, or help with YouTube SEO for an upload.
---

# yt-description

The description helps search and suggested placement, gives viewers navigation (chapters), and is where links and required disclosures live. Write it for people first.

## Before you write

Read the channel voice profile (`voice.md` in the project root, else `~/.claude/youtube-voice.md`). Get: the final title, the video's one promise, a transcript or timed outline (for chapters), the duration, the links to include (next video, playlist, resources, socials), and any sponsorship or affiliate relationships that need disclosure. Without timestamps, ask for them; never guess chapter times.

## Workflow

1. **Opening (first ~130 characters):** the part visible in search and before "...more". State what the viewer gets and use the main search phrase naturally, the way a person would say it. No greeting, no link, no "subscribe" first.
2. **Summary (2-4 sentences):** what the video covers and who it is for, in plain language. Include related phrases people actually search for, but only where they fit; do not stuff keywords.
3. **Links block:** the next video or playlist first, then resources mentioned in the video. Put the single most important link near the top.
4. **Disclosures:** if there is a sponsor, affiliate link, or free product, add a clear line near the top ("This video is sponsored by...", "Some links are affiliate links...") and remind the creator to use YouTube's paid-promotion setting and follow their country's rules. Do not omit this.
5. **Chapters:** from the timed outline, one per major beat. First at `0:00`, at least three, each at least 10 seconds, ascending, short descriptive titles that read like search phrases (not "Part 2").
6. **Hashtags:** 3-5 relevant ones at the end (the first three show above the title); more than 15 gets all of them ignored.
7. **Lint.** Save as `description.txt` and run `python skills/yt-description/desc.py description.txt --duration 12:34`. Fix every FIX line.
8. **Extras:** a pinned comment (a question that invites a specific answer, or the key resource), and 3-5 tags if the creator still wants them. Say honestly that tags have little effect today; the title, thumbnail, and viewer behavior matter far more.

## Rules

- Do not make claims about the video that it does not deliver.
- Do not add competitor channel names or trademarked terms to rank for them.
- Check that all links and timestamps are real; leave bracketed placeholders for anything the user has not supplied.
- The creator pastes it into YouTube Studio; do not attempt to upload.
