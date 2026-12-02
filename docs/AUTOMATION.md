# Automating the YouTube workflow

The goal: **video packages (titles, script, description) arrive on a schedule, pass automatic checks, and wait for you.** You automate the writing and checking. You still film, edit, review, and publish.

## What to automate, and what not to

| Step | Automate? | How |
|---|---|---|
| Collect ideas | Yes | Keep `queue/ideas.txt` and add a line whenever you have one |
| Titles, thumbnail concept, script, description | Yes | `scripts/draft-queue.sh` runs Claude headless with the `yt-*` skills |
| Checks (title score, beat sheet, description lint, slop) | Yes | `scripts/check-drafts.sh`, no AI needed |
| Weekly audit and next-month plan | Yes | Scheduled prompt (below) |
| Review, fact-check, film, edit | **No** | That is the work only you can do |
| Upload, publish, comment | **Mostly no** | See "Publishing and the YouTube API" |

## The pipeline

```
queue/ideas.txt   (idea | minutes | wpm)
      |  scripts/draft-queue.sh   (claude -p + yt-title, yt-script, yt-description)
      v
drafts/2026-11-17/video-01/
    titles.txt  packaging.md  script.txt  beats.md  description.txt
      |  scripts/check-drafts.sh  (titlescore + beats + desc + detect)
      v
you review, fact-check ([VERIFY] marks), film, edit, upload in Studio
      |
      v
export Studio analytics -> videos.csv -> yt-audit -> better ideas in the queue
```

## Level 1: one command by hand

```bash
# 1. add ideas (format: idea | target minutes | words per minute)
echo "I hand-checked a famous robot benchmark and found leaked test objects | 10 | 150" >> queue/ideas.txt

# 2. prepare the packages
scripts/draft-queue.sh queue/ideas.txt

# 3. check them
scripts/check-drafts.sh
```

Requirements: Claude Code installed and logged in (or `ANTHROPIC_API_KEY` set), Python 3, skills installed (`cp -r skills/yt-* .claude/skills/`), and `voice.md` in the repo root.

`draft-queue.sh` calls `claude -p` (headless mode) once per idea, tells it which skills to use in order (`yt-title`, then `yt-script`, then `yt-description`), where to save each file, and not to publish anything. It limits tools to `Read`, `Write`, and `python3`. Flag names can change between Claude Code versions; check `claude --help`.

Make queue lines specific: the promise, plus the proof you actually have (a result, a demo, a story). Claude will not invent results, so vague ideas give vague packages.

## Level 2: schedule it on your own machine

**macOS / Linux (cron):** prepare packages every Sunday evening.

```cron
0 19 * * 0  cd /path/to/youtube-agent-skill && scripts/draft-queue.sh >> drafts/cron.log 2>&1 && scripts/check-drafts.sh >> drafts/cron.log 2>&1
```

Cron has a minimal environment: use full paths, put `claude` on the `PATH`, and make sure you are logged in or export `ANTHROPIC_API_KEY`. On macOS, `launchd` is more reliable than cron.

**Windows:** Task Scheduler running the same commands under WSL or Git Bash.

**Claude scheduled tasks:** create a weekly task with a prompt such as *"Read queue/ideas.txt. For each idea, use yt-title, then yt-script, then yt-description, and save the results under drafts/<date>/video-NN/. Do not publish anything."* An unattended run that needs approval will stop, so check the task's permission settings.

## Level 3: cloud with GitHub Actions

`.github/workflows/weekly-drafts.yml` runs the preparation every Monday and attaches the output as a downloadable artifact.

1. Use a **private** repo (your voice profile is personal).
2. Add secrets `ANTHROPIC_API_KEY` and `VOICE_MD` (the contents of your voice file). The workflow writes `voice.md` at run time.
3. Run it once manually with **Run workflow**, download the `youtube-packages` artifact, and check the output.
4. Adjust the cron line for your schedule.

Verify the install command and flags against Claude Code's current documentation before relying on it.

## Weekly audit and planning on autopilot

A Friday prompt that reads your latest analytics and feeds the queue:

```bash
claude -p "Use the yt-audit skill on videos.csv. Then use the yt-plan skill to propose the next four videos using the audit's findings and my voice profile. Append up to five specific ideas to queue/ideas.txt in the format 'idea | minutes | wpm', each with the promise and the proof I have. Do not publish anything." \
  --allowedTools "Read" "Write" "Bash(python3:*)" --max-turns 20
```

You export `videos.csv` from YouTube Studio (Analytics, Content, Advanced mode, export). That step is manual by default. The result is a loop: results shape ideas, ideas become packages, packages become videos, videos produce results.

## Automating the Shorts

After you publish a long video, add its transcript and a prompt:

```bash
claude -p "Use the yt-repurpose skill on transcripts/latest.txt. Pick the 5 best self-contained moments, give timestamps, cut-in lines, on-screen text, and titles. Save to drafts/shorts-$(date +%F).md. Do not publish anything." \
  --allowedTools "Read" "Write" "Bash(python3:*)" --max-turns 15
```

You still do the cutting, or use your editor's templates. Clip only your own content.

## Add a human gate

- `check-drafts.sh` exits non-zero if any script, title, or description check has a FIX line. In CI, let that fail the job.
- Search every package for `[VERIFY]` marks and resolve each one before filming. Nothing factual should leave the folder unchecked.
- Read the first 30 seconds of each script aloud. If you would not say it, rewrite it.
- Move packages you will use to an `approved/` folder; only that folder is ever filmed from.

## Publishing and the YouTube API

Be careful here, and check the current rules:

- **Upload yourself in YouTube Studio** and use its built-in scheduling for publish time. It is reliable and carries no risk.
- YouTube has an official Data API that supports video uploads and metadata updates, but it requires OAuth setup, has a daily quota in which uploads cost a lot of units, and uploads from API projects that have not passed YouTube's compliance audit may be forced private. These rules have changed before, so read the current documentation before building on it.
- If you do script uploads, upload as **private or unlisted**, then publish manually after review. Do not automate comments, likes, or subscriptions; bot engagement violates YouTube's policies and can get a channel actioned.
- Use YouTube's **title and thumbnail testing** after publishing instead of building your own test harness.

## Safety and privacy checklist

- Keep `voice.md` and `drafts/` out of public repos (`.gitignore` covers both).
- Never commit API keys; use environment variables or CI secrets.
- Do not put unreleased sponsor details or private numbers in the idea queue.
- Check `drafts/*/video-NN/run.log` when a run fails; it shows what happened.
- Keep the `--max-turns` and `--allowedTools` limits as shipped; automation should have only the permissions it needs.
- Disclose sponsorships and affiliate links in descriptions and with YouTube's paid-promotion setting, whatever the automation produces.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---|---|---|
| `claude: command not found` in cron | Minimal `PATH` | Add a `PATH=` line or use the full path to `claude` |
| Run stops and asks for permission | Tool not on the allow list | Add it to `--allowedTools` only if you trust it |
| Skills not used | Not installed for the project | `cp -r skills/yt-* .claude/skills/` |
| Scripts ignore your voice | No `voice.md` found | Put it in the repo root or `~/.claude/youtube-voice.md` |
| Check fails on description | Placeholder timestamps | Fill in real timestamps; chapters must start at 0:00 and be at least 10 seconds apart |
| Packages are generic | Vague ideas | Add the proof you have; add real stories to `voice.md` |
| CI fails to authenticate | Missing or wrong secret | Re-add `ANTHROPIC_API_KEY` in repo secrets |
