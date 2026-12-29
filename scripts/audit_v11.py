"""Rebuild the MA V11 reference overlay from the repository root. No bank writes."""
import argparse
import csv
import hashlib
import io
import json
import re
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urldefrag

from bs4 import BeautifulSoup
from v11_adjudication import legal_dispositions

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
prior_stems = []
guides = defaultdict(list)
for session in sessions.values():
    guides[session['originalGuide'].split('#')[0]].append(session['owner'])


def index(kind, path, key, obj, candidates=(), *, parent='', decision='', refs=(),
          status='', disposition='UNINSPECTED', revision='', evidence='', anchor=''):
    if kind in {'speed', 'main', 'archivedMain', 'canonical', 'expansion', 'retake', 'cumulative', 'draft'}:
        stem = decision if kind == 'cumulative' else obj.get('stem') or obj.get('q')
        prior_stems.append((kind, key, revision, fingerprint(obj), stem))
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
# Preserve V10 status. Require exact hashes for scoped findings.
findings = load(out / 'hold-review.json')
for ref, finding in findings.items():
    assert fingerprint(rules[ref]) == finding['sha256']
    assert rules[ref]['legalStatus'] == 'HOLD' and finding['author'] == 'SOURCE_CHECKED'
    assert finding['independent'] == 'PENDING' and finding['examDate'] == 'HOLD'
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
    scoped = {'ma247-7-a': ('MA10-R-000646', 'MA10-R-000650') if suffix in ('01','02','06') else (),
              'ma247-11-b': ('MA10-R-000696',),
              'ma247-9-20-24-25': ('MA10-R-001021',),
              'ma247-20-a': ('MA10-R-001021', 'MA10-R-000926', 'MA10-R-000823') if suffix == '19' else ('MA10-R-001021',),
              'ma247-20-b': ('MA10-R-001021', 'MA10-R-000929', 'MA10-R-001062', 'MA10-R-001336', 'MA10-R-001069'),
              'ma247-16-b': ('MA10-R-000903', 'MA10-R-000908'),
              'ma247-9-11-12': ('MA10-R-000964',),
              'ma247-9-09-10': ('MA10-R-000961',)}.get(set_id, ())
    assert set(scoped) <= findings.keys()
    held = not refs or any(rules[k]['legalStatus'] == 'HOLD' and k not in scoped for k in refs)
    # No corresponding V10 ID for these two decisions. Keep the mapping gap explicit.
    if qid in ('ma247-16-c-17', 'ma247-16-c-18'):
        assert not refs and qid in load(out / 'units/C05.05.json')['sourceChecks']
        held = False
    note = ''
    if guide not in ('-', 'focused'):
        filename, prefix = {'INSPECT': ('inspection-quality', 'R3'), 'FAC': ('facility-lifecycle', 'R3'),
                            'QA': ('waiver-quality-master', 'V57'),
                            'COLD': ('cold-chain-equipment-master', 'V8')}[guide.split('-')[0]]
        note = f'{filename}.html#MA-RT-{prefix}-{guide}'
        assert 'id="' + note.split('#')[1] + '"' in read(retake / (filename + '.html'))
    elif guide == 'focused':
        note = 'catalog.json/studyNotes/' + set_id
    operations[qid] = dict(expected=expected, requirementIds=refs, note=note,
                           status={'A':'ANSWERABLE','M':'MISSING','P':'PARTIAL'}[quality],
                           gate='HOLD' if held else 'AUDIT_PENDING', reason=reason)
assert len(operations) == 580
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
                               citation=q['section'], sourceURL=bank['sources'][q.get('source', packet['source'])]['url'],
                               expected=trace['expected'],
                               ruleRefs=join(trace['requirementIds']), note=trace['note'],
                               noteOnly=trace['status'], gate=trace['gate'], reason=trace['reason']))
        refs = trace.get('requirementIds', [])
        owners = [rules[x]['ownerUnit'] for x in refs if x in rules]
        index('speed', catalog, qid, q, owners + candidates, parent=key,
              decision=q['target'], revision=packet['revision'], refs=refs, evidence=evidence,
              status=packet['status'], disposition=trace.get('status', 'UNINSPECTED'))
assert operations.keys() <= speed_ids
assert len(speed_ids) == 1080 and len(traces) == 500 and traces.keys() <= speed_ids

manual = {x['recordId']: x for x in csv.DictReader(io.StringIO(read(out / 'item-candidates.csv')))}
assert len(manual) == 848
validated = set()


def reviewed_candidate(obj):
    key = obj.get('id') or obj['question_id']
    assert fingerprint(obj) == manual[key]['sha256'], f'Recheck candidate {key}'
    validated.add(key)
    return [manual[key]['candidateUnit']]


# Mock D reuses V14 cases. v14_study.py and test_retake_mock.mjs check them, so they are not V11 inventory.
for path in sorted(p for p in retake.glob('*.json') if p.name != 'mock-d-data.json'):
    packet = load(path)
    by_id = {x['id']: x for x in packet.get('rules', [])}
    for field, kind in [('rules', 'legacyRule'), ('questions', 'retake'), ('cards', 'recall')]:
        for obj in packet.get(field, []):
            rule = by_id.get(obj.get('ruleId'), {})
            session = sessions.get(obj.get('session') or rule.get('session'))
            guide = obj.get('guide', rule.get('guide', ''))
            candidates = ([session['owner'], *session['related']] if session else
                          ['C04.04'] if path.name == 'content.json' else guides[guide.split('#')[0]])
            if guide.startswith('master-tables.html#'):
                legacy_id = guide.split('#')[1]
                candidates = [manual[legacy_id]['candidateUnit']]
                if field == 'rules' and path.name == 'diagnostic-data.json':
                    assert reviewed_candidate(obj) == candidates
            index(kind, path, obj['id'], obj, candidates, parent=obj.get('session', ''),
                  refs=[obj.get('ruleId')], anchor=guide, revision=obj.get('revision', packet.get('version', '')),
                  status=obj.get('status', packet.get('reviewStatus', '')),
                  disposition='REFERENCE_ONLY' if obj.get('status') == 'reference-only' else 'UNINSPECTED')

legacy = load(out / 'legacy-candidates.json')
assert {x for x in legacy if not x.startswith(('MA-', 'FED-'))} == ({x['section_id'] for x in load('data/study_guide/index.json')['sections']} |
                       {x['key'] for x in load(main / 'topic-inventory.json')['topic_counts']})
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
        owners = reviewed_candidate(q) if key in manual else legacy[q['topicKey']]
        index('main', path, key, q, owners,
              parent=join(membership[key] + ([f"set/{q['set']}"] if 'set' in q else [])),
              status='HOLD' if q.get('legalHold') else q.get('reviewStatus', ''), evidence=q.get('citation'))
assert len(seen) == 960 and seen == membership.keys()

history = main / 'bank-revisions.js'
for key, q in load(history)['snapshots'].items():
    assert key in seen and q['id'] == key
    index('archivedMain', history, key, q, parent=join(membership[key]),
          disposition='HISTORY_ONLY', status=q.get('reviewStatus'))

# Use real canonical guide links, not topic keywords, for these source candidates.
question_units = defaultdict(list)
rule_units = defaultdict(list)
live_guide = {s['section_id']: s for s in load('site/generated/study_guide.json')['sections']}
for path in sorted(Path('data/study_guide/sections').glob('*.json')):
    guide = load(path)
    key = guide['section_id']
    owners = legacy[key]
    if key in live_guide:
        assert guide['content_hash'] == live_guide[key]['content_hash']
    index('legacyGuide', path, key, guide, owners, refs=guide['rule_ids'],
          revision=guide['content_hash'], status=guide['verification_status'],
          evidence='site/generated/study_guide.json' if key in live_guide else '')
    for qid in guide['practice_question_ids']:
        question_units[qid].extend(owners)
    for rid in guide['rule_ids']:
        rule_units[rid].extend(owners)
    for field in ('worked_examples', 'retrieval_prompts', 'quick_review', 'comparison_tables',
                  'exceptions', 'common_traps', 'timing_deadlines', 'forms_records', 'role_duties'):
        for i, part in enumerate(guide[field]):
            for j, item in enumerate(part.get('rows', [part]) if isinstance(part, dict) else [part]):
                obj = item if isinstance(item, dict) else {'text': item}
                text = next((obj[k] for k in ('prompt', 'scenario', 'text', 'cells', 'title') if k in obj), '')
                index('guidePart', path, f'{key}/{field}/{i}/{j}', obj, owners, parent=key,
                      decision=str(text), refs=obj.get('rule_ids', []), revision=guide['content_hash'])
for path in sorted(Path('data/rules').glob('*.json')):
    rule = load(path)
    key = rule['rule_id']
    index('canonicalRule', path, key, rule, rule_units[key] or legacy[key], revision=rule['content_hash'],
          status=rule['status'], decision=rule['title'],
          evidence=join([a.get('section') for a in rule['authority']]))
delivered = {x['question_id']: x for x in load('site/generated/questions.json')['questions']}
assert set(delivered) == set(load('site/generated/preview_allowlist.json')['question_ids'])
verified = Path('site/verified-law')
holds = {q['question_id'] for q in load(verified / 'delivery-holds.json')['holds']}
collections = defaultdict(list)
for group in load(verified / 'sets.json')['sets']:
    for q in group['questions']:
        collections[q['question_id']].append(group['id'])
for path in sorted(Path('data/questions').glob('ma-q-*.json')):
    q = load(path)
    key = q['question_id']
    packet = delivered.get(key)
    if packet:
        assert all(packet[k] == v for k, v in q.items()), key
    candidates = question_units[key] or [u for rid in q['rule_ids'] for u in rule_units[rid]]
    if key in manual:
        candidates = reviewed_candidate(q)
    index('canonical', path, key, q, candidates, refs=q['rule_ids'], status=q['lifecycle_status'],
          revision=packet['question_content_hash'] if packet else '',
          evidence='site/generated/questions.json' if packet else '',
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
assert all(delivered[q['question_id']]['question_content_hash'] == q['question_content_hash']
           for q in load(verified / 'delivery-holds.json')['holds'])
for path in [Path('site/draft-practice/questions.json'), *sorted(Path('practice_expansion').rglob('questions.json'))]:
    packet = load(path)
    for q in packet['questions']:
        refs = [x['unit_id'] for x in q.get('note_evidence', [])]
        owners = (reviewed_candidate(q) if q.get('id') in manual else
                  [u for ref in refs for u in note_units.get(ref, [])])
        index('draft' if path.parts[0] == 'site' else 'expansion', path, q.get('question_id', q.get('id')), q,
              owners, parent=join(refs),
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

assert validated == manual.keys()
pages = {Path('site') / t['englishHref'] / 'index.html': t['candidateUnits']
         for t in topics.values() if t['englishHref']}
# Chapter 28 reuses the 270 original HTML exercises and adds three levels.
# Use source locations as locators only. Do not assign new bank or learner IDs.
def exercise(path, slug, level, i, payload, stem, citation=''):
    index('cumulative', path, f'{slug}/{level}/{i}', payload, topics[slug]['candidateUnits'],
          parent=slug, decision=stem, evidence=citation,
          anchor='quiz' if level == 'original' else '')
    rows[-1]['optionIds'] = 'A|B|C|D'


for path in sorted(main.parent.glob('*reviewed*.js')):
    content = read(path)
    literal = content.split('= {}), ', 1)[1] if '= {}), ' in content else content.split(' = ', 1)[1]
    groups = json.JSONDecoder().raw_decode(literal)[0]
    for slug, levels in groups.items():
        if isinstance(levels, list):
            levels = {'supplemental': levels}
        for level, questions in levels.items():
            for i, q in enumerate(questions, 1):
                assert len(q['choices']) == len(q['explanations']) == 4 and q['answer'] in 'ABCD'
                exercise(path, slug, level, i, q, q['question'], q['citation'])
path = main.parent / 'practice-review.js'
literal = read(path).split('const manuallyAuthored = [', 1)[1].split('\n  ];', 1)[0]
for i, block in enumerate(literal.split('question: ')[1:], 1):
    exercise(path, 'nonsterile-compounding', 'supplemental', i, block, block.splitlines()[0])
pages[main.parent / 'cumulative-practice/index.html'] = []
for path in sorted(p for p in retake.glob('*.html') if p.name != 'mock-d.html'):
    pages[path] = guides[path.name]
for path, base in pages.items():
    soup = BeautifulSoup(read(path), 'html.parser')
    for i, question in enumerate(soup.select('section.quiz > details'), 1):
        if path.parent.parent == main.parent:
            assert len(question.select('.answer ol.answers > li')) == 4
            assert re.search(r'Correct(?:\s+answer)?:\s*[A-D]\b', question.select_one('.answer p strong').text, re.I)
            exercise(path, path.parent.name, 'original', i, str(question), question.summary.text)
    for i, block in enumerate(soup.select('h2,h3,tr,p,li,details > summary'), 1):
        tag = block if block.has_attr('id') else block.find_parent(id=True)
        anchor = tag['id'] if tag else ''
        candidates = base
        if path.parent.name == 'label-interchange' and re.fullmatch('unit[0-9]+', anchor):
            candidates = ['C04.04'] if int(anchor[4:]) <= 4 else ['C04.06']
        if anchor in manual:
            candidates = [manual[anchor]['candidateUnit']]
        kind = {'tr': 'table', 'summary': 'prompt', 'h2': 'section', 'h3': 'section'}.get(block.name, 'paragraph')
        text = block.get_text(' ', strip=True)
        if text:
            index(kind, path, f'{block.name}@{i}', str(block), candidates, anchor=anchor, decision=text)
locators = [row['recordId'] for row in rows if row['kind'] == 'cumulative']
assert len(locators) == len(set(locators)) == 1080
assert Counter(x.split('/')[1] for x in locators) == dict(original=270, supplemental=270, moderate=270, hard=270)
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
assert all(x['candidates'] for x in rows if x['kind'] in ('main', 'retake', 'recall', 'speed', 'expansion', 'canonical'))
# Explicit links, never legal release or evidence of mastery.
lessons = load(out / 'units/C07.json')
for path in sorted((out / 'units').glob('C??.??.json')):
    assert path.stem not in lessons
    lessons[path.stem] = load(path)
assert lessons.keys() == units.keys()
notes_by_rule = defaultdict(list)
originals_by_rule = defaultdict(list)
speed_by_rule = defaultdict(list)
for question_id, trace in [(k, v[1]) for k, v in traces.items()] + list(operations.items()):
    for rid in trace.get('requirementIds', []):
        assert rid in rules
        speed_by_rule[rid].append(question_id)


def rule_id(value):
    return value if isinstance(value, str) else f'MA10-R-{value:06d}'


anchors = []
originals = []
case_ids = set()
for uid in units:
    lesson = lessons[uid]
    parts = {s['anchor']: s for s in lesson['sections']}
    assert len(parts) == len(lesson['sections'])
    for anchor, section in parts.items():
        target = f'learn/{uid}.html#{anchor}'
        refs = [rule_id(r) for r in section.get('refs', [])]
        for rid in refs:
            assert rid in rules
            notes_by_rule[rid].append(target)
        recall = [c[0] for c in section.get('recall', [])]
        anchors.append(dict(unit=uid, target=target, sha256=fingerprint(section),
                            ruleRefs=join(refs), citation=section['citation'],
                            legacyCards=join(section.get('cards', []) + [section.get('card')]),
                            addedRecall=join(recall), mapping='LINKED' if refs else 'REVIEW_MAPPING'))
    for case in lesson['cases']:
        key = case['id']
        assert key not in case_ids and key not in speed_ids and case['status'] == 'AUDIT_PENDING'
        case_ids.add(key)
        rid = rule_id(case['rule'])
        section = parts[case['anchor']]
        assert rid in [rule_id(r) for r in section['refs']]
        assert rules[rid]['legalStatus'] == 'SOURCE_CHECKED' or rid in findings
        originals_by_rule[rid].append(key)
        originals.append(dict(unit=uid, questionId=key, revision=case['revision'],
                              sha256=fingerprint(case), noteHash=fingerprint(section),
                              target=f"learn/{uid}.html#{case['anchor']}", ruleRef=rid,
                              ruleHash=fingerprint(rules[rid]), family=case.get('family', ''),
                              scope=findings.get(rid, {}).get('scope', ''),
                              status=case['status'], scoring='EXCLUDED', mock='EXCLUDED'))
dispositions = legal_dispositions(out, load, rules, findings)
facility_examples = load(out/'reviews/facility-examples.json')
assert facility_examples['status'] == 'STUDY_PREVIEW_ONLY'
assert facility_examples['scoring'] == facility_examples['mock'] == 'EXCLUDED'
assert facility_examples['examDate'] == 'HOLD'
for case in facility_examples['items']:
    key = case['requirementId']
    row = dispositions[key]
    assert row['currentLegalStatus'] == 'INDEPENDENT_KEEP' and row['evidenceEditor'] == 'KEEP'
    proof = next(i for i in load(out/'reviews'/row['evidenceFile'])['items'] if i['id'] == key)
    assert case['evidenceHash'] == hashlib.sha256(json.dumps(proof, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    assert set(case['sources'].values()) <= set(proof['sources'])
    location = next(i for i in anchors if i['target'] == case['target'])
    assert location['sha256'] == case['sourceHash']
    if case['target'] not in notes_by_rule[key]:
        notes_by_rule[key].append(case['target'])
matrix = []
for rid, rule in sorted(rules.items()):
    scope = findings.get(rid, {}).get('scope', '')
    linked = notes_by_rule[rid]
    speed = sorted(speed_by_rule[rid])
    drafts = originals_by_rule[rid]
    action = ('REVIEW_SCOPED_HOLD' if scope else 'RESOLVE_HOLD' if rule['legalStatus'] == 'HOLD'
              else 'WRITE_NOTE' if not linked else 'CHECK_OTHER_BANKS' if not speed and not drafts
              else 'REVIEW_ANSWERABILITY')
    if rid in dispositions:
        action = {'INDEPENDENT_KEEP': 'VERIFY_TEACHING_AND_EXAM_DATE',
                  'REVISE': 'REVISE_AND_REAUDIT'}.get(dispositions[rid]['currentLegalStatus'], action)
    matrix.append(dict(requirementId=rid, ownerUnit=rule['ownerUnit'], legalStatus=rule['legalStatus'],
                       scopedFinding=scope, noteTargets=join(linked), speedRefs=join(speed),
                       originalRefs=join(drafts), nextAction=action))
print('Rule triage', Counter(row['nextAction'] for row in matrix))
print('Sections', len(anchors), 'originals', len(originals), 'new recall',
      sum(len(s.get('recall', [])) for u in lessons.values() for s in u['sections']))

# Lexical neighbors help find prior exposure. Neither a low score nor an absent
# match establishes a new semantic family. Keep frozen forms out of public output.
def words(stem):
    return set(re.findall(r"[a-z0-9]+", stem.casefold()))


def neighbors():
    pool = prior_stems.copy()
    drafts = {c['id']: c for u in lessons.values() for c in u['cases']}
    assert len(drafts) == len(originals)
    for draft in originals:
        case = drafts[draft['questionId']]
        pool.append(('v11', case['id'], case['revision'], draft['sha256'], case['stem']))
    grouped = defaultdict(list)
    for kind, key, revision, digest, stem in pool:
        assert isinstance(stem, str) and stem.strip(), (kind, key)
        grouped[kind].append((key, revision, digest, words(stem)))
    print('Draft comparisons against', {k: len(g) for k, g in grouped.items()})
    edges = []
    for draft in originals:
        case = drafts[draft['questionId']]
        query = words(case['stem'])
        for kind, candidates in sorted(grouped.items()):
            best = None
            for key, revision, digest, tokens in candidates:
                if kind == 'v11' and key == case['id']:
                    continue
                common = len(query & tokens)
                total = len(query) + len(tokens) - common
                if best is None or common * best[1] > total * best[0]:
                    best = common, total, key, revision, digest
            common, total, key, revision, digest = best
            edges.append(dict(questionId=case['id'], sha256=draft['sha256'], bank=kind,
                              closestId=key, closestRevision=revision, closestHash=digest,
                              sharedTokens=common, unionTokens=total,
                              jaccard=f'{common / total:.4f}', familyReview='PENDING'))
    return edges


overlap = neighbors()
current = {case['questionId']: case for case in originals}
for key, record in load(out / 'case-history.json').items():
    previous = record['previous']
    assert previous['id'] == key and previous['revision'] != current[key]['revision']
    assert record['revision'] == current[key]['revision']
    assert record['comparison'] and all(
        edge['questionId'] == key and edge['sha256'] == fingerprint(previous)
        for edge in record['comparison'])
    assert current[key]['mock'] == current[key]['scoring'] == 'EXCLUDED'

# Verify actual rendered placements, including the separately scored label route.
placement = defaultdict(list)
embedded = {}
for uid in units:
    page = Path(f'site/learn/{uid}.html')
    doc = BeautifulSoup(read(page), 'html.parser')
    metadata = json.loads(doc.select_one('#unit-map').string)
    parts = {s['anchor']: s for s in lessons[uid]['sections']}

    def attach(kind, key, anchor, revision, mode):
        section = parts[anchor]
        assert doc.find(id=anchor) and section['title'] == doc.find(id=anchor).select_one('.rule-text h3').get_text()
        placement[kind, key].append((uid, f'learn/{uid}.html#{anchor}', revision, mode))

    for key, (anchor, owner, rev) in metadata.get('routes', {}).items():
        assert parts[anchor]['owner'] == owner
        attach('retake', key, anchor, rev, 'EXISTING_LABEL_QUIZ')
    for card in metadata.get('additions', []):
        assert card['id'] not in embedded
        embedded[card['id']] = card
    for key, rev, anchor in metadata['deck']:
        attach('addedRecall' if key in embedded else 'recall', key, anchor, rev, 'SELF_RATING')
    for article in doc.select('#quiz article[id], #cases article[id]'):
        key = article['id']
        anchor = article.select_one('details a')['href'].removeprefix('#')
        if key in current:
            expected = current[key]
            assert expected['target'] == f'learn/{uid}.html#{anchor}'
            attach('original', key, anchor, expected['revision'], 'UNSCORED')
        else:
            assert key in speed_ids
            assert key not in operations or operations[key]['gate'] == 'AUDIT_PENDING'
            attach('speed', key, anchor, packets[key.rsplit('-', 1)[0]]['revision'], 'UNSCORED')

delivery = []


def record(kind, key, rev, digest, status, candidates='', disposition=''):
    entries = placement.pop((kind, key), [])
    if kind in ('original', 'addedRecall'):
        assert len(entries) == 1
    if kind == 'speed':
        assert len(entries) <= 1
    for uid, target, bound, mode in entries or [('', '', rev, 'NOT_IN_READER')]:
        assert rev == bound, (key, rev, bound)
        assert kind != 'recall' or not target or status == 'study'
        delivery.append(dict(kind=kind, recordId=key, revision=rev, sha256=digest,
                             sourceStatus=status, candidateUnits=candidates, readerUnit=uid,
                             noteTarget=target, mode=mode, originalNoteReview=disposition,
                             newMockEligibility='EXCLUDED'))


for row in rows:
    kind, key = row['kind'], row['recordId']
    if kind in ('recall', 'speed', 'retake'):
        record(kind, key, row['revision'], row['sha256'], row['sourceStatus'],
               row['candidates'], row['disposition'] if kind == 'speed' else '')
for key, card in embedded.items():
    record('addedRecall', key, card['revision'], fingerprint(card), card['status'])
for key, case in current.items():
    record('original', key, case['revision'], case['sha256'], case['status'])
assert not placement, placement
print('Reader placements', Counter(x['kind'] for x in delivery if x['noteTarget']))

coverage = []
for uid, unit in units.items():
    owned = {k for k, r in rules.items() if r['ownerUnit'] == uid}
    hits = {k for t in traces.values() for k in t[1].get('requirementIds', [])} & owned
    added = {k for t in operations.values() for k in t['requirementIds']} & owned
    candidates = Counter(r['kind'] for r in rows if uid in r['candidates'].split('|'))
    coverage.append(dict(unit=uid, title=unit['title'], requirements=len(owned),
                         holds=sum(rules[k]['legalStatus'] == 'HOLD' for k in owned),
                         speedTraceRefs=len(hits | added), noSpeedTrace=len(owned - hits - added),
                         **{k: candidates[k] for k in ['section', 'korean', 'table', 'recall', 'retake', 'speed', 'main', 'expansion', 'canonical', 'cumulative']},
                         teaching='UNVERIFIED', assessment='NEEDS_DECISION_REVIEW', independent='PENDING',
                         publication='NOT_TESTED'))

# Triage only. A matching section can include unrelated paragraphs or exceptions.
by_url = defaultdict(list)
for rule in rules.values():
    by_url[urldefrag(rule.get('sourceURL') or '')[0]].append(rule)


def sections(citation):
    return set(re.findall(r'(?<![\d.])\d{1,3}\.\d{2,3}\b', citation))


pending = []
for packet in bank['sets']:
    for q in packet['questions']:
        if q['id'] in operations or q['id'] in traces:
            continue
        source = q.get('source', packet['source'])
        url = urldefrag(bank['sources'][source]['url'])[0]
        pool = by_url[url]
        hits = [rule for rule in pool if sections(q['section']) & sections(rule['exactCitation'])]
        pending.append(dict(questionId=q['id'], revision=packet['revision'], sha256=fingerprint(q),
                            source=source, url=url, section=q['section'], target=q['target'],
                            sameUrlRules=len(pool), sectionCandidates=join(x['requirementId'] for x in hits),
                            heldCandidates=join(x['requirementId'] for x in hits if x['legalStatus'] == 'HOLD'),
                            route='SECTION_LEAD' if hits else 'URL_ONLY' if pool else 'NO_URL_MATCH',
                            disposition='UNINSPECTED'))
assert len(pending) + len(operations) + len(traces) == len(speed_ids)
print('Pending', Counter(x['route'] for x in pending))

parser = argparse.ArgumentParser()
parser.add_argument('--write', action='store_true')
args = parser.parse_args()
for name, records in [('inventory', rows), ('gaps', coverage), ('operations', review), ('pending', pending),
                      ('lesson-map', anchors), ('original-cases', originals), ('rule-matrix', matrix),
                      ('legal-dispositions', list(dispositions.values())),
                      ('draft-neighbors', overlap), ('delivery', delivery)]:
    buffer = io.StringIO()
    fields = (['questionId', 'revision', 'sha256', 'source', 'url', 'section', 'target',
               'sameUrlRules', 'sectionCandidates', 'heldCandidates', 'route', 'disposition']
              if name == 'pending' else list(records[0]))
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator='\n')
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
