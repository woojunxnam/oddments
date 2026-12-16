"""Compile free-response rounds from author-reviewed sections, never held rules."""
import csv
import hashlib
from html import escape
import json
from pathlib import Path
from v11_focus import select_focus
from v11_boundaries import build_boundaries


def worked_examples(load):
    """Attach separately versioned teaching to the exact existing reader section."""
    packet = load('docs/retake-v11/reviews/decisions-focus.json')
    assert packet['scoring'] == packet['mock'] == 'EXCLUDED' and packet['examDate'] == 'HOLD'
    examples = {}
    for row in packet['lessons']:
        key = row['unit'], row['anchor']
        assert key not in examples
        cases = [i for i in packet['items'] if (i['unit'], i['anchor']) == key]
        assert sorted(int(i['requirementId'][-6:]) for i in cases) == sorted(row['refs'])
        assert all(i['sourceHash'] == row['sourceHash'] for i in cases)
        rows = ''.join(f'<tr><th scope="row">{escape(k)}</th><td>{escape(v)}</td></tr>'
                       for k, v in row['rows'])
        links = []
        for title, url in row['sources'].items():
            assert url.startswith(('https://www.mass.gov/', 'https://www.ecfr.gov/', 'https://malegislature.gov/'))
            links.append(f'<a href="{escape(url)}">{escape(title)}</a>')
        revision = hashlib.sha256(json.dumps(row, sort_keys=True).encode()).hexdigest()[:16]
        examples[key] = f'''<aside class="worked-decision" data-example="{revision}">
<h3>{escape(row['heading'])}</h3><p><strong>{escape(row['principle'])}</strong></p>
<p>{escape(row['example'])}</p><table aria-label="{escape(row['heading'])}"><tbody>{rows}</tbody></table>
<details><summary>{escape(row['probe'])}</summary><p>{escape(row['response'])}</p></details>
<small>Study Preview · {row["unit"]} · {packet["checked"]} · {" · ".join(links)}</small>
<div data-section-practice="{escape(row['anchor'])}" hidden></div></aside>'''
    facilities = load('docs/retake-v11/reviews/facility-examples.json')
    assert facilities['mock'] == facilities['scoring'] == 'EXCLUDED'
    for row in facilities['items']:
        page, anchor = row['target'].split('#')
        key = Path(page).stem, anchor
        assert key not in examples
        body = ''.join(f'<p>{escape(p)}</p>' for p in row['body'])
        links = ' · '.join(f'<a href="{escape(url)}">{escape(label)}</a>'
                           for label, url in row['sources'].items())
        examples[key] = f'''<aside class="worked-decision" data-facility="{row["requirementId"]}">
<h3>{escape(row["heading"])}</h3>{body}
<details><summary>{escape(row["case"])}</summary><p>{escape(row["answer"])}</p></details>
<small>Study Preview · {facilities["checked"]} · {links}</small></aside>'''
    return examples


def build_drills(load, emit):
    root = Path('docs/retake-v11')
    units = load(root/'units/C07.json')
    units.update({p.stem: load(p) for p in sorted((root/'units').glob('C??.??.json'))})
    build_boundaries(root, load, emit, units)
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
    contrasts = load(root/'reviews/decision-contrasts.json')
    assert contrasts.keys() == units.keys()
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
            comparison = contrasts[uid] if contrasts[uid]['anchor'] == anchor else None
            focus = select_focus(s, comparison)
            assert focus != s['memory'] and (focus in s['intro'] or focus in s['detail'])
            packet[uid][anchor] = dict(hash=row['sha256'], title=s['title'], cite=s['citation'],
                                      focus=focus, context=s['intro'] if focus in s['intro'] else s['detail'],
                                      items=[])
            if comparison:
                assert comparison['sourceHash'] == row['sha256'] and comparison['citation'] == s['citation']
                add(uid, anchor, 'V11-CONTRAST-'+uid, comparison['q'], comparison['a'], 'What changes?')
            for key, q, a in s.get('recall', []):
                add(uid, anchor, key, q, a, 'Recall')
    assert sum(i['kind'] == 'What changes?' for topics in packet.values()
               for topic in topics.values() for i in topic['items']) == len(units)
    for item in proposals['items']:
        add(item['unit'], item['anchor'], item['id'], item['q'], item['a'], 'Case')
    for filename, kind in [('decision-traps.json', 'Find the trap'),
                           ('decision-applications.json', 'Practice decisions'),
                           ('decisions-focus.json', 'Practice decisions')]:
        traps = load(root/'reviews'/filename)
        assert traps['mock'] == traps['scoring'] == 'EXCLUDED' and traps['status'] == 'AUDIT_PENDING'
        for case in traps['items']:
            uid, anchor = case['unit'], case['anchor']
            topic = packet[uid][anchor]
            expected = case['sourceHash']
            if case.get('requirementId') == 'MA10-R-000157':
                # Freeze the independently reviewed decision and bind the revised licensing paragraph separately.
                link = load(root/'reviews/decision-rebinding.json')
                assert link['priorCaseHash'] == digest(case) and digest(link['oldSection']) == expected
                assert link['examDate'] == 'HOLD' and link['scoring'] == link['mock'] == 'EXCLUDED'
                updated = next(s for s in units[uid]['sections'] if s['anchor'] == anchor)
                assert dict(link['oldSection'], intro=updated['intro']) == updated
                reviewed, = [q for q in load(root/'reviews/applied-specialty-fix.json')['items']
                             if q['unit'] == uid and q['anchor'] == anchor]
                expected = link['newSectionHash']
                assert expected == reviewed['lessonHash']
            assert (topic['hash'], topic['cite']) == (expected, case['citation'])
            key = f'V11-TRAP-{uid}-{anchor}'
            if kind == 'Practice decisions':
                ref = case['requirementId']
                assert ref in checked and ref in evidence[f'learn/{uid}.html#{anchor}']['ruleRefs'].split('|')
                key = 'V11-APPLY-'+ref
            add(uid, anchor, key, case['q'], case['a'], kind)
            item = topic['items'][-1]
            extra = {k: case[k] for k in ('yes','no','why','follow','answer','url')}
            assert all(extra.values()) and extra['yes'] != extra['no']
            assert extra['url'].startswith(('https://www.ecfr.gov/', 'https://malegislature.gov/', 'https://www.mass.gov/'))
            item.update(extra, revision=digest(case)[:16])
    for filename, prefix, kind in (
        ('decision-numbers.json', 'NUM', 'Numbers & deadlines'),
        ('decision-jurisdiction.json', 'LAW', 'MA vs Federal'),
    ):
        collection = load(root/'reviews'/filename)
        assert collection['mock'] == collection['scoring'] == 'EXCLUDED' and collection['status'] == 'AUDIT_PENDING'
        for case in collection['items']:
            uid, anchor = case['unit'], case['anchor']
            topic = packet[uid][anchor]
            expected = case['sourceHash']
            if case.get('requirementId') == 'MA10-R-000157':
                # Freeze the independently reviewed decision and bind the revised licensing paragraph separately.
                link = load(root/'reviews/decision-rebinding.json')
                assert link['priorCaseHash'] == digest(case) and digest(link['oldSection']) == expected
                assert link['examDate'] == 'HOLD' and link['scoring'] == link['mock'] == 'EXCLUDED'
                updated = next(s for s in units[uid]['sections'] if s['anchor'] == anchor)
                assert dict(link['oldSection'], intro=updated['intro']) == updated
                reviewed, = [q for q in load(root/'reviews/applied-specialty-fix.json')['items']
                             if q['unit'] == uid and q['anchor'] == anchor]
                expected = link['newSectionHash']
                assert expected == reviewed['lessonHash']
            assert (topic['hash'], topic['cite']) == (expected, case['citation'])
            if 'related' in case:
                assert packet[uid][case['related']]['hash'] == case['relatedHash']
            assert len(case['compare']) == 2 and all(len(pair) == 2 and all(pair) for pair in case['compare'])
            assert case['sources'] and all(url.startswith(('https://www.ecfr.gov/', 'https://malegislature.gov/',
                                                           'https://www.mass.gov/', 'https://uscode.house.gov/')) for url in case['sources'].values())
            add(uid, anchor, f'V11-{prefix}-{uid}-{anchor}', case['q'], case['a'], kind)
            topic['items'][-1].update(compare=case['compare'], sources=case['sources'],
                                      related=case.get('related'), revision=digest(case)[:16])
            if prefix == 'LAW':
                assert [pair[0] for pair in case['compare']] == ['Federal', 'Massachusetts']
                assert any('mass.gov/' in url or 'malegislature.gov/' in url for url in case['sources'].values())
                assert any('ecfr.gov/' in url or 'uscode.house.gov/' in url for url in case['sources'].values())
                assert case['follow'].strip() and case['answer'].strip()
                topic['items'][-1].update(follow=case['follow'], answer=case['answer'])
    assert len(packet) == 60 and all(any(s['items'] for s in x.values()) for x in packet.values())
    emit('site/assets/decision-drills.json', json.dumps(packet, ensure_ascii=False, indent=2)+'\n')
    return packet
