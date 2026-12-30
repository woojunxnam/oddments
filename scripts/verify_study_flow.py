"""Use the study flow like a learner: read, practice, miss, guess, review, restore."""
import json
from pathlib import Path

from playwright.sync_api import expect, sync_playwright
from verify_v11_rounds import site_url

DECK = {q['id']: q for q in json.loads(Path('site/assets/study-deck.json').read_text(encoding='utf8'))}
for topic in json.loads(Path('site/assets/ma-rounds.json').read_text(encoding='utf8')):
    for q in topic['items']:
        DECK[q['id']] = {**q, 'unit': topic['unit'], 'revision': topic['revision']}
STATE = 'Object.fromEntries(Object.entries(localStorage))'


def fits(page):
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), (page.url, page.viewport_size)


def answer(page, right=True, sure=True, keyboard=False):
    card = page.locator('#question')
    key = card.get_attribute('data-question')
    q = DECK[key]
    values = [i.get_attribute('value') for i in card.locator('input').all()]
    picks = list(q['answer']) if right else [next(v for v in values if v not in q['answer'])]
    for value in picks:
        box = card.locator(f'input[value={value}]')
        if keyboard:
            box.focus()
            box.press('Space')
        else:
            box.check()
    button = card.get_by_role('button', name='I’m sure' if sure else 'I’m not sure')
    if keyboard:
        button.focus()
        button.press('Enter')
    else:
        button.click()
    # Shuffling must never separate an option from its own key or reason.
    for label in card.locator('.option').all():
        at = 'ABCDEFGH'.index(label.locator('input').get_attribute('value'))
        text = label.inner_text()
        assert q['options'][at] in text and q['why'][at] in text, key
        assert (label.get_attribute('data-result') in ('hit', 'missed')) == ('ABCDEFGH'[at] in q['answer']), key
    assert card.locator('.result').get_attribute('data-match') == str(right).lower(), key
    return key


def saved(page, key):
    return json.loads(page.evaluate('k => localStorage.getItem(k)', f'oddments.mpje.v12.{key}@{DECK[key]["revision"]}'))


with site_url(False) as base, sync_playwright() as pw:
    browser = pw.chromium.launch()
    for width, height in ((390, 844), (768, 1024), (1440, 900)):
        context = browser.new_context(viewport={'width': width, 'height': height}, reduced_motion='reduce', accept_downloads=True)
        page = context.new_page()
        page.set_default_timeout(6000)
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)))
        # Records from before this version must survive everything below.
        page.goto(base)
        old = {'oddments.mpje.v12.OLD@1': '{"opened":true,"attempts":2}', 'oddments.mpje.retake.study.v1': '{"schema":1,"kind":"ma-retake-study-path","sessions":{},"ratings":{}}',
               'oddments.mpje.learn.flag.OLD@1': 'missed', 'oddments.mpje.learn.read.C04.02@older': 'read',
               'oddments.umpje.review.x': 'keep'}
        page.evaluate('o => Object.entries(o).forEach(([k, v]) => localStorage.setItem(k, v))', old)
        page.goto(base + '#home')
        page.reload()
        expect(page.locator('#progress-rows tr')).to_have_count(9)
        expect(page.locator('#progress-rows tr').nth(3)).to_contain_text('1 of 8')
        expect(page.locator('#home [data-due]')).to_have_text('Nothing due today')
        fits(page)

        # Focus areas: check two, see them in Learn and Practice, start a round, then clear them.
        expect(page.locator('#area-rows tr')).to_have_count(4)
        for area in '34':
            page.locator(f'[data-area="{area}"] input').check()
        fits(page)
        assert page.evaluate("localStorage.getItem('oddments.mpje.v14.focus')") == '34'
        page.reload()
        expect(page.locator('[data-area="3"] input')).to_be_checked()
        expect(page.locator('[data-area="1"] input')).not_to_be_checked()
        expect(page.locator('[data-unit="C04.04"].is-focus')).to_have_count(1)
        expect(page.locator('[data-unit="C01.02"].is-focus')).to_have_count(0)
        page.goto(base + '#practice')
        expect(page.locator('#focus-note')).to_contain_text('dispensing requirements and pharmacy operations')
        fits(page)
        page.locator('#focus-start').click()
        assert DECK[page.locator('#question').get_attribute('data-question')]['unit'][:3] not in ('C01',)
        page.evaluate("localStorage.removeItem('oddments.mpje.v14.round')")
        page.goto(base + '#home')
        page.reload()
        for area in '34':
            page.locator(f'[data-area="{area}"] input').uncheck()
        assert page.evaluate("localStorage.getItem('oddments.mpje.v14.focus')") is None

        # Reading: wide tables, self-test, then practice for this unit.
        page.goto(base + 'learn/C04.02.html')
        fits(page)
        expect(page.locator('#unit-status')).to_contain_text('earlier version')
        first = page.locator('section[tabindex="-1"]').first
        expect(first.locator('.show-answer')).to_be_hidden()
        page.locator('#cover').focus()
        page.keyboard.press('Enter')
        expect(first.locator('.answer')).to_be_hidden()
        expect(first.locator('.rule-text')).to_be_hidden()
        first.locator('.show-answer').click()
        expect(first.locator('.answer')).to_be_visible()
        first.get_by_role('button', name='Not yet').click()
        page.locator('#cover').click()
        expect(page.locator('.answer').nth(1)).to_be_visible()
        page.locator('.unit-actions .go').click()
        expect(page.locator('#scope')).to_have_value('C04.02')
        page.locator('#size').select_option('5')
        page.locator('#start').click()
        expect(page.locator('#question legend')).to_be_focused()
        fits(page)

        # Missed, guessed, then sure. Only the first two return tomorrow.
        missed = answer(page, right=False)
        fits(page)
        link = page.locator('.result .after a').first
        anchor = link.get_attribute('href')
        lesson = context.new_page()
        lesson.goto(base + anchor)
        assert '#' not in anchor or lesson.locator('#' + anchor.split('#')[1]).count() == 1, anchor
        lesson.close()
        assert saved(page, missed)['last']['exact'] is False
        twin = page.locator('#twin')
        unit_row = DECK[missed]
        if missed.startswith('V14-'):
            twin.click()
            other = page.locator('#question').get_attribute('data-question')
            assert other != missed and DECK[other]['anchor'] == unit_row['anchor']
            answer(page)
        page.locator('#next').click()
        guessed = answer(page, sure=False, keyboard=True)
        assert saved(page, guessed)['last'] | {'seconds': 0} == saved(page, guessed)['first'] | {'seconds': 0}
        page.locator('#next').click()

        # Refresh in the middle. The same round continues.
        waiting = page.locator('#question').get_attribute('data-question')
        page.reload()
        page.locator('#resume-round').click()
        assert page.locator('#question').get_attribute('data-question') == waiting
        while True:
            answer(page)
            last = page.locator('#next').inner_text() == 'See results'
            page.locator('#next').click()
            if last:
                break
        expect(page.locator('.summary li')).to_have_count(2)
        fits(page)
        page.get_by_role('button', name='Done').click()
        page.locator('#review-start').click()
        expect(page.locator('#launch-status')).to_contain_text('Nothing to review')

        # Tomorrow: the miss and the guess are due, and the sure answers are due after one day too.
        page.clock.install()
        page.clock.fast_forward('24:00:00')
        page.goto(base + '#home')
        page.reload()
        expect(page.locator('#home [data-due]')).to_contain_text('due')
        expect(page.locator('#weak-list li')).to_have_count(1)
        expect(page.locator('#forgot')).to_be_visible()
        page.locator('#home [data-due]').click()
        due = set()
        while page.locator('#question').count() or not due:
            due.add(answer(page))
            page.locator('#next').click()
        assert {missed, guessed} <= due
        assert saved(page, missed)['first']['exact'] is False and saved(page, missed)['last']['exact'] is True

        # Back up, clear, restore.
        page.goto(base + '#review')
        before = page.evaluate(STATE)
        assert old.items() <= before.items()
        with page.expect_download() as got:
            page.locator('#save-backup').click()
        path = got.value.path()
        page.evaluate("Object.keys(localStorage).filter(k => k.startsWith('oddments.mpje.')).forEach(k => localStorage.removeItem(k))")
        page.locator('#load-backup').set_input_files(files=[{'name': 'b.json', 'mimeType': 'application/json', 'buffer': Path(path).read_bytes()}])
        expect(page.locator('#backup-status')).to_contain_text('Added or updated')
        assert page.evaluate(STATE) == before
        page.locator('#load-backup').set_input_files(files=[{'name': 'b.json', 'mimeType': 'application/json', 'buffer': b'{"kind":"x"}'}])
        expect(page.locator('#backup-status')).to_contain_text('Nothing was changed')
        assert page.evaluate(STATE) == before
        assert not errors, errors
        context.close()
        print('PASS', width)

    # A browser that blocks storage can still practice and is told that nothing is saved.
    page = browser.new_page()
    page.add_init_script("for (const f of ['getItem','setItem','removeItem']) Storage.prototype[f] = () => { throw Error('blocked'); }")
    page.goto(base + '#practice')
    expect(page.locator('#storage-off')).to_be_visible()
    page.locator('#start').click()
    answer(page)
    browser.close()
print('PASS study flow with', len(DECK), 'questions')
