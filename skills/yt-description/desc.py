#!/usr/bin/env python3
"""Lint a YouTube description and its chapters. Local, no network.

Usage:
  python desc.py description.txt [--duration 12:34] [--json]

Limits and conventions used (verify occasionally; YouTube changes them):
  - Description max 5,000 characters.
  - Only the first ~100-150 characters show in search results and above the "...more" fold;
    put the video's value, not a greeting or a link, there.
  - Chapters: list of timestamps, first at 0:00, at least 3 entries, each at least 10 seconds.
    Timestamps must ascend. Titles should be short and descriptive.
  - Hashtags: the first 3 appear above the title; if more than 15 are used, YouTube ignores
    all of them. 3-5 is plenty.
  - Links: keep the most important one near the top (affiliate and sponsor disclosures too).
"""
import json
import re
import sys
from pathlib import Path

MAX_CHARS = 5000
FOLD = 130
TS = re.compile(r"^\s*(?:(\d{1,2}):)?(\d{1,2}):(\d{2})\s+[-–—:]?\s*(.+?)\s*$", re.M)


def secs(h, m, s):
    return int(h or 0) * 3600 + int(m) * 60 + int(s)


def parse_dur(d):
    p = [int(x) for x in d.split(":")]
    return p[0] * 60 + p[1] if len(p) == 2 else p[0] * 3600 + p[1] * 60 + p[2]


def lint(text, duration=None):
    t = text.replace("\r\n", "\n").strip()
    issues, ok = [], []
    first = t[:FOLD]
    chapters = [(secs(*m.groups()[:3]), m.group(4)) for m in TS.finditer(t)]
    hashtags = re.findall(r"(?<!\w)#\w+", t)
    urls = re.findall(r"https?://\S+", t)

    if len(t) > MAX_CHARS:
        issues.append(f"{len(t)} chars: over the {MAX_CHARS} limit")
    else:
        ok.append(f"{len(t)}/{MAX_CHARS} chars")
    if re.match(r"\s*(https?://|follow me|subscribe|like|welcome|hey|hi\b|in this video i)", first, re.I):
        issues.append("the first lines (all that shows in search) open with a link, ask, or greeting: lead with the video's value and the key search phrase")
    if len(re.findall(r"\w+", first)) < 8:
        issues.append("the visible opening is very short: use the first ~130 characters to say what the viewer gets")

    if chapters:
        if chapters[0][0] != 0:
            issues.append("chapters must start at 0:00")
        times = [c[0] for c in chapters]
        if times != sorted(times) or len(set(times)) != len(times):
            issues.append("chapter timestamps are not strictly ascending")
        if len(chapters) < 3:
            issues.append(f"{len(chapters)} chapters: YouTube needs at least 3")
        for (a, name), (b, _) in zip(chapters, chapters[1:]):
            if b - a < 10:
                issues.append(f"chapter '{name}' is {b - a}s: each must be at least 10 seconds")
        if duration:
            d = parse_dur(duration)
            if times[-1] >= d:
                issues.append("last chapter starts after the video ends")
        for _, name in chapters:
            if len(name) > 60:
                issues.append(f"chapter title too long ({len(name)} chars): '{name[:30]}...'")
                break
        ok.append(f"{len(chapters)} chapters found")
    else:
        issues.append("no chapters: add timestamps starting at 0:00 (helps viewers and search)")

    if len(hashtags) > 15:
        issues.append(f"{len(hashtags)} hashtags: over 15 and YouTube ignores all of them")
    elif len(hashtags) > 5:
        issues.append(f"{len(hashtags)} hashtags: 3-5 is plenty; the first 3 show above the title")
    if hashtags and not chapters and not re.search(r"(#\w+\s*)+$", t):
        ok.append("hashtags present")
    if urls and t.find(urls[0]) > 700:
        issues.append("first link appears deep in the description; move the key link up")
    if re.search(r"\b(affiliate|sponsor|sponsored|paid promotion|partner)\b", t, re.I) is None and re.search(r"amzn\.to|bit\.ly|geni\.us|ref=|affiliate", t, re.I):
        issues.append("affiliate-looking links with no disclosure line: add one near the top and use YouTube's paid-promotion toggle where required")
    if re.search(r"(.)\1{5,}", t) or len(re.findall(r"\b(\w+)\b(?:[ ,]+\1\b){3,}", t, re.I)):
        issues.append("keyword stuffing detected: write for people; stuffing can hurt")
    return {"chars": len(t), "visible_opening": first, "chapters": len(chapters), "hashtags": hashtags,
            "issues": issues, "ok": ok}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    dur = sys.argv[sys.argv.index("--duration") + 1] if "--duration" in sys.argv else None
    src = sys.stdin.read() if args[0] == "-" else Path(args[0]).read_text()
    if dur and dur in args:
        args.remove(dur)
    r = lint(src, dur)
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
        return
    print(f"Visible before '...more' (~{FOLD} chars):\n  {r['visible_opening']!r}\n")
    for i in r["issues"]:
        print("  FIX ", i)
    for o in r["ok"]:
        print("  ok  ", o)


if __name__ == "__main__":
    main()
