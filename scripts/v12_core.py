"""Render the same scoped explanations used in round feedback."""
import json
from html import escape as e
from pathlib import Path
from v12_regulations import chapter

topics = json.loads(Path('site/assets/ma-rounds.json').read_text(encoding='utf8'))
anchors = dict(access='print', pack='container', **{'practice-name': 'practice-name'},
               absence='absence-compare', change='transition', manager='manager',
               report='transition', paper='execute', lines='execute', count='measure',
               institution='institutional-order')
anchors.update(dict(zip(
    'validation auto-refill transfer-service pack-design deviation restock mail wall cold stock-bin remote-work records profile partial-ma equivalence hospital waiver'.split(),
    'facility on-duty service design emergency undispensed mail display temperature stock shared-work filing-groups profile state equivalence discharge-supply waiver-routes'.split())))
followups = json.loads(Path('site/assets/ma-followups.json').read_text(encoding='utf8'))
edits = json.loads(Path('site/assets/ma-revisions.json').read_text(encoding='utf8'))


def supplement():
    data = {t['id']:dict(t, **followups.get(t['id'], {})) for t in topics}
    revisions = {q['id']:dict(q, lesson={k:data[q['topic']][k] for k in
                 ('recall','response','follow','solution','note')}) for q in edits}
    return 'export const revisions = ' + json.dumps(revisions, ensure_ascii=False, indent=2) + ';\n' + (
        'export const followups = ' + json.dumps(followups, ensure_ascii=False, indent=2) + ';\n')


def render(code=None):
    cards = {}
    ordered = sorted(topics,key=lambda t:t['unit'])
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
<p><a href="{target}">Read {owner}</a> · {refs} · <a href="./#practice">Practice</a></p></section>'''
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
{''.join(cards.values())}</main></body></html>
'''
