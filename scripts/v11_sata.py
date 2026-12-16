"""Generate unscored practice with stable choice IDs, shared by Learn and Practice."""
from collections import defaultdict
from html import escape
from pathlib import Path
import json

from v11_adjudication import digest, official


ROOT = Path('docs/retake-v11/reviews')
PACKETS = ('dispensing', 'operations', 'foundations', 'labels', 'fieldwork', 'boundaries')
REPAIRS = ('choice-repairs', 'speed-improvements', 'speed-followup', 'gap-repairs', 'gap-followup',
           'choice-wording', 'interchange-wording')


def load(name):
    return json.loads((ROOT / name).read_text(encoding='utf8'))


def revisions():
    repairs = {}
    for name in REPAIRS:
        packet = load(name+'.json')
        assert packet['examDate'] == 'HOLD' and packet['mock'] == packet['scoring'] == 'EXCLUDED'
        for row in packet['items']:
            key = row['id']
            if name.endswith('-wording') and key in repairs:
                assert digest(repairs[key]) == row['priorReaderHash']
            elif name.endswith('-followup'):
                assert digest(repairs[key]) == row['draftHash']
            else:
                assert key not in repairs
            repairs[key] = row
    return repairs


def questions():
    groups = defaultdict(list)
    seen = set()
    replacements = revisions()
    for name in PACKETS:
        packet = load(f'sata-{name}.json')
        assert packet['status'] == 'STUDY_PREVIEW' and packet['examDate'] == 'HOLD'
        assert packet['scoring'] == packet['mock'] == 'EXCLUDED'
        for original in packet['items']:
            row = replacements.get(original['id'], original)
            if row is not original:
                assert row['previousHash'] == digest(original)
            assert row['id'] not in seen and row['id'].startswith('V11-SATA-')
            seen.add(row['id'])
            assert row['sources'] and all(official(s) for s in row['sources'])
            options = row['options']
            assert ''.join(o['id'] for o in options) == 'ABCDEFGH'
            assert len({o['text'].strip().lower() for o in options}) == 8
            assert all(o['rationale'].strip() and isinstance(o['correct'], bool) for o in options)
            assert 2 <= sum(o['correct'] for o in options) <= 6
            groups[row['unit']].append(row)
    return groups


def render(uid, unit, groups):
    if uid not in groups:
        return ''
    parts = {p['anchor']: p for p in unit['sections']}
    cards = []
    for number, item in enumerate(groups[uid], 1):
        anchor = item['anchor']
        part = parts[anchor]
        assert item['lessonHash'] == digest(part) and item['refs'] == part['refs']
        assert item['citation'] == part['citation']
        correct = ''.join(x['id'] for x in item['options'] if x['correct'])
        choices = ''.join(f'<li>{escape(x["text"])}</li>' for x in item['options'])
        why = ''.join(f'<li>{escape(x["rationale"])}</li>' for x in item['options'])
        cards.append(f"""<article id="{item['id']}" data-answer="{correct}" data-version="{digest(item)[:16]}" data-bank="challenge">
<h3>{number}. {escape(item['stem'])}</h3>
<ol type="A">{choices}</ol><details><summary>Review answer</summary>
<p>Proposed key · {', '.join(correct)}</p><ol type="A">{why}</ol>
<a href="#{anchor}">Review {escape(item['citation'])}</a> · <a href="#{item['id']}">Try again</a></details></article>""")
    return f"""<section id="sata"><h2>Select all that apply · {len(cards)}</h2>
<p>Study Preview · Select every supported answer. Check each choice against the specific rule in the question. These cases are unscored.</p>{''.join(cards)}</section>"""


def jump(uid, groups):
    if uid not in groups:
        return ''
    return f'<a class="sata-jump" href="#sata">Select all that apply · {len(groups[uid])} eight-option cases ↓</a>'
