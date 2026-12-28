"""Exercise per-question submission against authored keys, including reordered options."""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from playwright.sync_api import expect, sync_playwright
import open_extras  # noqa: F401

import v11_applied
from verify_v11_rounds import site_url


def expected_rows():
    root = Path('docs/retake-v11')
    rows = defaultdict(dict)
    bank = json.loads(Path('site/retake/speed-run/catalog.json').read_text(encoding='utf8'))
    lookup = {q['id']: q for s in bank['sets'] for q in s['questions']}
    lookup.update(v11_applied.speed_revisions(lookup))
    with (root/'delivery.csv').open(encoding='utf8') as stream:
        for r in csv.DictReader(stream):
            if r['kind'] == 'speed' and r['noteTarget']:
                q = lookup[r['recordId']]
                rows[r['readerUnit']][q['id']] = [''.join(q['answer']), r['noteTarget'].split('#')[1],
                                                 'speed', [x['rationale'] for x in q['options']]]
    units = json.loads((root/'units/C07.json').read_text(encoding='utf8'))
    for p in (root/'units').glob('C??.??.json'):
        units[p.stem] = json.loads(p.read_text(encoding='utf8'))
    for uid, data in units.items():
        for q in data['cases']:
            rows[uid][q['id']] = [q['answer'], q['anchor'], 'original', [x[2] for x in q['choices']]]
    for uid, items in v11_applied.combined().items():
        for q in items:
            rows[uid][q['id']] = [''.join(x['id'] for x in q['options'] if x['correct']),
                                  q['anchor'], 'challenge' if len(q['options'])==8 else 'five', [x['rationale'] for x in q['options']]]
    for edit in json.loads(Path('site/assets/ma-revisions.json').read_text(encoding='utf8')):
        matches = [group[edit['id']] for group in rows.values() if edit['id'] in group]
        assert len(matches) == 1 and matches[0][0] == edit['answer']
        assert len(matches[0][3]) == len(edit['why']) == len(edit['options'])
        matches[0][3] = edit['why']
    return rows


SUBMIT = """expected => {
  const cards = [...document.querySelectorAll('article.answer-card')];
  if (cards.length !== Object.keys(expected).length) throw Error('card count '+cards.length);
  for (const card of cards) {
    const check = (ok, why) => { if(!ok) throw Error(card.id + ' ' + why); };
    const [answer, anchor, bank, reasons] = expected[card.id];
    const multi = answer.length > 1;
    const button = card.querySelector('.submit-answer'), details = card.querySelector('details');
    const feedback = card.querySelector('.selection-result');
    check(card.dataset.bank === bank && card.dataset.answer === answer, 'key');
    check(details.querySelector('a').hash === '#'+anchor && document.getElementById(anchor), 'lesson');
    const attempt = (selected, exact) => {
      const inputs = [...card.querySelectorAll('fieldset input')];
      check(button.disabled && !button.hidden && !details.open && details.hidden && feedback.hidden, 'initial');
      check(inputs.length === reasons.length && new Set(inputs.map(i=>i.value)).size === inputs.length,'length');
      const letters = [];
      inputs.forEach((input,i) => {
        check(input.type === (multi?'checkbox':'radio') && !input.checked && !input.disabled,'input');
        if(answer.includes(input.value)) letters.push(String.fromCharCode(65+i));
        if(selected.includes(input.value)) input.click();
      });
      check(!button.disabled && details.hidden, 'selection');
      button.click();
      check(button.hidden && details.open && !details.hidden && !feedback.hidden,'reveal');
      check(feedback.dataset.match === String(exact) && inputs.every(i=>i.disabled), 'result');
      check(details.querySelector('p').textContent === 'Proposed key · '+letters.join(', '),'letter order');
      const why = details.querySelectorAll(':scope > ol > li');
      inputs.forEach((input,i) => {
        check(why[i]?.textContent === reasons[input.value.charCodeAt(0)-65], 'explanation '+input.value);
        const result = answer.includes(input.value) ? (input.checked?'hit':'miss') : (input.checked?'extra':'skip');
        check(input.closest('li').dataset.result === result, 'choice result');
      });
      check(!cards.some(other=>other!==card && other.querySelector('details').open), 'independent reveal');
      card.dispatchEvent(new Event('retry-case'));
    };
    const wrong = [...'ABCDEFGH'].slice(0,reasons.length).find(k=>!answer.includes(k));
    attempt(multi?answer.slice(1):wrong, false);
    if(multi) attempt(answer+wrong, false);
    attempt(answer,true);
    check(!details.open && button.disabled,'reset');
  }
}"""


def verify(base):
    data = expected_rows()
    totals = Counter(row[2] for group in data.values() for row in group.values())
    assert len(data) == 60 and totals == dict(speed=742, original=262, challenge=80+v11_applied.count(v11_applied.applied(),8), five=v11_applied.count(v11_applied.applied(),5)), totals
    errors = []
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page = browser.new_page(reduced_motion='reduce')
        page.on('pageerror', lambda error: errors.append(str(error)))
        for uid, group in sorted(data.items()):
            page.goto(base+'learn/'+uid+'.html', wait_until='domcontentloaded')
            page.wait_for_selector('.submit-answer', state='attached')
            page.evaluate(SUBMIT, group)
            for key, (answer, anchor, bank, _) in group.items():
                if bank not in ('five','challenge'):
                    continue
                card = page.locator('#'+key)
                card.locator('input').first.check()
                card.locator('.submit-answer').click()
                card.locator('details a').first.click()
                expect(page.locator('#'+anchor+' #return-case')).to_have_attribute('href', '#'+key)
                page.locator('#return-case').click()
                expect(card.locator(':scope > details')).to_be_hidden()
                expect(card.locator('details:visible')).to_have_count(0)
                expect(card.locator('.submit-answer')).to_be_disabled()
                assert page.url.endswith('#'+key), page.url
        print('PASS', base, len(data), totals, 'wrong, partial, extra, exact, reason order and reset')
        page = browser.new_page(reduced_motion='reduce')
        page.on('pageerror', lambda error: errors.append(str(error)))
        page.goto(base+'learn/C04.02.html#sata')
        card = page.locator('#sata article').first
        qid = card.get_attribute('id')
        for width in (320,390,768,1440):
            page.set_viewport_size({'width':width, 'height':810})
            assert card.evaluate('c=>c.scrollWidth<=c.clientWidth+1 && c.getBoundingClientRect().right<=innerWidth+1')
        card.locator('input').first.press('Space')
        card.locator('.submit-answer').press('Enter')
        expect(card.locator('[role=status]')).to_contain_text('missed')
        card.locator('details a').first.click()
        page.locator('#return-case').click()
        expect(card.locator('details')).to_be_hidden()
        page.goto(base+'#practice')
        page.select_option('#round-filter','missed')
        page.locator('#round-start').click()
        item = page.locator('#round-item article')
        expect(item).to_have_id(qid, timeout=45000)
        item.locator('input').first.check()
        item.locator('.submit-answer').click()
        item.get_by_text('Clear flag',exact=True).click()
        expect(item.locator('[role=status]')).to_have_text('No review flag')
        page.select_option('#round-scope', 'C06.01')
        page.select_option('#round-filter','five')
        page.locator('#round-start').click()
        expect(item).to_have_attribute('data-bank','five')
        expect(item.locator('input')).to_have_count(5)
        item.locator('input').first.check()
        item.locator('.submit-answer').click()
        expect(item.locator(':scope > details')).to_be_visible()
        page.select_option('#round-scope', 'C04.02')
        page.locator('#round-challenge').click()
        expect(page.locator('#round-status')).to_contain_text('C04.02')
        expect(item.locator('input[type=checkbox]')).to_have_count(8)
        page.select_option('#round-scope','C01.01')
        page.locator('#round-challenge').click()
        expect(page.locator('#round-status')).to_contain_text('No eight-option cases')
        expect(page.locator('#round-scope')).to_have_value('C01.01')
        page = browser.new_page(java_script_enabled=False)
        page.goto(base+'learn/C04.02.html#sata')
        card = page.locator('#sata article').first
        card.locator('summary').press('Enter')
        expect(card.locator('details p')).to_be_visible()
        page = browser.new_page()
        page.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw Error('blocked')}})")
        page.goto(base+'learn/C04.02.html#sata')
        card = page.locator('#sata article').first
        card.locator('input').first.check()
        card.locator('.submit-answer').click()
        expect(card.locator('.selection-result')).to_be_visible()
        assert not errors, errors
        browser.close()
    print('PASS scope, keyboard, mobile, flags, retry, no JS and blocked storage')


if __name__ == '__main__':
    with site_url('--public' in sys.argv) as base:
        verify(base)
