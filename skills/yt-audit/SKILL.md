---
name: yt-audit
description: Post-mortem of a YouTube channel's videos from analytics, ranked by outlier multiple over the channel median, with a diagnosis per video (packaging problem vs content problem) and a swipe file of what worked. Use when the user shares YouTube Studio data, asks why a video flopped or took off, wants to know what to make next, or wants to study another channel's best videos.
---

# yt-audit

Find out what actually worked and why, so the next videos copy causes instead of coincidences.

## Getting the data

Ask the creator to export from YouTube Studio (Analytics > Content, Advanced mode) or paste a table with `title, published, views` and, ideally, `impressions, ctr, avg_view_duration, avg_pct_viewed, duration, format`. You cannot log into their channel, and they should not share credentials. For another channel (a swipe study), the user can paste only what is public: title, views, upload date, length. CTR and retention are not public, so say that the diagnosis step is limited to the creator's own videos. Do not scrape YouTube.

Aim for 15+ videos; with under 10 per channel the script warns that outliers are hints.

## Workflow

1. Save to `videos.csv` and run `python skills/yt-audit/audit.py videos.csv --top 10`.
2. The script ranks by **multiple** (views over the channel's own median), so it compares each video to the channel's normal rather than to an outside benchmark, and labels each one:
   - **Packaging problem:** viewers who click stay, but too few click. Fix title and thumbnail (`yt-title`).
   - **Content problem:** good CTR, weak retention. The promise is not paid off; fix the hook and structure (`yt-script`).
   - **Both low:** the idea or audience fit is off.
   - **Both strong:** repeat the formula.
3. Look at the top 5 and bottom 3 yourself. For each, explain what was promised, what the first 30 seconds delivered, the length, and the traffic source if available (browse, suggested, search, external) because a viral external spike says little about repeatability. State hypotheses as hypotheses.
4. Summarize patterns the data supports: formulas, formats, lengths, topics, with sample sizes beside every claim.
5. Produce:
   - **Keep doing:** 2-3 repeatable patterns with evidence.
   - **Fix or test:** underperformers framed as experiments (new title/thumbnail test on an existing video, a re-edited intro).
   - **Swipe file:** the best 5 titles with their formulas as adaptable templates, never copied wording.
   - **Next 5 video ideas** that apply the patterns to the creator's pillars (from `voice.md`), each with a one-line promise.

## Rules

- Do not invent numbers or fill missing columns. Leave analysis out where data is missing.
- Views alone mislead: a video can have many views and poor watch time. Prefer watch time, retention, and returning viewers when available.
- Do not compare a 200-video channel's findings with a 12-video channel as if they were equivalent.
