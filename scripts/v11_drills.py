"""Compile free-response rounds from author-reviewed sections, never held rules."""
import csv
import hashlib
import json
from pathlib import Path


def build_drills(load, emit):
    root = Path('docs/retake-v11')
    units = load(root/'units/C07.json')
    units.update({p.stem: load(p) for p in sorted((root/'units').glob('C??.??.json'))})
    with (root/'rule-matrix.csv').open(encoding='utf8') as f:
        checked = {r['requirementId'] for r in csv.DictReader(f) if r['legalStatus'] == 'SOURCE_CHECKED'}
    # Do not emphasize a section while even one of its rules is comparison-only
    # or has unresolved teaching evidence.
    repaired = load(root/'reviews/prior-repairs.json')
    for path in (root/'reviews').glob('C??-*.csv'):
        if not path.stem.endswith(('-prior-links', '-gap-resolution')):
            continue
        with path.open(encoding='utf8') as f:
            for row in csv.DictReader(f):
                verdict = row.get('after', row.get('verdict'))
                if verdict in {'PARTIAL','MISSING','COMPARISON_ONLY'} and row['requirementId'] not in repaired:
                    checked.discard(row['requirementId'])
    with (root/'lesson-map.csv').open(encoding='utf8') as f:
        evidence = {r['target']: r for r in csv.DictReader(f)}
    proposals = load(root/'reviews/decision-drills.json')
    assert proposals['mock'] == proposals['scoring'] == 'EXCLUDED'
    assert proposals['status'] == 'AUDIT_PENDING'
    seen, prompts = set(), set()
    packet = {}

    def digest(obj):
        return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False).encode()).hexdigest()

    def add(uid, anchor, key, q, a, kind):
        topic = packet[uid][anchor]
        assert key not in seen and q.strip() and a.strip() and q not in prompts, key
        seen.add(key)
        prompts.add(q)
        revision = digest([key, q, a, topic['hash']])[:16]
        topic['items'].append(dict(id=key, q=q, a=a, kind=kind, revision=revision))

    for uid, unit in sorted(units.items()):
        packet[uid] = {}
        for s in unit['sections']:
            anchor = s['anchor']
            row = evidence[f'learn/{uid}.html#{anchor}']
            assert digest(s) == row['sha256']
            refs = row['ruleRefs'].split('|')
            if not set(refs) <= checked:
                continue
            packet[uid][anchor] = dict(hash=row['sha256'], title=s['title'], cite=s['citation'],
                                      memory=s['memory'], items=[])
            for key, q, a in s.get('recall', []):
                add(uid, anchor, key, q, a, 'Recall')
    for item in proposals['items']:
        add(item['unit'], item['anchor'], item['id'], item['q'], item['a'], 'Case')
    assert len(packet) == 60 and all(any(s['items'] for s in x.values()) for x in packet.values())
    emit('site/assets/decision-drills.json', json.dumps(packet, ensure_ascii=False, indent=2)+'\n')
    return packet
