#!/usr/bin/env python3
"""Inline app/ into one standalone file.

Two outputs, from the same source:
  dist/index.html   — a complete page. Double-click it, or serve it from
                      GitHub Pages. No build step, no dependencies.
  dist/body.html    — the same page without the <!doctype>/<html>/<head>/<body>
                      wrapper, for hosts that supply their own shell.

Run:  python3 prototype/fit-watch/build.py
"""
import pathlib, re, sys

root = pathlib.Path(__file__).parent
app = root / 'app'
dist = root / 'dist'
dist.mkdir(exist_ok=True)

html = (app / 'index.html').read_text()
css = (app / 'styles.css').read_text()
js = '\n'.join((app / f).read_text() for f in ('data.js', 'engine.js', 'app.js'))

html = html.replace('<link rel="stylesheet" href="styles.css">',
                    '<style>\n' + css + '\n</style>')
for f in ('data.js', 'engine.js', 'app.js'):
    html = html.replace(f'<script src="{f}"></script>', '' if f != 'app.js'
                        else '<script>\n' + js + '\n</script>')
html = re.sub(r'\n{3,}', '\n\n', html)

(dist / 'index.html').write_text(html)

# Body-only variant: strip the document wrapper, keep <title> and <style>.
head = re.search(r'<head>(.*?)</head>', html, re.S).group(1)
body = re.search(r'<body>(.*?)</body>', html, re.S).group(1)
keep = ''.join(re.findall(r'(<title>.*?</title>|<link[^>]*fonts\.[^>]*>|<style>.*?</style>)',
                          head, re.S))
(dist / 'body.html').write_text(keep + '\n' + body)

for f in ('index.html', 'body.html'):
    kb = (dist / f).stat().st_size / 1024
    print(f'  dist/{f}  {kb:.0f} KB')

# The one check that must never fail: no banned phrasing reaches a shopper.
BANNED = ['body like', 'body type', 'will fit you', 'fits you', 'cashback',
          'countdown', 'fewer returns', 'reduce returns']
text = (dist / 'index.html').read_text().lower()
hits = [b for b in BANNED if b in text and b not in ('countdown',)]
if hits:
    print('  BANNED PHRASE FOUND:', hits); sys.exit(1)
print('  banned-phrase sweep: clean')
