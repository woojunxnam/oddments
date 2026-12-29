"""Check signed-off preview content and exercise the public study round UI."""
import argparse
import csv
import hashlib
import json
import re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from bs4 import BeautifulSoup
from playwright.sync_api import expect, sync_playwright
import open_extras  # noqa: F401
from verify_v11_rounds import site_url
from v12_core import topics, render, followups, edits, supplement, excerpts
from ma_casebook import CASES

docs = Path('docs/retake-v12')


def check():
    reviews = {r['id']: r for file in ['round-review.json','extension-review.json',
                                      'operations-review.json','dispensing-review.json',
                                      'orders-review.json','care-review.json','stock-review.json','fresh01a-review.json',
                                      'fresh01b-review.json','fresh01c-review.json',
                                      'fresh02a-review.json','fresh02b-review.json','fresh02c-review.json',
                                      'fresh03a-review.json','fresh03b-review.json','fresh03c-review.json',
                                      'fresh04a-review.json','fresh04b-review.json','fresh04c-review.json',
                                      'fresh05a-review.json','fresh05b-review.json','fresh05c-review.json',
                                      'fresh06a-review.json','fresh06b-review.json','fresh06c-review.json',
                                      'fresh07a-review.json','fresh07b-review.json','fresh07c-review.json',
                                      'fresh08a-review.json','fresh08b-review.json','fresh08c-review.json',
                                      'fresh09a-review.json','fresh09b-review.json','fresh09c-review.json',
                                      'fresh10a-review.json','fresh10b-review.json','fresh10c-review.json',
                                      'fresh11a-review.json','fresh11b-review.json','fresh11c-review.json',
                                      'fresh12a-review.json','fresh12b-review.json','fresh12c-review.json',
                                      'fresh13a-review.json','fresh13b-review.json','fresh13c-review.json',
                                      'fresh14a-review.json','fresh14b-review.json','fresh14c-review.json',
                                      'fresh15a-review.json','fresh15b-review.json','fresh15c-review.json']
               for r in json.loads((docs/file).read_text(encoding='utf8'))['reviews']}
    proof = json.loads((docs/'excerpt-provenance.json').read_text(encoding='utf8'))
    assert set(proof['spans']) == set(excerpts) == set(reviews)
    for t in topics:
        for url,quote,span in zip(t['urls'],excerpts[t['id']],proof['spans'][t['id']],strict=True):
            source,start,size,sha = span
            origin = proof['sources'][source]['url']
            assert start >= 0 and len(quote)==size and hashlib.sha256(quote.encode()).hexdigest()==sha
            if 'ecfr.gov' in url:
                section = url.split('section-')[1]
                assert 'part='+section.split('.')[0] in origin or 'sec'+section.replace('.','-')+'.xml' in origin
            else:
                assert url.split('#')[0]==origin
    assert set(reviews) == {t['id'] for t in topics}
    assert render() == Path('site/ma-core.html').read_text(encoding='utf8')
    def digest(obj):
        return hashlib.sha256(json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',',':')).encode()).hexdigest()
    assert supplement() == Path('site/assets/ma-supplement.mjs').read_text(encoding='utf8')
    evidence = json.loads((docs/'dispensing-review.json').read_text(encoding='utf8'))
    assert evidence['followupsVerdict']=='KEEP' and evidence['followupsSha256']==digest(followups)
    reviewed_edits = {r['id']:r for file in ('revisions-review.json','improved-review.json','v13-review.json','team-review.json','ops-edits-review.json')
                      for r in json.loads((docs/file).read_text(encoding='utf8'))['reviews']}
    assert len(edits) == len(reviewed_edits) == 46
    assert set(reviewed_edits) == {q['id'] for q in edits}
    cases = {r['title']:r for r in json.loads((docs/'casebook-review.json').read_text(encoding='utf8'))['reviews']}
    assert len(cases) == sum(map(len, CASES.values())) == 5
    for q in edits:
        r = reviewed_edits[q['id']]
        assert r['verdict']=='KEEP' and q['answer']==r['answer'] and digest(q)==r['sha256']
    pages = {}
    for code in ('105','247'):
        for case in CASES[code]:
            evidence = cases[case[0]]
            assert evidence['verdict'] == 'KEEP' and evidence['sha256'] == digest(case)
        assert render(code) == Path('site/ma-'+code+'.html').read_text(encoding='utf8')
        for link in BeautifulSoup(render(code),'html.parser').select('a[href^="learn/"]'):
            path,anchor = link['href'].split('#')
            if path not in pages:
                pages[path] = BeautifulSoup(Path('site',path).read_text(encoding='utf8'),'html.parser')
            assert pages[path].find(id=anchor), link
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
    notes, prompts = set(), set()
    core = BeautifulSoup(render(),'html.parser')
    for t in topics:
        for q in t['items']:
            panels = core.find(id=q['id'] if 'lesson' in q else t['id']).select('.source-text blockquote')
            assert [(b['cite'], b.get_text()) for b in panels] == [
                (url, '… '+quote+' …') for url,quote in zip(t['urls'],excerpts[t['id']],strict=True)]
        review = reviews[t['id']]
        data = json.dumps(t, sort_keys=True, ensure_ascii=False, separators=(',',':')).encode()
        assert review['sha256'] == hashlib.sha256(data).hexdigest() and review['verdict'] == 'KEEP'
        assert review['items'] == [dict(id=q['id'],answer=q['answer'],verdict='KEEP') for q in t['items']]
        for q in t['items']:
            assert q['id'] not in ids and normalize(q['stem']) not in stems
            size = len(q['options'])
            assert size in (5,8) and size == len(set(q['options'])) == len(q['why'])
            assert all(s.strip() for s in q['options'] + q['why'])
            assert set(q['answer']) < set('ABCDEFGH'[:size]) and q['answer']
            assert ''.join(sorted(set(q['answer']))) == q['answer']
            if size == 8:
                assert len(q['answer']) > 1
            if q['id'].startswith('MA14-'):
                lesson = q['lesson']
                section = core.find(id=q['id'])
                assert section and all(lesson[k] and lesson[k] in section.get_text() for k in
                    ('focus','note','recall','response','follow','solution'))
                assert normalize(lesson['note']) not in notes
                notes.add(normalize(lesson['note']))
                for k in ('recall','follow'):
                    assert normalize(lesson[k]) not in prompts
                    prompts.add(normalize(lesson[k]))
            ids.add(q['id'])
            stems.add(normalize(q['stem']))
    assert len(notes)==510 and len(prompts)==1020
    personnel_sata = [q for t in topics if t['unit'].startswith('C01.')
                      for q in t['items'] if len(q['options']) == 8]
    assert len(personnel_sata) == 15
    assert {len(q['answer']) for q in personnel_sata} == {3, 4, 5, 6}
    assert all(len(set(q['why'])) == 8 for q in personnel_sata)
    print('PASS preview hashes, keys, distinct IDs and normalized stems', original, len(ids)-original)
    with open('docs/retake-v11/legal-dispositions.csv', encoding='utf-8-sig') as f:
        held = {r['requirementId']: r['ruleHash'] for r in csv.DictReader(f) if r['currentLegalStatus']=='HOLD'}
    reviewed = set()
    for name in ('authority','operations','compounding','people'):
        for r in json.loads((docs/(name+'.json')).read_text(encoding='utf8'))['items']:
            assert r['id'] not in reviewed and held[r['id']] == r['ruleHash'] and r['verdict']=='HOLD'
            reviewed.add(r['id'])
    assert reviewed == set(held)
    proxy = json.loads((docs/'proxy-review.json').read_text(encoding='utf8'))['items']
    assert {r['id']:r['ruleHash'] for r in proxy if r['verdict']=='HOLD'} == held
    print('PASS unresolved source hashes', len(reviewed))


def exercise(base):
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        p = browser.new_page(viewport={'width':390,'height':844})
        p.set_default_timeout(12000)
        errors = []
        p.on('pageerror', lambda err: errors.append(str(err)))
        for path in ['assets/ma-rounds.json','assets/workshop.mjs','assets/ma-rounds.mjs',
                     'assets/ma-supplement.mjs','ma-core.html','ma-105.html','ma-247.html']:
            response = p.request.get(base+path)
            assert response.ok and response.body().replace(b'\r\n',b'\n') == Path('site',path).read_bytes().replace(b'\r\n',b'\n'), path
        reader = browser.new_page(java_script_enabled=False)
        reader.goto(base+'ma-core.html#MA14-label-print-1')
        dual_card = reader.locator('#MA14-label-print-1')
        panels = dual_card.locator('.source-text')
        expect(panels).to_have_count(2)
        for i, phrase in enumerate(('ten characters per inch', 'Schedule II')):
            quote = panels.nth(i).locator('blockquote')
            expect(quote).to_be_hidden()
            panels.nth(i).locator('summary').press('Space')
            expect(quote).to_be_visible()
            expect(quote).to_contain_text(phrase)
            assert quote.get_attribute('cite') == dual_card.locator('a', has_text=f'Source {i+1}').get_attribute('href')
        # One state provision and two federal rules govern the same date decision.
        triple = reader.locator('#MA14-series-window-1 .source-text')
        expect(triple).to_have_count(3)
        for i, phrase in enumerate(('30 days after', '90-day supply', 'before that date')):
            triple.nth(i).locator('summary').press('Enter')
            quote = triple.nth(i).locator('blockquote')
            expect(quote).to_be_visible()
            expect(quote).to_contain_text(phrase)
        all_sources = reader.locator('.source-text summary')
        all_sources.evaluate_all('els=>els.forEach(el=>el.parentElement.open=true)')
        for width in (390, 768, 1440):
            reader.set_viewport_size(dict(width=width, height=844))
            assert reader.evaluate('document.documentElement.scrollWidth <= innerWidth')
        print('PASS dual source keyboard, no JS, expanded source panels', all_sources.count())
        reader.close()
        p.goto(base+'#learn')
        for code in ('247','105'):
            p.locator(f'a[href="ma-{code}.html"]').first.click()
            expect(p.locator('#casebook article')).to_have_count(len(CASES[code]))
            for width in (1440, 768, 390):
                p.set_viewport_size(dict(width=width, height=844))
                assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
            p.locator('section details summary').first.click()
            expect(p.locator('section details p').first).to_be_visible()
            assert p.evaluate("""() => {
              for (const d of document.querySelectorAll('details')) d.open = true;
              const lessons = Array.from(document.querySelectorAll('section[id^="law-"]'));
              return lessons.length > 0 && lessons.every(el=>el.querySelector('.example')?.innerText.trim()
                && el.querySelector('details p')?.innerText.trim());
            }""")
            assert p.evaluate('document.documentElement.scrollWidth <= innerWidth')
            p.locator('a[href="./#learn"]').click()
        p.locator('[data-unit="C04.04"] details > summary').first.click()
        p.locator('[data-unit="C04.04"] a[href^="ma-core"]').click()
        expect(p.locator('section:target')).to_have_id('access')
        p.locator('main > a[href="./#practice"]').click()
        card = p.locator('#round-item article')
        stats = p.locator('#round-counts')
        cases = {q['id']:q for t in topics for q in t['items']}
        expect(stats).to_contain_text(f'{len(cases)} unseen')
        p.select_option('#round-size',str(len(cases)))
        p.select_option('#round-filter','regulations')
        p.click('#round-start')
        regulatory = sum(len(t['items']) for t in topics if re.search(r'(247|105) CMR',t['citation']))
        expect(p.locator('#round-status')).to_contain_text(f'1 of {regulatory}')
        p.evaluate("""() => {
          for (const k of Object.keys(localStorage)) if(k.startsWith('oddments.mpje.v12.')) localStorage.removeItem(k);
        }""")
        p.select_option('#round-filter','revised')
        p.click('#round-start')
        # Mixed chapter review loads all unit pages before the first case is ready.
        expect(p.locator('#round-start')).to_be_enabled(timeout=30000)
        expect(p.locator('#round-status')).to_contain_text(f'1 of {len(edits)}')
        for _ in edits:
            expect(card).to_have_attribute('data-revised','true')
            edit = next(q for q in edits if q['id']==card.get_attribute('id'))
            expect(card.locator('legend')).to_have_text(edit['stem'])
            card.locator('input[value="'+edit['answer']+'"]').check()
            card.locator('.submit-answer').click()
            expect(card.locator('.selection-result')).to_have_attribute('data-match','true')
            expect(card.locator('.follow-up')).to_have_count(2)
            p.click('#round-next')
        p.click('#round-fresh')
        by_item = {q['id']:t for t in topics for q in t['items']}
        found = set()
        def answer(guess):
            q = cases[card.get_attribute('id')]
            expect(card.locator(':scope > details')).to_be_hidden()
            for key in q['answer']:
                card.locator(f'input[value="{key}"]').check()
            card.locator(':scope > label select').select_option('guessed' if guess else 'confident')
            card.locator('.submit-answer').click()
            expect(card.locator('.selection-result')).to_have_attribute('data-match','true')
            expect(card.locator('.follow-up')).to_have_count(2)
            if 'lesson' in q:
                lesson = q['lesson']
                expect(card.locator('details').first).to_contain_text(lesson['note'])
                expect(card.locator('.follow-up summary')).to_have_text([lesson['recall'],lesson['follow']])
                expect(card.locator('.follow-up p')).to_have_text([lesson['response'],lesson['solution']])
                expect(card.locator('a[href^="ma-core.html#"]')).to_have_attribute('href','ma-core.html#'+q['id'])
            for panel in card.locator('.follow-up').all():
                panel.locator('summary').click()
                expect(panel.locator('p')).to_be_visible()
            t = by_item[q['id']]
            for i,url in enumerate(t['urls']):
                panel = card.locator('.source-text').nth(i)
                quote = panel.locator('blockquote')
                expect(quote).to_be_hidden()
                panel.locator('summary').press('Enter')
                expect(quote).to_be_visible()
                assert quote.text_content() == '… '+excerpts[t['id']][i]+' …'
                assert quote.get_attribute('cite') == url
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
        browser.close()


def exercise_pools(base):
    """Pool, scope and transfer checks. Each uses its own page, so they run beside exercise()."""
    cases = {q['id']:q for t in topics for q in t['items']}
    by_item = {q['id']:t for t in topics for q in t['items']}
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        isolated = browser.new_page()
        isolated.goto(base+'#practice')
        expect(isolated.locator('#round-counts')).to_contain_text(f'{len(cases)} unseen')
        isolated.select_option('#round-size',str(len(cases)))
        isolated.select_option('#round-filter','ma')
        isolated.click('#round-start')
        pool = {q['id'] for t in topics if t['citation'].startswith('MA ') for q in t['items']}
        for _ in range(len(pool)):
            pool.remove(isolated.locator('#round-item article').get_attribute('id'))
            isolated.click('#round-next')
        isolated.click('#round-start')
        expect(isolated.locator('#round-status')).to_contain_text('No matching')
        dual = {q['id'] for t in topics if t['citation'].startswith('MA ') and '21 CFR' in t['citation']
                for q in t['items']}
        assert len(dual) == 52
        isolated.select_option('#round-filter','both')
        isolated.click('#round-start')
        for _ in range(len(dual)):
            expect(isolated.locator('#round-status')).to_contain_text('Massachusetts + Federal')
            dual.remove(isolated.locator('#round-item article').get_attribute('id'))
            isolated.click('#round-next')
        isolated.select_option('#round-scope','C06.06')
        isolated.click('#round-start')
        loss_cases = {q['id'] for t in topics if t['unit']=='C06.06'
                      and t['citation'].startswith('MA ') and '21 CFR' in t['citation'] for q in t['items']}
        assert len(loss_cases) == 16
        for i in range(1, 17):
            expect(isolated.locator('#round-status')).to_contain_text(f'{i} of 16')
            loss_cases.remove(isolated.locator('#round-item article').get_attribute('id'))
            isolated.click('#round-next')
        assert not loss_cases
        isolated.select_option('#round-scope','')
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
        unloaded = browser.new_page()
        unloaded.route('**/workshop.mjs*', lambda route: route.abort())
        unloaded.goto(base+'#practice')
        expect(unloaded.locator('#round-personal')).to_be_disabled()
        unloaded.close()
        eight = browser.new_page(viewport={'width':390,'height':844})
        eight.goto(base+'#practice')
        eight.select_option('#round-size',str(len(cases)))
        eight.select_option('#round-filter','eight')
        eight.click('#round-start')
        expected = {q['id'] for q in cases.values() if len(q['options']) == 8}
        assert len(expected) == 203
        current = eight.locator('#round-item article')
        for i in range(len(expected)):
            expect(current.locator('input[type=checkbox]')).to_have_count(8)
            item_id = current.get_attribute('id')
            expected.remove(item_id)
            if not i:
                key = cases[item_id]['answer']
                for c in key[:-1]:
                    current.locator(f'input[value="{c}"]').check()
                current.locator('.submit-answer').click()
                expect(current.locator('.selection-result')).to_have_attribute('data-match','false')
                current.get_by_text('Retry', exact=True).click()
                for c in key:
                    current.locator(f'input[value="{c}"]').check()
                current.locator('.submit-answer').click()
                expect(current.locator('.selection-result')).to_have_attribute('data-match','true')
            eight.click('#round-next')
        eight.click('#round-start')
        expect(eight.locator('#round-status')).to_contain_text('No matching')
        eight.close()
        latest = browser.new_page()
        latest.goto(base+'#practice')
        latest.select_option('#round-size','60')
        latest.click('#round-latest')
        unseen = {q['id'] for t in topics[-30:] for q in t['items']}
        assert len(unseen) == 60
        assert sum(by_item[q]['unit'].startswith(('C03.', 'C04.')) for q in unseen) == 30
        assert sum(by_item[q]['unit'].startswith(('C06.', 'C07.')) for q in unseen) == 30
        for _ in range(len(unseen)):
            item_id = latest.locator('#round-item article').get_attribute('id')
            jurisdiction = 'Federal' if by_item[item_id]['citation'].startswith('Federal ·') else 'Massachusetts'
            expect(latest.locator('#round-status')).to_contain_text(jurisdiction)
            unseen.remove(item_id)
            latest.click('#round-next')
        latest.reload()
        latest.click('#round-latest')
        expect(latest.locator('#round-status')).to_contain_text('No unseen cases from the latest batch')
        latest.close()
        split = browser.new_page(viewport={'width':390,'height':844})
        split.goto(base+'#practice')
        remaining = {q['id'] for t in topics[-30:] for q in t['items']}
        for _ in range(3):
            split.select_option('#round-size','20')
            split.click('#round-latest')
            for _ in range(20):
                remaining.remove(split.locator('#round-item article').get_attribute('id'))
                split.click('#round-next')
            split.reload()
        assert not remaining
        split.close()
        print('PASS latest 60 in one round and three mobile rounds of 20')
        staff = browser.new_page()
        staff.goto(base+'#practice')
        staff.select_option('#round-size','40')
        staff.select_option('#round-scope','C01.06')
        staff.select_option('#round-filter','fresh')
        staff.click('#round-start')
        roles = {q['id'] for t in topics if t['unit']=='C01.06' for q in t['items']}
        assert len(roles) == 18
        for _ in range(len(roles)):
            roles.remove(staff.locator('#round-item article').get_attribute('id'))
            staff.click('#round-next')
        staff.reload()
        staff.select_option('#round-scope','C01.06')
        staff.click('#round-fresh')
        expect(staff.locator('#round-status')).to_contain_text('No matching')
        staff.close()
        personal = browser.new_page()
        personal.goto(base+'#practice')
        personal.select_option('#round-size',str(len(cases)))
        personal.click('#round-personal')
        remaining = {q['id'] for q in cases.values() if 'lesson' in q}
        for _ in range(len(remaining)):
            remaining.remove(personal.locator('#round-item article').get_attribute('id'))
            personal.click('#round-next')
        personal.reload()
        personal.click('#round-personal')
        expect(personal.locator('#round-status')).to_contain_text('No unseen cases')
        expect(personal.locator('#round-counts')).to_contain_text(f"{sum('lesson' not in q for q in cases.values())} unseen")
        personal.close()
        transfer = browser.new_page()
        transfer.goto(base+'#practice')
        expect(transfer.locator('#round-counts')).to_contain_text(f'{len(cases)} unseen')
        transfer.select_option('#round-scope','C07.07')
        transfer.select_option('#round-filter','focus')
        transfer.click('#round-start')
        current = transfer.locator('#round-item article')
        prior = current.get_attribute('id')
        current.locator('input').first.check()
        current.locator(':scope > label select').select_option('guessed')
        current.locator('.submit-answer').click()
        transfer.click('#round-transfer')
        expect(transfer.locator('#round-status')).to_contain_text('come back tomorrow')
        transfer.evaluate("""id => {
          const k='oddments.mpje.v12.'+id+'@1', h=JSON.parse(localStorage[k]);
          h.first.day--; h.last.day--; h.due--; localStorage[k]=JSON.stringify(h);
        }""",prior)
        transfer.click('#round-transfer')
        new_id = current.get_attribute('id')
        assert prior != new_id and prior.rsplit('-',1)[0] == new_id.rsplit('-',1)[0]
        print('PASS new case on previous mistake after day boundary')
        browser.close()
        print('PASS mobile Learn, first/retry, all keys, reason order, flags, exhausted pool, daily and scope',base)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--public',action='store_true')
    args = parser.parse_args()
    check()
    with site_url(args.public) as url, ProcessPoolExecutor(2) as pool:
        for job in [pool.submit(exercise, url), pool.submit(exercise_pools, url)]:
            job.result()
