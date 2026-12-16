"""Count direct lesson destinations, not mastery, release status or total legal coverage."""
import csv
import io
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

root = Path('docs/retake-v11')


def rows(name):
    with (root/name).open(encoding='utf8') as stream:
        return list(csv.DictReader(stream))


def measure():
    sources = json.loads(Path('site/retake/speed-run/catalog.json').read_text(encoding='utf8'))
    keys = {q['id']:q['answer'] for s in sources['sets'] for q in s['questions']}
    drills = json.loads(Path('site/assets/decision-drills.json').read_text(encoding='utf8'))
    linked = defaultdict(list)
    multiple = Counter()
    eight = Counter()
    previous = Counter()
    for item in rows('original-cases.csv'):
        linked[item['target']].append(item['questionId'])
        previous[item['target']] += 1
    for item in rows('submission-review.csv'):
        target = item['target']
        linked[target].append(item['id'])
        if item['options'] == '8':
            eight[target] += 1
            multiple[target] += 1
        else:
            previous[target] += 1
            multiple[target] += len(keys[item['id']]) > 1

    lessons = rows('lesson-map.csv')
    assert len(lessons) == len({r['target'] for r in lessons}) == 740
    assert set(linked) <= {r['target'] for r in lessons}
    output = io.StringIO()
    writer = csv.writer(output,lineterminator='\n')
    writer.writerow(['unit','target','citation','questions','sata','eightOption','firstDirectEight',
                     'linkedIds','separateDrillKinds','cardRefs','questionsGap'])
    by_chapter = defaultdict(Counter)
    for row in lessons:
        uid, target = row['unit'], row['target']
        entry = drills[uid].get(target.split('#')[1])
        if entry:
            assert row['sha256'] == entry['hash']
        kinds = [i['kind'] for i in entry['items']] if entry else []
        cards = list(filter(None,[row['legacyCards'],row['addedRecall']]))
        count = len(linked[target])
        first = bool(count and not previous[target])
        writer.writerow([uid,target,row['citation'],count,multiple[target],eight[target],int(first),
                         '|'.join(sorted(linked[target])),'|'.join(sorted(set(kinds))),'|'.join(cards),
                         'NO_DIRECT_LINK' if not count else ''])
        by_chapter[uid[:3]].update(sections=1, direct=int(count>0), questions=count, sata=multiple[target],
                                   eight=eight[target], first=int(first), noDirect=int(count==0),
                                   noDirectOrDrill=int(not count and not kinds and not cards))
    total = sum(by_chapter.values(), Counter())
    assert total['questions'] == 1084 and total['sata'] == 287 and total['eight'] == 80
    assert len({k for group in linked.values() for k in group}) == total['questions']
    path = root/'lesson-practice.csv'
    if '--write' in sys.argv:
        path.write_bytes(output.getvalue().encode())
    assert output.getvalue() == path.read_text(encoding='utf8')
    return dict(by_chapter), total


if __name__ == '__main__':
    chapters, totals = measure()
    for key, counts in sorted(chapters.items()):
        print(key, dict(counts))
    print('All', dict(totals))
