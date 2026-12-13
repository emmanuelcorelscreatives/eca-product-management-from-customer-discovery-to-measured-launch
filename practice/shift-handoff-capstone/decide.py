"""Rehearse a fictional product decision. Never authorizes operational use."""
import json
from pathlib import Path
import sys

FIELDS = ("safe_validation_available", "authoritative_recipient_path_confirmed", "manual_fallback_confirmed",
          "open_ownership_breach", "comparable_evidence_available")

def decide(card):
    if set(card) != {"scenario", *FIELDS} or any(type(card[k]) is not bool for k in FIELDS):
        raise ValueError("Supply exactly one scenario label and explicit boolean inputs")
    if not isinstance(card["scenario"], str) or not card["scenario"].strip():
        raise ValueError("A scenario label is required")
    if card["open_ownership_breach"]:
        recommendation, reason = "Revise", "Pause and contain affected use, reconcile requests, and obtain a new authorized decision."
    elif not card["safe_validation_available"]:
        recommendation, reason = "Stop", "No safe validation route is available under the supplied conditions."
    elif not card["authoritative_recipient_path_confirmed"] or not card["manual_fallback_confirmed"]:
        recommendation, reason = "Revise", "Resolve the ownership or recovery dependency before an operational test."
    elif not card["comparable_evidence_available"]:
        recommendation, reason = "Revise", "Evidence is inconclusive; identify missing observations before progressing."
    else:
        recommendation, reason = "Proceed", "Consider only the next reversible validation step, not release."
    return {"recommendation": recommendation, "reason": reason, "operational_use_authorized": False,
            "evidence_scope": "synthetic practice card; does not verify real readiness"}

if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: python decide.py decision-baseline.json")
    print(json.dumps(decide(json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))), indent=2))
