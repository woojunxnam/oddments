"""Keep source comparisons separate from exam items and scored recall."""
import csv
import hashlib
import json
from html import escape as esc


def build_boundaries(root, load, emit, units):
    packet = load(root/'reviews/teaching-boundaries.json')
    assert packet['independent'] == 'PENDING' and packet['scoring'] == 'EXCLUDED'
    assert packet['examDate'] == 'HOLD' and packet['status'] == 'SOURCE_COMPARISON'
    with (root/'rule-matrix.csv').open(encoding='utf8') as f:
        matrix = {r['requirementId']: r for r in csv.DictReader(f)}
    toc, content = [], []
    for i, card in enumerate(packet['cards'], 1):
        uid, anchor = card['target'].split('#')
        section, = [s for s in units[uid]['sections'] if s['anchor'] == anchor]
        text = json.dumps(section, sort_keys=True, ensure_ascii=False)
        assert hashlib.sha256(text.encode()).hexdigest() == card['sectionHash']
        assert set(card['refs']) <= matrix.keys()
        assert all(url.startswith(('https://malegislature.gov/', 'https://www.mass.gov/',
                                   'https://www.ecfr.gov/')) for url in card['sources'].values())
        sources = ' · '.join(f'<a href="{esc(url)}">{esc(name)}</a>' for name,url in card['sources'].items())
        title = esc(card['title'])
        table = ''
        if 'table' in card:
            headers, *rows = card['table']
            assert rows and all(len(row) == len(headers) for row in rows)
            table = f'<table aria-label="{title}"><thead><tr>'
            table += ''.join(f'<th scope="col">{esc(value)}</th>' for value in headers)
            table += '</tr></thead><tbody>'
            for label, *values in rows:
                table += f'<tr><th scope="row">{esc(label)}</th>'
                table += ''.join(f'<td>{esc(value)}</td>' for value in values) + '</tr>'
            table += '</tbody></table>'
        revision = hashlib.sha256(json.dumps(units[uid], sort_keys=True).encode()).hexdigest()[:16]
        toc.append(f'<li><a href="#case-{i}">{uid} · {title}</a></li>')
        content.append(f"""<section id="case-{i}">
<a href="learn/{uid}.html#{anchor}">Read {uid} · {esc(section['title'])}</a>
<aside class="boundary-note" data-reader="{uid}" data-target="{anchor}" data-version="{revision}">
<small>Study Preview · Source comparison · Unscored</small>
<h3>{title}</h3>
<p>{esc(card['case'])}</p>{table}<p>{esc(card['rule'])}</p>
<strong>{esc(card['q'])}</strong>
<details><summary>Check the reasoning</summary><p>{esc(card['answer'])}</p></details>
<small>{sources}</small></aside></section>""")
    emit('site/study-boundaries.html', f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Reading rules in context · MA MPJE</title>
<link rel="stylesheet" href="retake/styles.css"><link rel="stylesheet" href="assets/course.css"><link rel="stylesheet" href="assets/learning-tools.css" data-oddments-tools><script src="assets/learning-tools.js" defer data-oddments-tools></script></head>
<body><main class="course reader"><nav><a href="./#learn">Learn</a> · <a href="./#practice">Practice</a></nav>
<h1>Reading rules in context</h1>
<p>Study Preview · {packet['checked']}. Compare the actor, setting and action in each source.
Where authorities differ, keep the distinction open. These examples are pending independent review and an exam-date check.</p>
<details><summary>Browse {len(toc)} examples</summary><ol>{''.join(toc)}</ol></details>
{''.join(content)}
<a href="./#learn">Back to Learn</a></main></body></html>
""")
