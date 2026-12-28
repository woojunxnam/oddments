"""Render the MA Learn scope notes and reproduce the author audit without releasing held rules."""
import argparse
import csv
from collections import Counter, defaultdict
from hashlib import sha256
from html import escape
import io
import json
from pathlib import Path

ROOT = Path('docs/retake-v13')
V11 = ROOT.parent / 'retake-v11'
V10 = ROOT.parent / 'retake-v10'
OLD = 'https://nabp.pharmacy/programs/examinations/mpje/competency-statements/'
NEW = 'https://nabp.pharmacy/wp-content/uploads/MPJE-Content-Outline.pdf'
BOARD = 'https://www.mass.gov/doc/multistate-pharmacy-jurisprudence-examination-mpje-review-information/download'
AFTER = """1A 1B1 1B2 1B3 1B4 1C 1D 1E 1F
2A1 2A2 2A3 2B1 2B2 2B3 2B4 2B5 2B6 2B7 2B8 2B9 2C
3A1 3A2 3B1 3B2 3B3 3B4 3B5 3B6 3C 4A 4B 4C 4D""".split()

# Extra authorities for comparisons whose limits turn on a second source.
CH94 = 'https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94C/Section'
WHOLESALE = ['https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112/Section36B',
             'https://www.mass.gov/lists/verifications-renovations-and-other-information']
NONSTERILE = 'https://www.mass.gov/doc/2023-07-non-sterile-compounding-pdf/download'
OTHER = {
    '0807': ['https://www.mass.gov/doc/2026-02-ratios-supervision-and-dedicated-training-personnel/download','0853'],
    '1101': ['0853'], '1480': ['0853',CH94+'20','https://www.ecfr.gov/current/title-21/section-1306.21'],
    '0673': [*WHOLESALE, CH94+'7'], '2165': ['1437'],
    **{k: [NONSTERILE] for k in ('0867','0878','1890','1892','1933','1934','1939')},
    '2350': ['https://www.mass.gov/medication-administration-in-massachusetts-rest-homes-mam-rh',
             'https://www.mass.gov/how-to/request-a-drug-administration-waiver'],
    '0853': ['1445', '1480'], '1445': ['0853', '1029', '1480'],
    '1521': ['1445', '0853'], '1523': ['1445'], '0779': ['1029'],
    '1213': [CH94+'19F', 'https://www.mass.gov/doc/pharmacist-prescribing-of-certain-medications/download'],
    '1342': [CH94+'24A', '1029'],
    '0923': ['1335'], '1975': [CH94+'13'], '1029': ['1183'], '1183': ['1029'],
    '0930': ['1335', 'https://www.mass.gov/doc/2026-03-action-level-environmental-monitoring-results/download'],
    '1335': ['0923'], '1006': ['https://www.mass.gov/doc/2026-01-loss-or-theft-of-controlled-substances-pdf/download'],
    '1944': ['https://www.ecfr.gov/current/title-21/section-1306.05', 'https://www.ecfr.gov/current/title-21/part-1311'],
    '0646': [*WHOLESALE,'1029'], '0648': WHOLESALE,
    '0657': ['1029', CH94+'15', 'https://www.mass.gov/doc/2026-01-loss-or-theft-of-controlled-substances-pdf/download'],
    '1437': ['https://www.govinfo.gov/content/pkg/FR-2026-12-02/pdf/2026-24421.pdf'],
}


def data(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f, delimiter='|' if path.suffix == '.psv' else ','))


def indexed(path, key):
    records = rows(path)
    result = {row[key]: row for row in records}
    assert len(records) == len(result)
    return result


def target(token):
    if token.startswith('@'):
        return '#case-' + token[1:]
    unit, anchor = token.split('/')
    return f'learn/C{unit}.html#{anchor}'


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def audit_data():
    curriculum = data(V10 / 'curriculum.json')
    families = {s['id']: s for s in curriculum['sourceFamilies']}
    original = {r['requirementId']: r for path in sorted((V10 / 'census').glob('*.json'))
                for r in data(path).get('requirements', [])}
    matrix = indexed(V11 / 'rule-matrix.csv', 'requirementId')
    reviews = indexed(V11 / 'legal-dispositions.csv', 'requirementId')
    held = {key: r for key, r in reviews.items() if r['currentLegalStatus'] in ('HOLD', 'REVISE')}
    lessons = indexed(V11 / 'lesson-map.csv', 'target')
    practice = indexed(V11 / 'lesson-practice.csv', 'target')
    assert original.keys() == matrix.keys() and len(matrix) == 2378
    assert practice.keys() == lessons.keys() and len(lessons) == 740
    assert len(reviews) == 363 and len(held) == 88
    decisions = rows(ROOT / 'decisions.psv')
    issues = {}
    for row in decisions:
        for n in row['ids'].split():
            key = 'MA10-R-00' + n
            assert key not in issues and key in held
            uid = held[key]['ownerUnit']
            ref = f'learn/{uid}.html#{row["anchor"]}'
            assert ref in lessons and row['limit'] and row['finding']
            issues[key] = dict(row, ref=ref)
    assert issues.keys() == held.keys()
    return families, original, matrix, reviews, held, lessons, practice, decisions, issues


def render():
    families, original, _, _, held, lessons, _, decisions, issues = audit_data()
    cases = (ROOT / 'cases.html').read_text(encoding='utf8')
    check = rows(ROOT / 'outline.psv')
    board = rows(ROOT / 'board.psv')
    titles = {}
    for row in check + board:
        for token in row['targets'].split():
            ref = target(token)
            if ref.startswith('#'):
                assert f'id="{ref[1:]}"' in cases
                continue
            if ref not in titles:
                uid = lessons[ref]['unit']
                folder = V11 / 'units'
                single = folder / (uid+'.json')
                unit = data(single) if single.exists() else data(folder / 'C07.json')[uid]
                titles[ref] = next(s['title'] for s in unit['sections'] if s['anchor'] == ref.split('#')[1])

    from bs4 import BeautifulSoup
    case_numbers = {'#' + tag['id']: n for n,tag in enumerate(BeautifulSoup(cases,'html.parser').select('details[id]'),1)}

    def links(r):
        result = []
        for token in r['targets'].split():
            ref = target(token)
            if ref.startswith('#'):
                result.append(f'Extra case {case_numbers[ref]} above')
            else:
                result.append(f'<a href="{ref}">{escape(titles[ref])}</a>')
        return ' · '.join(result)

    for ref,n in case_numbers.items():
        cases = cases.replace(f'id="{ref[1:]}">\n<summary>', f'id="{ref[1:]}">\n<summary>{n}. ')
    blocks = [f"""<div class="scope-review">
<details><summary>{len(case_numbers)} extra cases · Prescribing, OTC labels and compounding</summary>
<p>Study Preview · December 23, 2026. These examples explain specific decisions. Verify changes for your exam date.</p>
{cases}</details>
<details><summary>What does my exam cover? · Find the exact lessons</summary>
<p>Use the date you take the Massachusetts MPJE. Before March 1, 2027 use the <a href="{OLD}">competency numbers</a>. From March 1, 2027 use the <a href="{NEW}">new MPJE outline</a>. The codes below show both. The links are study examples. A topic match does not mean every exception has been checked.</p>"""]
    for area, title in enumerate(['Staff and licenses', 'Pharmacy practice', 'Dispensing', 'Operations'], 1):
        blocks.append(f'<details><summary>{area} · {title} · Before March 1, 2027</summary>')
        for r in check:
            if r['before'].startswith(str(area)+'.'):
                blocks.append(f'<p><strong>{r["before"]} · {escape(r["task"])}</strong><br>{links(r)}<br>{escape(r["limit"])}</p>')
        blocks.append('</details>')
    for area, title in enumerate(['Practice and standards', 'Medication use', 'Legal duties', 'Operations'], 1):
        blocks.append(f'<details><summary>{area} · {title} · From March 1, 2027</summary>')
        for code in AFTER:
            if code.startswith(str(area)):
                related = [r for r in check if code in r['after'].split()]
                blocks.append(f'<p><strong>{code}</strong> · '+ '<br>'.join(escape(r['task'])+'<br>'+links(r)+'<br>'+escape(r['limit']) for r in related)+'</p>')
        blocks.append('</details>')
    blocks.append(f'<details><summary>Massachusetts Board reading list · What still needs checking?</summary><p>These groups follow the <a href="{BOARD}">November 2026 reading list</a>. Use the latest effective text for your exam.</p>')
    for r in board:
        family = families[r['id']]
        blocks.append(f'<p><strong>{escape(family["title"])}</strong><br>{links(r)}<br>{escape(r["limit"])}</p>')
    outcomes = indexed(ROOT / 'review-outcomes.csv', 'id')
    assert outcomes.keys() == held.keys()
    checked = {key for key, row in outcomes.items() if row['scopedText'] == 'INDEPENDENT_KEEP'
               and row['reviewedHash'] == digest(issues[key])}
    second = data(ROOT.parent / 'retake-v14' / 'hold-review.json')
    again = second['answers']
    assert again.keys() == held.keys()
    status = {'RESOLVED': 'Answer found', 'PARTLY': 'Partly answered', 'OPEN': 'Still open'}
    totals = Counter(r['outcome'] for r in again.values())
    blocks.append('</details></details><details><summary>88 legal questions · What can I rely on?</summary>'
                  f'<p>Independent reviewers checked {len(checked)} limited explanations against the cited sources. '
                  'Read the first paragraph for what the source supports. <strong>HOLD</strong> marks what still needs confirmation before applying it to a case. '
                  'Related questions appear together. The numbers at the end identify the review records.</p>'
                  f'<p><strong>Checked again {second["checked"]}</strong> · An AI search of official texts found an answer for {totals["RESOLVED"]}, '
                  f'part of an answer for {totals["PARTLY"]}, and no answer for {totals["OPEN"]}. This is not legal approval, so the HOLD line stays.</p>')
    def second_look(group):
        seen, result = set(), []
        for k in group:
            a = again[k]
            if a['answer'] in seen:
                continue
            seen.add(a['answer'])
            refs = ' · '.join(f'<a href="{escape(e["url"])}">{escape(e["locator"])}</a>' for e in a['evidence'])
            still = f' <em>Still open:</em> {escape(a["stillOpen"])}' if a['stillOpen'] else ''
            result.append(f'<p><strong>{status[a["outcome"]]}</strong> · {escape(a["answer"])}{still}<br><small>{refs}</small></p>')
        return ''.join(result)

    chapters = ['Licenses and staff', 'Drug classes and restricted sales', 'Prescriptions', 'Dispensing',
                'Patient care', 'Registration, distribution and records', 'Facilities', 'Compounding', 'Product safety']
    for i, name in enumerate(chapters, 1):
        keys = {k for k in held if held[k]['ownerUnit'].startswith(f'C{i:02}.')}
        blocks.append(f'<details><summary>{i} · {name} ({len(keys)})</summary>')
        for row in decisions:
            group = ['MA10-R-00'+s for s in row['ids'].split()]
            if group[0] not in keys:
                continue
            assert keys.issuperset(group)
            first = group[0]
            links_out = dict.fromkeys(original[k]['sourceURL'] for k in group)
            for value in OTHER.get(first[-4:], []):
                url = original['MA10-R-00'+value]['sourceURL'] if value.isdigit() else value
                links_out[url] = None
            sources = ' · '.join(f'<a href="{escape(url)}">Source {j}</a>' for j, url in enumerate(links_out, 1))
            label = 'Source comparison' if checked.issuperset(group) else 'Under review'
            blocks.append(f'<details class="scope-decision"><summary>{escape(row["question"])}</summary>'
                          f'<p><strong>{label}</strong> · {escape(row["finding"])}</p><p><strong>HOLD</strong> · {escape(row["limit"])}</p>'
                          f'{second_look(group)}'
                          f'<p><a href="{issues[first]["ref"]}">Related lesson {held[first]["ownerUnit"]}</a> · {sources} · {row["ids"]}</p></details>')
        blocks.append('</details>')
    return '\n'.join(blocks) + '</details></div>'

def save(name, records, write):
    buf = io.StringIO(newline='')
    writer = csv.DictWriter(buf, fieldnames=records[0].keys(), lineterminator='\n')
    writer.writeheader()
    writer.writerows(records)
    path = ROOT / (name + '.csv')
    if write:
        path.write_bytes(buf.getvalue().encode())
    else:
        assert path.read_text(encoding='utf8') == buf.getvalue(), path


def verify(write):
    from bs4 import BeautifulSoup
    families, original, matrix, reviews, held, lessons, practice, decisions, issues = audit_data()
    targets = defaultdict(set)
    titles = {}
    for path in sorted((V11 / 'units').glob('C??.??.json')):
        titles[path.stem] = data(path)
    titles.update(data(V11 / 'units/C07.json'))
    assert len(titles) == 60
    board = indexed(ROOT / 'board.psv', 'id')
    assert families.keys() == board.keys() and len(board) == 22
    check = rows(ROOT / 'outline.psv')
    before = {r['competency'] for r in rows(V11 / 'reading-map.csv')}
    assert len(before) == 22 and before == {r['before'] for r in check}
    assert set(AFTER) == {c for r in check for c in r['after'].split()}
    assert set(titles) == {lessons[target(t)]['unit'] for r in check for t in r['targets'].split() if not t.startswith('@')}
    source_rows = []
    for key, family in families.items():
        source_rows.append(dict(id=key, title=family['title'], reference=family['url'],
                                priorInventory=family['atomicCensus'], **{k:v for k,v in board[key].items() if k!='id'}))
    save('board-map', source_rows, write)
    cross = []
    for n, row in enumerate(check,1):
        for token in row['targets'].split():
            ref = target(token)
            cross.append(dict(taskId=n, before=row['before'], after=row['after'], task=row['task'], target=ref,
                              limit=row['limit'], priorRefs=lessons.get(ref,{}).get('ruleRefs',''),
                              existingQuestions=practice.get(ref,{}).get('linkedIds','')))
    save('exam-map', cross, write)
    reports = {}
    access = indexed(ROOT / 'access.csv', 'url')
    assert len(access) == 43
    decisions_out = []
    for k, row in sorted(held.items()):
        evidence = row['evidenceFile'] or row['review']
        if evidence not in reports:
            reports[evidence] = {x['id']: x for x in data(V11 / 'reviews' / evidence)['items']}
        prior = reports[evidence][k]
        item = issues[k]
        rule = original[k]
        assert prior['hash'] == row['ruleHash'] == digest(rule)
        assert row['scoring'] == row['mock'] == 'EXCLUDED'
        seen = access[rule['sourceURL']]
        assert k[-4:] in seen['ids'].split(',') and int(seen['characters']) > 100
        decisions_out.append(dict(id=k, ownerUnit=row['ownerUnit'], disposition=row['currentLegalStatus'],
                                  review='AUTHOR_ONLY', blocker=item['blocker'], scopedReading=item['finding'],
                                  remaining=item['limit'], relatedLesson=item['ref'], originalTargets=matrix[k]['noteTargets'],
                                  checked=seen['checked'], publicSource=rule['sourceURL'], locator=rule['exactCitation'],
                                  priorEdition=rule['edition'], priorReview=evidence, priorCitations=prior['citation'],
                                  priorAuthorities='|'.join(prior['sources']), nextEvidence=row['nextStep'],
                                  ruleHash=row['ruleHash'], comparisonHash=digest(item), examDate=row['examDate'],
                                  scoring=row['scoring'], mock=row['mock']))
    save('hold-audit', decisions_out, write)
    notes = []
    supplement = indexed(ROOT / 'supplement.psv', 'target')
    assert set(supplement) == {ref for ref,l in lessons.items() if not l['ruleRefs']}
    for uid, unit in sorted(titles.items()):
        page = BeautifulSoup(Path('site/learn',uid+'.html').read_text(encoding='utf8'), 'html.parser')
        for s in unit['sections']:
            ref = f'learn/{uid}.html#{s["anchor"]}'
            node = page.find(id=s['anchor'])
            assert node and node.select_one('.plain-answer') and node.select_one('.rule-text'), ref
            lesson, drill = lessons[ref], practice[ref]
            refs = set(lesson['ruleRefs'].split('|')) - {''}
            assert refs <= matrix.keys()
            for rid in refs:
                targets[rid].add(ref)
            assert len(set(drill['linkedIds'].split('|'))-{''}) == int(drill['questions']), ref
            notes.append(dict(unit=uid, target=ref, question=node.select_one('.plain-answer strong').get_text(strip=True),
                              contentHash=digest(node.select_one('.plain-answer').get_text(' ', strip=True)),
                              sectionHash=lesson['sha256'], citation=lesson['citation'], ruleRefs=lesson['ruleRefs'],
                              mapping=lesson['mapping'], additionalSource=supplement.get(ref,{}).get('source',''),
                              directHold='|'.join(sorted(refs & held.keys())),
                              relatedHold='|'.join(k for k,v in issues.items() if v['ref']==ref),
                              questionCount=drill['questions'], linkedIds=drill['linkedIds'],
                              selectedExamples='|'.join(str(x['taskId']) for x in cross if x['target']==ref)))
    assert len(notes) == len({n['target'] for n in notes}) == 740
    save('sections', notes, write)
    rules_out = []
    related = {}
    for pair in rows(ROOT / 'related.psv'):
        refs = [target(token) for token in pair['targets'].split()]
        for ref in refs:
            assert ref in lessons or ref in {c['target'] for c in cross}, ref
        for n in pair['rules'].split():
            key = 'MA10-R-00' + n
            assert key not in related
            related[key] = '|'.join(refs)
    assert set(related) == {k for k,r in matrix.items() if not r['noteTargets'] and k not in held}
    for k,r in sorted(matrix.items()):
        refs = set(r['noteTargets'].split('|'))-{''}
        if targets[k] != refs:
            assert k == 'MA10-R-001303' and not targets[k] and refs == {'learn/C04.02.html#facility'}, k
        rules_out.append(dict(id=k, ownerUnit=r['ownerUnit'], source=original[k]['sourceURL'],
                              locator=original[k]['exactCitation'], status=reviews.get(k,{}).get('currentLegalStatus',r['legalStatus']),
                              originalMatrix=r['noteTargets'], directTargets='|'.join(sorted(targets[k])),
                              mapping=('DIRECT' if targets[k] else 'SUPPLEMENTED_IN_CASE_10' if refs else 'NO_DIRECT_LINK'),
                              relatedOnly=related.get(k, issues.get(k,{}).get('ref','')),
                              supplement='#case-portion' if k=='MA10-R-001303' else '',
                              questionIdsAtTargets='|'.join(sorted({q for ref in targets[k] for q in practice[ref]['linkedIds'].split('|') if q})),
                              priorScope=r['scopedFinding']))
    save('requirements', rules_out, write)
    hub = BeautifulSoup(Path('site/index.html').read_text(encoding='utf8'), 'html.parser')
    scope = hub.select_one('.scope-review')
    assert str(scope) == str(BeautifulSoup(render(), 'html.parser').div)
    assert len(scope.select('.scope-decision')) == len(decisions)
    for a in scope.select('a[href^="learn/"]'):
        assert a['href'] in lessons, a
    print('units, notes, with rule IDs, with direct questions',len(titles),len(notes),
          sum(bool(n['ruleRefs']) for n in notes),sum(bool(n['linkedIds']) for n in notes))
    print('requirements',Counter(r['mapping'] for r in rules_out))
    print('held rules, previously linked, affected units',len(held),sum(bool(targets[k]) for k in held),
          len({h['ownerUnit'] for h in held.values()}),Counter(r['blocker'] for r in decisions_out))
    print('outline codes before/after, board groups, comparison groups',len(before), len(AFTER), len(board),len(decisions))


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    verify(parser.parse_args().write)
