# Connecting the Google Sheet (survey responses)

One-time setup, about 10 minutes. After that, one command pulls the survey responses
into `data/` as a CSV — no downloading, no re-uploading, and no re-doing this setup
when new responses land.

We use a **service account**: a robot Google account with its own email address. You
share the sheet with it exactly as you'd share with a colleague, and a small script
signs in as that robot to read it. Terms used below are also in `docs/glossary.md`.

## The sheet

**The survey responses live here:**
<https://docs.google.com/spreadsheets/d/1e6UKDGZV2g3t2K7Z7Isqvxsr5JFM9He9w_ju5XdQkJw/edit>

Spreadsheet ID: `1e6UKDGZV2g3t2K7Z7Isqvxsr5JFM9He9w_ju5XdQkJw` — one tab, `Form Responses 1`.

Written down so no future session has to ask for it. The script accepts either the full
URL or the bare ID.

## Why this way

The robot can only see sheets that have been **explicitly shared with it**. That's the
whole appeal — it can't wander into the rest of your Drive, so a leaked key exposes the
survey sheet and nothing else.

The trade-off is one extra step per sheet: a new spreadsheet is invisible until you
share it. That's the cost of the safety, and it's the right side of the trade for
research data.

> An earlier attempt used Google's hosted Sheets MCP server instead. It doesn't work on
> a personal account — see [What happened to the MCP route](#what-happened-to-the-mcp-route)
> at the bottom. Don't retry it.

---

## Part 1 — Create the service account (in a browser)

1. <https://console.cloud.google.com/iam-admin/serviceaccounts> → sign in with the
   account that owns the sheet, and check the project dropdown in the top bar.
2. **+ Create service account**
   - Name: `myntra-reader` → **Create and continue**
   - "Grant this service account access to the project": **skip it**, click Continue.
     Roles govern the *Cloud project*; access to a *sheet* comes from sharing, which is
     Part 3. Adding a role here would grant more than needed and still not help.
   - **Done**
3. Click the account you just made → **Keys** tab → **Add key → Create new key → JSON**
   → **Create**. A `.json` file downloads to your Downloads folder.
4. Copy the account's **email**, shown at the top. It looks like:
   `myntra-reader@<project-id>.iam.gserviceaccount.com`

Also make sure **Google Sheets API** is enabled on the project
(<https://console.cloud.google.com/apis/library/sheets.googleapis.com>). You do *not*
need the Drive API, and you definitely don't need the MCP ones.

## Part 2 — Put the key somewhere safe

The downloaded JSON file is a **password in a file**. Anything that can read it can read
every sheet shared with the robot. It lives outside this repo:

```bash
mkdir -p ~/.config/myntra && chmod 700 ~/.config/myntra
mv ~/Downloads/<the-file-google-gave-you>.json ~/.config/myntra/sheets-key.json
chmod 600 ~/.config/myntra/sheets-key.json
```

`.gitignore` also blocks `*-key.json` and `*service-account*.json`, so a stray copy
inside the repo won't be committed by accident. That's a backstop, not the plan — keep
the real one in `~/.config/myntra/`.

To store it elsewhere, set `MYNTRA_SHEETS_KEY` to its path.

## Part 3 — Share the sheet with the robot

Open the spreadsheet → **Share** → paste the `…iam.gserviceaccount.com` address →
set it to **Viewer** → untick **Notify people** (there's no inbox behind it) → **Share**.

Repeat for every sheet you want readable. This is the step people forget; a `403` from
the script almost always means it was skipped.

## Part 4 — Install the one dependency

```bash
python3 -m pip install --user google-auth
```

---

## Using it

List the tabs in a sheet:

```bash
python3 scripts/fetch_sheet.py "1e6UKDGZV2g3t2K7Z7Isqvxsr5JFM9He9w_ju5XdQkJw"
```

Download one tab to `data/`:

```bash
python3 scripts/fetch_sheet.py "1e6UKDGZV2g3t2K7Z7Isqvxsr5JFM9He9w_ju5XdQkJw" "Form Responses 1"
```

Choose the output path:

```bash
python3 scripts/fetch_sheet.py "1e6UKDGZV2g3t2K7Z7Isqvxsr5JFM9He9w_ju5XdQkJw" "Form Responses 1" -o data/survey-responses.csv
```

It takes a full URL or a bare spreadsheet ID. Re-run it any time to pick up new
responses; it overwrites the CSV.

**The canonical refresh** — two commands, because the survey is stored twice on purpose
(`data/` is the raw export, `research/survey/` is the working copy Stage 3 codes against):

```bash
python3 scripts/fetch_sheet.py "1e6UKDGZV2g3t2K7Z7Isqvxsr5JFM9He9w_ju5XdQkJw" "Form Responses 1" -o data/survey-responses.csv
cp data/survey-responses.csv research/survey/responses.csv
```

Check the row count after every pull. The sheet includes one fully blank row, and one
respondent answered "No" to Q1, which ends the form — so the number of rows, the number
of submissions and the number of usable responses are three different figures.

## When it doesn't work

| What you see | What it means | Fix |
| --- | --- | --- |
| `the service account cannot see that sheet (403)` | The sheet was never shared with the robot | Part 3 — share it as Viewer, with the exact `…gserviceaccount.com` address |
| `no service-account key at …` | The key isn't where the script looks | Part 2 — check the filename is exactly `sheets-key.json` |
| `no sheet with that ID (404)` | Wrong URL, or the sheet was deleted | Re-copy the URL from the browser |
| `the google-auth library is not installed` | Missing dependency | Part 4 |
| `no tab called "…"` | Tab name typo — they're case-sensitive | Run without a tab name to list the real ones |

To revoke everything: delete the service account in the Cloud console, or remove it from
the sheet's Share list to cut off just that one sheet.

---

## What happened to the MCP route

The first attempt used Google's hosted **Sheets MCP server** (`sheetsmcp.googleapis.com`),
which would have let Claude read the sheet directly. Every call failed with
`The caller does not have permission`, despite all of the following being verified
correct: the right OAuth client, in the right Cloud project, with Sheets MCP API and
Drive MCP API showing **Enabled**, and a full four-scope grant confirmed on the Google
account's own permissions page.

The cause: **the Sheets and Drive MCP APIs are in Developer Preview**, an approval-gated
early-access programme. The Cloud console lets you switch them on regardless, so the
setup looks complete while every request is still refused at Google's end. Enrolment is
per Cloud project and aimed at Google Workspace organisations, so a personal `@gmail.com`
may not be eligible at all.

Recorded so nobody repeats the hunt. If Google takes these APIs to general availability,
the MCP route becomes viable again — until then, the service account above is the way.
