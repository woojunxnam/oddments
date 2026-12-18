"""Group the student text by issuing authority. Preserve canonical unit IDs."""
import csv
from ma_casebook import casebook
import re
from collections import defaultdict
from html import escape as e, unescape
from pathlib import Path

BOARD = 'https://www.mass.gov/doc/multistate-pharmacy-jurisprudence-examination-mpje-review-information/download'
GROUPS = {
    '247': [
        ('Dispensing and transfer', 'validation transfer-service deviation pack-design restock mail'),
        ('Before handoff · Review and counseling', 'profile-data dur-gate offer-role consult-space'),
        ('Safety events and inspections', 'qre-now qre-system inspection'),
        ('Security and federal reporting comparison', 'stock-secure camera fed-loss liner'),
        ('Supervision and operations', 'wall auto-refill remote-work cold stock-bin records profile'),
        ('Manager of Record', 'manager absence change report')],
    '105': [
        ('700 · Controlled substances, PMP and waiver limits', 'pmp-scope pmp-audit waiver'),
        ('720 · Drug comparisons', 'equivalence'),
        ('721 · Prescription format and patient requests', 'format-choice order-fields exception-test failover-vi partial-ma'),
        ('Emergency orders · State and federal boundaries', 'emergency-call emergency-paper purpose'),
        ('722 · Hospital dispensing', 'hospital')]
}
ROUTES = {
    '247': 'The Board regulates the pharmacy and the people working in it. Start with the licensed setting. Identify who must act, what must be recorded and which paragraph creates an exception. Practice by changing one fact at a time.',
    '105': 'Start with the patient and transaction. Chapter 700 implements the state controlled substances law. Chapter 720 helps compare products. Chapter 721 addresses prescription format and security, including partial fills. Chapter 722 addresses hospital and clinic dispensing. More than one chapter may apply.'
}
PRACTICE = {
    '247': [('Can a trained technician offer counseling and explain a new medication?', 'Separate the two actions. A trained designee may make the offer. Counseling is for a pharmacist or pharmacy intern.'),
            ('The pharmacist learns of a QRE on Friday afternoon. What waits until Monday?', 'Neither immediate patient protection nor initial documentation can wait that long. Record within 24 hours of pharmacist discovery or notice.'),
            ('An uncollected prescription or a bulk stock move?', 'For an undispensed return use 9.13. For ordinary bulk storage use 9.19(5). Compare the two dates in the stock lesson.'),
            ('A temperature log or a retail prescription file?', 'Under these sections remember one year for temperature records and two years for retail prescription records. These are minimums.'),
            ('Did the event change the person or the pharmacy?', 'A phone update belongs in the personal profile. An inspection report belongs with the pharmacy. Both examples use 14 calendar days but the triggers differ.')],
    '105': [('Does an electronic failure itself establish a valid failover?', 'No. Check Schedule VI origin, conversion, required information, identity verification when needed, immediate recording and Additional Drug status.'),
            ('Do an inpatient order and a prescription shipped from another state follow the same PMP route?', 'Hospital inpatient medication orders are excluded under the cited provision. Check the delivery destination and drug for a prescription.'),
            ('Did the patient ask for fewer tablets, or did stock run out?', 'Use the patient-request path in 721.055 only for the first situation. Open C04.02 for the separate shortage rules.'),
            ('Two clocks, one starting point', 'For the covered out-of-state order, count five calendar days for initial presentation and 30 days for the balance from the issue date.'),
            ('Does one store being out of stock establish the hospital exception?', 'No. Distinguish a product unavailable in retail pharmacy from a local stockout. Also check whether the manufacturer makes smaller packages.')]
}


def directory(code):
    refs = defaultdict(list)
    pages = {}
    with open('docs/retake-v11/legal-dispositions.csv', encoding='utf-8-sig') as f:
        held = {r['requirementId'] for r in csv.DictReader(f) if r['currentLegalStatus']=='HOLD'}
    with open('docs/retake-v11/rule-matrix.csv', encoding='utf-8-sig') as f:
        excluded = {a for r in csv.DictReader(f) if r['requirementId'] in held
                    for a in r['noteTargets'].split('|')}
    def plain(html):
        return e(unescape(re.sub('<[^>]*>', '', html)).strip())

    def entry(row):
        path, fragment = row['target'].split('#')
        if path not in pages:
            pages[path] = Path('site', path).read_text(encoding='utf8')
        block = re.search(r'<section id="' + re.escape(fragment) + r'"[^>]*>(.*?)</section>',pages[path],re.S)
        title = plain(re.search('<h2>(.*?)</h2>',block[1],re.S)[1])
        link = f'<a href="{e(row["target"])}">Open {row["unit"]} in context</a>'
        if row['target'] in excluded or held.intersection(row['ruleRefs'].split('|')):
            return f'<li>{title} · Source review pending · {link}</li>'
        paragraphs = re.findall('<p>(.*?)</p>',block[1],re.S)
        body = ''.join('<p>'+plain(p)+'</p>' for p in paragraphs)
        return f'<li><details class="reference"><summary>{row["unit"]} · {title}</summary>{body}<small>{e(row["citation"])}</small><br>{link}</details></li>'
    with open('docs/retake-v11/lesson-map.csv', encoding='utf-8-sig') as f:
        for row in csv.DictReader(f):
            patterns = r'247 CMR (\d+)\.' if code == '247' else r'105 CMR (7(?:0\d|1\d|2[0-2]))\.'
            for part in sorted(set(re.findall(patterns, row['citation']))):
                refs[int(part)].append(row)
    parts = []
    for part, rows in sorted(refs.items()):
        entries = ''.join(entry(r) for r in rows)
        parts.append(f'<details><summary>{code} CMR {part} · {len(rows)} lesson links</summary><ul>{entries}</ul></details>')
    return ''.join(parts)


def chapter(code, cards):
    other = '105' if code == '247' else '247'
    title = '247 CMR · Board practice' if code == '247' else '105 CMR · Public health and dispensing'
    links, sections = [], []
    for i,(heading,ids) in enumerate(GROUPS[code],1):
        links.append(f'<a href="#part{i}">{heading}</a>')
        sections.append(f'<h2 id="part{i}">{i}. {heading}</h2>' + ''.join(cards[k] for k in ids.split()))
    tests = ''.join(f'<details><summary>{question}</summary><p>{answer}</p></details>' for question,answer in PRACTICE[code])
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1"><title>{title} · MA MPJE</title>
<link rel="stylesheet" href="assets/learning-tools.css" data-oddments-tools>
<script src="assets/learning-tools.js" defer data-oddments-tools></script>
<style>body{{max-width:45rem;margin:auto;padding:1rem 1rem 6rem;font:1.08rem/1.62 system-ui;color:#172d45;overflow-wrap:anywhere}}
nav,details{{padding:.8rem;background:#eff6fc;margin:.5rem 0}}summary{{cursor:pointer;font-weight:600}}
section{{border-top:2px solid #bad1e6;margin:1.6rem 0;padding-top:1rem}}h1,h2{{line-height:1.2}}a{{color:#075789}}mark{{background:#fff0a9}}li{{margin-bottom:.8rem}}</style></head>
<body><main><a href="./#learn">← Learn</a> · <a href="ma-{other}.html">{other} CMR</a> · <a href="./#practice">Practice</a>
<h1>{title}</h1><strong>Study Preview · Selected decisions · December 2026</strong>
<p>{ROUTES[code]}</p><p>Say the rule aloud, then open each follow-up to check the boundary. CMR means Code of Massachusetts Regulations. MOR means Manager of Record. NDC means National Drug Code.</p>
<nav><a href="#casebook">Work through a prescription</a><br>{'<br>'.join(links)}<br><a href="#recap">Closed-book review</a><br><a href="#directory">More lessons by section</a></nav>
{casebook(code)}
{''.join(sections)}
<h2 id="recap">Closed-book review</h2>{tests}
<h2 id="directory">More lessons by section</h2>
<p>Use the headings as prompts. Try to name the actor, action, timing and exception before opening the original lesson text. These existing previews may compare several authorities. Items marked pending are for context only. This is a selection, not a complete code. Check the <a href="{BOARD}">Board study list</a> for statutes, policies and federal sources as well. Exam-date verification remains open.</p>
{directory(code)}</main></body></html>
'''
