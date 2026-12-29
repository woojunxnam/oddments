"""Render unscored worked questions only where an exact note section exists."""
import csv
from learn_reading import pending, added_topics, next_unit, reading_revision, opening, closing, section
from v14_study import FLAG_REVISIONS
from v11_sata import jump, render
from v11_applied import speed_revisions
import hashlib
import json
from html import escape
from pathlib import Path


def build_operations(chapters, cards, load, emit, examples, challenges, drills):
    units = load('docs/retake-v11/units/C07.json')
    for path in sorted(Path('docs/retake-v11/units').glob('C??.??.json')):
        if path.stem != 'C04.04':
            assert path.stem not in units
            units[path.stem] = load(path.as_posix())
    catalog = load('site/retake/speed-run/catalog.json')
    with Path('docs/retake-v11/operations.csv').open(encoding='utf8') as f:
        review = {row['questionId']: row for row in csv.DictReader(f)}
    titles = {u['id']: u['title'] for chapter in chapters for u in chapter['units']}
    bank = {q['id']: (packet, q) for packet in catalog['sets'] for q in packet['questions']}
    # Bind reviewed legacy traces to the exact original sets and option keys.
    for set_id, digest, file in (
        ('ma247-8-b', '23a6c518c3af302ec74b6565c4bbd565bd7060dea998a2571a10dd61a8b37124', 'ma247-8-a-e-trace'),
        ('ma247-8-c', '53a85f2f5e93c20033525cecab19793250dac38b9aca8c4f668d0556d3309525', 'ma247-8-a-e-trace'),
        ('ma247-8-d', '6229cea6a738cd1bed910a4213b7718eefd2360e200dbd6776aa5d2a658ada13', 'ma247-8-a-e-trace'),
        ('ma247-8-e', 'aaa5d3754703c6b30bb83021ff7cc78ddf548facb2276f5431074065fe8d6e05', 'ma247-8-a-e-trace'),
        ('ma247-4-a', '37c8310dbcb4b2e4ce45ed6d49556add3d5145baa144d2060ddfd7a83c3cfc14', 'ma247-4-trace'),
        ('ma247-4-b', '2ef43a4a54bc29205d505d5664fd0cdcca9594c52faef982bdcaf4ded4a4d485', 'ma247-4-trace'),
        ('ma247-10-a', '607c30a3b8601ee41b1a00830bbdb96cfc335e61c2ab23fa21e30acc5404585d', 'ma247-10-a-b-trace'),
        ('ma247-10-b', '5d4c3d95707673b151208cabe2e22f391e77201feadd5a2ec6de006fc3933345', 'ma247-10-a-b-trace'),
        ('ma247-9-06', '3fea22459f37332864253e6050129bee2c7e066d1c595c5d6cf6e7fc909f3f07', 'naloxone-packaging-trace'),
        ('ma247-9-21-a', 'a2c89d0861fdb4b861d6c1a03bd2fe522f4299c65524d163c36025c9ab2c6ff6', 'ma247-9-21-a-b-trace'),
        ('ma247-9-21-b', 'b5b34035fc61e9c38dadf799cb85ced245cd3b22a524bf5aaf8c3181eca79688', 'ma247-9-21-a-b-trace'),
        ('ma247-3', 'd8b80d9d01b8917fc81ef8d3fe3039d1a08256523335907a9c96344f25ece0c1', 'ma247-3-trace'),
        ('ma247-9-01', '69ccc8e3d02a77b9860c3bcab79351e1a43f8d93410c86da51520144177601d8', 'c01-definitions-practice-trace'),
        ('ma247-8-a', 'ac8f2a30fadb6fd35753ce011b2b8c7aa66987e1c3b77b596777f46e800015e5', 'ma247-8-a-e-trace'),
        ('ma247-9-15-16', '42607fc9d766cf1e1a49dec5b78b017188a45b6c5e8efc637f303448510ed2e2', 'ma247-9-15-16-trace'),
        ('ma247-9-17', '972d550550f492e74fd91673cc516833c611477d0cf43dfb4e4a602754db4bca', 'ma247-9-17-18-trace'),
        ('ma247-9-18', '4cc80221a87b4ba9354518dca5703bb2d570b0bfeaa7be296f87635a42e92f9f', 'ma247-9-17-18-trace'),
        ('ma247-9-13-14-a', '0ded5cb2266ed47ceaff242df5d0b48877052f8ea39835f90aa5d5891f0cc806', 'transfer-label-trace-p1gx'),
        ('ma247-9-14-b', '490f4a51edc385a5f5ac4b6f5a50a3ee8a3fede3d6353b066c50ccca72a06700', 'transfer-label-trace-p1gx'),
        ('ma247-9-02-03-05', '518063e5bfb13c4523b49d585f356b2d115b01e1ad70038580152aaa75826651', 'ma247-9-02-03-05-trace'),
        ('ma247-9-07-08-a', '06b43c792437dd411d109d7aa9870ebe9c1a46361b1cba83ee6409c291638184', 'naloxone-packaging-trace'),
        ('ma247-9-08-b', '31144f55f6a415588eeedada2da61278d4404b75f8d1ca511b4f1f689d5cc21e', 'naloxone-packaging-trace'),
        ('ma247-9-04', '69247e6ccfa777bfe9755476baefcc2237a192272d50e71e927c305c8d3968a1', 'ma247-9-04-trace'),
    ):
        packet = bank[set_id + '-01'][0]
        assert hashlib.sha256(json.dumps(packet, sort_keys=True, ensure_ascii=False).encode()).hexdigest() == digest
        for trace in load(f'docs/retake-v10/a3-{file}.json')['questionMap']:
            if trace['setId'] != set_id:
                continue
            key = trace['questionId']
            if set_id == 'ma247-8-b' and int(key[-2:]) not in [1, 2, 3, 5, 6, 7, 8, 10, 11, 17, 18, 19]:
                continue
            if set_id == 'ma247-8-c' and int(key[-2:]) not in [2, 4, 6, 7, 8, 11, 12, 13, 14, 15, 16, 19]:
                continue
            if set_id == 'ma247-8-d' and int(key[-2:]) not in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 15, 16, 17, 18, 19]:
                continue
            if set_id == 'ma247-8-e' and int(key[-2:]) not in [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20]:
                continue
            if set_id == 'ma247-10-a' and key[-2:] in ('18', '19'):
                continue
            if set_id == 'ma247-9-06' and key[-2:] not in ('01', '02', '03', '04', '05', '06', '07', '09', '10', '11', '12', '14', '17', '18', '19', '20'):
                continue
            if set_id == 'ma247-9-21-a' and int(key[-2:]) not in {*range(3, 12), *range(15, 21)}:
                continue
            if set_id == 'ma247-9-21-b' and int(key[-2:]) not in {*range(1, 7), *range(8, 21)}:
                continue
            if set_id == 'ma247-9-01' and key[-2:] not in ('01', '04', '05', '06', '07', '12', '15', '16', '17', '18', '19', '20'):
                continue
            if set_id == 'ma247-8-a' and int(key[-2:]) not in {*range(1, 7), *range(8, 17), 20}:
                continue
            if set_id.endswith('13-14-a') and key[-2:] in ('08', '14'):
                continue
            if set_id.endswith('9-04') and int(key[-2:]) not in {*range(1, 9), *range(10, 14), *range(15, 21)}:
                continue
            q = bank[key][1]
            status = ('AUTHOR_SCOPED_SOURCE_CONSISTENT' if file == 'naloxone-packaging-trace'
                      else 'AUTHOR_SCOPED_PRIMARY_SOURCE_CONSISTENT')
            if set_id in ('ma247-9-01', 'ma247-4-a', 'ma247-4-b'):
                assert trace['keyReview'] == (status if set_id == 'ma247-9-01' else 'AUTHOR_PRIMARY_SOURCE_CONSISTENT')
                assert trace['key'] == q['answer']
            elif set_id == 'ma247-3':
                if key.endswith('-20'):
                    continue
                assert trace['keyReview'] == 'AUTHOR_PRIMARY_SOURCE_CONSISTENT'
                assert trace['key'] == q['answer']
            elif set_id == 'ma247-9-15-16':
                if key[-2:] not in ('01', '07', '08', '14', '16', '17', '18', '19', '20'):
                    continue
                assert trace['keyReview'] == 'AUTHOR_SOURCE_CONSISTENT_WITH_SCOPED_STEM; NOT_INDEPENDENT'
                assert trace['key'] == q['answer']
            else:
                assert trace['keyReview'] == status
                assert trace['key'] == q['answer'] == trace['reviewedExpectedKey']
            review[key] = dict(revision=trace['revision'], expected=trace['key'], gate='AUDIT_PENDING',
                               citation=trace['section'], sha256=hashlib.sha256(json.dumps(q, sort_keys=True, ensure_ascii=False).encode()).hexdigest())
    # Four physician-side checks have primary-text support but no V10 requirement trace.
    for key, digest in units['C05.05']['sourceChecks'].items():
        packet, q = bank[key]
        assert q.get('source', packet['source']) == 'medCDTM'
        assert review[key]['sha256'] == digest
    repairs = speed_revisions({k: pair[1] for k, pair in bank.items()})
    counts = {}
    covered = set()
    for uid, unit in units.items():
        lesson = table = checks = ''
        deck = []
        additions = []
        count = 0
        for part in unit['sections']:
            anchor, title = part['anchor'], escape(part['title'])
            cite = f'<p class="cite">{escape(part["citation"])}</p>'
            lesson += section(uid, part, drills, cite, examples.get((uid, anchor), ''))
            hold = '<strong>HOLD: still open, do not memorize.</strong> ' if f'learn/{uid}.html#{anchor}' in pending else ''
            table += f'<tr><th scope="row"><a href="#{anchor}">{title}</a></th><td>{hold}{escape(part["memory"])}</td></tr>\n'
            for key in part['cards']:
                cid, revision = key.split('@')
                assert cards[cid]['revision'] == revision and cards[cid]['status'] == 'study'
                deck.append([cid, revision, anchor])
            for prompt in part.get('recall', []):
                cid, question, answer = prompt
                assert cid.startswith('RT-V11-') and cid not in cards and cid not in covered
                assert question and answer and part['refs']
                covered.add(cid)
                revision = hashlib.sha256(json.dumps([prompt, part['citation'], part['refs']]).encode()).hexdigest()[:8]
                additions.append(dict(id=cid, revision=revision, q=question, a=answer, status='study'))
                deck.append([cid, revision, anchor])
            for group in filter(None, part['items'].split(';')):
                suffix, numbers = group.split(':')
                for number in numbers.split(','):
                    prefix = 'ma247-' if suffix in ('11-a', '11-b', '14-a', '15-a', '16-a', '16-b', '16-c', '20-a', '20-b', '21-a', '21-b', '13-a', '13-b', '7-a', '6-a', '6-b', '6-c', '6-d', '6-e') else 'ma247-9-'
                    if suffix in ('9-21-a', '9-21-b', '2-b', '10-a', '10-b', '4-a', '4-b', '3', '8-a', '8-b', '8-c', '8-d', '8-e'):
                        prefix = 'ma247-'
                    key = f'{prefix}{suffix}-{int(number):02d}'
                    row = review[key]
                    packet, q = bank[key]
                    assert key not in covered and row['gate'] == 'AUDIT_PENDING', key
                    assert row['revision'] == packet['revision']
                    assert row['sha256'] == hashlib.sha256(json.dumps(q, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
                    covered.add(key)
                    count += 1
                    display = repairs.get(key, q)
                    choices = ''.join(f'<li>{escape(o["text"])}</li>' for o in display['options'])
                    assert [o['id'] for o in display['options']] == list('ABCD')
                    context = unit.get('contexts', {}).get(key, '')
                    prompt = ' '.join(filter(None, (context, q['stem'])))
                    proposed = ''.join(q['answer'])
                    assert proposed == ''.join(row['expected']), key
                    assert (q.get('type','SBA') == 'SATA') == (len(proposed) > 1)
                    version = f' data-version="{FLAG_REVISIONS[uid]}"'
                    if key in repairs:
                        repair = repairs[key]
                        assert repair['previousHash'] == row['sha256']
                        assert (repair['unit'], repair['anchor'], repair['answer']) == (uid, anchor, q['answer'])
                        if repair['stem'] != q['stem']:
                            prompt = repair['stem']
                        if (repair['stem'] != q['stem'] or
                                [o['text'] for o in display['options']] != [o['text'] for o in q['options']]):
                            version = f' data-version="{hashlib.sha256(json.dumps(repair,sort_keys=True).encode()).hexdigest()[:16]}"'
                    explanations = [o['rationale'] for o in display['options']]
                    assert len(set(explanations)) == 4 and all(explanations), key
                    reasons = '<ol type="A">' + ''.join(f'<li>{escape(r)}</li>' for r in explanations) + '</ol>'
                    rationale = unit.get('teachingExplanations', {}).get(key, q['explanation'])
                    if display['explanation'] != q['explanation']:
                        rationale = display['explanation']
                    checks += f'''<article id="{key}" data-answer="{proposed}" data-bank="speed"{version}><h3>{count}. {escape(prompt)}</h3>
<ol type="A">{choices}</ol><details><summary>Review answer</summary>
<p>Proposed key · {", ".join(row['expected'])}</p><p>{escape(rationale)}</p>{reasons}
<a href="#{anchor}">Review {escape(row['citation'])}</a> · <a href="#{key}">Try again</a>
</details></article>\n'''
        originals = unit.get('cases', [])
        for case in originals:
            part = next(x for x in unit['sections'] if x['anchor'] == case['anchor'])
            assert case['status'] == 'AUDIT_PENDING' and case['rule'] in part['refs']
            assert case['id'] not in covered and case['id'] not in bank
            covered.add(case['id'])
            assert [k for k, _, _ in case['choices']] == list('ABCD') and case['answer'] in 'ABCD'
            count += 1
            choices = ''.join(f'<li>{escape(text)}</li>' for _, text, _ in case['choices'])
            reasons = ''.join(f'<li>{escape(reason)}</li>' for _, _, reason in case['choices'])
            checks += f'''<article id="{case['id']}" data-answer="{case['answer']}" data-version="{FLAG_REVISIONS[uid]}" data-bank="original"><h3>{count}. New case · {escape(case['stem'])}</h3>
<ol type="A">{choices}</ol><details><summary>Review answer</summary>
<p>Proposed key · {case['answer']}</p><ol type="A">{reasons}</ol>
<a href="#{part['anchor']}">Review {escape(part['citation'])}</a> · <a href="#{case['id']}">Try again</a>
</details></article>'''
        counts[uid] = count
        origin = (f'{count - len(originals)} reused Speed Run examples and {len(originals)} original author drafts.'
                  if originals else 'Reused Speed Run author previews.')
        if count == len(originals):
            origin = 'Original author drafts.'
        links = ' · '.join(f'<a href="{u}.html">{u}</a>' for u in units if u != uid and u[:3] == uid[:3])
        if uid.startswith('C01.'):
            earlier = uid.lower().replace('.', '-') if uid not in ('C01.05', 'C01.06') else 'c01-04'
            links += f' · <a href="../retake/v10-c01.html#{earlier}">Earlier chapter draft</a>'
        if uid.startswith(('C02.', 'C03.')):
            links += f' · <a href="../retake/v10-{uid[:3].lower()}.html">Earlier chapter draft</a>'
        if uid == 'C05.05':
            links = '<a href="../retake/prescriber-authority-master.html#MA-RT-V9-CDTM-01">Prescriber guide</a>'
        if uid == 'C04.07':
            links = '<a href="C04.04.html">Patient labels</a> · <a href="../notes/#chapter/packaging-returns/return-pathways">Korean original</a>'
        if not links:
            links = '<a href="../#review">Review</a>'
        sources = ' · '.join(f'<a href="{escape(catalog["sources"][k]["url"])}">{escape(catalog["sources"][k]["title"])}</a>'
                             for k in {'C05.05': ['medCDTM', 'cmr16', 'ma24bhalf', 'ce2021'], 'C04.07': ['cmr9'], 'C07.07': ['cmr15', 'def2025', 'cmr20'],
                                       'C07.08': ['cmr14', 'waiverGuide'], 'C07.04': ['cmr9', 'cold2020']
                                       }.get(uid, ['cmr9', 'cmr20']))
        if unit.get('sources'):
            sources = ' · '.join(f'<a href="{escape(url)}">{escape(name)}</a>' for name, url in unit['sources'].items())
        revision = reading_revision(uid, unit)
        emit(f'site/learn/{uid}.html', f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{uid} · {escape(titles[uid])}</title><link rel="stylesheet" href="../retake/styles.css">
<link rel="stylesheet" href="../assets/course.css"><link rel="stylesheet" href="../assets/study.css"><script type="module" src="../assets/unit.mjs"></script><link rel="stylesheet" href="../assets/learning-tools.css" data-oddments-tools><script src="../assets/learning-tools.js" defer data-oddments-tools></script></head>
<body><main class="course reader" data-unit-id="{uid}" data-revision="{revision}">
<nav class="unit-top"><a href="../#learn">← All units</a><span>{uid}</span><a href="../?unit={uid}#practice">Practice</a></nav>
<h1>{escape(titles[uid])}</h1>{opening(uid, unit)}
<div id="order">{lesson}</div>{added_topics(uid)}{closing(uid, count)}{next_unit(uid)}
<details class="more-tools" id="more-tools"><summary>More drills and recall cards for this unit</summary>
<p>{escape(unit['intro'])}</p><p>{links}</p>
<nav><a href="#memorize">Memory table</a> · <a href="#recall">Recall cards</a> · <a href="#quiz">Worked questions</a></nav>
<section id="memorize"><h2>Memorize the decision</h2><table><thead><tr><th>Trigger</th><th>Response</th></tr></thead><tbody>{table}</tbody></table></section>
<section id="recall"><h2>Recall without looking</h2><button id="due" disabled>Due only</button> <button id="all" disabled>All cards</button>
<p id="card" aria-live="polite">Loading recall…</p><button id="reveal" disabled>Reveal answer</button><div id="answer" hidden><p></p><a>Read the rule</a>
<div><button data-rating="again">Again</button> <button data-rating="hard">Hard</button> <button data-rating="good">Good</button></div></div></section>
<section id="quiz"><h2>Practice · {count} worked questions</h2>
<p>{origin} Submit one question at a time. Review missed choices alongside the rule. These unscored examples do not change your timed results.</p>{jump(uid, challenges)}{checks}</section>
{render(uid, unit, challenges)}</details>
<section id="sources"><h2>Official texts</h2>{sources}<p><a href="../retake/recall.html">Original recall and backup</a> · <a href="../#learn">All chapters</a></p></section>
<script type="application/json" id="unit-map">{json.dumps(dict(deck=deck, additions=additions) if additions else dict(deck=deck)).replace('<', '&lt;')}</script>
</main></body></html>
''')
    return counts
