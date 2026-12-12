#!/usr/bin/env python3
"""Focused retake guided-study checks with disposable browser histories."""
import argparse
import functools
import http.server
import json
import threading
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parents[1]
KEY='oddments.mpje.retake.study.v1'

def verify(site, evidence):
    evidence.mkdir(parents=True,exist_ok=True)
    data=json.loads((site/'retake/study-data.json').read_text())
    eligible=[c for c in data['cards'] if c['status']=='study']
    assert len({c['id'] for c in data['cards']})==len(data['cards'])
    for c in data['cards']:
        path,anchor=c['guide'].split('#')
        assert f'id="{anchor}"' in (site/'retake'/path).read_text(), c['id']
    class Handler(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*args): pass
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(site)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/retake/'
    report=[]
    errors=[]
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(headless=True)
            context=browser.new_context(viewport={'width':1440,'height':1000},accept_downloads=True)
            page=context.new_page()
            page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(url+'index.html')
            expect(page.get_by_role('link',name='Start guided study')).to_be_visible()
            page.get_by_role('link',name='Start guided study').click()
            expect(page.locator('#next-title')).to_contain_text('01')
            expect(page.locator('[data-reviewed="S01"]')).to_be_visible()
            expect(page.locator('#session-progress')).to_have_text('0 / '+str(len(data['sessions']))+' sessions reviewed')
            page.evaluate("localStorage.setItem('oddments.mpje.retake.v1','preserved-sentinel')")
            page.locator('[data-reviewed="S01"]').click()
            expect(page.locator('#next-title')).to_contain_text('02')
            page.reload()
            expect(page.locator('#next-title')).to_contain_text('02')
            page.locator('[data-reviewed="S01"]').click()
            expect(page.locator('#next-title')).to_contain_text('01')
            report.append('Start, manual completion, resume, undo')
            page.locator('#next-recall').click()
            expect(page.locator('#start-recall')).to_be_enabled()
            expect(page.locator('#recall-filter')).to_have_value('S01')
            page.locator('#start-recall').click()
            expect(page.locator('#recall-counter')).to_contain_text('PROMPT 1 OF 10')
            expect(page.locator('#recall-feedback')).to_be_hidden()
            page.locator('#reveal-answer').click()
            expect(page.locator('#recall-feedback')).to_be_visible()
            expect(page.locator('#recall-answer-title')).to_be_focused()
            page.locator('[data-rate="again"]').click()
            expect(page.locator('#recall-counter')).to_contain_text('PROMPT 2 OF 10')
            page.locator('#skip-recall').click()
            expect(page.locator('#recall-counter')).to_contain_text('PROMPT 3 OF 10')
            expect(page.locator('#recall-feedback')).to_be_hidden()
            assert page.evaluate(f"Object.keys(JSON.parse(localStorage.getItem('{KEY}')).ratings).length")==1
            assert page.evaluate("localStorage.getItem('oddments.mpje.retake.v1')")=='preserved-sentinel'
            report.append('Recall reveal, keyboard focus, again, skip, isolated quiz state')
            page.goto(url+'recall.html?mode=due')
            expect(page.locator('#recall-overview')).to_contain_text('1 eligible')
            page.locator('#start-recall').click()
            page.locator('#reveal-answer').click()
            page.locator('[data-rate="good"]').click()
            expect(page.locator('#recall-question')).to_have_text('Review round complete')
            expect(page.locator('#start-recall')).to_be_disabled()
            report.append('Due review and completed-round state')
            page.goto(url+'study.html')
            expect(page.locator('#rating-progress')).to_have_text('1 / '+str(len(eligible))+' prompts rated at least once')
            page.locator('[data-reviewed="S01"]').click()
            with page.expect_download() as download:
                page.locator('#export-study').click()
            backup=evidence/'backup.json';download.value.save_as(backup)
            restored=browser.new_context(viewport={'width':768,'height':1024})
            rp=restored.new_page();rp.goto(url+'study.html')
            expect(rp.locator('#import-study')).to_be_visible()
            rp.locator('#study-import-file').set_input_files(str(backup))
            expect(rp.locator('#study-backup-status')).to_contain_text('Backup merged')
            expect(rp.locator('#next-title')).to_contain_text('02')
            expect(rp.locator('#rating-progress')).to_have_text('1 / '+str(len(eligible))+' prompts rated at least once')
            bad=evidence/'invalid.json';bad.write_text('{"schema":0}')
            rp.locator('#study-import-file').set_input_files(str(bad))
            expect(rp.locator('#study-backup-status')).to_contain_text('Backup not imported')
            expect(rp.locator('#next-title')).to_contain_text('02')
            report.append('Backup export/restore and malformed input rejection')
            blocked=browser.new_context(accept_downloads=True)
            blocked.add_init_script("Storage.prototype.getItem=function(){throw new Error('blocked')};Storage.prototype.setItem=function(){throw new Error('blocked')};")
            bp=blocked.new_page();bp.goto(url+'recall.html?session=S01')
            expect(bp.locator('#study-storage-warning')).to_be_visible()
            expect(bp.locator('#start-recall')).to_be_enabled()
            bp.locator('#start-recall').click();bp.locator('#reveal-answer').click();bp.locator('[data-rate="hard"]').click()
            expect(bp.locator('#recall-status')).to_contain_text('Rating saved')
            with bp.expect_download() as download:
                bp.locator('#export-study').click()
            temp=evidence/'blocked-backup.json';download.value.save_as(temp)
            assert len(json.loads(temp.read_text())['ratings'])==1
            report.append('Storage denied: in-memory recall and export')
            nojs=browser.new_context(java_script_enabled=False);np=nojs.new_page();np.goto(url+'study.html')
            expect(np.get_by_role('heading',name='Available sessions')).to_be_visible()
            assert np.locator('.path-step').count()==len(data['sessions'])
            expect(np.locator('[data-reviewed="S01"]')).to_be_hidden()
            report.append('No-JavaScript reading route')
            page.goto(url+'recall.html?session=S13')
            expect(page.locator('#recall-filter')).to_have_value('S13')
            expect(page.locator('#start-recall')).to_be_enabled()
            page.locator('#start-recall').click()
            expected=sum(c['session']=='S13' and c['status']=='study' for c in data['cards'])
            expect(page.locator('#recall-counter')).to_contain_text(f'PROMPT 1 OF {expected}')
            page.locator('#reveal-answer').click()
            expect(page.locator('#recall-source')).to_have_attribute('href','prescription-changes.html#MA-RT-R2-EDIT-01')
            page.locator('[data-rate="hard"]').click()
            report.append('New R2 session recall, source link and rating')
            page.goto(url+'mastery.html')
            expect(page.locator('#rated-count')).to_have_text('2 / '+str(len(eligible))+' current prompts rated')
            expect(page.locator('#weak-total')).to_have_text('1 latest Again / Hard')
            expect(page.locator('#baseline-status')).to_contain_text('0 / 60 submitted')
            expect(page.locator('#baseline-review')).to_be_hidden()
            page.locator('#mastery-filter').select_option('hard')
            expect(page.locator('#mastery-cards .mastery-row')).to_have_count(1)
            page.locator('#mastery-cards').get_by_role('link',name='Recall this prompt').click()
            expect(page.locator('#recall-overview')).to_contain_text('Focused review')
            page.locator('#start-recall').click()
            expect(page.locator('#recall-counter')).to_contain_text('PROMPT 1 OF 1')
            page.locator('#reveal-answer').click()
            page.locator('[data-rate="good"]').click()
            expect(page.locator('#recall-question')).to_have_text('Review round complete')
            held=next(c for c in data['cards'] if c['status']!='study')
            page.goto(url+'recall.html?card='+held['id'])
            expect(page.locator('#focus-clear')).to_be_visible()
            expect(page.locator('#start-recall')).to_be_disabled()
            page.locator('#focus-clear').click()
            page.locator('#recall-filter').select_option('S01')
            page.locator('#recall-mode').select_option('all')
            expect(page.locator('#start-recall')).to_be_enabled()
            report.append('Weakness filters, baseline feedback gate, single-card review, held prompt exclusion')
            page.goto(url+'mastery.html')
            expect(page.locator('#weak-total')).to_have_text('0 latest Again / Hard')
            before=page.evaluate(f"localStorage.getItem('{KEY}')")
            page.locator('#mastery-filter').select_option('all')
            page.locator('#mastery-search').fill('RT-LABEL-01')
            expect(page.locator('#mastery-cards .mastery-row')).to_have_count(1)
            assert page.evaluate(f"localStorage.getItem('{KEY}')")==before
            page.evaluate("localStorage.setItem('oddments.mpje.retake.diagnostic.v1','invalid')")
            page.reload()
            expect(page.locator('#baseline-status')).to_contain_text('unavailable')
            expect(page.locator('#mastery-warning')).to_be_visible()
            assert page.evaluate("localStorage.getItem('oddments.mpje.retake.diagnostic.v1')")=='invalid'
            report.append('Read-only tracker and incompatible baseline record handling')
            # A disposable mock first attempt; no learner state is accessed.
            page.goto(url+'mock.html')
            expect(page.locator('#mock-start')).to_be_enabled()
            page.locator('#mock-start').click()
            expect(page.locator('#mock-position')).to_have_text('Question 1 of 120')
            expect(page.locator('#mock-results')).to_be_hidden()
            page.locator('input[name="answer"]').first.check()
            expect(page.locator('#mock-submit')).to_be_disabled()
            page.locator('input[name="confidence"][value="sure"]').check()
            page.locator('#mock-submit').click()
            expect(page.locator('#mock-position')).to_have_text('Question 2 of 120')
            page.reload()
            expect(page.locator('#mock-position')).to_have_text('Question 2 of 120')
            expect(page.locator('#mock-results')).to_be_hidden()
            # Exercise timeout from the original start time, rather than waiting.
            page.evaluate("""() => {const k='oddments.mpje.retake.mock-a.v1';const s=JSON.parse(localStorage.getItem(k));const shift=Date.now()-s.startedAt-9001000;s.startedAt+=shift;s.answers=s.answers.map(a=>({...a,at:a.at+shift}));localStorage.setItem(k,JSON.stringify(s));}""")
            page.reload()
            expect(page.locator('#mock-results')).to_be_visible()
            expect(page.locator('#mock-summary')).to_contain_text('119 unanswered')
            expect(page.locator('#mock-summary')).to_contain_text('timeout')
            expect(page.locator('#mock-explanations details')).to_have_count(120)
            assert page.evaluate(f"localStorage.getItem('{KEY}')")==before
            report.append('Mock timer, confidence gate, reload, timeout and source-linked feedback')
            # B and C use separate storage keys, packet fingerprints and answer records.
            a_record=page.evaluate("localStorage.getItem('oddments.mpje.retake.mock-a.v1')")
            for letter in ('b','c'):
                page.goto(url+'mock-'+letter+'.html')
                expect(page.locator('#mock-start')).to_be_enabled()
                page.locator('#mock-start').click()
                expect(page.locator('#mock-position')).to_have_text('Question 1 of 120')
                expect(page.locator('#mock-results')).to_be_hidden()
                page.locator('#mock-options input').first.check()
                page.locator('input[name="confidence"][value="sure"]').check()
                page.locator('#mock-submit').click()
                expect(page.locator('#mock-position')).to_have_text('Question 2 of 120')
                page.reload()
                expect(page.locator('#mock-position')).to_have_text('Question 2 of 120')
                expect(page.locator('#mock-results')).to_be_hidden()
                assert page.evaluate("key => JSON.parse(localStorage.getItem(key)).answers.length", 'oddments.mpje.retake.mock-'+letter+'.v1')==1
            assert page.evaluate("localStorage.getItem('oddments.mpje.retake.mock-a.v1')")==a_record
            report.append('Mock B/C separate first-attempt storage, scoring and reload')

            # V3 distinction practice: disposable state, exact-match grading, confidence, local isolation.
            v3=json.loads((site/'retake/v3-content.json').read_text())
            page.goto(url+'advanced-practice.html?session=S25')
            expect(page.locator('#v3-session')).to_have_value('S25')
            expect(page.locator('#v3-start')).to_be_enabled()
            page.locator('#v3-start').click()
            expect(page.locator('#v3-feedback')).to_be_hidden()
            expect(page.locator('#v3-submit')).to_be_disabled()
            first=next(q for q in v3['questions'] if q['session']=='S25')
            wrong=next(o['id'] for o in first['options'] if o['id'] not in first['answer'])
            page.locator('input[name="v3-answer"][value="'+wrong+'"]').check()
            expect(page.locator('#v3-submit')).to_be_disabled()
            page.locator('input[name="v3-confidence"][value="sure"]').check()
            page.locator('#v3-submit').click()
            expect(page.locator('#v3-result')).to_have_text('Review this distinction')
            expect(page.locator('#v3-rationales .v3-rationale')).to_have_count(len(first['options']))
            expect(page.locator('#v3-answer')).to_contain_text('Missing:')
            page.locator('#v3-retry').click()
            for answer in first['answer']:
                page.locator('input[name="v3-answer"][value="'+answer+'"]').check()
            page.locator('input[name="v3-confidence"][value="unsure"]').check()
            page.locator('#v3-submit').click()
            expect(page.locator('#v3-result')).to_have_text('Correct — review uncertainty')
            page.reload()
            expect(page.locator('#v3-stats')).to_contain_text('First-attempt correct 0 / 1')
            page.locator('#v3-mode').select_option('review')
            page.locator('#v3-start').click()
            expect(page.locator('#v3-position')).to_have_text('Question 1 of 1')
            for answer in first['answer']:
                page.locator('input[name="v3-answer"][value="'+answer+'"]').check()
            page.locator('input[name="v3-confidence"][value="sure"]').check()
            page.locator('#v3-submit').click()
            expect(page.locator('#v3-result')).to_have_text('Correct')
            page.locator('#v3-next').click()
            expect(page.locator('#v3-complete')).to_be_visible()
            expect(page.locator('#v3-start')).to_be_disabled()
            assert page.evaluate(f"localStorage.getItem('{KEY}')")==before
            assert page.evaluate("localStorage.getItem('oddments.mpje.retake.v1')")=='preserved-sentinel'
            with page.expect_download() as dl:
                page.locator('#v3-export').click()
            dl.value.save_as(evidence/'v3-practice.json')
            record=next(iter(json.loads((evidence/'v3-practice.json').read_text())['records'].values()))
            assert record['first']['correct'] is False and record['latest']['correct'] is True and record['count']==3
            page.goto(url+'recall.html?session=S29')
            expect(page.locator('#recall-filter')).to_have_value('S29')
            expect(page.locator('#start-recall')).to_be_enabled()
            page.locator('#start-recall').click()
            expect(page.locator('#recall-counter')).to_contain_text('PROMPT 1 OF '+str(sum(c['session']=='S29' for c in eligible)))
            report.append('V3 linked session, exact match/confidence, review filter, first/latest records, export and isolated storage')
            # Verify a real versioned recall card survives a reload, plus exported/imported history.
            with browser.new_context(viewport={'width':768,'height':900},accept_downloads=True) as backup_ctx:
                bp=backup_ctx.new_page()
                modern=next(c for c in eligible if c['id'].startswith('RT-V8-'))
                bp.goto(url+'recall.html?card='+modern['id'])
                expect(bp.locator('#start-recall')).to_be_enabled()
                bp.locator('#start-recall').click()
                bp.locator('#reveal-answer').click()
                bp.locator('[data-rate="good"]').click()
                expect(bp.locator('#recall-question')).to_have_text('Review round complete')
                saved=bp.evaluate(f"localStorage.getItem('{KEY}')")
                assert modern['id']+'@'+modern['revision'] in json.loads(saved)['ratings']
                bp.goto(url+'mastery.html')
                expect(bp.locator('#weak-total')).to_have_text('0 latest Again / Hard')
                assert bp.evaluate(f"localStorage.getItem('{KEY}')")==saved
                bp.reload()
                expect(bp.locator('#weak-total')).to_have_text('0 latest Again / Hard')
                assert bp.evaluate(f"localStorage.getItem('{KEY}')")==saved
            report.append('Versioned recall card rating persists across navigation and reload')
            for width in (390,768,1440):
                page.set_viewport_size({'width':width,'height':900})
                for route in ('index.html','study.html','recall.html?session=S01','packaging-safety.html','coverage.html','prescription-changes.html','controlled-pathways.html','patient-information.html','restricted-sales.html','facility-lifecycle.html','inspection-quality.html','stock-and-disposal.html','shared-and-institutional.html','compounding-law.html','fda-supply-safety.html','personal-licensure.html','personnel-authority.html','immunization-prescribing.html','collaboration-counseling-privacy.html','mastery.html','mock.html','mock-b.html','mock-c.html','legal-audit.html','final-gap-review.html','advanced-practice.html','source-coverage.html','document-inspection-lab.html','drug-classification.html','registration-stock-orders.html','nuclear-pharmacy.html','product-law-restricted.html','prescriber-authority-master.html','usp-technical-master.html','required-documents-master.html','drug-schedule-lab.html','wholesale-outsourcing-master.html','pmp-reporting-master.html','waiver-quality-master.html','special-settings-master.html','uramp-recovery-master.html','part2-breach-master.html','recall-rems-master.html','cold-chain-equipment-master.html','reporting-correction-master.html','miis-vaccine-records-master.html'):
                    page.goto(url+route)
                    page.wait_for_load_state('networkidle')
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'),(width,route)
                page.goto(url+'study.html');page.wait_for_load_state('networkidle');page.screenshot(path=str(evidence/f'study-{width}.png'),full_page=True)
                page.goto(url+'recall.html?session=S01');expect(page.locator('#start-recall')).to_be_enabled();page.locator('#start-recall').click();page.screenshot(path=str(evidence/f'recall-{width}.png'))
            page.goto(url+'mastery.html');page.wait_for_load_state('networkidle');page.screenshot(path=str(evidence/'mastery-1440.png'),full_page=True)
            report.append('Phone/tablet/desktop reflow; screenshots')
            assert not errors,errors
            report.append('No observed page errors in primary flow')
            browser.close()
    finally:
        server.shutdown();server.server_close()
    result={'status':'PASS','observed_checks':report,'eligible':len(eligible),'reference_only':len(data['cards'])-len(eligible)}
    (evidence/'guided-study-report.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--site',type=Path,default=ROOT/'site');ap.add_argument('--evidence',type=Path,default=ROOT/'test-results/retake-guided');args=ap.parse_args();verify(args.site.resolve(),args.evidence.resolve())
