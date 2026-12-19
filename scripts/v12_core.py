"""Render the same scoped explanations used in round feedback."""
import json
from html import escape as e
from pathlib import Path
from v12_regulations import chapter
from ma_readers import reviewed_book

topics = json.loads(Path('site/assets/ma-rounds.json').read_text(encoding='utf8'))
excerpts = json.loads(Path('docs/retake-v12/round-excerpts.json').read_text(encoding='utf8'))


def source_panels(topic):
    links = []
    for n, (url, quote) in enumerate(zip(topic['urls'], excerpts[topic['id']], strict=True), 1):
        links.append(f'<details class="source-text"><summary>Read source {n} excerpt</summary>'
                     f'<p>Selected wording only. Read the linked source for full conditions and exceptions.</p>'
                     f'<blockquote cite="{e(url)}">… {e(quote)} …</blockquote></details>')
    return ''.join(links)


anchors = dict(access='print', pack='container', **{'practice-name': 'practice-name'},
               absence='absence-compare', change='transition', manager='manager',
               report='transition', paper='execute', lines='execute', count='measure',
               institution='institutional-order')
anchors.update(dict(zip(
    'validation auto-refill transfer-service pack-design deviation restock mail wall cold stock-bin remote-work records profile partial-ma equivalence hospital waiver'.split(),
    'facility on-duty service design emergency undispensed mail display temperature stock shared-work filing-groups profile state equivalence discharge-supply waiver-routes'.split())))
anchors.update(dict(zip(
    'dur-gate profile-data offer-role consult-space qre-now qre-system inspection failover-vi format-choice order-fields exception-test emergency-call emergency-paper purpose stock-secure camera fed-loss liner pmp-scope pmp-audit'.split(),
    'screen history offer privacy notify analysis inspection failed-transmission format elements exceptions threshold timing-review shared ordinary after-hours clocks liner-route pmp-reach pmp-security'.split())))
followups = json.loads(Path('site/assets/ma-followups.json').read_text(encoding='utf8'))
edits = json.loads(Path('site/assets/ma-revisions.json').read_text(encoding='utf8'))


def latest_topics():
    files = sorted(Path('docs/retake-v12').glob('fresh[0-9][0-9]?-review.json'))
    batch = files[-1].name[:7]
    return [r['id'] for f in files if f.name.startswith(batch)
            for r in json.loads(f.read_text(encoding='utf8'))['reviews'] if r['verdict']=='KEEP']


def supplement():
    data = {t['id']:dict(t, **followups.get(t['id'], {})) for t in topics}
    staff = reviewed_book('247')['lessons']
    for topic, index in [('ordinary-team',29),('training-team',30)]:
        lesson = staff[index]
        data[topic] = dict(note=lesson['rule'], recall=lesson['question'], response=lesson['answer'],
                           follow='How does the policy apply during this shift?', solution=lesson['caseText'])
    for number in (43,44):
        lesson = staff[number-1]
        data[f'ops-{number}'] = dict(note=lesson['rule'], recall=lesson['question'], response=lesson['answer'],
                                     follow='Which details control the next step?', solution=lesson['caseText'])
    revisions = {q['id']:dict(q, lesson={k:data[q['topic']][k] for k in
                 ('recall','response','follow','solution','note')}) for q in edits}
    return 'export const excerpts = ' + json.dumps(excerpts, ensure_ascii=False, indent=2) + ';\n' + 'export const latestTopics = ' + json.dumps(latest_topics()) + ';\n' + 'export const revisions = ' + json.dumps(revisions, ensure_ascii=False, indent=2) + ';\n' + (
        'export const followups = ' + json.dumps(followups, ensure_ascii=False, indent=2) + ';\n')


def render(code=None):
    cards = {}
    ordered = []
    for topic in sorted(topics,key=lambda t:t['unit']):
        if 'lesson' not in topic['items'][0]:
            ordered.append(dict(topic, panels=source_panels(topic)))
            continue
        for i,item in enumerate(topic['items'],1):
            ordered.append(dict(topic, panels=source_panels(topic), **item['lesson'], id=item['id'], title=f"{topic['title']} · Case {i}"))
    for t in ordered:
        uid, slug = t['unit'], t['id']
        t = dict(t, **followups.get(slug, {}))
        owner = 'C07.04' if slug == 'auto-refill' else uid
        target = 'learn/' + owner + '.html'
        if slug in anchors:
            target += '#' + anchors[slug]
        refs = ' · '.join(f'<a href="{e(url)}">Source {n}</a>' for n, url in enumerate(t['urls'], 1))
        cards[slug] = f'''<section id="{slug}"><small>{uid} · {e(t["citation"])}</small>
<h2>{e(t["title"])}</h2><p><mark>{e(t["focus"])}</mark></p>
<p>{e(t["note"])}</p><details><summary>{e(t["recall"])}</summary><p>{e(t["response"])}</p></details>
<details><summary>{e(t["follow"])}</summary><p>{e(t["solution"])}</p></details>
<p><a href="{target}">Read {owner}</a> · {refs} · <a href="./#practice">Practice</a></p>{t['panels']}</section>'''
    if code:
        return chapter(code, cards)
    links = ' · '.join(f'<a href="#{t["id"]}">{t["unit"]}</a>' for i,t in enumerate(ordered)
                       if not i or ordered[i-1]['unit'] != t['unit'])
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Core decisions · MA MPJE</title>
<link rel="stylesheet" href="assets/learning-tools.css" data-oddments-tools>
<script src="assets/learning-tools.js" defer data-oddments-tools></script>
<style>body{{max-width:42rem;margin:auto;padding:1rem;font:1.1rem/1.6 system-ui;color:#172d45}}
a{{color:#10538e}}section{{padding:1.3rem 0;border-top:1px solid #c7d6e5}}mark{{background:#ffefa5}}
h2{{line-height:1.25;margin:.5rem 0}}section:target{{border-top:4px solid #176ba3}}</style></head><body>
<main><a href="./#learn">← Learn</a> · <a href="./#practice">Practice</a>
<h1>Core decisions</h1><p>MA MPJE · Unscored Study Preview · December 2026. Check the authority named in each prompt. Exam-date review remains open.</p>
<p>Cover the explanation. Say who acts, what triggers the rule and which detail would change your answer. Follow the lesson link for exceptions and the source links for the original text.</p>
<nav>{links}</nav><p>Start with labels and pharmacy operations. MOR means Manager of Record.</p>
<p><a href="ma-247.html">247 CMR</a> · <a href="ma-105.html">105 CMR</a></p>
<details><summary id="week"><strong>Seven days of decision practice</strong></summary>
<p>Each day, start with a new case about a past mistake, then do the reviews due today. Choose five unseen cases and explain why the nearest wrong choice fails. Mark guesses even when the answer matches. This is a suggested routine. Adjust the size to your time.</p>
<ol>
<li><a href="#order-fields">Read the order</a>. Which field is missing? Who can fix it? Compare the patient label separately.</li>
<li><a href="#failover-vi">Choose the route</a>. Explain why an electronic failure, an ordinary fax and an emergency call differ.</li>
<li><a href="#partial-ma">Split a fill</a>. Write the issue date and the trigger before calculating the balance deadline.</li>
<li><a href="#offer-role">Walk through pickup</a>. Name who can invite, who can counsel and who must perform the clinical review.</li>
<li><a href="#stock-secure">Close the store</a>. Separate state storage, video retention and federal loss notices.</li>
<li><a href="#qre-now">Respond to an error</a>. Write three headings on paper. Act now. Document. Prevent recurrence.</li>
<li>Mix all chapters. Revisit any confident misses in <a href="./#practice">My round-only review log</a>. For each, write a counterexample that changes the answer. Return to the full lesson for unresolved boundaries.</li>
</ol></details>
<details><summary id="authority"><strong>Which authority should I check next?</strong></summary>
<p>Read one row for each role in a scenario. A prescriber's duty and the dispensing pharmacy's duty may have different triggers. Identify the exact question before comparing federal and state text.</p>
<ul>
<li><a href="learn/C01.01.html#rule-maker">Board authority</a> · M.G.L. c.13 §§22–25A. For professional and facility licensure, study c.112 §§24–42D. Also check §12D when deciding <a href="learn/C04.06.html#scope">interchange</a>.</li>
<li><a href="learn/C03.03.html#shared">Controlled substances</a> · c.94C §§1–30. Connect prescriber authority and purpose to §§18–19, prescription requirements to §§20–23, and monitoring to §24A. Check the <a href="learn/C03.04.html#timing-review">unresolved oral follow-up comparison</a> before using a deadline.</li>
<li><a href="https://www.mass.gov/lists/pharmacy-practice-resources">Board policies and DCP circulars</a> · Check the date, affected setting, exceptions and whether a newer document replaced an earlier one.</li>
<li><a href="https://www.ecfr.gov/current/title-21/chapter-II">Federal controlled substance regulations</a> · Compare registration, security and records with ordering, prescribing and disposal. Also review FDA labeling, patient information, <a href="learn/C09.03.html">REMS and recalls</a>, packaging and applicable USP standards.</li>
</ul>
<p>Use the <a href="https://www.mass.gov/doc/multistate-pharmacy-jurisprudence-examination-mpje-review-information/download">Massachusetts Board reference list</a> and the <a href="https://nabp.pharmacy/programs/examinations/mpje/prepare-for-the-exam/">NABP guide for your testing date</a>. For a January 2027 MPJE, follow the pre-March 2027 competencies.</p></details>
{''.join(cards.values())}</main></body></html>
'''
