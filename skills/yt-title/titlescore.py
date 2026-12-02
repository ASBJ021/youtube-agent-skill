#!/usr/bin/env python3
"""Rank candidate YouTube titles (and optional thumbnail text) on five properties.
Local, no network.

Usage:
  python titlescore.py titles.txt [--json]
  printf 'title one\ntitle two | THUMB TEXT\n' | python titlescore.py -

One candidate per line. Optional thumbnail text after a '|'. Lines starting with # are ignored.

Scores are a heuristic panel, 0-100. They catch weak titles (vague, bloated, clickbait
with no payoff) and cannot choose between several good ones; real CTR needs an A/B test
(YouTube's "Test & compare" for thumbnails and titles) once the video is live.

Limits assumed (check occasionally): title max 100 chars; roughly 60-70 chars show in
most feeds and search before truncation; thumbnail text works best at 1-4 words.
"""
import json
import re
import sys
from pathlib import Path

FORMULAS = json.loads((Path(__file__).parent / "titles.json").read_text())["formulas"]

VAGUE = re.compile(r"\b(video|vlog|update|stuff|things|thoughts|my life|random|part \d+|episode \d+|ep\.? ?\d+)\b", re.I)
BAIT = re.compile(r"\b(you won'?t believe|shocking|insane|gone wrong|destroyed|exposed|\bomg\b|gone sexual)\b", re.I)
POWER = re.compile(r"\b(how|why|never|stop|mistake|secret|actually|really|worth|best|worst|free|fast|easy|without|only|exact|real|truth)\b", re.I)


def words(t):
    return re.findall(r"[\w'%$€+#.-]+", t)


def score(line):
    title, _, thumb = [p.strip() for p in line.partition("|")]
    w = words(title)
    n, c = len(w), len(title)
    notes = []

    # 1 Length: front-load the point; ~60-70 chars survive truncation in feeds.
    if 25 <= c <= 65:
        length = 20
    elif c < 25:
        length = 10
        notes.append("very short: may be too vague to earn a click")
    elif c <= 100:
        length = 12
        notes.append(f"{c} chars: tail may be cut off in feeds; put the hook in the first ~60")
    else:
        length = 0
        notes.append(f"{c} chars: over the 100 limit")

    # 2 Specificity: numbers, named things, a clear outcome.
    digits = bool(re.search(r"\d", title))
    caps = len(re.findall(r"\b[A-Z][a-zA-Z0-9]{2,}\b", title)) - 1
    spec = min(20, (10 if digits else 0) + min(10, max(0, caps) * 4))
    if VAGUE.search(title):
        spec = max(0, spec - 8)
        notes.append("vague word ('video', 'update', 'part 2'...): say what the viewer gets")
    if not digits and caps <= 0:
        notes.append("no number or named subject")

    # 3 Curiosity / tension: an open question or a gap the video promises to close.
    t = len(POWER.findall(title))
    curiosity = min(20, t * 6 + (6 if title.endswith("?") else 0))
    if t == 0 and not title.endswith("?"):
        notes.append("no curiosity hook (how / why / mistake / versus ...)")

    # 4 Viewer payoff: "you", the outcome, or a clear audience.
    payoff = 0
    if re.search(r"\b(you|your|you're)\b", title, re.I):
        payoff += 8
    if re.search(r"\b(beginners?|developers?|engineers?|students?|creators?|founders?|parents?|gamers?)\b", title, re.I):
        payoff += 6
    if re.search(r"\b(how to|how i|learn|build|make|fix|save|get|grow|win)\b", title, re.I):
        payoff += 8
    payoff = min(20, payoff)

    # 5 Honesty / cleanliness: no ALL CAPS shouting, bait terms, emoji walls, mid-title punctuation spam.
    clean = 20
    if BAIT.search(title):
        clean -= 10
        notes.append("bait phrasing: it raises CTR and hurts watch time if the video doesn't pay it off")
    caps_words = [x for x in w if len(x) > 3 and x.isupper()]
    if len(caps_words) > 1:
        clean -= 6
        notes.append("several ALL-CAPS words")
    if title.count("!") > 1 or "?!" in title:
        clean -= 4
    if len(re.findall(r"[\U0001F300-\U0001FAFF]", title)) > 1:
        clean -= 4
    clean = max(0, clean)

    thumb_note = None
    if thumb:
        tw = len(words(thumb))
        if tw > 4:
            thumb_note = f"thumbnail text is {tw} words: cut to 4 or fewer"
        if thumb.lower() in title.lower() and len(thumb) > 3:
            thumb_note = (thumb_note + "; " if thumb_note else "") + "thumbnail text repeats the title: use it to add a second angle"
        if thumb_note:
            notes.append(thumb_note)

    total = length + spec + curiosity + payoff + clean
    formula = next((f["name"] for f in FORMULAS if re.search(f["match"], title, re.I)), "none matched")
    return {"title": title, "thumb": thumb, "score": total, "formula": formula, "chars": c, "words": n,
            "parts": {"length": length, "specificity": spec, "curiosity": curiosity, "viewer_payoff": payoff, "clean": clean},
            "notes": notes}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    src = sys.stdin.read() if args[0] == "-" else Path(args[0]).read_text()
    lines = [l.strip() for l in src.splitlines() if l.strip() and not l.startswith("#")]
    res = sorted((score(l) for l in lines), key=lambda r: -r["score"])
    if "--json" in sys.argv:
        print(json.dumps(res, indent=2, ensure_ascii=False))
        return
    for i, r in enumerate(res, 1):
        p = r["parts"]
        th = f"  [thumb: {r['thumb']}]" if r["thumb"] else ""
        print(f"{i}. [{r['score']:>3}] {r['title']}{th}")
        print(f"     {r['formula']} | {r['chars']}c {r['words']}w | len {p['length']} spec {p['specificity']} "
              f"curio {p['curiosity']} payoff {p['viewer_payoff']} clean {p['clean']}")
        for n in r["notes"]:
            print(f"     - {n}")


if __name__ == "__main__":
    main()
