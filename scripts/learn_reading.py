"""Static first reading and worked contrasts for the MA Learn pages."""
import csv
import hashlib
import json
from html import escape
from pathlib import Path
import re

from v14_study import extras, notes, rich

ROOT = Path('docs/retake-v11')
NOTES = notes()
# Topics that a pharmacist almost never decides. The page tells the reader to learn them last.
MINOR = json.loads(Path('docs/retake-v14/minor-topics.json').read_text(encoding='utf8'))
LATER = '<p class="later"><strong>Learn this last.</strong> Pharmacists rarely face this topic. Learn the other topics first.</p>'
PLAIN = {}
for uid, note in NOTES.items():
    PLAIN[uid] = {anchor: (part['q'], part['a']) for anchor, part in note['sections'].items()}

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

TERMS = {uid: note['terms'] for uid, note in NOTES.items()}
assert TERMS.keys() == GUIDES.keys() == PLAIN.keys()


def reading_revision(uid, unit):
    assert list(PLAIN[uid]) == [s['anchor'] for s in unit['sections']], uid
    content = [unit, NOTES[uid]]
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


def comparison(table):
    if not table:
        return ''
    head = ''.join(f'<th scope="col">{rich(x)}</th>' for x in table['head'])
    rows = ''.join('<tr>' + ''.join(
        f'<th scope="row">{rich(x)}</th>' if not i else f'<td data-label="{escape(table["head"][i])}">{rich(x)}</td>'
        for i, x in enumerate(row)) + '</tr>' for row in table['rows'])
    return (f'<table class="compare"><caption>{rich(table["title"])}</caption>'
            f'<thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table>')


def opening(uid, unit):
    note = NOTES[uid]
    sections = unit['sections']
    terms = ''.join(f'<dt>{rich(term)}</dt><dd>{rich(meaning)}</dd>' for term, meaning in note['terms'])
    words = set(re.findall(r'\b[A-Z]{2,}\b', json.dumps(note, ensure_ascii=False)))
    known = {term for term, _ in note['terms']}
    for key in sorted(words.intersection(SHORT_FORMS) - known):
        terms += f'<dt>{key}</dt><dd>{SHORT_FORMS[key]}</dd>'
    links = ''.join(f'<li><a href="#{a}">{escape(q)}</a></li>' for a, (q, _) in PLAIN[uid].items())
    new = extras(note).values()
    added_links = ('<details class="added"><summary>' + (f'{len(new)} added topics' if len(new) > 1 else '1 added topic') + '</summary><ol>' +
                   ''.join(f'<li><a href="#{x["anchor"]}">{escape(x["q"])}</a></li>' for x in new) + '</ol></details>') if new else ''
    return f'''<div class="first-read"><p class="start">{rich(note["start"])}</p>
<div class="unit-actions"><a class="go" href="../?unit={uid}#practice">Practice this unit</a>
<button type="button" id="cover" aria-pressed="false" hidden>Hide answers and test myself</button></div>
{comparison(note.get("compare"))}
<details class="words"><summary>Words to know</summary><dl>{terms}</dl></details>
<details id="contents"><summary>All {len(sections)} questions in this unit</summary><ol>{links}</ol></details>{added_links}</div>
<p class="notice"><strong>Study Preview.</strong> The author checked this unit against the sources. No independent reviewer has approved it. {escape(unit["limits"]) if unit.get("limits") else ""}</p>'''


def closing(uid, count):
    """End of the reading: one clear next step."""
    return f'''<div class="unit-end"><label><input type="checkbox" id="read-unit"> I finished reading this unit</label>
<p id="unit-status" role="status"></p>
<a class="go" href="../?unit={uid}#practice">Practice this unit</a></div>'''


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


def fold(uid, anchor, question, html):
    """Close the topics that a pharmacist rarely meets. The page opens one when a link points to it."""
    # C06.03 stays as its blind reader saw it. Fold it when that page next gets a new reader.
    if f'{uid}#{anchor}' not in MINOR or uid == 'C06.03':
        return html
    return f'<details class="later"><summary><strong>Learn this last</strong> {escape(question)}</summary>\n{html}</details>\n'


def section(uid, part, drills, source, example=''):
    """One topic: question, answer, what to memorize, then the complete rule once."""
    anchor = part['anchor']
    topic = drills[uid].get(anchor)
    focus = topic['focus'] if topic else ''
    note = NOTES[uid]['sections'][anchor]
    held = f'learn/{uid}.html#{anchor}' in pending
    caution = ''
    if held:
        caution = '<p class="hold"><strong>HOLD: this legal question is still open.</strong> The sources do not fully agree. Do not memorize an answer yet.</p>'
    elif not topic:
        caution = '<p class="open-point"><strong>Partly checked.</strong> At least one detail here still needs legal review. Learn the idea and confirm details in the source.</p>'
    if f'{uid}#{anchor}' in MINOR:
        caution += LATER
    keys = ''.join(f'<li>{rich(k)}</li>' for k in note['key'])
    label = 'What we know so far' if held else 'Memorize'
    extra = ''
    if note.get('example'):
        extra += f'<p class="illustration"><strong>Example</strong> {rich(note["example"])}</p>'
    if note.get('trap'):
        extra += f'<p class="trap"><strong>Watch out</strong> {rich(note["trap"])}</p>'
    if note.get('more'):
        # Rules added after V11. Each one carries its own official source.
        extra += '<div class="more"><strong>Also know</strong><ul>' + ''.join(
            f'<li>{rich(text)} <a href="{escape(url)}">{escape(name)}</a></li>' for text, name, url in note['more']) + '</ul></div>'
    if note.get('update'):
        # A second look at an open point. It does not approve or remove the HOLD in the frozen register.
        again = note['update']
        extra += (f'<details class="update"{" open" if held else ""}><summary>Side point, checked again {again["date"]}{": still open" if again["open"] else ""}</summary>{rich(again["text"])} '
                  f'<a href="{escape(again["url"])}">{escape(again["source"])}</a>' +
                  (f'<p><strong>Still open:</strong> {rich(again["open"])}</p>' if again['open'] else '') + '</details>')
    full = ''
    if note.get('correction'):
        # The V11 text below is frozen evidence, so a legal correction sits above it.
        fixed = note['correction']
        full += (f'<div class="correction"><strong>Corrected {fixed["date"]}.</strong> {rich(fixed["text"])} '
                 f'<a href="{escape(fixed["url"])}">{escape(fixed["source"])}</a></div>')
    if topic and not held:
        full += f'<div class="takeaway"><strong>{escape(part["memory"])}</strong></div>'
    for field in ('intro', 'detail'):
        full += ''.join(paragraphs(part[field], focus))
    if not (topic and not held):
        full += f'<div class="rest">{escape(part["memory"])}</div>'
    return fold(uid, anchor, note['q'], f'''<section id="{anchor}" tabindex="-1"><h2>{escape(note["q"])}</h2>
{caution}<div class="answer"><p class="plain">{rich(note["a"])}</p>
<div class="key"><strong>{label}</strong><ul>{keys}</ul></div>{extra}</div>
<details class="rule-text"><summary>Full rule and source</summary><h3>{escape(part["title"])}</h3>
{full}{example}{source}</details></section>\n''')


def added_topics(uid):
    """Topics from the official outline and the Board reading list that the V11 lessons did not teach."""
    html = ''
    for x in extras(NOTES[uid]).values():
        keys = ''.join(f'<li>{rich(k)}</li>' for k in x['key'])
        more = f'<p class="illustration"><strong>Example</strong> {rich(x["example"])}</p>' if x.get('example') else ''
        more += f'<p class="trap"><strong>Watch out</strong> {rich(x["trap"])}</p>' if x.get('trap') else ''
        links = ' · '.join(f'<a href="{escape(url)}">{escape(name)}</a>' for name, url in x['sources'])
        html += fold(uid, x['anchor'], x['q'], f'''<section id="{x["anchor"]}" class="added-topic" tabindex="-1"><h2>{escape(x["q"])}</h2>
{LATER if f'{uid}#{x["anchor"]}' in MINOR else ''}<div class="answer"><p class="plain">{rich(x["a"])}</p>
{comparison(x.get("table"))}<div class="key"><strong>Memorize</strong><ul>{keys}</ul></div>{more}</div>
<p class="cite">Added topic · {links}</p></section>\n''')
    return html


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
