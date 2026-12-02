# youtube-agent-skill

Ten Claude skills for YouTube creators. They write, score, and plan; **you record and publish.** Nothing here logs in to YouTube, uploads, scrapes, or automates an account.

 Inspired by the structure of [instagram-agent-skill](https://github.com/Jakeschincariol/instagram-agent-skill). All content here is original.

## Skills

| Command | What it does |
|---|---|
| `/yt-title` | 10 title and thumbnail-text options, scored, with a thumbnail concept and a click-versus-promise check |
| `/yt-script` | Hook, open loop, retention structure, B-roll cues, and a timed beat sheet |
| `/yt-description` | Search-friendly opening, chapters, links, disclosures, hashtags, pinned comment, linted |
| `/yt-shorts` | One idea into a vertical Short: 2-second hook, script, on-screen text, loop ending |
| `/yt-channel` | Audits channel positioning: promise line, About, trailer, playlists, niche check |
| `/yt-reply` | Triages comments by priority, drafts replies and a pinned comment, mines video ideas |
| `/yt-plan` | A 4-week content calendar sized to your real hours, with a series and one experiment |
| `/yt-human` | Cleans a script or description and scores it on five "sounds like AI" checks |
| `/yt-repurpose` | Turns one long video or podcast into Shorts, follow-ups, and community posts |
| `/yt-audit` | Ranks videos by outlier multiple over your median and diagnoses packaging vs content problems |

## Local tools

Python 3, standard library only, no network.

- `skills/yt-title/titlescore.py`: ranks titles (and `| THUMB TEXT`) on length, specificity, curiosity, viewer payoff, and cleanliness
- `skills/yt-script/beats.py`: turns a script into a timed beat sheet; flags slow starts, missing open loops, long stretches with no visual cue, end-ask pileups, and runtime overruns (`--max-seconds`)
- `skills/yt-description/desc.py`: lints the visible opening, chapters (start at 0:00, at least 3, at least 10s each), hashtags, link placement, disclosure
- `skills/yt-human/humanize.py` and `detect.py`: strip invisible characters and stock phrases; 0-100 slop score
- `skills/yt-audit/audit.py`: outlier multiple, CTR and retention diagnosis, breakdowns by title formula and format

Data files: `yt-title/titles.json` (11 title formulas), `yt-human/slop.json`, `templates/voice.md`.

## Install

```bash
cp -r skills/yt-* ~/.claude/skills/            # personal skills
# or: mkdir -p .claude/skills && cp -r skills/yt-* .claude/skills/   # one project
```

Or add the repo as a plugin: `/plugin marketplace add <your-github-user>/youtube-agent-skill`, then `/plugin install youtube-agent-skill`. Without Claude Code you can paste one `SKILL.md` into a chat; the Python tools will not run there.

## First step: fill in the channel voice

Copy `templates/voice.md` to `~/.claude/youtube-voice.md` (or `voice.md` in your project root) and fill it in. Every skill reads it. Real stories, numbers, and opinions in that file are what keep scripts from sounding like everyone else's.

## Guides

- [docs/HOWTO.md](docs/HOWTO.md): install, write your voice profile, first run, weekly routine, troubleshooting
- [docs/AUTOMATION.md](docs/AUTOMATION.md): schedule drafting and checks (cron, Claude scheduled tasks, GitHub Actions), with a human approval gate
- [templates/examples/](templates/examples/): filled-in voice profiles (fictional) to copy the structure from
- `scripts/draft-queue.sh` and `scripts/check-drafts.sh`: the automation entry points; `queue/ideas.txt` is the idea queue

## Honest limits

- The title scorer is a heuristic panel. It flags vague, bloated, or bait-heavy titles well and cannot choose between good ones; it is not validated against real CTR. Use YouTube's title and thumbnail testing once a video is live.
- Retention advice comes from common creator practice, not guarantees. YouTube's recommendations follow viewer satisfaction, which is why `yt-title` checks that the video pays off the promise.
- The slop detector uses local heuristics, not a detector service; a low score does not prove a person wrote the text.
- Limits and conventions (title 100 chars, description 5,000, chapter rules, hashtag caps, Shorts up to 3 minutes) change. They are set at the top of each script and in the SKILL.md files; update them when YouTube does.
- The skills never invent results, demos, sources, or credentials. If the material is missing they ask, and they mark claims to check with `[VERIFY]`.
- Disclose sponsorships and affiliate links, and follow the rules for your country.

## Quick tour

```bash
python skills/yt-title/titlescore.py titles.txt
python skills/yt-script/beats.py script.txt --wpm 150
python skills/yt-description/desc.py description.txt --duration 12:34
python skills/yt-audit/audit.py videos.csv --top 10
```

## License

MIT
