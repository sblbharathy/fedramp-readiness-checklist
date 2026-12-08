"""Summarize progress from the family tracker CSV.

Status values (in order): Not started, In progress, Implemented, Evidence ready, Assessed.
'Complete' counts Evidence ready and Assessed.
"""
import csv
import sys
from collections import Counter

STATUSES = ["Not started", "In progress", "Implemented", "Evidence ready", "Assessed"]
COMPLETE = {"Evidence ready", "Assessed"}


def summarize(rows):
    counts = Counter()
    unknown = []
    for row in rows:
        status = (row.get("status") or "").strip() or "Not started"
        if status not in STATUSES:
            unknown.append((row.get("family_id", "?"), status))
            continue
        counts[status] += 1
    total = sum(counts.values())
    done = sum(counts[s] for s in COMPLETE)
    pct = round(100 * done / total, 1) if total else 0.0
    return counts, total, pct, unknown


def main(path="tracker/family-tracker.csv") -> int:
    with open(path, newline="") as fh:
        counts, total, pct, unknown = summarize(csv.DictReader(fh))
    print(f"Control families tracked: {total}")
    for s in STATUSES:
        print(f"  {s:<15} {counts[s]}")
    print(f"Complete (evidence ready or assessed): {pct}%")
    for fam, status in unknown:
        print(f"WARNING: unknown status {status!r} for {fam}", file=sys.stderr)
    return 1 if unknown else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:2]))
