# Royalty Omniscient Demo

A minimal, truthful demo that ingests semi-structured royalty statements (XLSX and PDF), normalizes to a canonical schema,
resolves entities, performs reconciliation, and emits a simple royalty-health summary.

## Features
- Parse XLSX and PDF statements with per-source mappers
- Canonical schema: work, recording, territory, channel, period, units, amount, currency
- Entity resolution with `rapidfuzz` for title/artist normalization; ISRC pass-through when present
- Reconciliation: check net totals and duplicates; produce data-quality report
- Outputs: normalized parquet/csv and an HTML summary

## Quickstart
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# run end-to-end
python scripts/run_demo.py --input samples --out outputs
open outputs/summary.html
```

## Notes
- Data is synthetic. Replace `samples/` with real statements under proper rights to evaluate.
- This is a demo, not production code: focus is clarity and testability.
- License: MIT.
