#!/usr/bin/env python3
"""Mechanical guideline check for deck/deck.html.

Checks the things a marker can verify with a ruler, plus this project's own
banned phrasings. Exits non-zero if any hard rule fails.

Run:  python3 deck/check-deck.py
"""
import re
import sys
from pathlib import Path

DECK = Path(__file__).resolve().parent / "deck.html"

# 14pt on a 13.333in x 7.5in page at 96dpi. Nothing may be smaller.
FLOOR_PX = 18.67
TOLERANCE = 0.01

failures: list[str] = []
warnings: list[str] = []


def fail(msg: str) -> None:
    failures.append(msg)


def warn(msg: str) -> None:
    warnings.append(msg)


html = DECK.read_text(encoding="utf-8")
lines = html.splitlines()

# --- 1. slide count -------------------------------------------------------
slides = re.findall(r'<section class="slide"', html)
print(f"slides.............. {len(slides)}")
if len(slides) > 10:
    fail(f"{len(slides)} slides — the brief allows a maximum of 10.")

# --- 2. font floor --------------------------------------------------------
# Every px font-size in the file, whether in a CSS rule or an inline style.
bad_sizes = []
for i, line in enumerate(lines, 1):
    for m in re.finditer(r"font-size\s*:\s*([0-9.]+)px", line):
        px = float(m.group(1))
        if px < FLOOR_PX - TOLERANCE:
            bad_sizes.append((i, px, line.strip()[:90]))
# var(--fs-*) tokens are resolved from :root, so check the tokens themselves.
for m in re.finditer(r"--fs-[a-z-]+\s*:\s*([0-9.]+)px", html):
    px = float(m.group(1))
    if px < FLOOR_PX - TOLERANCE:
        bad_sizes.append((0, px, m.group(0)))
print(f"font floor.......... {FLOOR_PX}px (= 14pt at 13.333in x 7.5in)")
if bad_sizes:
    for ln, px, ctx in bad_sizes:
        fail(f"font-size {px}px below the 14pt floor, line {ln}: {ctx}")
else:
    print("                     no declaration below the floor")

# Relative units would dodge the check entirely.
for unit in ("em;", "rem;", "%;", "pt;", "smaller", "x-small"):
    for i, line in enumerate(lines, 1):
        if re.search(r"font-size\s*:\s*[^;]*" + re.escape(unit), line):
            warn(f"relative font-size on line {i} — cannot be verified: {line.strip()[:90]}")

# --- 3. the name must not appear -----------------------------------------
NAME_TOKENS = ["kaustubh", "mishal", "kmishal", "@gmail"]
for tok in NAME_TOKENS:
    for i, line in enumerate(lines, 1):
        if tok in line.lower():
            fail(f'the name/handle "{tok}" appears on line {i} — rule 1 of the brief.')
print("name................ absent" if not any(f.startswith("the name") for f in failures) else "name................ FOUND")

# Decision D4: never link the repo, because the name is in every commit.
for i, line in enumerate(lines, 1):
    if "github.com" in line.lower():
        fail(f"line {i} links GitHub — decision D4 forbids it (the name is in every commit).")

# --- 4. banned phrasings --------------------------------------------------
# Each rule is (label, regex, allowed-if-this-also-matches).
BANNED = [
    ("'X% of users' claim", r"\d[\d.]*\s*%\s*of\s+users", None),
    # A denial is not a claim. The allow-pattern is what makes the line a denial.
    ("accuracy claim", r"\baccurac(y|ies)\b", r"(never called accuracy|no accuracy claim)"),
    ("severity or damage claim", r"\bseverit(y|ies)\b",
     r"(severity was (dropped|tried)|no severity)"),
    ("percentage computed on the survey", r"\d[\d.]*\s*%\s*of\s+(respondents|savers|those surveyed)", None),
]
for label, pattern, allow in BANNED:
    for i, line in enumerate(lines, 1):
        if re.search(pattern, line, re.I):
            if allow and re.search(allow, line, re.I):
                continue
            fail(f"{label} on line {i}: {line.strip()[:110]}")
print("banned phrasings.... checked")

# A ranking inside the tied top four would be a claim the data cannot carry.
TIE_WORDS = r"(biggest|largest|top|number one|#1|leading|dominant|worst)"
for i, line in enumerate(lines, 1):
    if re.search(TIE_WORDS, line, re.I) and re.search(r"(blocker|driver)", line, re.I):
        warn(f"line {i} ranks a blocker — check it is not ranking inside the tied four: {line.strip()[:100]}")

# --- 5. survey figures must carry a base ---------------------------------
# Our house style for the survey is "N of 19" / "N of 17" / "N of 20".
survey_counts = re.findall(r"\b(\d+)\s+of\s+(\d+)\b", html)
bases = {b for _, b in survey_counts}
print(f"survey bases used... {sorted(bases)}")
ALLOWED_BASES = {"17", "19", "20", "191", "435"}
for a, b in survey_counts:
    if b not in ALLOWED_BASES:
        warn(f'"{a} of {b}" uses a base that is not one of {sorted(ALLOWED_BASES)} — check it.')

# Nothing should quote the retired "of 14" figure.
if re.search(r"\bof\s+14\b", html):
    fail('the stale "of 14" survey base appears — the bases are 20 / 19 / 17.')

# --- 6. shells must be obvious -------------------------------------------
shell_tags = html.count('class="tag"')
print(f"shell slides........ {shell_tags} marked")

# --- report ---------------------------------------------------------------
print()
if warnings:
    print("WARNINGS (read, do not necessarily fix):")
    for w in warnings:
        print(f"  ~ {w}")
    print()
if failures:
    print("FAILED:")
    for f in failures:
        print(f"  x {f}")
    sys.exit(1)
print("PASS — every hard rule holds.")
