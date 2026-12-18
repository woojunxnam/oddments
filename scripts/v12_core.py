"""Render the same scoped explanations used in round feedback."""
import json
from html import escape as e
from pathlib import Path

topics = json.loads(Path('site/assets/ma-rounds.json').read_text(encoding='utf8'))
anchors = dict(access='print', pack='container', **{'practice-name': 'practice-name'},
               absence='absence-compare', change='transition', manager='manager',
               report='transition', paper='execute', lines='execute', count='measure',
               institution='institutional-order')


def render():
    cards = []
    for t in topics:
        uid, slug = t['unit'], t['id']
        target = 'learn/' + uid + '.html'
        if slug in anchors:
            target += '#' + anchors[slug]
        refs = ' · '.join(f'<a href="{e(url)}">Source {n}</a>' for n, url in enumerate(t['urls'], 1))
        cards.append(f'''<section id="{slug}"><small>{uid} · {e(t["citation"])}</small>
<h2>{e(t["title"])}</h2><p><mark>{e(t["focus"])}</mark></p>
<p>{e(t["note"])}</p><p><strong>Change one fact</strong> · {e(t["recall"])}</p>
<p><a href="{target}">Read {uid}</a> · {refs} · <a href="./#practice">Practice</a></p></section>''')
    links = ' · '.join(f'<a href="#{t["id"]}">{t["unit"]}</a>' for i,t in enumerate(topics)
                       if not i or topics[i-1]['unit'] != t['unit'])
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
{''.join(cards)}</main></body></html>
'''
