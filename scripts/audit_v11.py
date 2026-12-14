"""Rebuild the MA V11 reference overlay from the repository root. No bank writes."""
import argparse
import csv
import hashlib
import io
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from bs4 import BeautifulSoup

v10 = Path('docs/retake-v10')
out = Path('docs/retake-v11')
retake = Path('site/retake')
main = Path('site/mpje-side-notes/exam-simulation-30')


def read(path):
    return Path(path).read_text(encoding='utf-8-sig')


def load(path):
    text = read(path)
    if str(path).endswith('.js'):
        # Parse only the literal payload, never execute bank JS.
        text = text[text.index('=', text.index('window.')) + 1:].lstrip()
        if '.concat([' in text[:110]:
            text = text.split('.concat(', 1)[1]
    return json.JSONDecoder().raw_decode(text)[0]


def fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def unique(values):
    return list(dict.fromkeys(filter(None, values)))


def join(values):
    return '|'.join(unique(values))


curriculum = load(v10 / 'curriculum.json')
units = {u['id']: u for c in curriculum['chapters'] for u in c['units']}
sessions = {s['id']: s for s in curriculum['legacySessions']}
sets = {s['id']: s for s in curriculum['legacySets']}
topics = {t['legacySlug']: t for t in load(out / 'asset-crosswalk.json')['topics']}
assert (len(units), len(sessions), len(sets), len(topics)) == (60, 41, 54, 33)
rows = []
guides = defaultdict(list)
for session in sessions.values():
    guides[session['originalGuide'].split('#')[0]].append(session['owner'])


def index(kind, path, key, obj, candidates=(), *, parent='', decision='', refs=(),
          status='', disposition='UNINSPECTED', revision='', evidence='', anchor=''):
    candidates = unique(candidates)
    assert set(candidates) <= units.keys(), (key, candidates)
    data = obj if isinstance(obj, dict) else {}
    options = data.get('choices', data.get('options', []))
    text = data.get('stem') or data.get('q') or data.get('ruleText') or decision
    rows.append(dict(kind=kind, path=path.as_posix(), recordId=key, parent=parent,
                     anchor=anchor, revision=revision or data.get('revision', ''),
                     sha256=fingerprint(obj), candidates=join(candidates),
                     decision=' '.join(str(decision or data.get('topic') or data.get('title') or text or '').split())[:160],
                     ruleRefs=join(refs), family=data.get('family_id', ''),
                     optionIds=join([str(o.get('id', chr(65+i) if kind == 'main' else '')) for i, o in enumerate(options) if isinstance(o, dict)]),
                     sourceStatus=status or data.get('status', ''), disposition=disposition,
                     evidence=evidence, match=fingerprint(' '.join(text.casefold().split())) if text else ''))


rules = {}
for path in sorted((v10 / 'census').glob('*.json')):
    for rule in load(path).get('requirements', []):
        key = rule['requirementId']
        assert key not in rules
        rules[key] = rule
        index('requirement', path, key, rule, [rule['ownerUnit'], *rule.get('relatedUnits', [])],
              decision=rule['ruleText'], status=rule['legalStatus'], anchor=rule.get('noteAnchor'),
              disposition='HOLD' if rule['legalStatus'] == 'HOLD' else 'VERIFY_TEACHING',
              evidence=rule['exactCitation'])
assert Counter(x['legalStatus'] for x in rules.values()) == {'SOURCE_CHECKED': 2015, 'HOLD': 363}

traces = {}
for path in sorted(v10.glob('a3-*trace*.json')):
    for trace in load(path)['questionMap']:
        key = trace['questionId']
        assert key not in traces
        traces[key] = (path.as_posix(), trace)

catalog = retake / 'speed-run/catalog.json'
bank = load(catalog)
# The author review is a separate layer. Never change V10 history or score eligibility.
operations = {}
packets = {s['id']: s for s in bank['sets']}
for line in read(out / 'operations-review.txt').splitlines():
    if line.startswith('#'):
        continue
    if line.startswith('@'):
        set_id, digest = line[1:].split()
        assert digest == fingerprint([packets[set_id], bank['studyNotes'][set_id]])
        continue
    suffix, expected, ids, guide, quality, reason = line.split(' ', 5)
    qid = set_id + '-' + suffix
    assert qid not in operations and qid not in traces
    refs = [] if ids == '-' else ['MA10-R-%06d' % int(x) for x in ids.split(',')]
    held = not refs or any(rules[k]['legalStatus'] == 'HOLD' for k in refs)
    note = ''
    if guide not in ('-', 'focused'):
        filename, prefix = {'INSPECT': ('inspection-quality', 'R3'), 'FAC': ('facility-lifecycle', 'R3'),
                            'COLD': ('cold-chain-equipment-master', 'V8')}[guide.split('-')[0]]
        note = f'{filename}.html#MA-RT-{prefix}-{guide}'
        assert 'id="' + note.split('#')[1] + '"' in read(retake / (filename + '.html'))
    elif guide == 'focused':
        note = 'catalog.json/studyNotes/' + set_id
    operations[qid] = dict(expected=expected, requirementIds=refs, note=note,
                           status={'A':'ANSWERABLE','M':'MISSING','P':'PARTIAL'}[quality],
                           gate='HOLD' if held else 'AUDIT_PENDING', reason=reason)
assert len(operations) == 80
speed_ids = set()
review = []
for packet in bank['sets']:
    key = packet['id']
    owner = sets[key]
    candidates = [owner['owner'], *owner['related']]
    note = bank['studyNotes'][key]
    for i, rule in enumerate(note['rules']):
        index('speedNote', catalog, f'{key}/rules/{i}', rule, candidates, parent=key,
              revision=note['basisRevision'], decision=rule['text'])
    for q in packet['questions']:
        qid = q['id']
        assert qid not in speed_ids
        speed_ids.add(qid)
        evidence, trace = traces.get(qid, ('', {}))
        if trace:
            assert (trace['setId'], trace['revision'], trace['key']) == (key, packet['revision'], q['answer']), qid
        if qid in operations:
            trace = operations[qid]
            assert ''.join(q['answer']) == trace['expected'], qid
            evidence = 'docs/retake-v11/operations-review.txt'
            review.append(dict(questionId=qid, revision=packet['revision'], sha256=fingerprint(q),
                               citation=q['section'], expected=trace['expected'],
                               ruleRefs=join(trace['requirementIds']), note=trace['note'],
                               noteOnly=trace['status'], gate=trace['gate'], reason=trace['reason']))
        refs = trace.get('requirementIds', [])
        owners = [rules[x]['ownerUnit'] for x in refs if x in rules]
        index('speed', catalog, qid, q, owners + candidates, parent=key,
              decision=q['target'], revision=packet['revision'], refs=refs, evidence=evidence,
              status=packet['status'], disposition=trace.get('status', 'UNINSPECTED'))
assert operations.keys() <= speed_ids
assert len(speed_ids) == 1080 and len(traces) == 500 and traces.keys() <= speed_ids

for path in sorted(retake.glob('*.json')):
    packet = load(path)
    by_id = {x['id']: x for x in packet.get('rules', [])}
    for field, kind in [('rules', 'legacyRule'), ('questions', 'retake'), ('cards', 'recall')]:
        for obj in packet.get(field, []):
            rule = by_id.get(obj.get('ruleId'), {})
            session = sessions.get(obj.get('session') or rule.get('session'))
            guide = obj.get('guide', rule.get('guide', ''))
            candidates = ([session['owner'], *session['related']] if session else
                          ['C04.04'] if path.name == 'content.json' else guides[guide.split('#')[0]])
            index(kind, path, obj['id'], obj, candidates, parent=obj.get('session', ''),
                  refs=[obj.get('ruleId')], anchor=guide, revision=obj.get('revision', packet.get('version', '')),
                  status=obj.get('status', packet.get('reviewStatus', '')),
                  disposition='REFERENCE_ONLY' if obj.get('status') == 'reference-only' else 'UNINSPECTED')

membership = defaultdict(list)
for path in [main / 'mock-forms.js', main / 'mixed-forms.js', *sorted(main.glob('form-*-manifest.js'))]:
    packet = load(path)
    for form, ids in packet['forms'].items():
        assert len(set(ids)) == len(ids) == 120
        for i, key in enumerate(ids, 1):
            membership[key].append(f"{form}/{i}@{packet['bankSignature']}")
seen = set()
for path in sorted(main.glob('*questions.js')):
    for q in load(path):
        key = q['id']
        assert key not in seen and key in membership
        seen.add(key)
        index('main', path, key, q, topics.get(q.get('topicKey'), {}).get('candidateUnits', []),
              parent=join(membership[key] + ([f"set/{q['set']}"] if 'set' in q else [])),
              status='HOLD' if q.get('legalHold') else q.get('reviewStatus', ''), evidence=q.get('citation'))
assert len(seen) == 960 and seen == membership.keys()

verified = Path('site/verified-law')
holds = {q['question_id'] for q in load(verified / 'delivery-holds.json')['holds']}
collections = defaultdict(list)
for group in load(verified / 'sets.json')['sets']:
    for q in group['questions']:
        collections[q['question_id']].append(group['id'])
for path in sorted(Path('data/questions').glob('ma-q-*.json')):
    q = load(path)
    key = q['question_id']
    index('canonical', path, key, q, refs=q['rule_ids'], status=q['lifecycle_status'],
          parent=join(collections[key]), disposition='DELIVERY_HOLD' if key in holds else 'UNINSPECTED')
notes = Path('site/notes/content.js')
note_units = {}
for chapter in load(notes)['chapters']:
    slug = chapter['id']
    for item in chapter['units']:
        candidates = topics[slug]['candidateUnits']
        if slug == 'label-interchange':
            candidates = (['C04.04', 'C03.02', 'C07.09'] if item['id'] == 'w3-a-1' else
                          ['C04.04'] if item['id'] in ('w3-a-2', 'w3-a-3', 'w3-a-4') else ['C04.06'])
        note_units[item['id']] = candidates
        index('korean', notes, item['id'], item, candidates, parent=slug,
              anchor='#chapter/' + slug + '/' + item['id'], revision=item['body_sha256'], status=join(item['flags']))
for path in [Path('site/draft-practice/questions.json'), *sorted(Path('practice_expansion').rglob('questions.json'))]:
    packet = load(path)
    for q in packet['questions']:
        refs = [x['unit_id'] for x in q.get('note_evidence', [])]
        index('draft' if path.parts[0] == 'site' else 'expansion', path, q.get('question_id', q.get('id')), q,
              [u for ref in refs for u in note_units.get(ref, [])], parent=join(refs),
              status=q.get('review_status', packet.get('publication_status')), revision=packet.get('edition'))


for path in [Path('site/notes/study-data.js'), Path('site/notes/refresh-data.js'), notes,
             main.parent / 'drug-memorization/data.js']:
    data = load(path)
    if isinstance(data, list):
        data = {'drugs': data}
    for kind in ['cards', 'lessons', 'comparisons', 'clocks', 'drugs', 'glossary']:
        for item in data.get(kind, []):
            refs = item.get('note_units', [])
            candidates = [u for ref in refs for u in note_units.get(ref, [])]
            index(kind, path, item.get('id', item.get('term')), item,
                  ['C02.02'] if kind == 'drugs' else candidates, parent=join(refs),
                  revision=data.get('edition', ''), decision=item.get('generic', item.get('term', '')))

pages = {Path('site') / t['englishHref'] / 'index.html': t['candidateUnits']
         for t in topics.values() if t['englishHref']}
pages[main.parent / 'cumulative-practice/index.html'] = []
for path in sorted(retake.glob('*.html')):
    pages[path] = guides[path.name]
for path, base in pages.items():
    soup = BeautifulSoup(read(path), 'html.parser')
    for i, block in enumerate(soup.select('h2,h3,tr,p,li,details > summary'), 1):
        tag = block if block.has_attr('id') else block.find_parent(id=True)
        anchor = tag['id'] if tag else ''
        candidates = base
        if path.parent.name == 'label-interchange' and re.fullmatch('unit[0-9]+', anchor):
            candidates = ['C04.04'] if int(anchor[4:]) <= 4 else ['C04.06']
        kind = {'tr': 'table', 'summary': 'prompt', 'h2': 'section', 'h3': 'section'}.get(block.name, 'paragraph')
        text = block.get_text(' ', strip=True)
        if text:
            index(kind, path, f'{block.name}@{i}', str(block), candidates, anchor=anchor, decision=text)
for path in sorted((v10 / 'drafts').glob('*.md')):
    for i, line in enumerate(read(path).splitlines(), 1):
        if line.strip():
            index('draftNote', path, str(i), line, [u for u in units if u in line], decision=line)

# A search lead is never evidence of legal equivalence or eligibility.
terms = {
    'C01.02': 'reciprocity|licensure exam', 'C01.03': 'continuing education|ce credit',
    'C01.04': 'intern', 'C01.05': 'technician|trainee', 'C01.06': 'delegation|staffing',
    'C01.07': 'discipline|impairment', 'C02.03': 'pseudoephedrine|ephedrine',
    'C03.02': 'prescription (elements|format|validity)', 'C03.03': 'legitimate purpose',
    'C04.01': 'refill', 'C04.02': 'partial fill|partial dispensing', 'C04.03': 'prescription transfer|transfer of prescription',
    'C04.04': 'container label|patient label|labeling|label requirements|label fields|prescription label',
    'C04.05': 'packaging|pppa|child.resistant', 'C04.06': 'substitution|interchange|biosimilar',
    'C05.01': 'dur|drug utilization review', 'C05.02': 'counseling', 'C05.03': 'vaccin[a-z]+|immunization',
    'C05.04': 'naloxone', 'C05.05': 'cdtm|collaborative drug', 'C06.01': 'mcsr|dea registration',
    'C06.02': 'form 222|csos', 'C06.04': 'inventory', 'C06.05': 'security', 'C06.06': 'theft|loss',
    'C06.07': 'disposal|reverse distribution', 'C06.08': 'pmp reporting', 'C07.02': 'mor|manager of record',
    'C07.03': 'inspection', 'C07.04': 'storage|operating hours', 'C07.05': 'central fill|automation',
    'C07.07': 'cqi|quality improvement', 'C08.01': '503a|503b', 'C08.02': '795|nonsterile',
    'C08.03': '797|sterile compounding', 'C08.04': 'hazardous drug[s]?|800', 'C08.05': '825|nuclear',
    'C08.08': 'outsourcing', 'C09.01': 'misbranding|adulteration', 'C09.02': 'dscsa|pdma',
    'C09.03': 'rems|recall', 'C09.04': 'hipaa|confidentiality|part 2'
}
patterns = {u: re.compile(r'\b(?:' + expr + r')\b', re.I) for u, expr in terms.items()}
matches = Counter(r['match'] for r in rows if r['match'])
for row in rows:
    row['searchLeads'] = join(u for u, pattern in patterns.items() if pattern.search(row['decision']))
    if not row['candidates'] and row['disposition'] == 'UNINSPECTED':
        row['disposition'] = 'HOLD_OWNER_REVIEW'
    row['matchCount'] = matches[row['match']]
assert all(x['recordId'] for x in rows)
coverage = []
for uid, unit in units.items():
    owned = {k for k, r in rules.items() if r['ownerUnit'] == uid}
    hits = {k for t in traces.values() for k in t[1].get('requirementIds', [])} & owned
    added = {k for t in operations.values() for k in t['requirementIds']} & owned
    candidates = Counter(r['kind'] for r in rows if uid in r['candidates'].split('|'))
    coverage.append(dict(unit=uid, title=unit['title'], requirements=len(owned),
                         holds=sum(rules[k]['legalStatus'] == 'HOLD' for k in owned),
                         speedTraceRefs=len(hits | added), noSpeedTrace=len(owned - hits - added),
                         **{k: candidates[k] for k in ['section', 'korean', 'table', 'recall', 'retake', 'speed']},
                         teaching='UNVERIFIED', assessment='NEEDS_DECISION_REVIEW', independent='PENDING',
                         publication='NOT_TESTED'))

parser = argparse.ArgumentParser()
parser.add_argument('--write', action='store_true')
args = parser.parse_args()
for name, records in [('inventory', rows), ('gaps', coverage), ('operations', review)]:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=list(records[0]), lineterminator='\n')
    writer.writeheader()
    writer.writerows(records)
    path = out / (name + '.csv')
    if args.write:
        path.write_text(buffer.getvalue(), encoding='utf8', newline='')
    elif read(path) != buffer.getvalue():
        raise SystemExit(f'Stale {path}')
print(Counter(x['kind'] for x in rows))
print('Distinct traced requirements', sum(x['speedTraceRefs'] for x in coverage))
print('Speed dispositions', Counter(t['status'] for _, t in traces.values()))
print('Operations', Counter(row['noteOnly'] for row in review), Counter(row['gate'] for row in review))
