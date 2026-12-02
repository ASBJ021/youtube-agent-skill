---
name: yt-script
description: Write a YouTube video script from one idea, with a hook for the first 30 seconds, an open loop, a retention-aware structure, B-roll and visual cues, and a timed beat sheet. Use whenever the user wants to script, outline, or tighten a YouTube video, fix a weak intro, improve retention, or asks how to structure a video.
---

# yt-script

A script has one job: keep the viewer watching until the promise in the title is paid off. Retention comes from a fast start, a reason to stay, and a visual or conceptual change every few seconds.

## Before you write

1. Read the channel voice profile (`voice.md` in the project root, else `~/.claude/youtube-voice.md`). Match the creator's pace and wording, and use their real stories and numbers only.
2. Confirm the packaging first: the title and thumbnail promise (see `yt-title`). If there is none, write one line: *"Viewers click because ___; they stay because ___."* The script is built to deliver exactly that.
3. Get the facts: what the creator did, found, or knows, with real numbers, names, and steps. Do not invent demos, results, sources, or quotes. For explainers on facts you do not already hold, research and cite sources or ask the creator.
4. Ask the target length and speaking pace (default 150 words per minute) if unknown.

## Structure

- **Hook (0-30s):** show the payoff or the stakes immediately. State the promise, prove it is real with a quick glimpse of the result or the problem, and skip greetings, channel intros, and "before we get started". The title's promise should be confirmed in the first sentence or two.
- **Open loop:** plant a question or reveal the viewer only gets by staying ("the third mistake cost me two weeks", "I'll show the result at the end").
- **Body:** 3-5 beats, each a mini-story: a problem, an attempt, a turn, a takeaway. Put the strongest beat early, not last. Change something every 5-10 seconds: a cut, a graphic, a screen recording, a B-roll shot, a zoom, or a shift in energy. Mark these in `[brackets]`.
- **Pattern interrupts** at natural dips: a surprising stat, a question to the viewer, a quick recap, or a section title card.
- **Payoff:** close the open loop clearly and fully.
- **Ending:** one next step, ideally the next video that continues the viewer's journey ("if you want X, watch this next"). Skip long goodbyes and multi-part asks. Mention sponsors or affiliate links where the creator has them, with required disclosure, in their natural place (never buried).

## Workflow

1. Outline in 5-8 lines: hook, loop, beats, payoff, ending. Show it if the video is long, and wait for a nod only if the direction is unclear.
2. Write the script in the creator's voice: short sentences, spoken rhythm (read it aloud), contractions. Put visual cues in `[brackets]` on their own lines, section names as `## HOOK`, `## BEAT 1`, and so on.
3. Save as `script.txt` and run `python skills/yt-script/beats.py script.txt --wpm 150`. It prints a timed beat sheet and flags: slow starts, no open loop or no payoff, long stretches without a visual cue, a pile of end asks, and (with `--max-seconds`) a runtime over the limit. Fix every FIX line.
4. Run the spoken lines through `yt-human` if they read like writing instead of speech.
5. Deliver: the script, the timed beat sheet, a B-roll/asset shot list, and 3 alternative hooks with different openings (a result-first, a problem-first, and a story-first) so the creator can pick the one that sounds like them.

## Rules

- Everything factual must be true and attributable. Mark any claim the creator needs to verify or source with `[VERIFY]`.
- Do not write medical, legal, or financial claims as certainties.
- Do not pad to hit a length target. Shorter and denser beats longer and thinner.
- This skill writes the script; the creator records and publishes.
