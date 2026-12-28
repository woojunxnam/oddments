"""Verify static MA side-note readings against the original scoped lessons."""
import csv
import json
from pathlib import Path
from bs4 import BeautifulSoup
from learn_reading import GUIDES, NOTES, TERMS, PLAIN, pending, reading_revision

root = Path('docs/retake-v11')
units = root / 'units'
source = json.loads((units / 'C07.json').read_text(encoding='utf8'))
source.update({p.stem: json.loads(p.read_text(encoding='utf8')) for p in units.glob('C??.??.json')})
drills = json.loads(Path('site/assets/decision-drills.json').read_text(encoding='utf8'))
assert source.keys() == GUIDES.keys() == drills.keys()
with (root / 'lesson-map.csv').open(encoding='utf8') as f:
    expected = {row['target'] for row in csv.DictReader(f)}
seen = set()
questions = set()
for uid, unit in sorted(source.items()):
    soup = BeautifulSoup(Path(f'site/learn/{uid}.html').read_text(encoding='utf8'), 'html.parser')
    first = soup.select_one('.first-read')
    note = NOTES[uid]
    assert first.select_one('.start').text and soup.select_one(f'.unit-actions a[href="../?unit={uid}#practice"]')
    assert soup.main['data-revision'] == reading_revision(uid,unit)
    assert soup.select_one('.unit-path')
    assert len(first.select('.words dt')) >= len(TERMS[uid]) >= 2
    table = first.select_one('table.compare')
    assert bool(table) == bool(note.get('compare'))
    if table:
        assert len(table.select('tbody tr')) == len(note['compare']['rows'])
    assert [a['href'] for a in first.select('#contents a')] == ['#'+x['anchor'] for x in unit['sections']]
    for item in unit['sections']:
        key = item['anchor']
        seen.add(f'learn/{uid}.html#{key}')
        section = soup.find('section', id=key)
        assert section.select_one('.rule-text h3').text == item['title']
        q, a = PLAIN[uid][key]
        assert q not in questions and a not in (item['intro'], item['detail'], item['memory'])
        questions.add(q)
        assert section.h2.text == q
        assert section.select_one('.answer .plain').text == a.replace('**', '')
        keys = [li.text for li in section.select('.answer .key li')]
        assert keys == [k.replace('**', '') for k in note['sections'][key]['key']]
        # Reading order: question, answer, what to memorize, then the rule and its source.
        html = str(section)
        assert html.index('<h2') < html.index('class="plain"') < html.index('class="key"') < html.index('class="rule-text"')
        full = section.select_one('details.rule-text')
        held = f'learn/{uid}.html#{key}' in pending
        # The warning is always visible, outside the closed rule text.
        assert bool(section.select_one(':scope > .hold')) == held
        assert bool(section.select_one(':scope > .open-point')) == (not held and key not in drills[uid])
        if held:
            assert 'HOLD' in section.select_one('.hold').text
            assert 'Do not memorize' in section.select_one('.hold').text
        text = ' '.join(p.text for p in full.find_all('p', recursive=False)
                        if 'cite' not in p.get('class', []) and not p.select_one('.cite'))
        assert ' '.join(text.split()) == ' '.join((item['intro']+' '+item['detail']).split()), (uid,key)
        assert section.select_one('.cite').text == item['citation']
        brief = section.select_one('.takeaway')
        if key in drills[uid] and not held:
            assert brief.strong.text == item['memory']
            assert any(drills[uid][key]['focus'] in p.text for p in full.find_all('p'))
        else:
            assert not brief
assert expected == seen and len(questions) == 740
print('PASS units, sections, highlighted summaries',len(source),len(seen),sum(map(len,drills.values())))

hub = BeautifulSoup(Path('site/index.html').read_text(encoding='utf8'), 'html.parser')
assert len(hub.select('.guide-gaps li')) == 6
assert len(hub.select('.exam-reading li')) == 22
assert len(hub.select('.bridge > details')) == 6
for link in hub.select('.guide-gaps li a, .exam-reading li a, .bridge a[href^="learn/"]'):
    path, _, fragment = link['href'].partition('#')
    target = Path('site', path)
    if target.is_dir():
        target /= 'index.html'
    assert target.is_file(), target
    if fragment and not fragment.startswith('chapter/'):
        assert BeautifulSoup(target.read_text(encoding='utf8'),'html.parser').find(id=fragment), link
print('PASS original chapter gaps and exam reading links')
