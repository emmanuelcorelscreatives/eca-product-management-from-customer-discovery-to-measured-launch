"""Reconcile fictional handoff rows; cannot verify a service or authorize release."""
import argparse
import csv
from datetime import datetime
import json
from pathlib import Path

FIELDS = ['request_id', 'handoff_id', 'offered_at', 'deadline', 'acknowledged_at',
          'intended_recipient', 'ack_recipient', 'confirmed_owner',
          'confirmed_owner_count', 'record_complete', 'manual_fallback']


def utc(value):
    if not value.endswith('Z'):
        raise ValueError('UTC timestamps ending in Z required')
    parsed = datetime.fromisoformat(value[:-1] + '+00:00')
    if parsed.tzinfo is None:
        raise ValueError('UTC timestamps require a time of day, not just a date')
    return parsed


def reconcile(rows, observed_through):
    """All rows are prespecified eligible offers; never drop missing outcomes."""
    seen = set()
    counts = dict(eligible=0, on_time=0, late=0, manual=0, unacknowledged=0,
                  missing=0, disputed=0)
    breaches = dict(false_acknowledgements=0, duplicate_confirmed_owners=0,
                    unauthorized_owner_changes=0)
    for row in rows:
        if set(row) != set(FIELDS) or any(v is None for v in row.values()):
            raise ValueError('Required schema missing or changed')
        key = row['request_id'], row['handoff_id']
        if not all(key) or not row['intended_recipient'] or key in seen:
            raise ValueError('Missing join key/recipient or duplicate handoff; reconcile source')
        seen.add(key)
        offered, deadline = utc(row['offered_at']), utc(row['deadline'])
        ack = utc(row['acknowledged_at']) if row['acknowledged_at'] else None
        if not offered < deadline <= observed_through or (ack and not offered <= ack <= observed_through):
            raise ValueError('Invalid event ordering or incomplete observation window')
        if row['record_complete'] not in {'true', 'false'} or row['manual_fallback'] not in {'true', 'false'}:
            raise ValueError('Explicit true/false flags required')
        if row['confirmed_owner_count'] not in {'0', '1', '2'}:
            raise ValueError('Owner count must be 0, 1 or 2 (2 means two or more)')
        owners = int(row['confirmed_owner_count'])
        if bool(row['ack_recipient']) != bool(ack) or bool(row['confirmed_owner']) != bool(owners):
            raise ValueError('Contradictory acknowledgement or owner fields')
        counts['eligible'] += 1
        complete = row['record_complete'] == 'true'
        false_ack = bool(ack and (row['ack_recipient'] != row['intended_recipient']
                                  or (complete and not owners)))
        unauthorized = bool(owners and row['confirmed_owner'] != row['intended_recipient'])
        breaches['false_acknowledgements'] += int(false_ack)
        breaches['duplicate_confirmed_owners'] += int(owners > 1)
        breaches['unauthorized_owner_changes'] += int(unauthorized)
        if not complete:
            counts['missing'] += 1
        elif false_ack or unauthorized or owners > 1 or (owners and not ack):
            counts['disputed'] += 1
        elif row['manual_fallback'] == 'true':
            counts['manual'] += 1
        elif ack:
            counts['on_time' if ack <= deadline else 'late'] += 1
        else:
            counts['unacknowledged'] += 1
    status = ('Pause and contain' if any(breaches.values()) else
              'Inconclusive' if counts['missing'] or counts['disputed'] or not counts['eligible'] else
              'Review complete fixture')
    rate = counts['on_time'] / counts['eligible'] if status == 'Review complete fixture' else None
    return {'counts': counts, 'guardrails': breaches, 'status': status, 'on_time_rate': rate,
            'authorized_to_launch': False, 'scope': 'synthetic rows only; not a source audit or readiness approval'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('csv', type=Path)
    p.add_argument('--observed-through', required=True, type=utc)
    args = p.parse_args()
    try:
        with args.csv.open(newline='', encoding='utf-8') as stream:
            reader = csv.DictReader(stream)
            if reader.fieldnames != FIELDS:
                raise ValueError('Required schema missing or changed')
            result = reconcile(reader, args.observed_through)
    except (ValueError, OSError) as exc:
        p.exit(2, f'Invalid fixture: {exc}\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
