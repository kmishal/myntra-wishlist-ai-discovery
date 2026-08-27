#!/usr/bin/env python3
"""Re-embed the method files into the published results page.

The page carries each method file verbatim inside window.__D__ so the artefact is
self-contained and auditable. Editing a method file on disk therefore leaves the page
stale. This re-copies every one of them in, by targeted replacement — the rest of the
blob is left byte-for-byte alone, so the diff shows only what actually changed.

    python3 scripts/sync_publish.py          # report drift, change nothing
    python3 scripts/sync_publish.py --write  # copy the files in

--page picks which published page to check. It defaults to the current page, v2.
The v1 page (docs/publish/saved-not-bought.html) is kept frozen as the reference version
and deliberately holds the older text — never run --write against it.
"""
import io, json, sys, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DEFAULT_PAGE = "docs/publish/saved-not-bought-v2.html"


def body_span(s, path):
    """Byte span of the JSON-escaped body string for one embedded file."""
    anchor = '"file": "%s", "body": "' % path
    i = s.find(anchor)
    if i < 0:
        return None
    start = i + len(anchor)
    j = start
    while True:                      # walk to the unescaped closing quote
        if s[j] == "\\":
            j += 2
            continue
        if s[j] == '"':
            return start, j
        j += 1


def main(write, page):
    PAGE = ROOT / page
    s = io.open(PAGE, encoding="utf-8").read()
    blob = s[s.find("<script>window.__D__=") :]
    files = [m["file"] for m in json.loads(blob[len("<script>window.__D__=") : blob.find("</script>")].rstrip().rstrip(";"))["methods"]]

    stale = []
    for path in files:
        span = body_span(s, path)
        if span is None:
            print("  ?? not found in page: %s" % path)
            continue
        a, b = span
        current = json.loads('"%s"' % s[a:b])
        disk = io.open(ROOT / path, encoding="utf-8").read()
        if current == disk:
            continue
        stale.append(path)
        if write:
            s = s[:a] + json.dumps(disk, ensure_ascii=False)[1:-1] + s[b:]

    if not stale:
        print("in sync — all %d method files match the page" % len(files))
        return 0
    for path in stale:
        print("  stale: %s" % path)
    if write:
        io.open(PAGE, "w", encoding="utf-8").write(s)
        print("updated %d file(s) in %s — republish the artifact" % (len(stale), PAGE.name))
        return 0
    print("\n%d file(s) drifted. Re-run with --write to copy them in." % len(stale))
    return 1


if __name__ == "__main__":
    argv = sys.argv[1:]
    page = DEFAULT_PAGE
    if "--page" in argv:
        page = argv[argv.index("--page") + 1]
    sys.exit(main("--write" in argv, page))
