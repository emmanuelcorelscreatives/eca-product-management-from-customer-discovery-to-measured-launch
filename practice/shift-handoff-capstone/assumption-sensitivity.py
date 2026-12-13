"""One-change sensitivity rehearsal, not evidence verification or launch authority."""
import argparse
import json
from pathlib import Path


def compare(card, decision_fn):
    baseline = decision_fn(card)  # Existing strict schema and safety precedence.
    fields = ('safe_validation_available', 'authoritative_recipient_path_confirmed',
              'manual_fallback_confirmed', 'open_ownership_breach', 'comparable_evidence_available')
    rows = []
    for field in fields:
        changed = dict(card)
        changed[field] = not card[field]
        result = decision_fn(changed)
        rows.append({'field': field, 'original': card[field], 'changed': changed[field],
                     'recommendation': result['recommendation'], 'reason': result['reason'],
                     'recommendation_changes': result['recommendation'] != baseline['recommendation'],
                     'operational_use_authorized': result['operational_use_authorized']})
    return {'baseline_recommendation': baseline['recommendation'], 'comparisons': rows,
            'operational_use_authorized': False,
            'limit': 'One input at a time; unchanged recommendation can mask a different reason. '
                     'Not an empirical risk ranking, probability estimate or release approval.'}


def main():
    from decide import decide
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('card', type=Path)
    args = parser.parse_args()
    try:
        result = compare(json.loads(args.card.read_text(encoding='utf-8')), decide)
    except (ValueError, OSError) as exc:
        parser.exit(2, f'Invalid card: {exc}\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
