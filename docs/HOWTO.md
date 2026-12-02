# How to use youtube-agent-skill

A hands-on guide, from zero to your first video package. About 30 minutes.

## 1. Install (5 minutes)

You need [Claude Code](https://claude.com/claude-code) (or any Claude setup that supports skills) and Python 3.

```bash
git clone <your-fork-or-copy> youtube-agent-skill
cd youtube-agent-skill

# Option A: personal skills, available everywhere
cp -r skills/yt-* ~/.claude/skills/

# Option B: this project only
mkdir -p .claude/skills && cp -r skills/yt-* .claude/skills/
```

Open Claude Code in the repo and type `/` to see the `yt-*` commands. If they do not show up, restart the session. In a plain chat window you can paste a single `SKILL.md`, but the Python tools will not run.

## 2. Write your channel voice profile (15 minutes, the most important step)

```bash
cp templates/voice.md voice.md        # project root
# or: cp templates/voice.md ~/.claude/youtube-voice.md
```

Fill it in. Three examples are in `templates/examples/`:

| Example | Style |
|---|---|
| `voice-ai-explainer-channel.md` | calm, dry, technical build-and-explain |
| `voice-coding-tutorials.md` | encouraging, screen-recorded project builds |
| `voice-cooking-channel.md` | fast, warm, lots of Shorts |

All three are fictional channels. Copy the structure, not the content.

What makes a profile work:
- **Real material beats adjectives.** Three real stories with numbers outweigh a paragraph about your tone.
- **Paste the opening 30 seconds of two videos you are proud of.** Scripts then match your actual rhythm.
- **List what you never say** ("welcome back to the channel", "smash that like button") and what you will not claim.
- **Write down disclosures** (sponsors, affiliate links) so descriptions always include them.

## 3. Your first video package

Start with packaging, then the script, then the description.

```
/yt-title   My simulator was perfect but the real arm failed in 3 seconds; randomizing friction, mass and latency fixed it
```

You get 10 title candidates with thumbnail text, scored by `titlescore.py`, a recommended pick, a thumbnail concept, and a **click-versus-promise check** (does the video deliver what the title implies in the first 30 seconds?).

```
/yt-script   Use the chosen title. 12 minutes, I speak at about 150 words per minute.
```

You get a script with a 30-second hook, an open loop, visual cues in `[brackets]`, and a timed beat sheet from `beats.py` that flags slow starts, long talking stretches with no visual change, and ending pileups.

```
/yt-description   <paste your timestamps and links>
```

You get a search-friendly opening, chapters, links, disclosure lines, hashtags, and a pinned comment, linted by `desc.py`.

Then record, edit, and publish yourself. After upload, use YouTube Studio's title and thumbnail testing ("Test & compare") where available to compare two variants.

## 4. The weekly routine (1-2 hours of planning and writing; filming is separate)

| Step | Command | Time |
|---|---|---|
| Review what worked | `/yt-audit` with your Studio export | 10 min |
| Plan the month | `/yt-plan` | 10 min |
| Package the next video | `/yt-title` | 15 min |
| Write the script | `/yt-script`, then `/yt-human` | 30-60 min |
| Description and chapters | `/yt-description` | 10 min |
| Shorts from the long video | `/yt-shorts` or `/yt-repurpose` | 20 min |
| Comments | `/yt-reply` | 15 min |

## 5. The other workflows

- **Channel setup or rebrand:** paste your channel name, About text, trailer description, playlists, and the last 10-20 titles into `/yt-channel`. You get a five-second-visitor test, scores, a promise line, a rewritten About, and playlist structure.
- **Shorts:** `/yt-shorts` writes a 20-45 second script with a 2-second hook and on-screen text (many people watch muted). Run `beats.py short.txt --max-seconds 45` to check length.
- **Repurposing:** give `/yt-repurpose` a transcript with timestamps. It picks the 5-8 self-contained moments, gives cut points and on-screen text, and suggests follow-up videos.
- **Comments:** paste a comment export into `/yt-reply` for prioritized replies, a pinned comment, and the questions that deserve their own videos.

## 6. Use the tools on their own

No Claude needed:

```bash
python3 skills/yt-title/titlescore.py titles.txt
python3 skills/yt-script/beats.py script.txt --wpm 150
python3 skills/yt-script/beats.py short.txt --max-seconds 45
python3 skills/yt-description/desc.py description.txt --duration 12:34
python3 skills/yt-human/detect.py script.txt
python3 skills/yt-audit/audit.py videos.csv --top 10
```

- `titles.txt`: one title per line, thumbnail text after a `|`.
- `script.txt`: sections start with `## NAME`, visual cues start with `[`, blank lines separate beats.
- `videos.csv`: `title, published, views` and, ideally, `impressions, ctr, avg_pct_viewed, format`. Export from YouTube Studio (Analytics, Content, Advanced mode).

## 7. Make it yours

- **Add title formulas** that work in your niche to `skills/yt-title/titles.json`.
- **Add your pet peeves** to `skills/yt-human/slop.json`.
- **Update limits** (title length, description length, chapter rules, Shorts length) at the top of the scripts if YouTube changes them.
- **Change the pace default** (150 wpm) with `--wpm`; measure your own by timing a recorded script.

## 8. Troubleshooting

| Problem | Fix |
|---|---|
| Scripts sound written, not spoken | Run `/yt-human`, read the script aloud, and break any sentence you run out of breath on. |
| Beat sheet says "slow start" | Delete greetings and channel intros from the first 30 seconds; open on the payoff or stakes. |
| Audit says "packaging problem" | Viewers who click stay; test a new title and thumbnail. |
| Audit says "content problem" | Good click-through, weak retention; tighten the hook and make sure the promise is paid off early. |
| Titles all look alike | Give `/yt-title` the proof you have (a result, a demo, a story). Vague input gives vague titles. |
| Commands do not show up | Check `~/.claude/skills/yt-title/SKILL.md` exists, then restart the session. |

## 9. Ground rules

- The skills write; you record and publish. Do not use bots to upload, comment, or engage on your behalf.
- No misleading titles or thumbnails. The skills check promise-versus-payoff for a reason: clicks without satisfaction lower watch time and hurt the video.
- Disclose sponsorships and affiliate links, and follow the rules in your country.
- Only clip and re-upload your own content (or content you have permission to use).

Next: [AUTOMATION.md](AUTOMATION.md) shows how to automate the packaging and checking so the manual steps are your review, filming, and publishing.
