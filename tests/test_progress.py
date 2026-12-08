import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from progress import summarize  # noqa: E402


def test_percentages_and_blank_status():
    rows = [{"family_id": "AC", "status": "Assessed"}, {"family_id": "AU", "status": ""},
            {"family_id": "IA", "status": "Evidence ready"}, {"family_id": "SC", "status": "In progress"}]
    counts, total, pct, unknown = summarize(rows)
    assert total == 4 and pct == 50.0 and counts["Not started"] == 1 and not unknown


def test_unknown_status_reported():
    _, _, _, unknown = summarize([{"family_id": "AC", "status": "Done!"}])
    assert unknown == [("AC", "Done!")]
