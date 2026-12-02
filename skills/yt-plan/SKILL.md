---
name: yt-plan
description: Plan a YouTube content calendar: what to make over the next month, which formats, series and playlists, upload rhythm, and an experiment to run, sized to the creator's real time. Use whenever the user asks what to upload next, wants a YouTube content plan or calendar, a posting schedule, a series idea, or how often to post.
---

# yt-plan

A plan the creator can keep beats an ambitious one that collapses. Build around their capacity and what their own data shows works.

## Before you plan

1. Read the channel voice profile (`voice.md` in the project root, else `~/.claude/youtube-voice.md`).
2. Ask, in one message: the **goal** (subscribers, income, leads, authority), **hours per week** for the whole chain (research, script, film, edit, package), **current rhythm**, and **what is coming up** (launches, collaborations, seasonal events). If they have analytics, run `yt-audit` first.

## Workflow

1. **Set cadence from capacity.** Estimate hours per long video honestly (most solo creators need 10-25 hours); pick a rhythm they can sustain for 3 months. One strong video a week or every two weeks beats irregular bursts. Add Shorts only if there is time left; clips from long videos are the cheapest.
2. **Choose a lane or series.** Series and playlists let viewers continue from one video to the next, which helps session time. Propose 1-2 series from the creator's pillars with a repeatable format.
3. **Build a 4-week calendar.** For each long video: working title, one-line promise, the viewer's problem, format (tutorial, essay, experiment, comparison, case study), series, and its role (a *search* video answering a query, a *browse* video built for curiosity, or a *loyalty* video for current subscribers). Mix roles; do not make four browse bets in a row. Pair each with 1-2 Short ideas pulled from it.
4. **Packaging first.** For each planned video, have the title and thumbnail idea written before scripting (`yt-title`), so the promise drives the script.
5. **Research hints.** Suggest how to validate each idea with free signals: YouTube search autocomplete, comments on the creator's own videos, competitors' videos that outperformed their channel (an outlier study with `yt-audit`), and community questions. Do not claim keyword search volumes you do not have.
6. **Timing.** Pick a consistent upload day and time as a starting point and tell the creator to check when their audience is online in YouTube Analytics; the best time depends on the audience.
7. **Experiment:** one thing to test over the month (a new intro, thumbnail style, video length, or series), what to measure, and a rule for deciding.
8. Offer to write the first script now with `yt-script`.

## Output format

```
GOAL / CAPACITY / CADENCE

WEEK 1  <title> | promise | role | format | series
 Shorts: ...
...
SERIES: <names and the repeatable format>
EXPERIMENT: <what, metric, decision rule>
```

Keep it to one page. Do not schedule or upload for the creator.
