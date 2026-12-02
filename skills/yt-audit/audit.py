#!/usr/bin/env python3
"""Rank YouTube videos by outlier multiple over the channel median and diagnose them.
Local, no network.

Input CSV (header required; extra columns ignored). Export from YouTube Studio
Analytics > Content > "Videos" (Advanced mode) or build by hand:
  title, published, views [, impressions, ctr, avg_view_duration, avg_pct_viewed,
  duration, format, channel]

  ctr and avg_pct_viewed can be 4.7 or 0.047 or "4.7%"; durations as seconds or m:ss/h:mm:ss.
  'channel' lets one file hold several channels for a swipe study; medians are per channel.

Usage:
  python audit.py videos.csv [--top 10] [--json]

For each video: multiple (views / channel median), CTR, average % viewed, and a diagnosis:
  packaging problem  - low CTR but healthy retention (people who click like it; fewer click)
  content problem    - healthy CTR, low retention (the promise isn't delivered)
  both low           - rethink the idea
  both strong        - repeat the formula
Benchmarks are rough and depend on niche, video length, and traffic source; the script
compares each video to the channel's own median, which is more useful than any universal number.
"""
import csv
import json
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

TITLES = json.loads((Path(__file__).parent.parent / "yt-title" / "titles.json").read_text())["formulas"]


def num(x):
    try:
        return float(str(x).replace(",", "").replace("%", "").strip())
    except ValueError:
        return None


def pct(x):
    v = num(x)
    if v is None:
        return None
    return v * 100 if v <= 1 else v


def dur(x):
    if x is None or str(x).strip() == "":
        return None
    s = str(x).strip()
    if ":" in s:
        p = [int(v) for v in s.split(":")]
        return p[0] * 60 + p[1] if len(p) == 2 else p[0] * 3600 + p[1] * 60 + p[2]
    return num(s)


def formula(title):
    return next((f["name"] for f in TITLES if re.search(f["match"], title, re.I)), "none matched")


def med(vals):
    vals = [v for v in vals if v is not None]
    return statistics.median(vals) if vals else None


def run(path):
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8-sig")))
    by = defaultdict(list)
    for r in rows:
        r["_views"] = num(r.get("views")) or 0
        r["_ctr"] = pct(r.get("ctr"))
        r["_apv"] = pct(r.get("avg_pct_viewed"))
        by[(r.get("channel") or "me").strip()].append(r)
    out = []
    stats = {}
    for ch, v in by.items():
        mv = med([x["_views"] for x in v]) or 1
        mc, ma = med([x["_ctr"] for x in v]), med([x["_apv"] for x in v])
        stats[ch] = {"videos": len(v), "median_views": mv, "median_ctr": mc, "median_avg_pct_viewed": ma}
        for x in v:
            ctr_hi = None if x["_ctr"] is None or mc is None else x["_ctr"] >= mc
            apv_hi = None if x["_apv"] is None or ma is None else x["_apv"] >= ma
            if ctr_hi is None or apv_hi is None:
                diag = "not enough data (needs ctr and avg_pct_viewed)"
            elif ctr_hi and apv_hi:
                diag = "both strong: repeat the formula"
            elif apv_hi:
                diag = "packaging problem: viewers who click stay; test a new title/thumbnail"
            elif ctr_hi:
                diag = "content problem: the click isn't paid off; tighten the hook and promise"
            else:
                diag = "both low: rethink the idea or the audience fit"
            out.append({"channel": ch, "title": x.get("title", ""), "published": x.get("published", ""),
                        "views": int(x["_views"]), "multiple": round(x["_views"] / mv, 2),
                        "ctr": x["_ctr"], "avg_pct_viewed": x["_apv"],
                        "format": (x.get("format") or "").strip() or "unspecified",
                        "formula": formula(x.get("title", "")), "diagnosis": diag})
    out.sort(key=lambda p: -p["multiple"])
    warn = [f"{c}: only {s['videos']} videos; outliers are hints, not findings" for c, s in stats.items() if s["videos"] < 10]

    def grp(key):
        g = defaultdict(list)
        for p in out:
            g[p[key]].append(p["multiple"])
        return sorted(({"group": k, "videos": len(v), "median_multiple": round(statistics.median(v), 2)}
                       for k, v in g.items()), key=lambda x: -x["median_multiple"])

    return {"videos": out, "by_formula": grp("formula"), "by_format": grp("format"), "stats": stats, "warnings": warn}


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    top = int(sys.argv[sys.argv.index("--top") + 1]) if "--top" in sys.argv else 10
    if str(top) in args:
        args.remove(str(top))
    r = run(args[0])
    if "--json" in sys.argv:
        print(json.dumps(r, indent=2))
        return
    for ch, s in r["stats"].items():
        print(f"{ch}: {s['videos']} videos, median {s['median_views']:,.0f} views, CTR {s['median_ctr']}, avg viewed {s['median_avg_pct_viewed']}")
    print(f"\nTOP {top} BY OUTLIER MULTIPLE")
    for p in r["videos"][:top]:
        print(f"  {p['multiple']:>5}x {p['views']:>9,}  ctr {p['ctr']}  apv {p['avg_pct_viewed']}  [{p['formula']}] {p['title'][:60]}")
        print(f"          -> {p['diagnosis']}")
    print("\nBOTTOM 3")
    for p in r["videos"][-3:]:
        print(f"  {p['multiple']:>5}x  [{p['formula']}] {p['title'][:60]}  -> {p['diagnosis']}")
    print("\nBY TITLE FORMULA (median multiple)")
    for g in r["by_formula"]:
        print(f"  {g['median_multiple']:>5}x  {g['group']} ({g['videos']})")
    print("\nBY FORMAT")
    for g in r["by_format"]:
        print(f"  {g['median_multiple']:>5}x  {g['group']} ({g['videos']})")
    for w in r["warnings"]:
        print("  NOTE", w)


if __name__ == "__main__":
    main()
