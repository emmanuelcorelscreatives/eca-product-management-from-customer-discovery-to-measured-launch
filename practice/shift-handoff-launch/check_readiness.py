"""Decision rehearsal for local synthetic launch cards; cannot approve a release."""
import json
import sys
from pathlib import Path

BOOLS = ("prerequisites_verified", "primary_coverage", "backup_coverage", "manual_route_ready", "measurement_complete")
COUNTS = ("false_acknowledgements", "duplicate_confirmed_owners", "unauthorized_owner_changes")

def assess(card):
    if set(card) != {"scenario", *BOOLS, *COUNTS}:
        raise ValueError("Missing or unknown scenario field")
    if not isinstance(card["scenario"], str) or not card["scenario"].strip():
        raise ValueError("Scenario label required")
    for key in BOOLS:
        if type(card[key]) is not bool:
            raise ValueError("Readiness fields must be explicit booleans")
    for key in COUNTS:
        if type(card[key]) is not int or card[key] < 0:
            raise ValueError("Guardrail counts must be nonnegative integers")
    breaches = [key for key in COUNTS if card[key] > 0]
    missing = [key for key in BOOLS if not card[key]]
    if breaches:
        decision = "Pause and contain"
    elif any(not card[key] for key in BOOLS if key != "measurement_complete"):
        decision = "Hold readiness"
    elif not card["measurement_complete"]:
        decision = "Inconclusive"
    else:
        decision = "Eligible for a bounded decision"
    return {"decision": decision, "breaches": breaches, "unmet_conditions": missing,
            "authorized_to_launch": False,
            "scope": "synthetic rehearsal; actual evidence and separate authorized decision required"}

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python check_readiness.py readiness-card.json")
    print(json.dumps(assess(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))), indent=2))
