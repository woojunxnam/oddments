"""Static first reading and worked contrasts for the MA Learn pages."""
import csv
import hashlib
import json
from html import escape
from pathlib import Path
import re

ROOT = Path('docs/retake-v11')
PLAIN = {}
for path in sorted(ROOT.glob('plain-*.psv')):
    for line in path.read_text(encoding='utf8').splitlines():
        if re.fullmatch(r'C\d\d\.\d\d', line):
            uid = line
            assert uid not in PLAIN
            PLAIN[uid] = {}
            continue
        anchor, prompt, explanation = line.split('|')
        assert anchor not in PLAIN[uid] and prompt.endswith('?') and explanation
        PLAIN[uid][anchor] = (prompt, explanation)

with (ROOT / 'legal-dispositions.csv').open(encoding='utf-8-sig') as f:
    holds = {r['requirementId'] for r in csv.DictReader(f) if r['currentLegalStatus'] in ('REVISE','HOLD')}
with (ROOT / 'rule-matrix.csv').open(encoding='utf-8-sig') as f:
    pending = {target for r in csv.DictReader(f) if r['requirementId'] in holds
               for target in r['noteTargets'].split('|')}
with (ROOT / 'lesson-map.csv').open(encoding='utf-8-sig') as f:
    pending.update(r['target'] for r in csv.DictReader(f) if holds.intersection(r['ruleRefs'].split('|')))

GUIDES = {}
for line in Path('docs/retake-v11/reading-guides.psv').read_text(encoding='utf8').splitlines():
    uid, question, story, trap = line.split('|')
    assert uid not in GUIDES and question.endswith('?') and story and trap
    GUIDES[uid] = question, story, trap

TERMS = {}
for line in Path('docs/retake-v11/reading-terms.psv').read_text(encoding='utf8').splitlines():
    uid, *pairs = line.split('|')
    assert uid not in TERMS and len(pairs) in (4, 6) and all(pairs)
    TERMS[uid] = list(zip(pairs[::2], pairs[1::2]))
assert TERMS.keys() == GUIDES.keys() == PLAIN.keys()


def reading_revision(uid, unit):
    assert list(PLAIN[uid]) == [s['anchor'] for s in unit['sections']], uid
    content = [unit, GUIDES[uid], TERMS[uid], PLAIN[uid]]
    return hashlib.sha256(json.dumps(content, sort_keys=True).encode()).hexdigest()[:16]


def next_unit(uid):
    ids = sorted(PLAIN)
    pos = ids.index(uid)
    nav = ['<a href="../#learn">All units</a>']
    if pos:
        prev = ids[pos-1]
        nav.insert(0, f'<a href="{prev}.html">← {prev}</a>')
    if pos+1 < len(ids):
        nxt = ids[pos+1]
        nav.append(f'<a href="{nxt}.html">Next · {nxt} · {escape(GUIDES[nxt][0])} →</a>')
    return '<nav class="unit-path" aria-label="Reading order">' + ' '.join(nav) + '</nav>'

SHORT_FORMS = {
    'DEA': 'Drug Enforcement Administration',
    'MCSR': 'Massachusetts Controlled Substances Registration',
    'FDA': 'Food and Drug Administration',
    'DPH': 'Department of Public Health',
    'CMR': 'Code of Massachusetts Regulations',
    'CFR': 'Code of Federal Regulations',
    'USP': 'United States Pharmacopeia',
    'PMP': 'Prescription Monitoring Program',
    'MOR': 'Manager of Record',
    'PIC': 'Pharmacist in Charge',
    'DCP': 'Drug Control Program',
    'CE': 'Continuing Education',
    'ACPE': 'Accreditation Council for Pharmacy Education',
    'NABP': 'National Association of Boards of Pharmacy',
    'CDTM': 'Collaborative Drug Therapy Management',
    'NDC': 'National Drug Code',
    'HHS': 'Department of Health and Human Services',
    'HIPAA': 'Health Insurance Portability and Accountability Act',
    'PHI': 'Protected Health Information',
    'LTCF': 'Long-Term Care Facility',
    'OTC': 'Over the Counter',
    'CQI': 'Continuous Quality Improvement',
    'EPT': 'Expedited Partner Therapy',
    'MIIS': 'Massachusetts Immunization Information System',
    'EPCS': 'Electronic Prescribing of Controlled Substances',
}


def opening(uid, unit, drills):
    question, story, trap = map(escape, GUIDES[uid])
    sections = unit['sections']
    terms = ''.join(f'<tr><th scope="row">{escape(term)}</th><td>{escape(meaning)}</td></tr>'
                    for term, meaning in TERMS[uid])
    words = set(re.findall(r'\b[A-Z]{2,}\b', ' '.join(
        s[field] for s in sections for field in ('intro', 'detail', 'memory'))))
    keys = sorted(words.intersection(SHORT_FORMS) - {term for term, _ in TERMS[uid]})
    glossary = ''
    if keys:
        entries = ''.join(f'<li><strong>{k}</strong> · {SHORT_FORMS[k]}</li>' for k in keys)
        glossary = f'<details><summary>Abbreviations in this lesson</summary><ul>{entries}</ul></details>'
    links = ''.join(f'<li><a href="#{a}">{escape(q)}</a></li>' for a, (q, _) in PLAIN[uid].items())
    anchor, case = next((a, i) for a, t in drills[uid].items()
                        for i in t['items'] if i['kind'] == 'What changes?')
    return f'''<div class="first-read">
<h2>{question}</h2><p>{story}</p>
<table aria-label="Key distinctions"><tbody>{terms}</tbody></table>
<p class="pitfall"><strong>MPJE exam trap</strong> {trap}</p>
<details><summary>Real-world example · {escape(case["q"])}</summary>
<p>{escape(case["a"])}</p><a href="#{anchor}">Read the rule and its exceptions</a></details>
{glossary}<details id="contents"><summary>In this unit · {len(sections)} topics</summary>
<ol>{links}</ol></details></div>'''


def paragraphs(text, focus):
    # Keep the exact wording and any multi-sentence highlight in one text node.
    start = text.find(focus) if focus else -1
    cuts = [0]
    for match in re.finditer(r'(?<=[.?!]) (?=[A-Z“])', text):
        pos = match.start()
        if start >= 0 and start <= pos < start + len(focus):
            continue
        if text[:pos].endswith(('U.S.', 'Mass.', 'Dr.', 'Mr.', 'Ms.', 'No.', 'M.G.L.')):
            continue
        chunk = text[cuts[-1]:pos]
        if len(chunk) >= 180 or text[pos+1:].startswith(('For example,', 'Example ', 'Suppose ')):
            cuts.append(pos+1)
    cuts.append(len(text))
    for a, b in zip(cuts, cuts[1:]):
        value = text[a:b].strip()
        example = value.startswith(('For example,', 'Example ', 'Suppose '))
        style = ' class="illustration"' if example else ''
        yield f'<p{style}>{escape(value)}</p>'


def reading(uid, section, drills):
    anchor = section['anchor']
    topic = drills[uid].get(anchor)
    focus = topic['focus'] if topic else ''
    question, answer = PLAIN[uid][anchor]
    held = f'learn/{uid}.html#{anchor}' in pending
    caution = ''
    if held:
        caution = '<p class="pitfall"><strong>HOLD · Application unresolved</strong> Compare the sources below before drawing a conclusion. Do not memorize this as a settled rule.</p>'
    elif not topic:
        caution = '<p class="review-scope">Read the full conditions below. This comparison is outside the highlighted review set.</p>'
    html = f'''{caution}<div class="plain-answer"><strong>{escape(question)}</strong>
<p>{escape(answer)}</p></div>
<details class="rule-text"{" open" if held or not topic else ""}><summary>Full rule, limits and exceptions</summary>'''
    if topic and not held:
        html += f'<div class="takeaway"><strong>{escape(section["memory"])}</strong></div>'
    for field in ('intro', 'detail'):
        html += ''.join(paragraphs(section[field], focus))
    return html + '</details>'


def exam_reading():
    rows = []
    with Path('docs/retake-v11/reading-map.csv').open(encoding='utf8') as f:
        for row in csv.DictReader(f):
            links = ' · '.join(f'<a href="learn/{u}.html">{u}</a>' for u in row['learnUnits'].split())
            rows.append(f'<li><strong>{row["competency"]} · {escape(row["studyQuestion"])}</strong><br>'
                        f'<a href="mpje-side-notes/{row["sideNote"]}">Side Notes</a> · {links}</li>')
    return f'''<details class="exam-reading"><summary>MPJE reading checklist · exams before March 1, 2027</summary>
<p>Use the numbers in the <a href="https://nabp.pharmacy/programs/examinations/mpje/competency-statements/">NABP competency statements</a>.
Each question below is a starting point for one competency. The links cover selected examples only.
For later exams use the <a href="https://nabp.pharmacy/programs/examinations/mpje/prepare-for-the-exam/">new outline</a>.</p>
<ul>{"".join(rows)}</ul></details>'''


def gaps(topics):
    from ma_learn_scope import render as scope_notes
    related = {
        'discipline-inspection': ('numbers-records/#unit16', 'Inspection and discipline deadlines'),
        'packaging-returns': ('storage-shipping/#unit2', 'Returns and stock'),
        'restricted-sales': ('drug-directory/#unit16', 'Product examples'),
        'cqi-reporting': ('numbers-records/#unit2', 'Quality-related events'),
        'environmental-monitoring': ('sterile-compounding/#unit8', 'Sterile monitoring'),
    }
    rows = []
    for topic in topics:
        if topic['englishHref']:
            continue
        units = ' · '.join(f'<a href="learn/{u}.html">{u}</a>' for u in topic['candidateUnits'])
        extra = ''
        if topic['legacySlug'] in related:
            target, label = related[topic['legacySlug']]
            extra = f'<br>Also in English · <a href="mpje-side-notes/{target}">{label}</a>'
        rows.append(f'<li><strong>{escape(topic["title"])}</strong><br>Learn · {units}{extra}</li>')
    bridge = (ROOT / 'bridge-lessons.html').read_text(encoding='utf8')
    return scope_notes() + bridge + f'''<details class="guide-gaps"><summary>How do the older English Side Notes fit in?</summary>
<p>The <a href="mpje-side-notes/">original library</a> has English guides for {len(topics)-len(rows)} of {len(topics)} topics.
The topics below lack dedicated English chapters. Some appear in parts of other guides. Use the links to fill gaps in your reading.</p>
<ul>{"".join(rows)}</ul><p>This is a library comparison. It does not establish full exam coverage.
Check the <a href="https://nabp.pharmacy/programs/examinations/mpje/prepare-for-the-exam/">NABP guide for your test date</a>
and the <a href="https://www.mass.gov/doc/multistate-pharmacy-jurisprudence-examination-mpje-review-information/download">Massachusetts Board reading list</a>.</p></details>''' + exam_reading()
