# Deck rules

- Read `deck/deck-plan.md` before touching either deck — it is the self-contained build spec.
- Max 10 slides, and every title states the slide's key message, not its section name.
- Font 14 is the body-text floor: nothing below 18.67px (= 14pt on a 13.333in × 7.5in page), in a stylesheet or an inline style.
- Never put the fellow's name, or a GitHub link, anywhere in a deck.
- Write for a reader who is not in the research: lead with the plain sentence, move the method to a footnote line — never delete it.
- Take colours only from a `:root` block that clears the palette contract in `deck/palettes.css`; never hardcode a hex outside it.
- Run `python3 deck/check-deck.py` after any deck change, then render to PDF and look at every page — slides clip silently.
- Never invent a number, quote or persona detail; if a figure is not in `deck/deck-plan.md` §8, say so instead of guessing.
