"""Build a two-pass practice route from the reviewed question links."""
import json
import re
from html import escape
from pathlib import Path


def pairs():
    guide = Path('docs/retake-v11/DISPENSING_OPERATIONS.md').read_text(encoding='utf8')
    plan = json.loads(Path('docs/retake-v10/curriculum.json').read_text(encoding='utf8'))
    topics = {r['code']: r['units'] for r in plan['blueprint']['map'] if r['code'][0] in '34'}
    prompts = dict(re.findall(r'^- \*\*(C\d\d\.\d\d)\*\* (.+)$', guide, re.M))
    seen, codes = set(), set()
    for line in guide.splitlines():
        if not line.startswith(('| 3.', '| 4.')):
            continue
        _, code, unit, prompt, first, second, _ = map(str.strip, line.split('|'))
        assert prompt and unit in topics[code]
        codes.add(code)
        links = []
        for letter, cell in zip('AB', (first, second)):
            match = re.fullmatch(
                r'\[([AB]) · ([458]) (single|SATA)\]\(https://woojunxnam\.github\.io/oddments/'
                r'(learn/(C\d\d\.\d\d)\.html#(V11-[\w-]+))\)', cell)
            assert match, cell
            label, size, kind, path, uid, key = match.groups()
            assert label == letter and uid == unit and key not in seen
            seen.add(key)
            links.append((path, uid, key, int(size), kind))
        yield code, unit, prompt, links, prompts.pop(unit)
    assert not prompts
    assert len(seen) == 40 and codes == set(topics) and len(codes) == 15


def render():
    blocks = ['''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Paired practice · MA MPJE</title>
<link rel="stylesheet" href="retake/styles.css"><link rel="stylesheet" href="assets/course.css"><link rel="stylesheet" href="assets/learning-tools.css" data-oddments-tools><script src="assets/learning-tools.js" defer data-oddments-tools></script></head>
<body><main class="course reader"><nav><a href="./#learn">Learn</a> · <a href="./#practice">Practice</a></nav>
<h1>Dispensing &amp; Operations</h1>
<p>Study Preview · 20 pairs · 40 existing questions · Unscored</p>
<p>Try A today. Before submitting, name the fact that changes your answer. Read the explanation for every choice you missed or guessed. Use Back to return here. Tomorrow, try B without the notes and explain the difference.</p>
<p>These pairs emphasize C06 and follow <a href="https://nabp.pharmacy/programs/examinations/mpje/competency-statements/">NABP topics before March 2027</a>. The mix is for review. It cannot predict a score. SATA means select all that apply.</p>
<nav class="launch"><a href="#dispensing">Dispensing · 8 pairs</a><a href="#operations">Operations · 12 pairs</a></nav>
<div id="pairs">''']
    for index, (code, unit, prompt, links, review) in enumerate(pairs(), 1):
        if index == 1:
            blocks.append('<h2 id="dispensing">Dispensing Requirements</h2>')
        if index == 9:
            blocks.append('<h2 id="operations">Pharmacy Operations</h2>')
        blocks.append(f'<section id="pair-{index}"><small>{unit} · Topic {code}</small>'
                      f'<h3>{index}. {escape(prompt)}</h3><div class="launch">')
        for label, (path, _, _, size, kind) in zip('AB', links):
            mode = 'SATA' if kind == 'SATA' else 'single answer'
            blocks.append(f'<a href="{path}" aria-label="Pair {index} {label}, {size} options, {mode}">'
                          f'{label} · {size} options · {mode}</a>')
        blocks.append('</div><details><summary>After both attempts</summary>'
                      f'<p>{escape(review)}</p></details></section>')
    blocks.append('</div><a href="./#practice">Review missed or uncertain questions in Practice</a></main></body></html>')
    return '\n'.join(blocks) + '\n'
