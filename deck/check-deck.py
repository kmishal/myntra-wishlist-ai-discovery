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


# --- the palette contract -------------------------------------------------
# Roles, and the contrast each must clear. See deck/palettes.css for the four
# palettes and the full explanation.
NEEDS = {"ink": 4.5, "muted": 4.5, "accent": 4.5, "brand": 3.0, "alt": 3.0}
SURFACES = ["paper", "tint-a", "tint-b", "quiet"]
CB_MIN = 0.30   # accent vs alt, under simulated colour blindness


def read_palette(html):
    """Pull the colour half of the :root block out of a deck."""
    root = re.search(r":root\{(.*?)\n\}", html, re.S)
    if not root:
        return {}
    return {m.group(1): m.group(2)
            for m in re.finditer(r"--([a-z-]+)\s*:\s*(#[0-9A-Fa-f]{6})", root.group(1))}


def simulate(rgb, kind):
    """Rough deuteranopia / protanopia simulation, enough to catch a clash."""
    r, g, b = rgb
    if kind == "deuteranopia":
        return (0.625 * r + 0.375 * g, 0.70 * r + 0.30 * g, 0.30 * g + 0.70 * b)
    return (0.567 * r + 0.433 * g, 0.558 * r + 0.442 * g, 0.242 * g + 0.758 * b)


def _rgb(hexcode):
    h = hexcode.lstrip("#")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def check_palette(deck, html):
    """Prove the palette contract holds for one deck."""
    bad = []
    pal = read_palette(html)
    missing = [k for k in list(NEEDS) + SURFACES if k not in pal]
    if missing:
        return [f"{deck.name}: palette is missing {', '.join(missing)}"]

    print(f"\n=== palette · {deck.name} ===")
    for role, need in NEEDS.items():
        worst, where = 99, ""
        for surf in SURFACES:
            c = contrast(pal[role], pal[surf])
            if c < worst:
                worst, where = c, surf
        ok = worst >= need
        print(f"  --{role:<7} {pal[role]}  worst {worst:5.2f} on {where:<7} "
              f"need {need}  {'ok' if ok else 'LOW'}")
        if not ok:
            bad.append(f"{deck.name}: --{role} is {worst:.2f} on {where}, below {need}")

    # White text sits on --brand in the pill and the solid cards.
    c = contrast("#FFFFFF", pal["brand"])
    print(f"  white on --brand         {c:5.2f}          need 3.0  "
          f"{'ok' if c >= 3.0 else 'LOW'}")
    if c < 3.0:
        bad.append(f"{deck.name}: white on --brand is {c:.2f}, below 3.0")

    # The two accent hues must stay tellable apart for a colour-blind reader.
    for kind in ("deuteranopia", "protanopia"):
        a = simulate(_rgb(pal["accent"]), kind)
        b = simulate(_rgb(pal["alt"]), kind)
        d = sum((x - y) ** 2 for x, y in zip(a, b)) ** 0.5
        print(f"  accent vs alt, {kind:<12} {d:5.2f}          need {CB_MIN}  "
              f"{'ok' if d >= CB_MIN else 'LOW'}")
        if d < CB_MIN:
            bad.append(f"{deck.name}: --accent and --alt are only {d:.2f} apart "
                       f"under {kind}, below {CB_MIN}")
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
palette_bad = []
for d in DECKS:
    palette_bad += check_palette(d, d.read_text(encoding="utf-8"))
for b in palette_bad:
    print(f"  x {b}")

print()
if ok and not palette_bad:
    print("PASS — every hard rule holds on every deck.")
    sys.exit(0)
print("FAILED")
sys.exit(1)
