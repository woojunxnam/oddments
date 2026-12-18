"""Check signed-off preview content and exercise the public study round UI."""
import argparse
import csv
import hashlib
import json
import re
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import expect, sync_playwright
from verify_v11_rounds import site_url
from v12_core import topics, render

docs = Path('docs/retake-v12')


def check():
    reviews = {r['id']: r for file in ['round-review.json','extension-review.json']
               for r in json.loads((docs/file).read_text(encoding='utf8'))['reviews']}
    assert set(reviews) == {t['id'] for t in topics}
    assert render() == Path('site/ma-core.html').read_text(encoding='utf8')
    def normalize(s):
        return re.sub(r'[\W_]+', '', re.sub(r'^\d+\. ', '', s).lower())
    ids, stems = set(), set()
    for path in Path('site/learn').glob('C*.html'):
        page = BeautifulSoup(path.read_text(encoding='utf8'), 'html.parser')
        for a in page.select('article[id]'):
            ids.add(a['id'])
            if a.h3:
                stems.add(normalize(a.h3.get_text(' ', strip=True)))
    original = len(ids)
    for t in topics:
        review = reviews[t['id']]
        data = json.dumps(t, sort_keys=True, ensure_ascii=False, separators=(',',':')).encode()
        assert review['sha256'] == hashlib.sha256(data).hexdigest() and review['verdict'] == 'KEEP'
        assert review['items'] == [dict(id=q['id'],answer=q['answer'],verdict='KEEP') for q in t['items']]
        for q in t['items']:
            assert q['id'] not in ids and normalize(q['stem']) not in stems
            assert len(set(q['options'])) == len(q['why']) == 5
            assert set(q['answer']) < set('ABCDE') and q['answer']
            ids.add(q['id'])
            stems.add(normalize(q['stem']))
    print('PASS preview hashes, keys, distinct IDs and normalized stems', original, len(ids)-original)
    with open('docs/retake-v11/legal-dispositions.csv', encoding='utf-8-sig') as f:
        held = {r['requirementId']: r['ruleHash'] for r in csv.DictReader(f) if r['currentLegalStatus']=='HOLD'}
    reviewed = set()
    for name in ('authority','operations','compounding','people'):
        for r in json.loads((docs/(name+'.json')).read_text(encoding='utf8'))['items']:
            assert r['id'] not in reviewed and held[r['id']] == r['ruleHash'] and r['verdict']=='HOLD'
            reviewed.add(r['id'])
    assert reviewed == set(held)
    print('PASS unresolved source hashes', len(reviewed))


def exercise(base):
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        p = browser.new_page(viewport={'width':390,'height':844})
        p.set_default_timeout(12000)
        errors = []
        p.on('pageerror', lambda err: errors.append(str(err)))
        for path in ['assets/ma-rounds.json','assets/workshop.mjs','assets/ma-rounds.mjs','ma-core.html']:
            response = p.request.get(base+path)
            assert response.ok and response.body().replace(b'\r\n',b'\n') == Path('site',path).read_bytes().replace(b'\r\n',b'\n'), path
        p.goto(base+'#learn')
        p.locator('[data-unit="C04.04"] a[href^="ma-core"]').click()
        expect(p.locator('section:target')).to_have_id('access')
        p.locator('main > a[href="./#practice"]').click()
        card = p.locator('#round-item article')
        stats = p.locator('#round-counts')
        cases = {q['id']:q for t in topics for q in t['items']}
        expect(stats).to_contain_text(f'{len(cases)} unseen')
        p.select_option('#round-size','40')
        p.click('#round-fresh')
        found = set()
        def answer(guess):
            q = cases[card.get_attribute('id')]
            expect(card.locator('details')).to_be_hidden()
            for key in q['answer']:
                card.locator(f'input[value="{key}"]').check()
            card.locator(':scope > label select').select_option('guessed' if guess else 'confident')
            card.locator('.submit-answer').click()
            expect(card.locator('.selection-result')).to_have_attribute('data-match','true')
            order = card.locator('input').evaluate_all('xs => xs.map(x=>x.value)')
            assert card.locator('details ol li').all_text_contents() == [q['why'][ord(c)-65] for c in order]
            assert p.evaluate('document.documentElement.scrollWidth <= innerWidth'), 'mobile overflow'
        expect(card).to_be_visible()
        first = card.get_attribute('id')
        for i in range(len(cases)):
            expect(card).to_be_visible()
            found.add(card.get_attribute('id'))
            answer(i==0)
            if not i:
                card.locator('details select').select_option('ACTOR')
                card.get_by_text('Retry', exact=True).click()
                answer(False)
            p.click('#round-next')
        assert found == set(cases)
        p.reload()
        expect(stats).to_contain_text('0 unseen · 0 due')
        expect(p.locator('#round-log li')).to_have_count(len(cases))
        p.locator('summary',has_text='My round-only review log').click()
        log = p.locator('#round-log li',has_text='Who acts · Due')
        expect(log).to_contain_text('First · matched · guessed')
        expect(log).to_contain_text('Latest retry · matched · confident')
        p.locator('summary',has_text='My round-only review log').click()
        p.click('#round-fresh')
        expect(p.locator('#round-status')).to_contain_text('No matching')
        p.select_option('#round-filter','unsure')
        p.click('#round-start')
        expect(card).to_have_id(first)
        p.evaluate("""id => {
          const k='oddments.mpje.v12.'+id+'@1', h=JSON.parse(localStorage[k]);
          if (h.step!==-1 || h.first.confidence!=='guessed' || h.attempts!==2) throw Error(k);
          h.due--; localStorage[k]=JSON.stringify(h);
        }""", first)
        p.click('#round-daily')
        expect(card).to_have_id(first)
        answer(False)
        expect(card.locator('.selection-result')).to_contain_text('Review in 1 day')
        p.select_option('#round-scope','C03.01')
        p.select_option('#round-filter','repeat')
        p.click('#round-start')
        expect(p.locator('#round-status')).to_contain_text('C03.01')
        card.locator('input').evaluate_all('xs=>xs.find(x=>!x.closest("article").dataset.answer.includes(x.value)).click()')
        card.locator('.submit-answer').click()
        expect(card.locator('.selection-result')).to_have_attribute('data-match','false')
        p.select_option('#round-filter','missed')
        p.click('#round-start')
        expect(card).to_be_visible()
        assert not errors, errors
        isolated = browser.new_page()
        isolated.goto(base+'#practice')
        expect(isolated.locator('#round-counts')).to_contain_text(f'{len(cases)} unseen')
        isolated.select_option('#round-size','40')
        isolated.select_option('#round-filter','ma')
        isolated.click('#round-start')
        pool = {q['id'] for t in topics if t['citation'].startswith('MA ') for q in t['items']}
        for _ in range(len(pool)):
            pool.remove(isolated.locator('#round-item article').get_attribute('id'))
            isolated.click('#round-next')
        isolated.click('#round-start')
        expect(isolated.locator('#round-status')).to_contain_text('No matching')
        isolated.click('#round-daily')
        expect(isolated.locator('#round-item article')).to_be_visible()
        assert isolated.evaluate("""async () => {
          const api = await import('./assets/ma-rounds.mjs');
          const row = (await api.scoped('C03.01'))[0];
          const key = 'oddments.mpje.v12.'+row.item.id+'@'+row.revision;
          for (const days of [1,3,7,14,14]) {
            const label=api.submit(row,true,'confident','C');
            if (label!=='Review in '+days+' day(s)') return false;
            const h=JSON.parse(localStorage[key]);
            h.due-=days;
            localStorage[key]=JSON.stringify(h);
          }
          return true;
        }""")
        browser.close()
        print('PASS mobile Learn, first/retry, all keys, reason order, flags, exhausted pool, daily and scope',base)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--public',action='store_true')
    args = parser.parse_args()
    check()
    with site_url(args.public) as url:
        exercise(url)
