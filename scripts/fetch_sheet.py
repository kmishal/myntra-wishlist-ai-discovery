#!/usr/bin/env python3
"""Pull a Google Sheet tab down to a local CSV.

Reads as a service account (a robot Google account), so the sheet stays private —
it only sees sheets that have been explicitly shared with its email address.

Usage:
    python3 scripts/fetch_sheet.py <sheet-url-or-id>                 # list the tabs
    python3 scripts/fetch_sheet.py <sheet-url-or-id> "Form Responses 1"
    python3 scripts/fetch_sheet.py <sheet-url-or-id> "Sheet1" -o data/survey-responses.csv

The key file defaults to ~/.config/myntra/sheets-key.json; override with
the MYNTRA_SHEETS_KEY environment variable. It is a password in a file — it
never belongs in this repo.
"""

import argparse
import csv
import os
import re
import sys
import warnings
from pathlib import Path

# Two warnings fire on every run and neither is actionable here: google-auth
# noting Python 3.9 is end-of-life, and urllib3 noting macOS ships LibreSSL.
# Silence them so real errors are the only thing on stderr.
warnings.filterwarnings("ignore", category=FutureWarning)
warnings.filterwarnings("ignore", message=r".*OpenSSL.*")

API = "https://sheets.googleapis.com/v4/spreadsheets"
SCOPES = ["https://www.googleapis.com/auth/spreadsheets.readonly"]
DEFAULT_KEY = Path.home() / ".config" / "myntra" / "sheets-key.json"


def die(msg, hint=None):
    print(f"error: {msg}", file=sys.stderr)
    if hint:
        print(f"  -> {hint}", file=sys.stderr)
    sys.exit(1)


def sheet_id(value):
    """Accept either a bare spreadsheet ID or a full Google Sheets URL."""
    m = re.search(r"/spreadsheets/d/([a-zA-Z0-9-_]+)", value)
    return m.group(1) if m else value


def token(key_path):
    if not key_path.exists():
        die(
            f"no service-account key at {key_path}",
            "download the JSON key from the Cloud console, then move it there "
            "(see docs/sheets-setup.md)",
        )
    try:
        from google.oauth2 import service_account
        from google.auth.transport.requests import Request
    except ImportError:
        die(
            "the google-auth library is not installed",
            "run: python3 -m pip install --user google-auth",
        )
    creds = service_account.Credentials.from_service_account_file(
        str(key_path), scopes=SCOPES
    )
    creds.refresh(Request())
    return creds.token


def call(url, tok, params=None):
    import requests

    r = requests.get(url, headers={"Authorization": f"Bearer {tok}"},
                     params=params or {}, timeout=30)
    if r.status_code == 403:
        die(
            "the service account cannot see that sheet (403)",
            "open the sheet -> Share -> add the service-account email as Viewer",
        )
    if r.status_code == 404:
        die("no sheet with that ID (404)", "check the URL you passed")
    if not r.ok:
        die(f"Google returned {r.status_code}: {r.text[:300]}")
    return r.json()


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-") or "sheet"


def main():
    p = argparse.ArgumentParser(description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("sheet", help="spreadsheet URL or ID")
    p.add_argument("tab", nargs="?", help="tab name; omit to list the tabs")
    p.add_argument("-o", "--out", help="output CSV path (default: data/<tab>.csv)")
    p.add_argument("--key", default=os.environ.get("MYNTRA_SHEETS_KEY", str(DEFAULT_KEY)),
                   help="path to the service-account JSON key")
    args = p.parse_args()

    sid = sheet_id(args.sheet)
    tok = token(Path(args.key).expanduser())

    meta = call(f"{API}/{sid}", tok,
                {"fields": "properties.title,sheets.properties(title,gridProperties)"})
    title = meta["properties"]["title"]
    tabs = [s["properties"] for s in meta.get("sheets", [])]

    if not args.tab:
        print(f'"{title}" has {len(tabs)} tab(s):\n')
        for t in tabs:
            g = t.get("gridProperties", {})
            print(f'  {t["title"]}  ({g.get("rowCount", "?")} rows x '
                  f'{g.get("columnCount", "?")} cols)')
        print("\nRe-run with a tab name to download it.")
        return

    names = [t["title"] for t in tabs]
    if args.tab not in names:
        die(f'no tab called "{args.tab}"', "available: " + ", ".join(names))

    values = call(f"{API}/{sid}/values/{args.tab}", tok,
                  {"majorDimension": "ROWS"}).get("values", [])
    if not values:
        die(f'tab "{args.tab}" is empty')

    out = Path(args.out) if args.out else Path("data") / f"{slugify(args.tab)}.csv"
    out.parent.mkdir(parents=True, exist_ok=True)

    # Sheets omits trailing empty cells, so rows come back ragged — pad them.
    width = max(len(r) for r in values)
    with out.open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        for row in values:
            w.writerow(row + [""] * (width - len(row)))

    print(f'"{title}" / "{args.tab}" -> {out}  ({len(values)} rows x {width} cols)')


if __name__ == "__main__":
    main()
