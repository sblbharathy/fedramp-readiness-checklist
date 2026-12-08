# FedRAMP Readiness Checklist

A practical, GitHub-friendly checklist and tracker for cloud service providers (CSPs) preparing for FedRAMP certification. Use it to plan the work, assign owners and see progress at a glance.

> **Not official guidance.** FedRAMP changed a lot in 2026 (Consolidated Rules for 2026, "Certification Classes" A-D, and the 20x path alongside Rev5). This repo is a planning aid written from public sources. **Always confirm requirements, templates and dates at [fedramp.gov](https://www.fedramp.gov)** before you rely on anything here. It is not legal or compliance advice.

## What is inside

| File | Purpose |
|---|---|
| `docs/00-path-selection.md` | Rev5 vs 20x, certification classes, and a quick decision guide |
| `docs/01-master-checklist.md` | The phased checklist (use GitHub task lists to tick items off) |
| `docs/02-control-families.md` | Control families with example evidence to collect |
| `docs/03-package-documents.md` | The documents a certification package usually contains |
| `docs/04-continuous-monitoring.md` | What you must keep doing after certification |
| `tracker/family-tracker.csv` | Family-level tracker: owner, status, evidence link, notes |
| `scripts/progress.py` | Prints completion percentages from the tracker |

## Quick start

```bash
python scripts/progress.py                     # progress summary
python scripts/progress.py tracker/family-tracker.csv
pytest                                         # tests for the script
```

1. Read `docs/00-path-selection.md` and decide your path and class.
2. Work through `docs/01-master-checklist.md` in order. Tick items in your fork.
3. Track each control family in `tracker/family-tracker.csv`. For control-level tracking, import the official baseline workbook from fedramp.gov for your class.
4. Re-run `scripts/progress.py` weekly.

## Safety rules for this repository

- **Do not commit real evidence**, System Security Plans, network diagrams, scan results, keys or customer data. Keep those in a private, access-controlled system. The `.gitignore` blocks common file types as a safety net.
- Keep the tracker free of sensitive details: use evidence **links or IDs**, not the evidence itself.
- If you fork this for a real program, make the fork **private**.

## Contributing

Corrections are welcome, especially where FedRAMP rules have changed. Please cite the fedramp.gov page in your pull request.

MIT licensed.
