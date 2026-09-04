#!/usr/bin/env python3
"""Mechanical guideline check for the deck HTML files.

Checks the things a marker can verify with a ruler, plus this project's own
banned phrasings, plus the contrast of the palette. Exits non-zero if any hard
rule fails on any deck.

Run:  python3 deck/check-deck.py [path/to/deck.html ...]
      With no argument it checks every .html file next to this script.
"""
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DECKS = [Path(a) for a in sys.argv[1:]] or sorted(HERE.glob("*.html"))

# 14pt on a 13.333in x 7.5in page at 96dpi. Nothing may be smaller.
FLOOR_PX = 18.67
TOLERANCE = 0.01
ALLOWED_BASES = {"17", "19", "20", "191", "435"}
NAME_TOKENS = ["kaustubh", "mishal", "kmishal", "@gmail"]

BANNED = [
    ("'X% of users' claim", r"\d[\d.]*\s*%\s*of\s+users", None),
    # A denial is not a claim. The allow-pattern is what makes the line a denial.
    ("accuracy claim", r"\baccurac(y|ies)\b",
     r"(never call it accuracy|never called accuracy|no accuracy claim)"),
    ("severity or damage claim", r"\bseverit(y|ies)\b",
     r"(severity was (dropped|tried)|no severity)"),
    ("percentage computed on the survey",
     r"\d[\d.]*\s*%\s*of\s+(respondents|savers|those surveyed)", None),
]


# --- contrast -------------------------------------------------------------
def _lin(c):
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def _lum(hexcode):
    h = hexcode.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
    return .2126 * _lin(r) + .7152 * _lin(g) + .0722 * _lin(b)


def contrast(a, b):
    la, lb = _lum(a), _lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + .05) / (lo + .05)


# Myntra's palette, and the only place each colour is allowed to be used.
# "body" must clear 4.5; "bold" is heading/large text and only needs 3.0.
PALETTE = [
    ("Midnight ink on white", "#29303E", "#FFFFFF", "body"),
    ("Midnight ink on pink tint", "#29303E", "#FDEBF7", "body"),
    ("Midnight ink on warm tint", "#29303E", "#FFF1E6", "body"),
    ("Midnight ink on grey tint", "#29303E", "#F2F3F5", "body"),
    ("Maroon accent on white", "#9F163C", "#FFFFFF", "body"),
    ("Maroon accent on pink tint", "#9F163C", "#FDEBF7", "body"),
    ("Muted grey on grey tint", "#5A6070", "#F2F3F5", "body"),
    ("Nav grey on white", "#6E7484", "#FFFFFF", "body"),
    ("Flamingo heading on warm tint", "#F05524", "#FFF1E6", "bold"),
    # Playful deck only: the section pill is white on brand pink. Bold 14pt
    # counts as large text, so it needs 3.0, not 4.5.
    ("White pill text on brand pink", "#FFFFFF", "#F13AB1", "bold"),
    ("White pill text on Flamingo", "#FFFFFF", "#F05524", "bold"),
]


def check_palette():
    bad = []
    print("\n=== palette ===")
    for name, fg, bg, kind in PALETTE:
        c = contrast(fg, bg)
        need = 4.5 if kind == "body" else 3.0
        ok = c >= need
        print(f"  {name:32} {c:5.2f}  need {need}  {'ok' if ok else 'LOW'}")
        if not ok:
            bad.append(f"{name} is {c:.2f}, below {need}")
    return bad


# --- one deck -------------------------------------------------------------
def check(deck: Path) -> bool:
    failures, warnings = [], []
    fail, warn = failures.append, warnings.append

    print(f"\n=== {deck.name} ===")
    html = deck.read_text(encoding="utf-8")
    lines = html.splitlines()

    slides = re.findall(r'<section class="slide[ "]', html)
    print(f"  slides.............. {len(slides)}")
    if len(slides) > 10:
        fail(f"{len(slides)} slides — the brief allows a maximum of 10.")

    # font floor, in CSS rules, inline styles, and the :root tokens
    bad_sizes = []
    for i, line in enumerate(lines, 1):
        for m in re.finditer(r"font-size\s*:\s*([0-9.]+)px", line):
            if float(m.group(1)) < FLOOR_PX - TOLERANCE:
                bad_sizes.append((i, float(m.group(1)), line.strip()[:90]))
    for m in re.finditer(r"--fs-[a-z-]+\s*:\s*([0-9.]+)px", html):
        if float(m.group(1)) < FLOOR_PX - TOLERANCE:
            bad_sizes.append((0, float(m.group(1)), m.group(0)))
    if bad_sizes:
        for ln, px, ctx in bad_sizes:
            fail(f"font-size {px}px below the 14pt floor, line {ln}: {ctx}")
    else:
        print(f"  font floor.......... nothing below {FLOOR_PX}px (= 14pt)")

    for unit in ("em;", "rem;", "%;", "pt;", "smaller", "x-small"):
        for i, line in enumerate(lines, 1):
            if re.search(r"font-size\s*:\s*[^;]*" + re.escape(unit), line):
                warn(f"relative font-size on line {i} — cannot be verified")

    for tok in NAME_TOKENS:
        for i, line in enumerate(lines, 1):
            if tok in line.lower():
                fail(f'the name/handle "{tok}" appears on line {i} — rule 1 of the brief.')
    print("  name................ " + ("absent" if not failures or not any(
        "name/handle" in f for f in failures) else "FOUND"))

    # Decision D4: never link the repo, because the name is in every commit.
    for i, line in enumerate(lines, 1):
        if "github.com" in line.lower():
            fail(f"line {i} links GitHub — decision D4 forbids it.")

    for label, pattern, allow in BANNED:
        for i, line in enumerate(lines, 1):
            if re.search(pattern, line, re.I):
                if allow and re.search(allow, line, re.I):
                    continue
                fail(f"{label} on line {i}: {line.strip()[:110]}")
    print("  banned phrasings.... checked")

    tie = r"(biggest|largest|top|number one|#1|leading|dominant|worst)"
    for i, line in enumerate(lines, 1):
        if re.search(tie, line, re.I) and re.search(r"(blocker|driver|reason)", line, re.I):
            warn(f"line {i} ranks a reason — check it is not ranking inside the tied four")

    counts = re.findall(r"\b(\d+)\s+of\s+(\d+)\b", html)
    print(f"  survey bases used... {sorted({b for _, b in counts})}")
    for a, b in counts:
        if b not in ALLOWED_BASES:
            warn(f'"{a} of {b}" uses a base outside {sorted(ALLOWED_BASES)} — check it.')
    # The retired survey base was "N of 14". "the list of 14 reasons" is the
    # codebook and is fine, so require a digit immediately before "of".
    if re.search(r"\b\d+\s+of\s+14\b", html):
        fail('the stale "N of 14" survey base appears — the bases are 20 / 19 / 17.')

    shells = html.count('class="tag"')
    print(f"  shell slides........ {shells} marked")

    if warnings:
        print("  warnings:")
        for w in warnings:
            print(f"    ~ {w}")
    if failures:
        print("  FAILED:")
        for f in failures:
            print(f"    x {f}")
        return False
    return True


ok = all([check(d) for d in DECKS])
palette_bad = check_palette()
for b in palette_bad:
    print(f"  x {b}")

print()
if ok and not palette_bad:
    print("PASS — every hard rule holds on every deck.")
    sys.exit(0)
print("FAILED")
sys.exit(1)
