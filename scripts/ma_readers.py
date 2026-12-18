"""Render original regulation lessons and independently reviewed study-only exercises."""
import hashlib
import json
from html import escape as esc
from pathlib import Path

ROOT = Path("docs/retake-v12")
PDF = {
    '3': '3-pharmacist-licensure-requirements',
    '6': '6-licensure-of-pharmacies',
    '10': '10-disciplinary-proceedings',
    '11': '11-registration-under-the-controlled-substances-act-mgl-c94c',
    '21': '21-registration-of-outsourcing-facilities',

    '8': '8-pharmacy-interns-and-technicians',
    '700': '700-implementation-of-mgl-c94c-0', '720': '720-list-of-interchangeable-drug-products',
    '721': '721-standards-for-prescription-format-and-security-in-massachusetts',
    '722': '722-dispensing-procedures-for-clinic-and-hospital-pharmacies',
    '9': '9-professional-practice-standards', '15': '15-continuous-quality-improvement-program',
}
TARGETS = {'105': [(2,3),(9,10),(13,),(17,18),(20,21),(23,24),(26,27,28),(31,),(37,38),(40,41),(49,),(48,),(45,),(42,43,47),(9,10),(10,12),(17,18),(17,18),
                   (2,),(3,),(4,),(8,11),(13,),(14,),(15,16),(16,)],
           '247': [(7,8),(9,),(17,18),(23,24),(27,28),(29,30),(31,),(36,37),(39,),(40,),(41,43),(47,48,51),(49,50),(48,51),(46,52),(8,),(8,16),(6,),(10,),
                   (17,),(18,),(19,),(21,),(22,),(9,),(7,),(11,),(14,),(16,),
                   (53,54,55),(57,58),(56,60),(59,60)]}
GROUPS = {'105': [(1,6,'700 · Registrants, samples and monitoring'),(7,7,'720 · Interchangeability'),
                  (8,16,'721 · Prescription decisions'),(17,19,'722 · Hospitals and clinics'),
                  (20,22,'700 · Registration, exemption and termination'),
                  (23,28,'700 · Security, records and inventories'),
                  (29,34,'700 · Classification, prescribing and reporting'),
                  (35,38,'700 · PMP access and safeguards'),(39,41,'700 · Enforcement'),
                  (42,45,'700 · Limited registrations and facility authority'),
                  (46,49,'700 · Exemptions and pharmacist services')],
          '247': [(1,5,'Intake and dispensing'),(6,10,'Packaging and automation'),
                  (11,15,'Patient review and records'),(16,22,'Operations and oversight'),(23,24,'Quality events'),
                  (25,32,'8 · Interns, technicians and supervision'),
                  (33,35,'3 · Pharmacist licensure'),(36,40,'6 · Facilities and ownership'),
                  (41,44,'10 and 11 · Discipline and registrations'),(45,46,'6 and Board policy · Compounding'),
                  (47,52,'Policy 2023-07 · Nonsterile preparation and release'),
                  (53,55,'Sterile pharmacies · Massachusetts licensing and oversight'),
                  (56,60,'USP · Sterile preparation and hazardous handling')]}

STATUTE = 'https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94c/Section'
POLICY = ('Board Policy 2023-07','https://www.mass.gov/doc/2023-07-non-sterile-compounding-pdf/download')
SUPPORT = {
    **{('247',n): POLICY for n in range(47,53)},
    ('105',46): ('c.94C §7',STATUTE+'7'),
    ('105',47): ('c.112 §265','https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112/Section265'),
    ('105',49): ('c.94C §19F',STATUTE+'19F'),
    ('247',44): ('c.94C §7',STATUTE+'7'),
    ('247',45): POLICY, ('247',46): POLICY,
    ('105',31): ('c.112 §24B½','https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXVI/Chapter112/Section24B%201~2'),
    ('105',33): ('c.94C §15',STATUTE+'15'),
    ('105',36): ('c.94C §24A',STATUTE+'24A'),
    ('105',39): ('c.94C §13',STATUTE+'13'),
    ('105',40): ('c.94C §14',STATUTE+'14'),
    ('105',41): ('c.94C §13',STATUTE+'13'),
    ('247',28): ('Board extension form','https://www.mass.gov/doc/pharmacy-technician-in-training-extension-request/download'),
    ('105',25): ('21 CFR 1304.04','https://www.ecfr.gov/current/title-21/section-1304.04'),
    ('105',26): ('21 CFR 1304.11','https://www.ecfr.gov/current/title-21/section-1304.11'),
}


def read(name):
    return json.loads((ROOT / (name+'.json')).read_text(encoding='utf8'))


def digest(obj):
    return hashlib.sha256(json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(',',':')).encode()).hexdigest()


def verify(rows, reviews, field):
    if len(rows) != len(reviews):
        raise ValueError('Missing preview review')
    for row, evidence in zip(rows, reviews):
        if (row[field], digest(row), 'KEEP') != (evidence[field], evidence['sha256'], evidence['verdict']):
            raise ValueError('Reopen review for ' + row[field])


def exercise(uid, row, options, key, links):
    single = len(key) == 1
    kind = 'radio' if single else 'checkbox'
    labels = 'ABCDE' if single else 'ABCDEFGH'
    assert set(key) < set(labels) and len(set(key)) == len(key)
    assert len(set(x for x,_ in options)) == len(labels)
    actions, analysis = [], []
    for letter, (text, why) in zip(labels,options,strict=True):
        actions.append(f'<label><input type="{kind}" name="answer" value="{letter}"> {letter}. {esc(text)}</label>')
        status = 'Correct' if letter in key else 'Incorrect'
        analysis.append(f'<li><strong>{status}.</strong> {esc(why)}</li>')
    mode = 'Choose one' if single else 'Select all that apply'
    return f"""<form class="drill" id="{uid}" data-version="{digest(row)[:16]}" data-key="{key}">
<fieldset><legend>{esc(row['stem'])}</legend><small>{mode} · Unscored</small>{''.join(actions)}</fieldset>
<button disabled type="submit" hidden>Submit</button> <button type="reset" hidden>Try again</button>
<p role="status"></p><details><summary>Answer and explanations</summary>
<p>Key · {', '.join(key)}</p><ol type="A">{''.join(analysis)}</ol>{links}</details></form>"""


def reviewed_book(code):
    # Append new material to keep previous URLs and saved revision keys stable.
    book = {'lessons': [], 'cases': []}
    for name in ('textbook-' + code, 'extension-' + code, 'operations-' + code, 'detail-' + code):
        part, reviews = read(name), read(name+'-review')
        for field in book:
            verify(part[field], reviews[field], 'cite')
            book[field].extend(part[field])
    extra = read('dispense-extra')
    verify(extra, read('dispense-extra-review')['cases'], 'cite')
    book['cases'].extend(row for row in extra if row['cite'].startswith('9.') == (code == '247'))
    workflow = read('workflow-'+code)
    verify(workflow, read('workflow-'+code+'-review')['cases'], 'cite')
    book['cases'].extend(workflow)
    if code == '247':
        for name,field in [('sterile','lessons'),('sterile-practice','cases')]:
            rows = read(name)[field]
            verify(rows, read(name+'-review')[field], 'cite')
            book[field].extend(rows)
    return book


PRACTICE_GROUPS = {
    '247': [(1,'Board practice'),(12,'Nonsterile compounding'),(16,'Dispensing'),
            (20,'Pharmacy operations'),(26,'Packaging and patient care'),(30,'Sterile and hazardous work')],
    '105': [(1,'Public health'),(11,'Special registrations and exemptions'),
            (15,'Hospital and retail dispensing'),(19,'Samples, pumps and prescription decisions')]
}


def usp_table():
    rows = read('sterile-practice')['rows']
    verify(rows, read('sterile-practice-review')['rows'], 'task')
    cells = ''.join(f"""<tr><th scope="row">{esc(r['task'])}</th>
<td><strong>{esc(r['chapters'])}</strong></td><td>{esc(r['focus'])}</td>
<td>{esc(r['ask'])} <a href="#law-{int(r['lesson'])}">Review</a></td></tr>""" for r in rows)
    return f"""<section id="usp"><h2>USP &lt;795&gt; · &lt;797&gt; · &lt;800&gt;</h2>
<p>Decide what the product needs, then what protects the people handling it. HD means hazardous drug. CSP means compounded sterile preparation.</p>
<table class="jurisdictions"><caption>Use the task to select the standards. Then check Massachusetts licensing separately.</caption>
<thead><tr><th scope="col">Task</th><th scope="col">USP</th><th scope="col">Focus</th><th scope="col">Ask first</th></tr></thead>
<tbody>{cells}</tbody></table>
<p>These examples use public USP materials. Confirm current chapter text before assigning a specific beyond-use date or approving a facility.</p>
<a href="#law-53">Massachusetts sterile licenses</a> · <a href="#sata-30">Try four cases</a></section>"""


def authority(code, number, cite):
    if code == '247' and number >= 53:
        sources = read('sterile')['sources']
        labels = ('USP 797 FAQ','USP 800 FAQ','USP 795 preview','c.112 §39G','c.112 §39I','Board policy')
        refs = (3,4) if number <= 55 else {56:(2,0,1,5),57:(0,),58:(0,),59:(0,),60:(1,)}[number]
        links = ' · '.join(f'<a href="{esc(sources[i])}">{labels[i]}</a>' for i in refs)
        return ('MGL c.112 ' if number <= 55 else 'USP ') + cite + ' · ' + links
    source = f'https://www.mass.gov/doc/{code}-cmr-{PDF[cite.split(".")[0]]}/download'
    return f'<a href="{source}">{code} CMR {cite}</a>'


def comparison():
    rows = read('comparison')
    verify(rows, read('comparison-review')['reviews'], 'topic')
    body = []
    for r in rows:
        href = f'ma-{r["code"]}.html#law-{r["lesson"]}'
        fed = 'https://www.ecfr.gov/current/title-21/section-' + r['cfr']
        body.append(f"""<tr><th scope="row">{esc(r['topic'])}</th>
<td>{esc(r['ma'])} <a href="{href}">{r['code']} CMR lesson</a></td>
<td>{esc(r['federal'])} <a href="{fed}">21 CFR {r['cfr']}</a></td>
<td>{esc(r['decision'])}</td></tr>""")
    return f"""<section id="compare"><h2>Massachusetts vs Federal</h2>
<table class="jurisdictions"><caption>Identify the actor and trigger. Apply both sets of requirements where both govern. Federal comparison checked against the December 16, 2026 eCFR. Check current text and exam-date changes through the linked sections.</caption>
<thead><tr><th scope="col">Trigger</th><th scope="col">Massachusetts</th><th scope="col">Federal</th>
<th scope="col">Try this case</th></tr></thead><tbody>{''.join(body)}</tbody></table>
<a href="#contents">Contents ↑</a></section>"""


def textbook(code):
    book = reviewed_book(code)
    lessons = book['lessons']
    menu, blocks, quizzes = [], [], []
    for first,last,title in GROUPS[code]:
        entries = ''.join(f'<li><a href="#law-{i}">{esc(lessons[i-1]["cite"])} · {esc(lessons[i-1]["title"])}</a></li>'
                          for i in range(first,last+1))
        menu.append(f'<details><summary>{title}</summary><ul>{entries}</ul></details>')
        for number in range(first,last+1):
            row = lessons[number-1]
            cite = esc(row['cite'])
            citation = authority(code,number,cite)
            more = ''
            if (code,number) in SUPPORT:
                label,url = SUPPORT[code,number]
                more = f' · <a href="{url}">{label}</a>'
            if (code,number) == ('247',48):
                more += ' · <a href="https://www.mass.gov/doc/2024-04-defective-drug-preparations/download">Defect policy</a>'
            if (code,number) == ('247',52):
                more += ' · <a href="https://www.mass.gov/doc/2020-02-compounding-copies-of-commercially-available-drugs/download">Copy policy</a>'
            if (code,number) == ('105',49):
                more += ' · <a href="https://www.mass.gov/doc/pharmacist-prescribing-of-certain-medications/download">Department guidance</a>'
            if 'Policy 2026-02' in cite:
                more = ' · <a href="https://www.mass.gov/doc/2026-02-ratios-supervision-and-dedicated-training-personnel/download">Board policy</a>'
            related = ''.join(f'<a href="#sata-{j}">Apply it · Case {j}</a> · '
                              for j,pair in enumerate(TARGETS[code],1) if number in pair)
            if code == '247' and number == 53:
                blocks.append(usp_table())
            blocks.append(f"""<section id="law-{number}"><small>{citation}{more}</small>
<h2>{esc(row['title'])}</h2><p>{esc(row['rule'])}</p>
<p class="example">{esc(row['caseText'])}</p>
<details><summary>{esc(row['question'])}</summary><p>{esc(row['answer'])}</p></details>
{related}<a href="#contents">Contents ↑</a></section>""")
    assert [n for first,last,_ in GROUPS[code] for n in range(first,last+1)] == list(range(1,len(lessons)+1))
    starts = dict(PRACTICE_GROUPS[code])
    jumps = ' · '.join(f'<a href="#sata-{i}">{title}</a>' for i,title in starts.items())
    usp = '#usp' if code == '247' else 'ma-247.html#usp'
    for i,(row,targets) in enumerate(zip(book['cases'],TARGETS[code],strict=True),1):
        links = ' · '.join(f'<a href="#law-{n}">Read {esc(lessons[n-1]["cite"])}</a>' for n in targets)
        heading = f'<h3>{starts[i]}</h3>' if i in starts else ''
        quizzes.append(heading + exercise('sata-'+str(i),row,row['options'],row['key'],links))
    scope = ('Selected sections of 3, 6, 8, 9, 10, 11 and 15 and compounding policy, plus c.112 sterile licensing and selected USP decisions. For other chapters use the source directory below.' if code=='247'
             else 'Selected sections of 700, 720, 721 and 722. The final status of proposed 700 changes, PMP reporting time and oral follow-up clocks require further verification.')
    extra = ''
    if code == '105':
        extra = ' · '.join(f'<a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleXV/Chapter94c/Section{n}">c.94C §{n}</a>' for n in (9,18,23))
    return f"""<p>{scope} Check exam-date amendments separately.</p>
<nav id="contents"><strong>{len(lessons)} lessons · {len(quizzes)} eight-choice cases</strong>
<p><a href="#compare">Massachusetts vs Federal</a> · <a href="{usp}">USP comparison</a> · <a href="#directory">Read linked lessons here</a></p>{''.join(menu)}<a href="#challenge">Practice without the notes</a> · <a href="#casebook">Paired cases</a> · <a href="#directory">Source directory</a></nav>
{extra}{''.join(blocks)}{comparison()}<section id="challenge"><h2>Make the decision</h2>
<p>Submit each case separately. Review a missed choice, then retry. Practice here does not affect your exam record.</p>
<p>{jumps}</p>
<p class="missed" aria-live="polite"></p>{''.join(quizzes)}</section>"""


def orders():
    packet = read('replacement-candidates')
    assert packet['scoring'] == 'EXCLUDED'
    verify(packet['items'], read('replacement-preview-review')['items'], 'id')
    drills = []
    for item in packet['items']:
        links = [f'<a href="{esc(url)}">Review {esc(url.split("#")[1])}</a>' for url in item['notes']]
        links.extend(f'<a href="{esc(url)}">21 CFR {url.split("-")[-1]}</a>' for url in item['sources'])
        drills.append(exercise(item['id'], item, list(zip(item['choices'],item['why'],strict=True)),
                               ''.join(item['correct_choice_ids']), ' · '.join(links)))
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>Inventory and orders · Study Preview</title>
<link rel="stylesheet" href="assets/ma-reader.css">
<link rel="stylesheet" href="assets/learning-tools.css" data-oddments-tools>
<script src="assets/learning-tools.js" defer data-oddments-tools></script>
<script type="module" src="assets/ma-reader.mjs"></script></head>
<body><main><a href="./#practice">← Practice</a> · <a href="ma-247.html">Massachusetts operations</a>
<h1>Federal inventory and ordering</h1>
<strong>Study Preview · Six revised practice cases</strong>
<p>These reuse decisions from Mixed 120. Take that exam first if you want to avoid advance exposure. These answers do not affect your exam history.</p>
<p class="example">On the date covered activity begins, inventory all controlled substances on hand. If none are on hand, record zero.
<a href="https://www.ecfr.gov/current/title-21/section-1304.11">21 CFR 1304.11(b)</a></p>
<p class="missed" aria-live="polite"></p>{''.join(drills)}</main></body></html>
"""
