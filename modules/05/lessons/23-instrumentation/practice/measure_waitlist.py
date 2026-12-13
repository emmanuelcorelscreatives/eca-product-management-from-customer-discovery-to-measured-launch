#!/usr/bin/env python3
"""Measure the supplied synthetic first-offer fixture, not actual bookings."""
import argparse
import csv
from datetime import datetime, timedelta, timezone
import json

KINDS = {'offer_available', 'offer_opened', 'claim_requested', 'seat_confirmed', 'claim_rejected'}
FIELDS = ['event_id', 'account_key', 'offer_id', 'event_name', 'timestamp', 'expires_at']
WINDOW = timedelta(hours=24)


def timestamp(value):
    if not value.endswith('Z'):
        raise ValueError('Expected UTC timestamps ending in Z')
    return datetime.fromisoformat(value[:-1] + '+00:00').astimezone(timezone.utc)


def measure(path, start, end, observed_through):
    if end - start != timedelta(days=7) or observed_through < end:
        raise ValueError('Supply a seven-day half-open cohort and an observation cutoff at or after its end')
    first, actions, offers, by_id, availability_times = {}, [], {}, {}, set()
    duplicates = 0
    with open(path, encoding='utf-8', newline='') as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != FIELDS:
            raise ValueError('Missing or changed required event schema')
        for row in reader:
            if None in row or None in row.values() or any(not row[k] for k in FIELDS[:-1]) or row['event_name'] not in KINDS:
                raise ValueError('Missing join key, timestamp or supported event type')
            if row['event_id'] in by_id:
                if row != by_id[row['event_id']]:
                    raise ValueError('Conflicting rows for the same event ID')
                duplicates += 1
                continue
            by_id[row['event_id']] = row
            at = timestamp(row['timestamp'])
            if at > observed_through:
                raise ValueError('Event occurs after declared observation cutoff')
            key = row['account_key'], row['offer_id']
            if row['event_name'] != 'offer_available':
                if row['expires_at']:
                    raise ValueError('Only availability events carry expiry in this fixture')
                actions.append((key, row['event_name'], at))
                continue
            expiry = timestamp(row['expires_at'] or '')
            if key in offers or expiry <= at:
                raise ValueError('Ambiguous availability or expiry')
            offers[key] = at, expiry
            account = key[0]
            if (account, at) in availability_times:
                raise ValueError('Ambiguous same-account offer timestamp')
            availability_times.add((account, at))
            if account not in first or at < first[account][0]:
                first[account] = at, key
    cohort = {key: at for at, key in first.values() if start <= at < end}
    report = {'eligible_accounts': len(cohort), 'exact_duplicate_rows_ignored': duplicates}
    if not cohort or any(at + WINDOW > observed_through for at in cohort.values()):
        return {**report, 'status': 'not_derivable', 'adoption': None, 'value': None,
                'reason': 'No eligible accounts or incomplete cohort follow-up'}
    adopted, value = set(), set()
    ignored = 0
    for key, kind, at in actions:
        if kind not in {'claim_requested', 'seat_confirmed'}:
            continue
        if kind == 'seat_confirmed' and key in cohort and at >= offers[key][1]:
            return {**report, 'status': 'not_derivable', 'adoption': None, 'value': None,
                    'reason': 'Confirmation at or after offer expiry; reconcile booking source'}
        if key not in cohort or not cohort[key] <= at < cohort[key] + WINDOW:
            ignored += 1
            continue
        (adopted if kind == 'claim_requested' else value).add(key)
    return {**report, 'status': 'fixture_computed', 'adoption_accounts': len(adopted),
            'value_accounts': len(value), 'adoption': len(adopted) / len(cohort),
            'value': len(value) / len(cohort), 'noncohort_or_out_of_window_actions_ignored': ignored}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('events')
    for flag in ('start', 'end', 'observed-through'):
        p.add_argument('--' + flag, required=True, type=timestamp)
    args = p.parse_args()
    try:
        result = measure(args.events, args.start, args.end, args.observed_through)
    except (OSError, ValueError) as error:
        p.exit(2, f'Invalid fixture: {error}\n')
    print(json.dumps(result, indent=2))


if __name__ == '__main__':
    main()
