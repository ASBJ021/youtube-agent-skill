#!/usr/bin/env python3
"""Score a draft on five local heuristics for "reads like generic AI/LinkedIn copy".
0 = reads human, 100 = pure slop. Local, no network, not a detector-service call.

Usage:
  python detect.py draft.txt [--json]

Checks (each 0-20):
  1 stock     density of stock phrases from slop.json
  2 dashes    em/en dash and colon-list density
  3 rhythm    sentence-length variation (flat rhythm = machine-like)
  4 triplets  "A, B, and C" lists and "not X, but Y" frames
  5 openers   repeated sentence/line openers and one-line-paragraph overuse

These are blunt instruments. A high score means "rewrite these lines"; a low score
does not prove a person wrote it.
"""
import json
import re
import statistics
import sys
from pathlib import Path

LEX = json.loads((Path(__file__).parent / "slop.json").read_text())


def sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+|\n+", t) if len(s.strip()) > 1]


def detect(t):
    low = t.lower()
    n_words = max(1, len(re.findall(r"\w+", t)))
    sents = sentences(t)
    findings = {}

    stock = [p for p in list(LEX["replace"]) + LEX["flag"] if p in low]
    findings["stock"] = (min(20, round(len(stock) / n_words * 1000)), stock[:8])

    dashes = len(re.findall(r"[—–]", t)) + len(re.findall(r"^\s*[\w ]{2,30}:\s", t, re.M))
    findings["dashes"] = (min(20, round(dashes / n_words * 600)), [f"{dashes} dash/colon-label uses"])

    lens = [len(re.findall(r"\w+", s)) for s in sents]
    if len(lens) >= 4:
        cv = statistics.pstdev(lens) / (statistics.mean(lens) or 1)
        rhythm = max(0, min(20, round((0.55 - cv) * 40)))
        note = [f"sentence-length variation {cv:.2f} (human prose is usually >0.5)"]
    else:
        rhythm, note = 0, ["too short to judge rhythm"]
    findings["rhythm"] = (rhythm, note)

    triplets = len(re.findall(r"\b\w+(?: \w+)?, \w+(?: \w+)?,? and \w+", t))
    frames = len(re.findall(r"\bnot (?:just )?[^.,;]{2,40}, (?:but|it'?s)\b", low))
    findings["triplets"] = (min(20, (triplets + frames * 2) * 4), [f"{triplets} A,B,and C lists, {frames} 'not X but Y' frames"])

    firsts = [" ".join(s.split()[:2]).lower() for s in sents if len(s.split()) > 2]
    repeats = sum(c - 1 for c in (firsts.count(f) for f in set(firsts)) if c > 2)
    one_liners = sum(1 for p in re.split(r"\n\s*\n", t) if len(p.strip().splitlines()) == 1 and len(p) < 70)
    ratio = one_liners / max(1, len(re.split(r"\n\s*\n", t)))
    findings["openers"] = (min(20, repeats * 4 + (8 if ratio > 0.7 else 0)),
                           [f"{repeats} repeated openers, {ratio:.0%} one-line paragraphs"])

    total = sum(v[0] for v in findings.values())
    return {"score": total, "checks": {k: {"score": v[0], "detail": v[1]} for k, v in findings.items()}}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    src = sys.stdin.read() if args[0] == "-" else Path(args[0]).read_text()
    r = detect(src)
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
        return
    verdict = "reads human" if r["score"] < 20 else "some tells" if r["score"] < 45 else "heavy tells"
    print(f"slop score {r['score']}/100 ({verdict})")
    for k, v in r["checks"].items():
        print(f"  {k:<9} {v['score']:>2}/20  {'; '.join(map(str, v['detail']))}")


if __name__ == "__main__":
    main()
