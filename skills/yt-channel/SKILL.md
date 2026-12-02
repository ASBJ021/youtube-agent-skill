---
name: yt-channel
description: Audit and rewrite a YouTube channel's positioning: channel name and handle fit, banner promise, About description, trailer or featured video, playlists, and what a new visitor understands in five seconds. Use whenever the user wants to improve, rebrand, niche down, or set up their YouTube channel, write the channel description, or plan playlists.
---

# yt-channel

A new visitor decides in seconds whether to subscribe. The channel page should answer: who is this for, what will I get, and why this creator.

## Before you start

Read the channel voice profile (`voice.md` in the project root, else `~/.claude/youtube-voice.md`). Ask for pasted text or screenshots of: channel name and handle, banner, About text and links, channel trailer or featured video, playlist names, and the titles of the last 10-20 videos. You cannot view their logged-in Studio. For a public channel, fetch only what is publicly readable and say what you could not see. Ask for the goal (grow audience, sell a product, get clients, get hired) and the one viewer they most want.

## Workflow

1. **Five-second test:** from the pasted material alone, write what a new visitor would conclude the channel is about. Compare to what the creator intends. The gap is the headline finding.
2. **Score** each part 0-10 with a one-line reason: promise clarity, audience fit, name and handle, banner, About description, trailer, playlists, and consistency of the recent uploads with the promise (do the last 10 videos feel like one channel?).
3. **Rewrite**, in this order:
   - **Promise line:** one sentence: "I help [who] [get what] with [how]" or the channel's equivalent. This becomes the banner text and the first line of About.
   - **About:** first 1-2 lines carry the promise (they show before "more"), then what to expect and how often, who is behind the channel with one real credential or story, and one contact or business link. Add the creator's real upload rhythm only if they keep it.
   - **Trailer or featured video:** a 30-60 second pitch script for new visitors (what the channel covers, the best proof, one video to start with), using `yt-script` conventions. Returning subscribers get a featured video that matches the newest series.
   - **Playlists:** 3-6 playlists named by viewer outcome ("Learn Sim2Real from scratch") rather than internal series names, ordered as a path from beginner to advanced.
   - **Name and handle:** suggest changes only if the current ones hurt discoverability or clarity; renaming has real costs, so say so.
4. **Niche check:** if the recent videos span unrelated topics, say so plainly and propose 1-2 focused lanes with the evidence from `yt-audit` if available. Do not nudge a creator to abandon a topic they love without showing the tradeoff.
5. Run the About and trailer script through `yt-human`.

## Rules

- Use only facts the creator gives: no invented subscriber counts, credentials, or client logos.
- Keep claims honest; no "best channel for X".
- The creator applies the changes in YouTube Studio.
