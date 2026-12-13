"""Local synthetic dependency check; does not validate any actual integration."""
import json
from pathlib import Path
import sys

REQUIRED = ("intended_recipient_identifiable", "recipient_authorization_verified", "manual_fallback_confirmed")

def check(card):
    if set(card) != {"scenario", "proposed_outcome", *REQUIRED}:
        raise ValueError("Missing or unknown field")
    if any(type(card[k]) is not bool for k in REQUIRED):
        raise ValueError("Dependencies require explicit booleans")
    if any(not isinstance(card[k], str) or not card[k].strip() for k in ("scenario", "proposed_outcome")):
        raise ValueError("Scenario and outcome required")
    missing = [k for k in REQUIRED if not card[k]]
    return {"scope_result": "Revise or hold operational scope" if missing else "Dependencies claimed in scenario; verify before actual use",
            "unmet_dependencies": missing, "production_permission": False,
            "learning_option": "A labeled simulated prototype may examine state comprehension; it cannot establish recipient authorization or operational handoff."}

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python check_scope.py baseline-card.json")
    print(json.dumps(check(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))), indent=2))
