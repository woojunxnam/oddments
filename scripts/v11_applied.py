"""Scoped new preview cases. Preserve each original draft and any subsequent revision."""
from collections import defaultdict
from v11_sata import load, questions, revisions
from v11_adjudication import digest, official


def packets():
    for name in ('orders', 'disposal', 'records', 'pmp', 'state', 'federal', 'wholesale', 'facility',
                 'dispense', 'packaging', 'issuance', 'transmission', 'oversight', 'logs',
                 'specialty', 'distribution', 'privacy', 'board', 'roles', 'classify', 'care'):
        packet = load(f'applied-{name}.json')
        assert packet['status'] == 'STUDY_PREVIEW' and packet['examDate'] == 'HOLD'
        assert packet['scoring'] == packet['mock'] == 'EXCLUDED'
        yield from packet['items']


def corrections():
    for name in ('applied-corrections.json','applied-facility-fix.json', 'applied-dispensing-fix.json',
                 'applied-issuance-fix.json', 'applied-transmission-fix.json', 'applied-oversight-fix.json',
                 'applied-logs-fix.json', 'applied-specialty-fix.json', 'applied-distribution-fix.json',
                 'applied-decision-fix.json'):
        packet = load(name)
        assert packet['status'] == 'STUDY_PREVIEW' and packet['examDate'] == 'HOLD'
        assert packet['scoring'] == packet['mock'] == 'EXCLUDED'
        yield from packet['items']


def applied():
    groups = defaultdict(list)
    rows = {}
    for item in packets():
        assert item['id'] not in rows
        rows[item['id']] = item
    for row in corrections():
        assert row['previousHash'] == digest(rows[row['id']])
        rows[row['id']] = row
    for key, row in rows.items():
        expected = 'V11-APPLY-' + row['unit'].replace('.', '') + '-' + row['anchor'].upper()
        assert key == expected or (expected == 'V11-APPLY-C0702-ABSENCE-COMPARE' and key == expected+'-LONG')
        assert row['sources'] and all(official(s) for s in row['sources'])
        opts = row['options']
        assert ''.join(o['id'] for o in opts) in ('ABCDE', 'ABCDEFGH')
        assert len({o['text'].strip().lower() for o in opts}) == len(opts)
        assert all(o['rationale'].strip() and isinstance(o['correct'], bool) for o in opts)
        assert (2 if len(opts)==8 else 1) <= sum(o['correct'] for o in opts) < len(opts)
        groups[row['unit']].append(row)
    return groups


def speed_revisions(bank):
    repairs = revisions()
    packet = load('applied-speed.json')
    assert packet['status'] == 'STUDY_PREVIEW' and packet['examDate'] == 'HOLD'
    assert packet['scoring'] == packet['mock'] == 'EXCLUDED'
    for row in packet['items']:
        key = row['id']
        original = bank[key]
        assert row['previousHash'] == digest(original)
        assert row['priorReaderHash'] == digest(repairs.get(key, original))
        assert row['answer'] == original['answer']
        repairs[key] = row
    return repairs


def combined():
    groups = questions()
    for uid, rows in applied().items():
        groups[uid].extend(rows)
    return groups


def count(groups, size):
    return sum(len(q['options']) == size for rows in groups.values() for q in rows)
