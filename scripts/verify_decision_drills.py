"""Synthetic chapter and reader drills. Never read a learner profile."""
import json
import sys
from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import open_extras  # noqa: F401
from verify_v11_rounds import site_url


def verify(base):
    data = json.loads(Path('site/assets/decision-drills.json').read_text(encoding='utf8'))
    # A later review corrected or completed some older answers. The page shows those texts.
    fixes = json.loads(Path('site/assets/old-items.json').read_text(encoding='utf8'))
    for item in (i for unit in data.values() for topic in unit.values() for i in topic['items'] if i['id'] in fixes):
        verdict, text = fixes[item['id']]
        item['a'] = (item['a'] + ' (Extra detail. Learn this last.)' if verdict == 'TRIVIAL'
                     else ('The question leaves out a fact. ' if verdict == 'UNCLEAR' else 'Corrected answer. ') + text)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        p = browser.new_page(viewport={'width':390,'height':830},reduced_motion='reduce')
        errors = []
        p.on('pageerror', lambda e: errors.append(str(e)))
        for asset in ['decision-drills.json', 'decision-drills.mjs', 'workshop.mjs','course.css']:
            res = p.request.get(base+'assets/'+asset)
            assert res.ok and res.text().replace('\r\n','\n') == (Path('site/assets')/asset).read_text(encoding='utf8')
        p.goto(base+'#practice')
        expect(p.locator('#practice [data-drill^="C0"] .drill-tools')).to_have_count(9)
        priority = {'C04':'★★', 'C06':'★★', 'C07':'★★', 'C08':'★'}
        for tab in ('learn', 'practice'):
            expect(p.locator(f'#{tab} .study-key')).to_have_count(1)
            labels = p.locator(f'#{tab} summary .study-stars').evaluate_all(
                "nodes=>nodes.map(n=>[n.closest('summary').textContent.slice(0,3),n.textContent])")
            assert [tuple(row) for row in labels] == list(priority.items()), labels
        for opt in p.locator('#round-scope option').all():
            value = opt.get_attribute('value')
            assert opt.inner_text().count('★') == len(priority.get(value, ''))
        print('PASS Learn, Practice and chapter selector priorities')
        for i in range(1,10):
            chapter = f'C{i:02}'
            deck = p.locator(f'#practice [data-drill="{chapter}"]')
            deck.evaluate('d => d.closest("details").open=true')
            deck.get_by_role('button',name='Short cases').click()
            size = sum(item['kind']=='Case' for uid, topics in data.items() if uid.startswith(chapter)
                       for s in topics.values() for item in s['items'])
            for n in range(size):
                expect(deck.locator('.drill-solution')).to_have_count(0)
                deck.locator('textarea').fill('synthetic answer only')
                deck.get_by_text('Show reasoning').click()
                deck.get_by_text('See the rule in context').click()
                link = deck.locator('.drill-solution a')
                assert link.get_attribute('href').startswith(base+'learn/'+chapter)
                assert deck.locator('mark').inner_text()
                deck.get_by_text('Missed' if i==4 and n==0 else 'Got it',exact=True).click()
            expect(deck.get_by_text('Round complete',exact=False)).to_be_visible()
        print('PASS nine chapters, all 25 new cases with delayed explanations')
        p.goto(base+'#practice')
        focus = p.locator('[data-drill="topics"]')
        for i in range(5):
            focus.locator('select').select_option(index=i)
            focus.get_by_text('Quick 10').click()
            expect(focus.locator('select')).to_be_disabled()
            assert '1 of 10' in focus.locator('.drill-stage > small:first-child').inner_text()
            focus.get_by_text('End round').click()
            expect(focus.locator('select')).to_be_enabled()
        print('PASS four topic filters and all chapters')
        deck = p.locator('#practice [data-drill="C04"]')
        deck.evaluate('d => d.closest("details").open=true')
        deck.get_by_text('Missed or unsure (1)').click()
        deck.get_by_text('Show reasoning').click()
        dest = deck.locator('.drill-solution a').get_attribute('href')
        p.goto(dest)
        host = p.locator('#decision-practice')
        host.get_by_text('Missed or unsure (1)').click()
        host.get_by_text('Show reasoning').click()
        host.get_by_text('Unsure',exact=True).click()
        host.get_by_text('Retry these questions').click()
        host.get_by_text('Show reasoning').click()
        host.get_by_text('Got it',exact=True).click()
        expect(host.get_by_text('Missed or unsure (0)')).to_be_disabled()
        assert 'synthetic answer' not in p.evaluate('JSON.stringify(localStorage)')
        print('PASS Learn -> Practice -> exact note -> retry -> clear')
        for j,(uid,topics) in enumerate(data.items()):
            p.set_viewport_size({'width':[390,768,1440][j%3],'height':850})
            p.goto(base+'learn/'+uid+'.html')
            p.get_by_role('button', name='Open all full rules', exact=True).click()
            marks = p.locator('section > .rule-text > p mark.decision-point')
            expect(marks).to_have_count(len(topics))
            actual = marks.evaluate_all('''nodes=>nodes.map(m=>[
                m.closest("section").id, m.textContent, m.parentElement.textContent,
                Array.from(m.closest(".rule-text").querySelectorAll(":scope > p"),p=>p.textContent).join(" ")
            ])''')
            for anchor, selected, paragraph, full in actual:
                # Short paragraphs split the original context, but must preserve every word in order.
                context = topics[anchor]['context']
                assert selected == topics[anchor]['focus'] and paragraph in context and context in full, (uid,anchor)
            assert not p.locator('aside.decision-point').count()
            variant, = [i for t in topics.values() for i in t['items'] if i['kind']=='What changes?']
            box = p.locator('aside.apply-rule').filter(has_text=variant['q'])
            expect(box.locator('details p')).to_be_hidden()
            box.locator('summary').press('Enter')
            expect(box.locator('details p')).to_have_text(variant['a'])
            p.get_by_text('Hide highlights',exact=True).click()
            expect(marks.first).to_have_css('background-color', 'rgba(0, 0, 0, 0)')
            expect(marks.first).to_be_visible()
            p.get_by_text('Show highlights',exact=True).click()
            p.get_by_text('Practice first ↓',exact=True).click()
            host.get_by_role('button',name='What changes?').click()
            expect(host.locator('.drill-question')).to_have_text(variant['q'])
            host.get_by_text('Show reasoning').click()
            host.get_by_text('See the rule in context').click()
            expect(host.locator('mark')).to_be_visible()
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),uid
            assert host.locator('.drill-solution a').get_attribute('href').startswith(base+'learn/'+uid+'.html#'), (uid, p.url, host.locator('.drill-solution a').get_attribute('href'))
        print('PASS 60 unit drills, highlights and viewport widths',sum(map(len,data.values())))
        traps = {i['q']:(uid,anchor,i) for uid,t in data.items() for anchor,s in t.items()
                 for i in s['items'] if i['kind']=='Find the trap'}
        assert len(traps) == 12
        for j,(uid,anchor,item) in enumerate(traps.values()):
            p.set_viewport_size({'width':[390,768,1440][j%3],'height':850})
            p.goto(base+'learn/'+uid+'.html#'+anchor)
            box = p.locator('#'+anchor+' .trap-inline')
            expect(box.locator('.trap-feedback')).to_have_count(0)
            box.get_by_text(item['no'],exact=True).press('Enter')
            expect(box.locator('.trap-feedback strong').first).to_be_focused()
            expect(box).to_contain_text(item['why'])
            expect(box.locator('details p')).to_be_hidden()
            box.locator('summary').press('Enter')
            expect(box.locator('details p')).to_have_text(item['answer'])
            assert box.locator('a').get_attribute('href') == item['url']
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
        p.goto(base+'#practice')
        for chapter in ['C04','C06','C07','C08']:
            deck = p.locator(f'#practice [data-drill="{chapter}"]')
            deck.evaluate('d => d.closest("details").open=true')
            deck.get_by_text('Find the trap (3)').click()
            for step in range(3):
                uid,anchor,item = traps[deck.locator('.drill-question').inner_text()]
                assert uid.startswith(chapter)
                deck.get_by_text(item['yes'],exact=True).click()
                expect(deck.locator('.trap-feedback')).to_contain_text(item['a'])
                assert deck.locator('.drill-passage a').get_attribute('href').endswith(uid+'.html#'+anchor)
                deck.get_by_text('Unsure' if not step else 'Got it',exact=True).click()
            deck.get_by_text('Retry these questions').click()
            deck.locator('.trap-choices button').first.click()
            deck.get_by_text('Got it',exact=True).click()
            expect(deck.get_by_text('Missed or unsure (0)')).to_be_disabled()
        print('PASS 12 traps, both choices, follow-ups, exact anchors and retry')
        for kind,style in [('Numbers & deadlines','number'),('MA vs Federal','law')]:
            p.goto(base+'#practice')
            numbers = {i['q']:(uid,anchor,i) for uid,t in data.items() for anchor,s in t.items()
                       for i in s['items'] if i['kind']==kind}
            assert len(numbers) == 10
            focus.locator('select').select_option(value='C')
            focus.get_by_text(kind+' (10)').click()
            for n in range(10):
                uid,anchor,item = numbers.pop(focus.locator('.drill-question').inner_text())
                expect(focus.locator('.number-guide')).to_have_count(0)
                focus.get_by_text('Show reasoning').press('Enter')
                expect(focus.locator('.number-guide dd')).to_have_text([row[1] for row in item['compare']])
                assert focus.locator('.drill-passage a').get_attribute('href').endswith(uid+'.html#'+anchor)
                if not n:
                    first = uid,anchor,item
                focus.get_by_text('Unsure' if not n else 'Got it',exact=True).click()
            uid,anchor,item = first
            p.goto(base+'learn/'+uid+'.html#'+anchor)
            host.get_by_text('Missed or unsure (1)').click()
            expect(host.locator('.drill-question')).to_have_text(item['q'])
            host.get_by_text('Show reasoning').click()
            host.get_by_text('Got it',exact=True).click()
            for j,(uid,t) in enumerate(data.items()):
                if not any(i['kind']==kind for s in t.values() for i in s['items']):
                    continue
                p.set_viewport_size({'width':[390,768,1440][j%3],'height':850})
                p.goto(base+'learn/'+uid+'.html')
                for anchor,s in t.items():
                    for item in (i for i in s['items'] if i['kind']==kind):
                        box = p.locator('#'+anchor+' .'+style+'-inline')
                        expect(box.locator('.number-guide')).to_be_hidden()
                        box.locator(':scope > details > summary').press('Enter')
                        expect(box.locator(':scope > details > p')).to_have_text(item['a'])
                        for label,url in item['sources'].items():
                            assert box.get_by_text(label,exact=False).get_attribute('href') == url
                        if style == 'law':
                            expect(box.locator('dt')).to_have_text(['Federal','Massachusetts'])
                            expect(box.locator('details details p')).to_be_hidden()
                            box.locator('details details summary').press('Enter')
                            expect(box.locator('details details p')).to_have_text(item['answer'])
                        if item['related']:
                            assert box.locator('a').first.get_attribute('href').endswith(uid+'.html#'+item['related'])
                        assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
            print('PASS 10',kind,'mixed practice, review, citations and inline disclosures')
        p.goto(base+'#practice')
        focus.locator('select').select_option(value='C')
        applications = {i['q']:(uid,x,i) for uid,t in data.items() for x,s in t.items()
                        for i in s['items'] if i['kind']=='Practice decisions'}
        assert len(applications) == 51
        for choice in ['no','yes']:
            focus.get_by_text(f'Practice decisions ({len(applications)})').click()
            remaining = applications.copy()
            for j in range(len(applications)):
                uid,x,item = remaining.pop(focus.locator('.drill-question').inner_text())
                expect(focus.locator('.trap-feedback')).to_have_count(0)
                focus.get_by_text(item[choice],exact=True).press('Enter')
                expect(focus.locator('.trap-feedback')).to_contain_text(item['why'])
                expect(focus.locator('.trap-feedback details p')).to_be_hidden()
                focus.locator('.trap-feedback summary').press('Enter')
                expect(focus.locator('.trap-feedback details p')).to_have_text(item['answer'])
                assert focus.locator('.drill-passage a').get_attribute('href').endswith(uid+'.html#'+x)
                focus.get_by_text('Missed' if choice=='no' else 'Got it',exact=True).click()
            expect(focus.get_by_text('Missed or unsure ('+(str(len(applications)) if choice=='no' else '0')+')')).to_be_visible()
        print('PASS 51 application decisions, 102 choice paths, explanations, follow-ups and flags')
        packet = json.loads(Path('docs/retake-v11/reviews/teaching-boundaries.json').read_text(encoding='utf8'))
        cards = packet['cards']
        p.goto(base+'#learn')
        p.get_by_role('link', name='Reading rules in context').click()
        assert p.url == base+'study-boundaries.html'
        res = p.request.get(p.url)
        assert res.ok and res.text().replace('\r\n','\n') == Path('site/study-boundaries.html').read_text(encoding='utf8')
        plain = browser.new_page(java_script_enabled=False,viewport={'width':390,'height':800})
        plain.goto(p.url)
        expect(plain.locator('.boundary-note')).to_have_count(20)
        expect(plain.locator('.boundary-note table')).to_have_count(6)
        plain.locator('.boundary-note summary').first.press('Enter')
        expect(plain.locator('.boundary-note details p').first).to_be_visible()
        plain.close()
        for j,uid in enumerate(sorted({c['target'].split('#')[0] for c in cards})):
            p.set_viewport_size({'width':[390,768,1440][j%3],'height':850})
            relevant = [c for c in cards if c['target'].startswith(uid+'#')]
            p.goto(base+'learn/'+uid+'.html')
            expect(p.locator('.boundary-note')).to_have_count(len(relevant),timeout=15000)
            for card in relevant:
                note = p.locator('#'+card['target'].split('#')[1]+' .boundary-note').filter(has_text=card['title'])
                expect(note.locator('details p')).to_be_hidden()
                note.locator('summary').press('Enter')
                expect(note.locator('details p')).to_have_text(card['answer'])
                if 'table' in card:
                    assert note.locator('tr').evaluate_all('rows=>rows.map(row=>[...row.cells].map(c=>c.textContent))') == card['table']
                assert note.locator('a').evaluate_all('nodes => nodes.map(a=>a.href)') == list(card['sources'].values())
                assert p.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
        print('PASS 20 source comparisons, 14 lessons and no-script reader')
        # Do not infer a successful save or lose a same-page retry when storage fails.
        offline = browser.new_page(viewport={'width':390,'height':790}, reduced_motion='reduce')
        offline.on('pageerror', lambda e: errors.append(str(e)))
        offline.add_init_script('''Object.defineProperty(window, "localStorage", {
            get() { throw new DOMException("Denied","SecurityError"); }
        })''')
        offline.goto(base+'learn/C06.04.html#decision-practice')
        drills = offline.locator('#decision-practice')
        drills.get_by_role('button',name='Short cases').press('Enter')
        expect(drills.locator('.drill-question')).to_be_focused()
        drills.get_by_text('Show reasoning').press('Enter')
        expect(drills.locator('.drill-solution > p')).to_be_focused()
        drills.get_by_text('Missed',exact=True).press('Enter')
        expect(drills.get_by_role('status')).to_contain_text('Storage unavailable')
        drills.get_by_text('End round').click()
        drills.get_by_text('Missed or unsure (1)').click()
        expect(drills.locator('.drill-stage > small:first-child')).to_contain_text('1 of 1')
        print('PASS keyboard reveal and denied-storage retry')
        assert not errors, errors
        browser.close()


if __name__ == '__main__':
    with site_url('--public' in sys.argv) as url:
        verify(url)
