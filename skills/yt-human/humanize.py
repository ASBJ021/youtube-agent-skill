#!/usr/bin/env python3
"""Mechanical clean-up for drafts: strip invisible characters, normalize typography,
swap stock phrases. Local, no network.

Usage:
  python humanize.py draft.txt                 # cleaned text to stdout, report to stderr
  python humanize.py draft.txt --keep-dashes   # leave em dashes alone
  python humanize.py - < draft.txt

This is the cheap first pass. It does not make writing sound human; it removes the
obvious tells. The real fix is rewriting flagged lines in the author's voice
(see SKILL.md).
"""
import json
import re
import sys
from pathlib import Path

LEX = json.loads((Path(__file__).parent / "slop.json").read_text())


def clean(text, keep_dashes=False):
    report = []
    # 1. Invisible characters
    for ch, name in LEX["invisible_chars"].items():
        n = text.count(ch)
        if n:
            report.append(f"removed {n}x {name}")
            text = text.replace(ch, "")
    # 2. Typography: curly quotes -> straight, odd spaces -> normal, ellipsis char
    swaps = {"‘": "'", "’": "'", "“": '"', "”": '"',
             " ": " ", " ": " ", " ": " ", "…": "..."}
    for a, b in swaps.items():
        n = text.count(a)
        if n:
            report.append(f"normalized {n}x U+{ord(a):04X}")
            text = text.replace(a, b)
    # 3. Em / en dashes used as punctuation -> comma or period
    if not keep_dashes:
        n = len(re.findall(r"\s*[—–]\s*", text))
        if n:
            report.append(f"replaced {n} em/en dashes with commas")
            text = re.sub(r"\s*—\s*", ", ", text)
            text = re.sub(r"(?<=\D)\s*–\s*(?=\D)", ", ", text)
    # 4. Stock phrases (longest first so shorter ones don't clobber them)
    for phrase in sorted(LEX["replace"], key=len, reverse=True):
        rep = LEX["replace"][phrase]
        pat = re.compile(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)[,:]?[ \t]*", re.I)
        def sub(m, rep=rep):
            s = m.group(0)
            if not rep:
                return ""
            out = rep + (" " if s.endswith(" ") else "")
            return out
        new, n = pat.subn(sub, text)
        if n:
            report.append(f"stock phrase x{n}: '{phrase}' -> '{rep}'")
            text = new
    # 5. Tidy whitespace, preserve blank lines
    text = re.sub(r"[ \t]+\n", "\n", text)
    text = re.sub(r"[ \t]+([.,!?;:])", r"\1", text)
    text = re.sub(r"[ \t]{2,}", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"(^|\n)([a-z])", lambda m: m.group(1) + m.group(2).upper(), text)
    for phrase in LEX["flag"]:
        if phrase in text.lower():
            report.append(f"FLAG (rewrite by hand): '{phrase}'")
    return text.strip() + "\n", report


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:
        print(__doc__)
        sys.exit(1)
    src = sys.stdin.read() if args[0] == "-" else Path(args[0]).read_text()
    out, report = clean(src, keep_dashes="--keep-dashes" in sys.argv)
    sys.stdout.write(out)
    print("\n".join("  " + r for r in report) or "  nothing to clean", file=sys.stderr)


if __name__ == "__main__":
    main()
