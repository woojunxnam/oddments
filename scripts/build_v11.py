"""Generate the Learn directory and the scoped MA labeling reader."""
import argparse
import csv
from learn_reading import added_topics, next_unit, reading_revision, GUIDES, opening, closing, section, gaps
from v14_study import FLAG_REVISIONS, build_deck
from v11_drills import build_drills, worked_examples
from v11_operations import build_operations
import v11_sata
import v11_applied
import v11_pairs
import v12_core
from ma_readers import orders
import json
import re
from html import escape as e
from pathlib import Path

parser = argparse.ArgumentParser()
parser.add_argument('--write', action='store_true')
args = parser.parse_args()


def load(path):
    return json.loads(Path(path).read_text(encoding='utf8'))


def emit(path, text):
    target = Path(path)
    if args.write:
        target.write_text(text, encoding='utf8', newline='\n')
    elif target.read_text(encoding='utf8') != text:
        raise SystemExit('Stale ' + path)


curriculum = load('docs/retake-v10/curriculum.json')
chapters = curriculum['chapters']
topics = load('docs/retake-v11/asset-crosswalk.json')['topics']
unit = load('docs/retake-v11/units/C04.04.json')
examples = worked_examples(load)
rev = reading_revision('C04.04', unit)
sections = unit['sections']
bank = load('site/retake/content.json')
sources = {x['id']: x['url'] for x in bank['sources']}
for key, href in unit.get('sources', {}).items():
    assert key not in sources and href.startswith('https://')
    sources[key] = href
questions = {x['id']: x for x in bank['questions']}
cards = {x['id']: x for x in load('site/retake/study-data.json')['cards']}
routes = {}
deck = []
drills = build_drills(load, emit)
assert drills.keys() == GUIDES.keys()
body = table = ''
for item in sections:
    anchor, owner = item['anchor'], item['owner']
    if item['question']:
        q = questions[item['question']]
        assert q['revision'] == item['questionRevision']
        routes[q['id']] = [anchor, owner, q['revision']]
    if item['card']:
        card = cards[item['card']]
        assert card['status'] == 'study' and card['revision'] == item['cardRevision']
        deck.append([card['id'], card['revision'], anchor])
    extra = ''
    for key, label in item.get('also', []):
        extra += f' · <a href="{e(sources[key])}">{e(label)}</a>'
    if anchor in ('central-fill', 'institution'):
        extra = f' · <a href="{sources["FED-1306-24"]}">§1306.24</a> · <a href="{sources["FED-1306-14"]}">§1306.14</a>'
    cite = (f'<p><a class="cite" href="{e(sources[item["source"]])}">{e(item["citation"])}</a>{extra}</p>')
    body += section('C04.04', item, drills, cite, examples.get(('C04.04', anchor), '')).replace(
        '</section>', '<a class="back" href="#quiz">Return to quiz</a></section>')
    table += f'<tr><th scope="row"><a href="#{anchor}">{e(item["title"])}</a></th><td>{e(item["memory"])}</td></tr>\n'
assert len(routes) == len(deck) == 8
cases = ''
for case in unit['cases']:
    note = next(x for x in sections if x['anchor'] == case['anchor'])
    assert case['rule'] in note['refs'] and case['status'] == 'AUDIT_PENDING'
    assert [c[0] for c in case['choices']] == list('ABCD') and case['answer'] in 'ABCD'
    options = ''.join(f'<li>{e(text)}</li>' for _, text, _ in case['choices'])
    why = ''.join(f'<li>{e(reason)}</li>' for _, _, reason in case['choices'])
    cases += f'''<article id="{case['id']}" data-answer="{case['answer']}" data-version="{FLAG_REVISIONS['C04.04']}" data-bank="original"><h3>{e(case['stem'])}</h3><ol type="A">{options}</ol>
<details><summary>Review answer</summary><p>Proposed answer · {case['answer']}</p>
<ol type="A">{why}</ol><a href="#{case['anchor']}">{e(note['citation'])}</a></details></article>'''
url = 'learn/C04.04.html'
challenges = v11_applied.combined()
operations = build_operations(chapters, cards, load, emit, examples, challenges, drills)


def link(scope, label):
    return f'<a href="{url}?scope={scope}#quiz">{e(label)}</a>'


build_deck(emit, chapters, drills, challenges)
with open('docs/retake-v11/legal-dispositions.csv', encoding='utf-8-sig') as f:
    held = sum(r['currentLegalStatus'] in ('REVISE', 'HOLD') for r in csv.DictReader(f))
toc = """<div class="course"><p>Each unit starts with short answers and the points to memorize. Open the full rule when you need the exact wording and the source.</p>
<p class="reading-status">Every unit is a Study Preview. No independent reviewer has approved the notes.</p>
<div class="launch"><a id="resume" data-resume href="learn/C04.04.html">Start C04.04 · Patient labels</a></div>
<label for="unit-search">Search units</label> <input type="search" id="unit-search" placeholder="Try labeling, PMP or C04">
<p role="status" id="unit-count">60 units</p>"""
reference = (f'<p class="reading-status">740 sections · Study Preview. {held} legal questions are on HOLD because the sources do not settle them. '
             'No unit has final independent approval. Check open points against official sources before your exam.</p>'
             '<details class="more-tools" id="reference"><summary>Regulations, exam outline and open legal questions</summary>'
             + gaps(topics) +
             '<p><a href="study-boundaries.html">Reading rules in context</a> · Compare sources and work through exceptions.</p>')
practice = """<div class="study" id="study"><p id="storage-off" hidden>This browser is blocking storage. Your answers will be lost when you close the page.</p>
<div id="launcher"><div class="pick"><label for="scope">Topic</label><select id="scope" disabled><option value="">All chapters</option><option value="time">Deadlines and renewals · all chapters</option></select>
<label for="size">Questions</label><select id="size" disabled><option>5</option><option selected>10</option><option>20</option></select></div>
<p id="scope-count" role="status"></p>
<div class="actions"><button type="button" class="go" id="start" disabled>Start</button><button type="button" id="focus-start" disabled hidden>Practice my focus areas</button><button type="button" id="resume-round" hidden></button>
<button type="button" id="review-start" disabled>Review missed and unsure</button><button type="button" id="weak-start" disabled>Practice my weakest units</button></div>
<p id="focus-note" hidden></p>
<p id="launch-status" role="status"></p>
<details><summary>How practice works</summary><p>A round from all chapters follows the NABP exam weights. Before March 1, 2027: licensure and staff 22%, pharmacist practice 33%, dispensing 24%, operations 21%. From that date: 30%, 30%, 20% and 20% for the four new domains. </p><p>First, answer from the facts in the question. Then say how sure you are. A miss or an unsure answer comes back the next day. After a correct, sure answer, the question comes back after 1, 3, 7 and then 14 days.</p>
<p>A round mixes questions that are due with new ones. It never shows two questions on the same rule unless you ask for one. New questions are Study Previews. No independent reviewer has approved them.</p></details></div>
<div id="stage"></div></div>
<details class="more-tools" id="more-practice"><summary>More practice sets</summary>
<p class="notice">These are older questions. Some of them name a law and ask what it says. The real exam does not ask that way. For cases in exam style, use the practice above.</p>"""
practice += '<div class="course"><h2>Practice by decision</h2><p>Study Preview · Every unit includes original unscored cases. Mix chapters or focus on one unit. The separate label quiz uses existing questions and saves its own results.</p>'
practice += """<div class="drill" data-drill="topics" hidden>
<h3>Practice across chapters</h3>
<p>For MA vs Federal, name the federal rule, check the Massachusetts requirement, then decide what the pharmacy can do. Choose All chapters to mix dispensing and operations.</p>
<p>Try a short answer before reading the explanation. Flag a miss or an uncertain answer to revisit it here. These overlapping study groups are unscored Study Previews.</p>
<label>Focus <select>
<option value="C02.03 C03.02 C03.03 C03.04 C04.01 C04.02 C04.03 C04.04 C04.05 C04.07 C05.01 C09.01">Dispensing requirements</option>
<option value="C04.06 C04.08 C06 C07 C08 C09.02">Pharmacy operations</option>
<option value="C01 C07.01 C07.02">Licensure and personnel</option>
<option value="C02 C03 C05 C09">Pharmacist practice</option>
<option value="C">All chapters</option>
</select></label></div>"""
priorities = {'C04': '★★', 'C06': '★★', 'C07': '★★', 'C08': '★'}
focus_labels = {'★★': 'Study first', '★': 'Review next'}


def priority_badge(stars):
    return (f'<span class="study-stars" role="img" aria-label="{focus_labels[stars]}">'
            f'{stars}</span>')


legend = ('<p class="study-key"><strong>Study priority</strong> ' +
          ' '.join(f'<span>{priority_badge(stars)} {label}</span>' for stars, label in focus_labels.items()) +
          '</p>')
emit('site/ma-core.html', v12_core.render())
emit('site/ma-orders.html', orders())
emit('site/assets/ma-supplement.mjs', v12_core.supplement())
reference += """<h3>Massachusetts regulations · Study Preview</h3>
<p><a href="ma-247.html">247 CMR · Board practice and pharmacy operations</a><br>
<a href="ma-247.html#compare">Massachusetts vs Federal · Six decisions</a><br>
<a href="ma-105.html">105 CMR · 700, 720, 721 and 722</a><br>
<a href="ma-core.html#authority">Other statutes and federal sources</a> · <a href="ma-core.html#week">Seven-day study routine</a></p>"""
reference += '<p><a href="ma-core.html">★ Core decisions · Labels, operations and common traps</a></p>'
toc += legend
options = ''
for chapter in chapters:
    available = [u for u in chapter['units'] if u['id'] in operations or u['id'] == 'C04.04']
    if available:
        stars = priorities.get(chapter['id'], '')
        label = ' '.join(filter(None, [chapter['id'], stars]))
        options += f'<option value="{chapter["id"]}">{label} · {e(chapter["title"])}</option>'
        for u in available:
            options += f'<option value="{u["id"]}">{u["id"]} · {e(u["title"])}</option>'
practice += '''<a class="hub-card" href="mixed-120.html"><strong>Mixed 120 · Timed practice exam</strong>
<span>150 minutes · Reuses released questions · Resume or review your first attempt</span></a>'''
emit('site/paired-practice.html', v11_pairs.render())
practice += '''<a class="hub-card" href="paired-practice.html"><strong>Dispensing &amp; Operations · Paired practice</strong>
<span>Try A today and B tomorrow · 20 pairs including all eight C06 units · Unscored</span></a>'''
round_total = sum(len(t['items']) for t in v12_core.topics)
individual_total = sum('lesson' in q for t in v12_core.topics for q in t['items'])
practice += f'''<section id="workshop" class="reader"><h3>Unscored study rounds</h3>
<p>Submit each response to compare it with the proposed key. Misses are flagged for review. You can mark uncertainty or clear a flag. Review flags stay on this device. No scores or exam history change.</p>
<button id="round-challenge" disabled type="button">Start 8-option practice</button> <label>Selection <select id="round-scope"><option value="">Mixed · all available units</option>{options}</select></label>
<label>Questions <select id="round-size"><option>5</option><option>10</option><option>20</option><option>40</option><option>60</option><option value="100">Up to 100</option><option value="{round_total}">Up to {round_total}</option></select></label>
<p>{round_total} round-only questions include {individual_total} with individual notes and two case-specific follow-ups. Unseen means you have not opened the question on this device. The same rule may appear in a different case.</p>
<label>Include <select id="round-filter"><option value="">All chapter examples</option><option value="new">Original four-option cases</option>
<option value="latest">Latest batch · unseen</option>
<option value="eight">Round-only · 8-option SATA (unseen)</option><option value="personal">Round-only · unseen with individual notes</option><option value="fresh">Round-only · unseen</option><option value="daily">Daily · due + unfinished + unseen</option>
<option value="ma">Round-only · MA requirements (unseen)</option>
<option value="both">Round-only · MA + Federal sources (includes repeats)</option>
<option value="regulations">Round-only · 247 and 105 CMR topics (includes repeats)</option>
<option value="transfer">Round-only · Unseen cases on past mistakes</option>
<option value="focus">Round-only · Dispensing and operations (unseen)</option>
<option value="revised">Revised cases · Staffing, dispensing and operations</option>
<option value="due">Round-only · due</option><option value="repeat">Round-only · seen</option>
<option value="five">5 options · Applied cases ({v11_applied.count(challenges, 5)})</option>
<option value="challenge">8 options · Select all that apply ({v11_applied.count(challenges, 8)})</option>
<option value="sata">Select all that apply · All lengths</option>
<option value="speed">Speed Run · From the notes</option>
<option value="missed">Missed</option><option value="unsure">Uncertain</option>
<option value="flagged">Missed or uncertain</option><option value="earlier">Flagged in earlier unit revisions</option></select></label>
<button id="round-start" disabled>Start round</button>
<p><button id="round-latest" disabled>Latest batch · unseen</button> <button id="round-personal" disabled>Unseen with individual notes</button> <button id="round-fresh" disabled>New round-only cases</button> <button id="round-daily" disabled>Daily mix</button>
<button id="round-transfer" disabled>Test a past mistake with a new case</button>
 <a href="ma-core.html">Core decisions</a></p>
<p>Unscored study sets · <a href="ma-247.html#challenge">247 CMR SATA</a> · <a href="ma-105.html#challenge">105 CMR SATA</a> · <a href="ma-orders.html">Revised inventory and ordering cases</a></p>
<details><summary>How to study with these questions</summary>
<p>Start with five unfamiliar cases. Before looking at the choices, say who must act, what starts the clock and what changes the answer. Choose your confidence before submitting.</p>
<p>After a miss or a guess, name the decisive fact. Try both follow-ups before revealing their answers. Tomorrow, use the past-mistake button before rereading the note. It selects a different, unseen case on the same topic when available, one per topic. Then use Daily mix to revisit the original.</p>
<p>Keep a short list of errors you made confidently. Compare the relevant state and federal sections before memorizing a number. Spacing and self-testing have <a href="https://pubmed.ncbi.nlm.nih.gov/37615780/">research support in health professions education</a>. This schedule is a study aid, not a pass prediction.</p></details>
<p>Round-only cases use separate questions for labels, management, orders, inventory, hazardous drugs, practitioner authority, STI services and compounding. Choose Mixed for all topics. Confidence and first attempts stay on this device. Review misses and guesses tomorrow. Confident correct answers progress through 1, 3, 7 and 14 days. Retrying early cannot advance a review.</p>
<p id="round-counts" aria-live="polite"></p>
<details><summary>My round-only review log</summary>
<p>First and latest submissions for the selected scope, ordered by due date. Time includes pauses while the question is open. Tag the reason after Submit. The tag stays until you change it.</p>
<ol id="round-log"></ol></details>
<p role="status" id="round-status"></p><div id="round-item"></div>
<button id="round-next" hidden>Next case</button></section>'''
practice += link('mixed', f'Mixed · Orders, dispensing records and labels ({len(routes)})') + legend
for chapter in chapters:
    cid = chapter['id']
    stars = priorities.get(cid)
    title = cid + (' ' + priority_badge(stars) if stars else '') + ' · ' + e(chapter['title'])
    toc += f'<details data-chapter{" open" if cid == "C04" else ""}><summary>{title}</summary>'
    practice += f'<details><summary>{title}</summary>'
    count = sum(owner.startswith(cid) for _, owner, _ in routes.values())
    if any(u.startswith(cid) for u in operations):
        practice += f'<p>{sum(n for u, n in operations.items() if u.startswith(cid)) + (len(unit["cases"]) if cid == "C04" else 0)} unscored worked examples across the available units.</p>'
    if count:
        practice += link(cid, f'All available in {cid} ({count})')
    for u in chapter['units']:
        uid = u['id']
        label = uid + ' · ' + e(u['title'])
        count = sum(owner == uid for _, owner, _ in routes.values())
        if uid not in operations or count:
            practice += '<p>' + (link(uid, f'{uid} · {u["title"]} ({count})') if count else label + ' —') + '</p>'
        if uid in operations:
            practice += f'<a href="learn/{uid}.html#quiz">{uid} · {operations[uid]} worked examples</a>'
            entry = f'<a href="learn/{uid}.html">{label}</a>'
        elif uid == 'C04.04':
            entry = f'<a href="{url}">{label}</a>'
        elif cid in ('C01', 'C02', 'C03'):
            section = {'C02.01':'#c02-foundations', 'C02.03':'#c02-chemicals',
                       'C03.03':'#c03-legitimacy'}.get(uid, '')
            if cid == 'C01':
                section = '#' + uid.lower().replace('.', '-')
            entry = label + f' · <a href="retake/v10-{cid.lower()}.html{section}">Chapter draft</a>'
        else:
            entry = label + ' · Planned'
        originals = [(f"retake/{x['originalGuide']}", x['title']) for x in curriculum['legacySessions']
                     if uid == x['owner']]
        originals.extend((t['englishHref'], t['title']) for t in topics
                         if t['englishHref'] and uid in t['candidateUnits'])
        resources = ' · '.join(f'<a href="{e(path)}">{e(title)}</a>' for path, title in originals)
        if resources:
            resources = '<small>Original references · ' + resources + '</small>'
        core = next((t['items'][0]['id'] if 'lesson' in t['items'][0] else t['id']
                     for t in v12_core.topics if t['unit'] == uid), None)
        core_link = ''
        if core:
            core_link = f'<small><a href="ma-core.html#{core}">Core decisions · Recall and traps</a></small>'
        extension = {
            'C01.06': ('247', 30, 'Staffing ratios and dedicated training'),
            'C06.04': ('105', 26, 'State and federal inventory dates'),
            'C06.05': ('105', 23, 'Personnel and parcel security')
        }.get(uid)
        if extension:
            code, section, topic = extension
            resources += f'<small><a href="ma-{code}.html#law-{section}">{code} CMR · {topic}</a></small>'
        toc += f'<div data-unit="{uid}">{entry}<p class="unit-question">{e(GUIDES[uid][0])}</p><details><summary>Scope and references</summary><small>{e(u["scope"])}</small>{core_link}{resources}</details></div>'
    checks = [i for uid, topics in drills.items() if uid.startswith(cid)
              for topic in topics.values() for i in topic['items']]
    n_cases = sum(i['kind'] == 'Case' for i in checks)
    n_variants = sum(i['kind'] == 'What changes?' for i in checks)
    n_decisions = sum(i['kind'] == 'Practice decisions' for i in checks)
    n_recall = sum(i['kind'] == 'Recall' for i in checks)
    control = (f'<div class="drill" data-drill="{cid}"><strong>Test yourself · {cid}</strong>'
               f'<p>{n_cases} short cases · {n_variants} decision checks · {n_decisions} practice decisions · {n_recall} recall prompts · Unscored Study Preview</p>'
               f'<a href="learn/{chapter["units"][0]["id"]}.html#quiz">Open first unit quiz</a></div>')
    practice += control
    practice += '</details>'
    toc += '</details>'
toc += reference + """<h3>Comprehensive assessment</h3><div class="launch"><a href="#practice">Main A–H and mixed exams</a>
<a href="retake/diagnostic.html">Baseline 60</a><a href="retake/mock.html">Retake A</a>
<a href="retake/mock-b.html">Retake B</a><a href="retake/mock-c.html">Retake C</a><a href="retake/mock-d.html">Retake D · New cases</a></div>
<h3>Review &amp; memorization</h3><div class="launch"><a href="learn/C04.04.html#recall">Label recall</a>
<a href="retake/recall.html">All recall</a><a href="retake/master-tables.html">Master tables</a>
<a href="retake/drug-schedule-lab.html">Drug lab</a><a href="retake/speed-run/">Speed Run</a></div>
</details></div>"""
review = """<div class="study"><div class="actions"><a class="go" href="#practice" data-go="review" data-due>Review</a> <a href="#practice" data-go="weak">Practice my weakest units</a></div>
<h2>Keep a copy of your progress</h2><p>Your progress is stored only in this browser. Save a file before you clear browser data or change devices. Loading a file adds to your record and deletes nothing.</p>
<div class="actions"><button type="button" id="save-backup">Save progress to a file</button><label class="file">Load a saved file <input type="file" id="load-backup" accept="application/json,.json"></label></div>
<p id="backup-status" role="status"></p></div>
<details class="more-tools"><summary>Review tools for labels and older unit quizzes</summary><div class="course"><a href="learn/C04.04.html?mode=review#quiz">Incorrect or uncertain · Labeling preview</a> · <a href="learn/C04.04.html#recall">Due recall</a><p><a href="#practice" data-review="missed">Missed study cases</a> · <a href="#practice" data-review="unsure">Uncertain study cases</a></p></div></details>"""
hub = Path('site/index.html').read_text(encoding='utf8')
if 'assets/course.css' not in hub:
    hub = hub.replace('</head>', '<link rel="stylesheet" href="assets/course.css"><script defer src="assets/course.js"></script></head>')
hub = re.sub(r'(<h1 id="learn-heading">).*?</div>', r'\1Study notes</h1></div>', hub, count=1)
for name, html in [('learn', toc), ('practice', practice + '</div></details>'), ('review', review)]:
    marker = f'<!-- course-{name} -->'
    hub = re.sub(marker + '.*?<!-- end-course -->', '', hub, flags=re.S)
    pos = hub.index('</div>', hub.index(f'id="{name}-heading"')) + 6
    hub = hub[:pos] + marker + html + '<!-- end-course -->' + hub[pos:]
emit('site/index.html', hub)
emit('site/' + url, f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Patient labels · C04.04 · Massachusetts MPJE</title>
<link rel="stylesheet" href="../retake/styles.css"><link rel="stylesheet" href="../assets/course.css"><link rel="stylesheet" href="../assets/study.css">
<script defer src="../retake/app.js"></script><script type="module" src="../assets/unit.mjs"></script><link rel="stylesheet" href="../assets/learning-tools.css" data-oddments-tools><script src="../assets/learning-tools.js" defer data-oddments-tools></script></head>
<body><main class="course reader" data-unit-id="C04.04" data-revision="{rev}">
<nav class="unit-top"><a href="../#learn">← All units</a><span>C04.04</span><a href="../?unit=C04.04#practice">Practice</a></nav>
<h1>What belongs on the patient’s label?</h1>
{opening('C04.04', dict(unit, limits='State institutional exceptions, special products, USP details and full dating rules are still open. Do not use this page as a final dispensing checklist.'))}
{body}
{added_topics('C04.04')}{closing('C04.04', len(unit['cases']))}
{next_unit('C04.04')}
<details class="more-tools" id="more-tools"><summary>More drills and recall cards for this unit</summary>
<nav><a href="#memorize">Memory table</a> · <a href="#recall">Recall cards</a> · <a href="#quiz">Quiz</a> · <a href="#sources">Sources</a></nav>
<section id="memorize"><h2>Memorize by trigger</h2><table><thead><tr><th>Decision</th><th>What changes?</th></tr></thead><tbody>{table}</tbody></table></section>
<section id="recall"><h2>Recall without looking</h2><button id="due" disabled>Due only</button> <button id="all" disabled>All eight cards</button>
<p id="card" aria-live="polite">Loading recall…</p><button id="reveal" disabled>Reveal answer</button><div id="answer" hidden><p></p><a>Read the rule</a>
<div><button data-rating="again">Again</button> <button data-rating="hard">Hard</button> <button data-rating="good">Good</button></div></div></section>
<section id="quiz"><h2>Apply the rule</h2><p id="scope"></p><p id="storage-warning" role="status" hidden></p>
<label>Show <select id="practice-mode"><option value="all">All selected questions</option><option value="review">Incorrect or uncertain</option></select></label>
<p id="practice-first"></p><div id="question-dots"></div><div id="question-host" aria-live="polite"></div>
<p><a href="?scope=mixed#quiz">All eight boundary checks</a> · <a href="../retake/practice.html">Original ten and backup tools</a> · <a href="../retake/recall.html">Recall backup</a></p>
<noscript>Interactive review requires JavaScript. The lesson, table and worked cases remain available.</noscript></section>
<section id="cases"><h2>Try new situations</h2>
<p>Unscored author drafts awaiting independent review. Submit each response to see the explanation.</p>{v11_sata.jump('C04.04', challenges)}{cases}</section>
{v11_sata.render('C04.04', unit, challenges)}</details>
<section id="sources"><h2>Check the scope</h2>
<p>Federal comparisons use the December 10, 2026 eCFR edition. Use the linked provisions under each decision. For protected care, compare the <a href="{sources['MA-94C-21']}">updated state text</a> with the <a href="https://malegislature.gov/Laws/SessionLaws/Acts/2025/Chapter16">enacted amendment, §§7 and 27</a>. The older consolidated text omits the change. The <a href="https://malegislature.gov/Laws/GeneralLaws/PartI/TitleII/Chapter19A/Section14">age definition</a> now says “older adult.”</p>
<p><a href="../notes/#chapter/label-interchange">Korean original</a> · <a href="../mpje-side-notes/label-interchange/">English original</a> · <a href="../retake/labeling.html">Retake guide</a></p>
<p>Related decisions · <a href="#order">C03.02 Order</a> · <a href="#record">C07.09 Records</a> · <a href="#interchange">C04.06 Interchange</a></p>
<nav><a href="C04.03.html">← C04.03 Transfers</a> · <a href="../#learn">All chapters</a> · <a href="C04.05.html">C04.05 Packaging →</a></nav></section>
<script type="application/json" id="unit-map">{json.dumps(dict(routes=routes, deck=deck))}</script>
</main></body></html>
""")

# Regulation pages embed excerpts of all generated units, including C04.04.
for code in ('247', '105'):
    emit('site/ma-' + code + '.html', v12_core.render(code))
