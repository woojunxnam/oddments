"""Offline screening for word-count and absolute-word cues, not a legal verdict."""
import csv
import re
from pathlib import Path
from collections import defaultdict
from bs4 import BeautifulSoup
from v12_core import topics, edits

cue = re.compile(r'\b(?:only|always|never|automatically|solely|every|all|any)\b',re.I)
report = Path('docs/retake-v12')
groups = defaultdict(list)


def screen(source, unit, identifier, answer, choices):
    lengths = list(map(lambda text: len(text.split()), choices))
    correct = [chr(65+i) in answer for i in range(len(choices))]
    gap = max(lengths) - sorted(lengths)[-2]
    single = len(answer) == 1
    longest = single and gap > 0 and correct[lengths.index(max(lengths))]
    hits = [bool(cue.search(text)) for text in choices]
    wrong = sum(a and not b for a,b in zip(hits,correct))
    right = sum(a and b for a,b in zip(hits,correct))
    groups[source,unit[:3]].append(dict(unit=unit,id=identifier,kind='SBA' if single else 'SATA',
        uniqueLongestKey=int(longest) if single else '',keyLeadWords=gap if longest else 0,
        absoluteWrong=wrong,absoluteRight=right))


revised = {q['id']:q for q in edits}
for path in sorted(Path('site/learn').glob('C??.??.html')):
    doc = BeautifulSoup(path.read_text(encoding='utf8'),'html.parser')
    for card in doc.select('article[data-answer]'):
        screen('chapter',path.stem,card['id'],card['data-answer'],
               [li.get_text() for li in card.select(':scope > ol > li')])
        if card['id'] in revised:
            q = revised.pop(card['id'])
            assert q['answer'] == card['data-answer']
            screen('revision',path.stem,q['id'],q['answer'],q['options'])
assert not revised
for topic in topics:
    for q in topic['items']:
        screen('round',topic['unit'],q['id'],q['answer'],q['options'])

with open('docs/retake-v11/choice-screen.csv',encoding='utf-8-sig') as f:
    prior = {r['id']:r for r in csv.DictReader(f) if r['cohort']!='before'}
with (report/'choice-screen.csv').open('w',encoding='utf8',newline='') as out:
    writer = csv.writer(out,lineterminator='\n')
    writer.writerow(['pool','unit','id','kind','uniqueLongestKey','keyLeadWords','absoluteWrong','absoluteRight'])
    for (source,chapter),rows in sorted(groups.items()):
        for r in sorted(rows,key=lambda r:(-r['keyLeadWords'],-r['absoluteWrong'],r['id'])):
            if source == 'chapter':
                old = prior.pop(r['id'])
                assert old['longestIsKey']==str(r['uniqueLongestKey'])
                assert all(old[k]==str(r[k]) for k in ('absoluteWrong','absoluteRight'))
            writer.writerow([source,*r.values()])
        print(source,chapter,len(rows),sum(r['kind']=='SBA' for r in rows),
              sum(r['uniqueLongestKey'] or 0 for r in rows),
              sum(r['keyLeadWords']>=5 for r in rows))
assert not prior
