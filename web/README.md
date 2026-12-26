# Emporion web console

Dependency-free, responsive operator website over the repository's existing
paper research engine. Includes the seven research desks (Desks 5-7 have
dedicated boards), provenance, JSON/Markdown downloads and browser-local
Yellow Sheets. There are no trade authorization or order submission endpoints.

## Run locally

From the repository root:

```sh
python scripts/build_web.py                 # bundle web/ -> dist/
bash scripts/demo.sh                        # serve on :8765 (PORT=... to change)
# or: PORT=8765 python -m hedge_desk.server
```

Open http://localhost:8765. Do not serve `web/` with a plain static server:
the report and research data routes live in `hedge_desk.server`, and the page
will load without them. The export runs the existing report publication
validator before atomically writing `web/report.json`. To use a finalized report:

```sh
python scripts/build_web.py --report /path/to/morning-report.json
```

Production data is live/timestamped or the latest real batch; missing data
shows the literal `data unavailable`, never an invented or synthetic value.
Evaluation dates remain visible so a stale snapshot cannot pass as current.
The web layer never calculates, estimates, or changes Risk of Ruin.

Yellow Sheets are browser-local research notes, not authoritative audit records
or human authorizations. Export notes before clearing browser storage or moving
to another device. They are never sent to a server.

## Brand

Public presentation uses the Emporion Institutional Seal with the approved
**Markets · Intelligence · Discipline** brand line and **A Bolton Investment Group (BIG) Project** attribution.

## Verify

```sh
cp web/app.js /tmp/app.mjs && node --check /tmp/app.mjs   # app.js is an ES module
node --test web/*.test.mjs
python -m pytest tests -q
python scripts/lint_copy.py
```

No JavaScript dependencies or paid APIs are required. Google Fonts is
optional; system fonts render if it is unavailable.
