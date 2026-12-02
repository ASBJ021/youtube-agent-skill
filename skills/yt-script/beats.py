#!/usr/bin/env python3
"""Turn a YouTube script into a timed beat sheet and flag retention problems.
Local, no network.

Input: plain text. Sections are separated by blank lines; a line starting with
'## ' names a section (e.g. '## HOOK', '## SETUP'). Lines starting with '[' are
treated as visual/B-roll notes and are not spoken.

Usage:
  python beats.py script.txt [--wpm 150] [--max-seconds 60] [--json]

  --wpm          speaking pace (default 150; ask the creator, fast talkers reach 180)
  --max-seconds  fail if total runtime exceeds this (use 60 for a classic Short;
                 Shorts can be up to 3 minutes, so choose deliberately)

Checks:
  - hook: first 30 seconds should state the payoff or stakes (flags a slow start
    such as greetings, channel intros, or "before we get started")
  - no spoken section runs more than ~45s without a visual change or a pattern
    interrupt note ('[' line)
  - an open loop is planted early and paid off before the end
  - ending: a single next step, not a pile of asks
"""
import json
import re
import sys
from pathlib import Path

SLOW_START = re.compile(
    r"\b(welcome (back )?to|hey (guys|everyone)|what'?s up|hi (guys|everyone)|before we (get started|begin|dive in)|"
    r"my name is|today i'?m going to talk about|like and subscribe|smash that|quick intro|let'?s get (right )?into it)\b",
    re.I,
)
LOOP_OPEN = re.compile(r"\b(later|by the end|at the end|stick around|in a minute|i'?ll show you|you'?ll see|here'?s why|the (real )?reason|turns out)\b", re.I)
LOOP_CLOSE = re.compile(r"\b(here'?s (the|what)|that'?s (why|the|how)|so the answer|the answer is|which is why|remember)\b", re.I)
ASKS = re.compile(r"\b(subscribe|like|comment|share|follow|bell|join|link in|check out|download|sign up)\b", re.I)


def wcount(t):
    return len(re.findall(r"[\w'’%$€-]+", t))


def parse(text):
    sections, name, buf = [], "SECTION 1", []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        if lines and lines[0].startswith("## "):
            if buf:
                sections.append((name, buf))
                buf = []
            name = lines[0][3:].strip().upper() or name
            lines = lines[1:]
        if lines:
            buf.append(lines)
    if buf:
        sections.append((name, buf))
    return sections


def analyze(text, wpm=150, max_seconds=None):
    secs = parse(text)
    t = 0.0
    beats, issues, spoken_all = [], [], []
    for name, blocks in secs:
        for b in blocks:
            spoken = " ".join(l for l in b if not l.strip().startswith("["))
            visuals = [l for l in b if l.strip().startswith("[")]
            w = wcount(spoken)
            dur = w / wpm * 60
            beats.append({"section": name, "start": round(t, 1), "seconds": round(dur, 1), "words": w,
                          "visual_cues": len(visuals), "text": spoken[:70]})
            spoken_all.append((t, spoken))
            if dur > 45 and not visuals:
                issues.append(f"{name} at {fmt(t)}: {dur:.0f}s of talking with no visual cue; add B-roll, a graphic, or a cut")
            t += dur
    total = t
    first30 = " ".join(s for st, s in spoken_all if st < 30)
    if SLOW_START.search(first30):
        issues.append("slow start: greeting, channel intro, or 'before we get started' inside the first 30s; open on the payoff or stakes")
    if not re.search(r"\d|\?|how|why|never|mistake|secret|result|actually", first30, re.I):
        issues.append("first 30s has no number, question, or stakes: the hook may be vague")
    full = " ".join(s for _, s in spoken_all)
    early = " ".join(s for st, s in spoken_all if st < min(60, total * 0.25 + 1))
    if not LOOP_OPEN.search(early):
        issues.append("no open loop in the opening: promise something the viewer only gets by staying")
    elif not LOOP_CLOSE.search(" ".join(s for st, s in spoken_all if st > total * 0.6)):
        issues.append("an open loop is planted but no payoff language appears in the last 40%")
    tail = " ".join(s for st, s in spoken_all if st > total - 25)
    asks = len(set(m.group(1).lower() for m in ASKS.finditer(tail)))
    if asks > 2:
        issues.append(f"ending asks for {asks} different things: pick one next step (ideally the next video)")
    if max_seconds and total > max_seconds:
        issues.append(f"runtime {total:.0f}s is over the {max_seconds}s limit by {total - max_seconds:.0f}s")
    # pacing: first third should not be the longest by far
    return {"wpm": wpm, "total_seconds": round(total, 1), "total_words": wcount(full), "beats": beats, "issues": issues}


def fmt(s):
    return f"{int(s // 60)}:{int(s % 60):02d}"


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    wpm = int(sys.argv[sys.argv.index("--wpm") + 1]) if "--wpm" in sys.argv else 150
    mx = int(sys.argv[sys.argv.index("--max-seconds") + 1]) if "--max-seconds" in sys.argv else None
    # skip the values that follow flags
    path = args[0]
    src = sys.stdin.read() if path == "-" else Path(path).read_text()
    r = analyze(src, wpm, mx)
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
        return
    print(f"{r['total_words']} spoken words at {wpm} wpm = {fmt(r['total_seconds'])}\n")
    for b in r["beats"]:
        print(f"  {fmt(b['start'])}  {b['section']:<10} {b['seconds']:>5.0f}s  {b['visual_cues']} cue(s)  {b['text']}")
    print()
    for i in r["issues"]:
        print("  FIX ", i)
    if not r["issues"]:
        print("  ok  no issues")


if __name__ == "__main__":
    main()
