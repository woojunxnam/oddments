#!/usr/bin/env python3
"""Exercise the R1 assessment over HTTP using disposable browser histories."""
import argparse
import functools
import http.server
import json
import threading
from html.parser import HTMLParser
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
KEY = 'oddments.mpje.retake.diagnostic.v1'
class TableRows(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.rows={}; self.active=None
    def handle_starttag(self, tag, attrs):
        if tag=='tr':
            rid=dict(attrs).get('id')
            if rid: self.active=rid;self.rows[rid]=''
    def handle_data(self, text):
        if self.active: self.rows[self.active]+=text+' '
    def handle_endtag(self, tag):
        if tag=='tr': self.active=None
def normalized(s): return ' '.join(s.split())

def verify(site, evidence):
    evidence.mkdir(parents=True, exist_ok=True)
    p=json.loads((site/'retake/diagnostic-data.json').read_text())
    table=TableRows();table.feed((site/'retake/master-tables.html').read_text())
    assert len(table.rows)==len(p['rules'])==60
    for r in p['rules']:
        row=normalized(table.rows[r['id']])
        assert normalized(r['rule']) in row,r['id']
        assert normalized(r['scope']) in row,r['id']
        assert normalized(r['trap']) in row,r['id']
        assert r['section'] in row,r['id']
    class Handler(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*args): pass
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(site)))
    threading.Thread(target=server.serve_forever,daemon=True).start()
    url=f'http://127.0.0.1:{server.server_port}/retake/'
    report=['All 60 master-table rows match canonical source rule, scope, distinction and section']
    errors=[]
    try:
        with sync_playwright() as pw:
            browser=pw.chromium.launch(headless=True)
            ctx=browser.new_context(viewport={'width':768,'height':1024},accept_downloads=True)
            page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
            page.goto(url+'study.html')
            page.get_by_role('link',name='Start or resume baseline').click()
            expect(page.locator('#diag-start')).to_be_enabled()
            expect(page.locator('#diag-results')).to_be_hidden()
            page.evaluate("localStorage.setItem('oddments.mpje.retake.v1','label-sentinel');localStorage.setItem('oddments.mpje.retake.study.v1','study-sentinel')")
            page.locator('#diag-start').click()
            expect(page.locator('#diag-question')).to_be_focused()
            expect(page.locator('#diag-submit')).to_be_disabled()
            q=p['questions'][0]
            wrong=next(o['id'] for o in q['options'] if o['id'] not in q['answer'])
            page.locator(f'input[name="answer"][value="{wrong}"]').check()
            expect(page.locator('#diag-submit')).to_be_disabled()
            page.locator('input[name="confidence"][value="sure"]').check()
            page.locator('#diag-submit').click()
            expect(page.locator('#diag-position')).to_have_text('Question 2 of 60')
            expect(page.locator('#diag-results')).to_be_hidden()
            assert page.locator('#diag-all').inner_text()==''
            page.locator('#diag-pause').click()
            expect(page.locator('#diag-start')).to_have_text('Resume at question 2')
            page.reload()
            expect(page.locator('#diag-start')).to_have_text('Resume at question 2')
            report.append('Entry, required confidence, immutable submission, hidden feedback, pause and reload')
            with page.expect_download() as download:
                page.locator('#diag-export').click()
            backup=evidence/'baseline-backup.json';download.value.save_as(backup)
            assert len(json.loads(backup.read_text())['answers'])==1
            other=browser.new_context(); op=other.new_page();op.goto(url+'diagnostic.html')
            expect(op.locator('#diag-import')).to_be_enabled()
            op.locator('#diag-file').set_input_files(str(backup))
            expect(op.locator('#diag-backup-status')).to_contain_text('restored')
            expect(op.locator('#diag-start')).to_have_text('Resume at question 2')
            invalid=evidence/'bad.json';invalid.write_text('{"schema":0}')
            op.locator('#diag-file').set_input_files(str(invalid))
            expect(op.locator('#diag-backup-status')).to_contain_text('not imported')
            expect(op.locator('#diag-start')).to_have_text('Resume at question 2')
            report.append('Backup export/restore, malformed import and retained progress')
            page.locator('#diag-start').click()
            for i,q in enumerate(p['questions'][1:],start=1):
                expect(page.locator('#diag-position')).to_have_text(f'Question {i+1} of 60')
                for ans in q['answer']:
                    page.locator(f'input[name="answer"][value="{ans}"]').check()
                conf='guess' if i==1 else 'sure'
                page.locator(f'input[name="confidence"][value="{conf}"]').check()
                page.locator('#diag-submit').click()
                if (i+1)%20==0 and i+1<60:
                    expect(page.locator('#diag-start')).to_have_text(f'Resume at question {i+2}')
                    expect(page.locator('#diag-results')).to_be_hidden()
                    page.locator('#diag-start').click()
            expect(page.locator('#diag-score')).to_have_text('59 / 60 correct')
            expect(page.locator('#diag-review-count')).to_have_text('2 items need review')
            expect(page.locator('#diag-priorities .diag-priority-row').first).to_contain_text('Confident wrong')
            expect(page.locator('#diag-priorities .diag-priority-row').last).to_contain_text('Uncertain correct')
            assert page.locator('#diag-all details').count()==60
            assert page.evaluate("localStorage.getItem('oddments.mpje.retake.v1')")=='label-sentinel'
            assert page.evaluate("localStorage.getItem('oddments.mpje.retake.study.v1')")=='study-sentinel'
            page.reload();expect(page.locator('#diag-score')).to_have_text('59 / 60 correct')
            report.append('All 60 submissions, block pauses, exact result, confidence priority, option explanations, isolated history')
            for width in (390,768,1440):
                page.set_viewport_size({'width':width,'height':900})
                for route in ('diagnostic.html','master-tables.html','study.html'):
                    page.goto(url+route);page.wait_for_load_state('networkidle')
                    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(width,route)
                page.goto(url+'diagnostic.html')
                expect(page.locator('#diag-score')).to_have_text('59 / 60 correct')
                page.screenshot(path=str(evidence/f'diagnostic-results-{width}.png'))
            report.append('390/768/1440px result, guide and study-path reflow')
            blocked=browser.new_context(accept_downloads=True)
            blocked.add_init_script("Storage.prototype.getItem=function(){throw new Error('blocked')};Storage.prototype.setItem=function(){throw new Error('blocked')}")
            bp=blocked.new_page();bp.goto(url+'diagnostic.html')
            expect(bp.locator('#diag-warning')).to_be_visible()
            expect(bp.locator('#diag-start')).to_be_enabled()
            bp.locator('#diag-start').click()
            bp.locator('input[name="answer"]').first.check()
            bp.locator('input[name="confidence"][value="sure"]').check()
            bp.locator('#diag-submit').click()
            expect(bp.locator('#diag-position')).to_have_text('Question 2 of 60')
            with bp.expect_download() as download: bp.locator('#diag-export').click()
            path=evidence/'blocked-baseline.json';download.value.save_as(path)
            assert len(json.loads(path.read_text())['answers'])==1
            report.append('Blocked storage supports in-memory assessment and export')
            assert not errors,errors
            browser.close()
    finally:
        server.shutdown();server.server_close()
    outcome={'status':'PASS','items':60,'observed_checks':report}
    (evidence/'diagnostic-report.json').write_text(json.dumps(outcome,indent=2)+'\n')
    print(json.dumps(outcome,indent=2))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--site',type=Path,default=ROOT/'site');parser.add_argument('--evidence',type=Path,default=ROOT/'test-results/retake-guided/diagnostic');args=parser.parse_args();verify(args.site.resolve(),args.evidence.resolve())
