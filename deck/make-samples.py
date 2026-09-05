#!/usr/bin/env python3
"""Render one sample page per palette, so a palette can be picked by eye.

Takes deck.html, swaps in each palette from palettes.css, keeps two colour-rich
slides, and prints each to deck/samples/<palette>.pdf.

Run:  python3 deck/make-samples.py
"""
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SAMPLES = HERE / "samples"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
KEEP = (2, 4)          # zero-based: the findings slide and the personas slide

palettes_src = (HERE / "palettes.css").read_text(encoding="utf-8")
deck = (HERE / "deck.html").read_text(encoding="utf-8")

# Each palette in palettes.css is a numbered heading followed by a :root block,
# commented out for all but the active one.
blocks = re.findall(r"^ +(\d)\. ([A-Z +&-]+?) +—.*?(:root\{.*?\n\})",
                    palettes_src, re.S | re.M)
if not blocks:
    sys.exit("no palettes found in palettes.css")

slides = re.findall(r"<section class=\"slide[\s\S]*?</section>", deck)
head, tail = deck.split(slides[0], 1)[0], "</body>\n</html>\n"
kept = "\n".join(slides[i] for i in KEEP if i < len(slides))

SAMPLES.mkdir(exist_ok=True)
for num, name, root in blocks:
    slug = name.strip().lower().replace(" ", "-").replace("+", "plus")
    # keep the type tokens from the real deck, swap only the colours
    fs = "\n".join(l for l in re.search(r":root\{(.*?)\n\}", head, re.S).group(1).split("\n")
                   if "--fs-" in l)
    colours = re.search(r":root\{(.*?)\n\}", root, re.S).group(1)
    new_head = re.sub(r":root\{.*?\n\}", ":root{\n" + fs + "\n" + colours + "\n}",
                      head, count=1, flags=re.S)
    out_html = SAMPLES / f"{num}-{slug}.html"
    out_html.write_text(new_head + kept + tail, encoding="utf-8")
    out_pdf = SAMPLES / f"{num}-{slug}.pdf"
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={out_pdf}", f"file://{out_html}"],
                   capture_output=True)
    out_html.unlink()
    print(f"  {num}. {name.strip():22} -> {out_pdf.relative_to(HERE.parent)}")
print("\nOpen them side by side, pick one, then copy that block from "
      "palettes.css over the colour half of :root in both decks.")
