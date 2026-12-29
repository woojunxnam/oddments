"""Load the easy-English notes and paired study cases. Run directly to check them."""
import csv
import hashlib
import json
import re
import sys
from html import escape
from pathlib import Path

ROOT = Path('docs/retake-v14')
CASE_STATUS = 'AUDIT_PENDING'
# Main exam area of each unit: [NABP area before 2027-03-01, NABP domain from that date].
# ponytail: one area per unit; map single sections if a unit ever splits evenly between areas.
AREAS = {
    'C01.01': (2, 3), 'C01.02': (1, 1), 'C01.03': (1, 1), 'C01.04': (1, 1), 'C01.05': (1, 1), 'C01.06': (1, 1), 'C01.07': (1, 3),
    'C02.01': (2, 3), 'C02.02': (2, 2), 'C02.03': (3, 2), 'C02.04': (3, 2),
    'C03.01': (2, 1), 'C03.02': (2, 2), 'C03.03': (3, 2), 'C03.04': (2, 2), 'C03.05': (3, 2),
    'C04.01': (3, 2), 'C04.02': (3, 2), 'C04.03': (3, 2), 'C04.04': (3, 2), 'C04.05': (3, 2), 'C04.06': (4, 2), 'C04.07': (2, 2), 'C04.08': (4, 4),
    'C05.01': (3, 2), 'C05.02': (2, 2), 'C05.03': (2, 2), 'C05.04': (2, 1), 'C05.05': (2, 1), 'C05.06': (2, 2),
    'C06.01': (4, 3), 'C06.02': (4, 3), 'C06.03': (4, 4), 'C06.04': (4, 3), 'C06.05': (4, 4), 'C06.06': (4, 3), 'C06.07': (4, 3), 'C06.08': (3, 2),
    'C07.01': (4, 4), 'C07.02': (4, 4), 'C07.03': (4, 3), 'C07.04': (4, 4), 'C07.05': (4, 4), 'C07.06': (4, 4), 'C07.07': (2, 3), 'C07.08': (4, 3), 'C07.09': (4, 4),
    'C08.01': (4, 1), 'C08.02': (4, 1), 'C08.03': (4, 1), 'C08.04': (4, 1), 'C08.05': (4, 1), 'C08.06': (4, 4), 'C08.07': (4, 1), 'C08.08': (4, 4),
    'C09.01': (3, 1), 'C09.02': (3, 1), 'C09.03': (3, 1), 'C09.04': (2, 1), 'C09.05': (3, 2),
}


def load(path):
    return json.loads(Path(path).read_text(encoding='utf8'))


# Review flags saved before V14 used the page revision. The questions did not
# change when the notes were rewritten, so they keep that key.
FLAG_REVISIONS = load(ROOT / 'flag-revisions.json')


def units():
    found = load('docs/retake-v11/units/C07.json')
    found.update({p.stem: load(p) for p in Path('docs/retake-v11/units').glob('C??.??.json')})
    return dict(sorted(found.items()))


def notes():
    return {p.stem: load(p) for p in sorted((ROOT / 'notes').glob('C*.json'))}


def rich(text):
    """Escape everything, then allow **bold** only."""
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', escape(text, quote=False))


def extras(note):
    """Topics added after the frozen V11 lessons, by anchor. Each one carries its own official sources."""
    return {x['anchor']: x for x in note.get('extra', [])}


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def blocked(uid, drills):
    """Sections with a HOLD or an incomplete rule trace. They never get a new case."""
    return {s['anchor'] for s in units()[uid]['sections']} - set(drills[uid])


def check_note(uid, note, unit):
    problems = []

    def bad(where, why):
        problems.append(f'{uid}#{where}: {why}')
    if note.get('unit') != uid:
        bad('', 'unit id')
    if list(note['sections']) != [s['anchor'] for s in unit['sections']]:
        bad('', 'sections must keep every anchor in the original order')
    if not note['start'] or not 2 <= len(note['terms']) <= 6 or any(len(t) != 2 for t in note['terms']):
        bad('', 'start and 2 to 6 terms are required')
    table = note.get('compare')
    if table:
        if not table['title'] or len(table['head']) not in (2, 3) or len(table['rows']) < 2:
            bad('compare', 'needs a title, 2 or 3 columns and 2 or more rows')
        if any(len(r) != len(table['head']) for r in table['rows']):
            bad('compare', 'uneven rows')
    added = extras(note)
    if len(added) != len(note.get('extra', [])) or set(added) & set(note['sections']):
        bad('extra', 'anchors must be new and unique')
    for anchor, s in added.items():
        if not re.fullmatch(r'x-[a-z0-9-]+', anchor) or set(s) - {'trap', 'example', 'table'} != {'anchor', 'outline', 'title', 'q', 'a', 'key', 'sources'}:
            bad(anchor, 'an added topic needs anchor, outline, title, q, a, key and sources')
        elif s.get('table') and any(len(r) != len(s['table']['head']) for r in s['table']['rows']):
            bad(anchor, 'uneven table rows')
        elif not s['sources'] or any(len(r) != 2 or not r[0] or not r[1].startswith('https://') for r in s['sources']):
            bad(anchor, 'sources need a name and an https link')
    shared = {'q', 'a', 'key', 'trap', 'example', 'correction', 'more', 'update'}
    for anchor, s in [*note['sections'].items(), *((a, {k: v for k, v in x.items() if k in shared}) for a, x in added.items())]:
        if not set(s) <= shared or not s['q'].endswith('?'):
            bad(anchor, 'fields q, a, key, trap, example. q ends with a question mark')
        again = s.get('update')
        if again and (set(again) != {'date', 'text', 'open', 'source', 'url'} or not again['text'] or not again['url'].startswith('https://')):
            bad(anchor, 'an update needs date, text, open, source and url')
        fixed = s.get('correction')
        if fixed and (set(fixed) != {'date', 'text', 'source', 'url'} or not all(fixed.values())):
            bad(anchor, 'a correction needs date, text, source and url')
        for row in s.get('more', []):
            if len(row) != 3 or not all(row) or not row[2].startswith('https://') or len(row[0].split()) > 55 or row[0].count('**') % 2:
                bad(anchor, 'each "more" row needs text (55 words or fewer), source and https link')
        if not 1 <= len(s['key']) <= 4:
            bad(anchor, '1 to 4 key lines')
        if len(s['a'].split()) > 95:
            bad(anchor, f'answer has {len(s["a"].split())} words, limit 95')
        for k in s['key']:
            if len(k.split()) > 22:
                bad(anchor, 'key line over 22 words: ' + k)
        text = ' '.join([s['q'], s['a'], *s['key'], s.get('trap', ''), s.get('example', '')])
        if text.count('**') % 2 or '<' in text or ' — ' in text:
            bad(anchor, 'unbalanced bold, markup or dash')
        for sentence in re.split(r'(?<=[.?!]) ', re.sub(r'\*\*', '', s['a'])):
            if len(sentence.split()) > 34:
                bad(anchor, 'sentence over 34 words: ' + sentence[:70])
    return problems


# The exam gives facts and expects the candidate to know the law. A question must not announce or ask for the source.
NAMES_SOURCE = re.compile(
    r"\b(?:under|according to|by|in) (?:the |this |that |a )?(?:[\w’'-]+ ){0,4}(?:rule|law|regulation|statute|policy|guidance|provision)s?\b|"
    r'\b(?:law|rule|regulation|policy|statute)s? (?:say|require|treat|allow|define|view|mean)|'
    r'\bwhich (?:law|rule|regulation|policy|statute)', re.I)


def check_item(item, bad, most=6):
    key, texts, answer = item['id'], [t for t, _ in item['options']], item['answer']
    letters = 'ABCDEFGH'[:len(texts)]
    if not 4 <= len(texts) <= most or len(set(texts)) != len(texts):
        bad(key, f'4 to {most} different options')
    if not answer or ''.join(sorted(set(answer))) != answer or not set(answer) < set(letters):
        bad(key, 'answer letters')
    if (len(answer) > 1) != item['stem'].endswith('Select all that apply.'):
        bad(key, 'multiple answers must end with "Select all that apply."')
    if any(not why for _, why in item['options']) or len({w for _, w in item['options']}) != len(texts):
        bad(key, 'every option needs its own reason')
    if re.search(r'§|\bCMR\b|\bCFR\b|M\.G\.L|all of the above|none of the above', item['stem'] + ' '.join(texts), re.I):
        bad(key, 'no section numbers or all/none of the above')
    question = re.split(r'(?<=[.?!]) ', item['stem'].replace(' Select all that apply.', ''))[-1]
    if NAMES_SOURCE.search(question):
        bad(key, 'the question names a law or policy; ask what to do, who, how many or by when')
    if re.search(r'\b[Oo]ption [A-H]\b|\bchoice [A-H]\b', ' '.join(w for _, w in item['options'])):
        bad(key, 'reasons cannot name letters because options are shuffled')
    if not item['key'] or len(item['stem'].split()) < 18:
        bad(key, 'needs a deciding fact and a real situation')


def check_length(items, bad):
    """The right answer must not stand out as the longest option."""
    singles = longest = 0
    for item in items:
        if len(item['answer']) == 1:
            size = [len(t) for t, _ in item['options']]
            right = size['ABCDEFGH'.index(item['answer'])]
            singles += 1
            longest += right == max(size) and size.count(right) == 1
    if singles >= 4 and longest / singles > .4:
        bad('', f'correct answer is the longest option in {longest} of {singles}')


def check_cases(uid, packet, unit, drills, seen, note):
    problems, items = [], []

    def bad(where, why):
        problems.append(f'{uid} {where}: {why}')
    allowed = {s['anchor'] for s in unit['sections']} - blocked(uid, drills) | set(extras(note))
    if packet['unit'] != uid or not packet['topics']:
        bad('', 'unit id or no topics')
    for topic in packet['topics']:
        if topic['anchor'] not in allowed:
            bad(topic['anchor'], 'unknown section, or a section with open legal questions')
        if len(topic['items']) != 2 or not topic['title'] or not topic['decide'].endswith('?'):
            bad(topic['anchor'], 'needs title, decide question and exactly two sibling cases')
        for item in topic['items']:
            if not re.fullmatch('V14-' + uid.replace('.', '') + r'-\d\d', item['id']) or item['id'] in seen:
                bad(item['id'], 'id')
            seen.add(item['id'])
            check_item(item, bad)
            items.append(item)
    check_length(items, bad)
    return problems


VERDICTS = {'KEEP', 'REVISE', 'LEARN_ONLY', 'REPLACE'}


def check_review(uid, packet, unit, drills, expected):
    """expected: the older question ids of this unit. Every one needs a verdict."""
    problems = []

    def bad(where, why):
        problems.append(f'{uid} {where}: {why}')
    anchors = {s['anchor'] for s in unit['sections']}
    open_points = blocked(uid, drills)
    verdicts, rewritten = packet['verdicts'], []
    if packet['unit'] != uid or set(verdicts) != set(expected):
        bad('', f'missing or extra ids: {sorted(set(verdicts) ^ set(expected))[:8]}')
    for key, row in verdicts.items():
        if row['verdict'] not in VERDICTS or len(row['reason'].split()) < 4:
            bad(key, 'verdict and a reason of 4 or more words')
        if row['anchor'] not in anchors:
            bad(key, 'unknown section ' + row['anchor'])
        new = row.get('rewrite')
        if bool(new) != (row['verdict'] == 'REVISE'):
            bad(key, 'REVISE needs a rewrite, and only REVISE has one')
        if new:
            if row['anchor'] in open_points:
                bad(key, 'no new wording for a section with open legal questions; use LEARN_ONLY')
            item = dict(new, id='V14R-' + key)
            check_item(item, bad, 8)
            rewritten.append(item)
    check_length(rewritten, bad)
    return problems


TIME = re.compile(r'\b(?:\d+|one|two|three|four|five|six|seven|eight|nine|ten|twelve|fourteen|fifteen|thirty|sixty|ninety)[- ]'
                  r'(?:\w+ )?(?:minute|hour|day|week|month|year)s?\b|\b(?:January|February|March|April|May|June|July|August|'
                  r'September|October|November|December) \d|\b(?:on time|too late|overdue|expired|immediately)\b', re.I)


def timed(options):
    """A deadline question: most of its options are times, dates or a decision about being late."""
    return int(sum(bool(TIME.search(text)) for text in options) * 2 > len(options))


# A question that only got new wording keeps the revision that its saved answers use.
KEPT = load(ROOT / 'kept-revisions.json')


def row_of(uid, anchor, item, sections, note, source=None, **more):
    added = extras(note).get(anchor)
    citation = source or (' · '.join(name for name, _ in added['sources']) if added else sections[anchor]['citation'])
    return dict(unit=uid, anchor=anchor, citation=citation, keys=(added or note['sections'][anchor])['key'], status=CASE_STATUS,
                id=item['id'], revision=KEPT.get(item['id']) or digest([item, more.get('decide', ''), citation]), stem=item['stem'],
                options=[t for t, _ in item['options']], why=[w for _, w in item['options']],
                answer=item['answer'], fact=item['key'], **more)


def older_questions(applied):
    """Round-only and applied questions written before V14, grouped by unit."""
    found = {}
    for topic in load('site/assets/ma-rounds.json'):
        for q in topic['items']:
            lesson = q.get('lesson') or topic
            found.setdefault(topic['unit'], {})[q['id']] = dict(
                stem=q['stem'], options=q['options'], why=q['why'], answer=q['answer'],
                rule=lesson['focus'] + ' ' + lesson['note'], citation=topic['citation'], anchor='',
                revision=topic['revision'], bank='round')
    for uid, rows in applied.items():
        for q in rows:
            found.setdefault(uid, {})[q['id']] = dict(
                stem=q['stem'], options=[o['text'] for o in q['options']], why=[o['rationale'] for o in q['options']],
                answer=''.join(o['id'] for o in q['options'] if o['correct']), rule='', citation=q['citation'],
                anchor=q['anchor'], bank='applied', revision=hashlib.sha256(
                    json.dumps(q, sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16])
    return found


def build_deck(emit, chapters, drills, applied):
    """Write the practice deck and the small index that the home page reads."""
    everything, written = units(), notes()
    deck, index, seen = [], [], set()
    older = older_questions(applied)
    for uid, unit in everything.items():
        sections = {s['anchor']: s for s in unit['sections']}
        packet = load(ROOT / 'cases' / f'{uid}.json')
        review = load(ROOT / 'item-review' / f'{uid}.json') if older.get(uid) else dict(unit=uid, verdicts={})
        problems = (check_cases(uid, packet, unit, drills, seen, written[uid]) +
                    check_review(uid, review, unit, drills, older.get(uid, {})))
        assert not problems, '\n'.join(problems)
        rows = [row_of(uid, t['anchor'], item, sections, written[uid], t.get('source'), title=t['title'], decide=t['decide'])
                for t in packet['topics'] for item in t['items']]
        rows += [row_of(uid, r['anchor'], dict(r['rewrite'], id='V14R-' + key), sections, written[uid])
                 for key, r in review['verdicts'].items() if r['verdict'] == 'REVISE']
        deck += rows
        index += [[q['id'], q['revision'], uid, q['anchor'], 'new', 1, timed(q['options'])] for q in rows]
        for key, q in older.get(uid, {}).items():
            r = review['verdicts'][key]
            index.append([key, q['revision'], uid, r['anchor'], q['bank'], int(r['verdict'] == 'KEEP'), timed(q['options'])])
            if q['bank'] == 'applied':
                deck.append(dict(id=key, unit=uid, anchor=r['anchor'], revision=q['revision'], citation=q['citation'],
                                 keys=written[uid]['sections'][r['anchor']]['key'], stem=q['stem'],
                                 options=q['options'], why=q['why'], answer=q['answer']))
    assert len({row[0] for row in index}) == len(index)
    titles = {u['id']: u['title'] for c in chapters for u in c['units']}
    info = dict(chapters=[[c['id'], c['title']] for c in chapters],
                units={uid: [titles[uid], len(u['sections']), *AREAS[uid]] for uid, u in everything.items()}, items=index)
    emit('site/assets/old-items.json', json.dumps({k: [r['verdict'], r.get('right', '')] for k, r in load(ROOT / 'old-items.json').items()},
                                                  ensure_ascii=False, separators=(',', ':')) + '\n')
    emit('site/assets/study-deck.json', json.dumps(deck, ensure_ascii=False, separators=(',', ':')) + '\n')
    emit('site/assets/study-index.json', json.dumps(info, ensure_ascii=False, separators=(',', ':')) + '\n')


if __name__ == '__main__':
    everything = units()
    drills = load('site/assets/decision-drills.json')
    import v11_applied
    older = older_questions(v11_applied.combined())
    chosen = sys.argv[1:] or list(everything)
    problems, seen = [], set()
    for uid in chosen:
        note, case = ROOT / 'notes' / f'{uid}.json', ROOT / 'cases' / f'{uid}.json'
        if note.exists():
            problems += check_note(uid, load(note), everything[uid])
        else:
            problems.append(uid + ' notes missing')
        if case.exists():
            problems += check_cases(uid, load(case), everything[uid], drills, seen, load(note))
        else:
            problems.append(uid + ' cases missing')
        review = ROOT / 'item-review' / f'{uid}.json'
        if review.exists():
            problems += check_review(uid, load(review), everything[uid], drills, older[uid])
        elif uid in older:
            problems.append(uid + ' item review missing')
    print('\n'.join(problems) or f'OK {len(chosen)} units, {len(seen)} cases')
    raise SystemExit(bool(problems))
