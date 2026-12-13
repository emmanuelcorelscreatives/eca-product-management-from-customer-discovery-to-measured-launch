"""Score local synthetic course observations; no network or real-person inference."""
import csv
import json
import sys
from pathlib import Path

FIELDS = ["participant_id", "first_request", "acknowledged", "hint", "state_understood", "note"]

def review(filename):
    with Path(filename).open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            raise ValueError("Unexpected observation columns")
        rows = list(reader)
    ids = [row["participant_id"] for row in rows]
    if not rows or any(not value for value in ids) or len(ids) != len(set(ids)):
        raise ValueError("Observation IDs must be present and unique")
    for row in rows:
        for field in ("acknowledged", "hint", "state_understood"):
            if row[field] not in ("yes", "no", "unknown"):
                raise ValueError("Expected yes, no or unknown")
        if row["first_request"] not in ("R-101", "R-102", "unknown"):
            raise ValueError("Unexpected request label")
        if row["note"] is None or not row["note"].strip():
            raise ValueError("Retain an observation note")
    incomplete = sum(any(row[f] == "unknown" for f in FIELDS[1:5]) for row in rows)
    successes = sum(row["first_request"] == "R-101" and row["acknowledged"] == "yes"
                    and row["hint"] == "no" and row["state_understood"] == "yes" for row in rows)
    misunderstandings = sum(row["state_understood"] == "no" for row in rows)
    outcome = "Inconclusive" if len(rows) != 5 or incomplete else (
        "Candidate next validation" if successes >= 4 and misunderstandings == 0 else "Revise")
    return {"records": len(rows), "incomplete": incomplete, "unassisted_successes": successes,
            "state_misunderstandings": misunderstandings, "outcome": outcome,
            "scope": "synthetic usability practice only; not launch approval or market-demand evidence"}

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python review_observations.py observations-baseline.csv")
    try:
        result = review(sys.argv[1])
    except ValueError as exc:
        print(f"Invalid observations: {exc}", file=sys.stderr)
        raise SystemExit(2)
    print(json.dumps(result, indent=2))
