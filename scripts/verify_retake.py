#!/usr/bin/env python3
"""Focused checks for the isolated retake route. Browser checks use disposable profiles."""
from __future__ import annotations
import argparse
import functools
import http.server
import json
import tempfile
import threading
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT=Path(__file__).resolve().parents[1]

class Elements(HTMLParser):
    def __init__(self):super().__init__();self.ids=[];self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if 'id' in a:self.ids.append(a['id'])
        if tag in ('a','link','script'):
            v=a.get('href',a.get('src'))
            if v:self.links.append(v)

def static(site):
    checks=[];base=site/'retake';data=json.loads((base/'content.json').read_text())
    ids=[q['id'] for q in data['questions']];assert len(ids)==len(set(ids))
    sources={s['id'] for s in data['sources']};assert len(sources)==len(data['sources'])
    for q in data['questions']:
        opts={o['id'] for o in q['options']};assert len(opts)==len(q['options'])
        assert q['type'] in ('SBA','SATA') and set(q['answer'])<=opts
        assert len(q['answer'])==len(set(q['answer'])) and q['answer']
        assert q['type']!='SBA' or len(q['answer'])==1
        assert q.get('revision') and len(q['revision'])==16
        assert q['sourceIds'] and set(q['sourceIds'])<=sources
        assert all(o.get('text') and o.get('explanation') for o in q['options'])
    checks.append(f'{len(ids)} unique, source-linked questions with valid keys, revisions and complete rationales')
    for section in data['sections']:assert set(section.get('sourceIds',[]))<=sources
    for path in base.glob('*.html'):
        parser=Elements();parser.feed(path.read_text());assert len(parser.ids)==len(set(parser.ids)),path
        for link in parser.links:
            url=urlparse(link)
            if url.scheme or url.netloc:continue
            target=(path.parent/unquote(url.path)).resolve() if url.path else path
            if target.is_dir():target/= 'index.html'
            assert target.exists(),f'{path.name}: missing {link}'
            if url.fragment and not url.fragment.startswith('/') and '/' not in url.fragment and target.suffix=='.html':
                other=Elements();other.feed(target.read_text());assert url.fragment in other.ids,f'Missing anchor {link}'
    checks.append('All retake page IDs, local assets, note routes and static anchors resolve')
    hub=(site/'index.html').read_text()
    learn=hub.split('<!-- course-learn -->')[1].split('<!-- end-course -->')[0]
    assert 'retake/' not in hub.replace(learn, '')
    assert all(f'href="retake/{name}"' in learn for name in
               ('mock.html','mock-b.html','mock-c.html','diagnostic.html','recall.html'))
    assert '<script' not in learn and 'oddments.mpje.retake' not in hub
    checks.append('Learn links to isolated Retake engines without loading them on Home')
    assert 'oddments.mpje.retake.v1' in (base/'app.js').read_text()
    assert 'localStorage.clear' not in (base/'app.js').read_text()
    checks.append('Dedicated progress namespace; no global storage clearing')
    return data,checks

def browser_checks(site,data,evidence,browser_executable=None):
    from playwright.sync_api import sync_playwright
    class Handler(http.server.SimpleHTTPRequestHandler):
        def log_message(self,*args):pass
    server=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Handler,directory=str(site)))
    thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
    base=f'http://127.0.0.1:{server.server_port}/retake/'
    checks=[];errors=[]
    evidence.mkdir(parents=True,exist_ok=True)
    try:
        with sync_playwright() as p:
            browser=p.chromium.launch(headless=True,executable_path=str(browser_executable) if browser_executable else None)
            ctx=browser.new_context(viewport={'width':1440,'height':1000})
            page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
            for route in ('index.html','labeling.html','practice.html'):
                page.goto(base+route);page.wait_for_load_state('networkidle')
                assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),route
            checks.append('Desktop routes render without horizontal overflow')
            page.goto(base+'practice.html?q=MA-RETAKE-LABEL-002');page.wait_for_selector('#check-answer')
            assert page.locator('#check-answer').is_disabled()
            page.check('input[name=answer][value=A]');assert page.locator('#check-answer').is_disabled()
            page.check('input[name=confidence][value=sure]');page.click('#check-answer')
            assert page.locator('#feedback h3').inner_text()=='Review this rule'
            page.fill('#personal-note','Separate the prescription order from the patient label.')
            page.reload();page.wait_for_selector('#feedback:not([hidden])')
            assert page.locator('#personal-note').input_value().startswith('Separate')
            checks.append('Unanswered/confidence gating, wrong SBA grading, notes and reload persistence')
            page.click('#retry-question');page.check('input[name=answer][value=B]');page.check('input[name=confidence][value=unsure]');page.click('#check-answer')
            assert page.locator('#feedback h3').inner_text()=='Correct'
            assert 'stays in your review list' in page.locator('#feedback').inner_text()
            page.click('#retry-question');page.check('input[name=answer][value=B]');page.check('input[name=confidence][value=sure]');page.click('#check-answer')
            stored=page.evaluate("JSON.parse(localStorage.getItem('oddments.mpje.retake.v1'))")
            assert stored['attempts'][0]['selected']==['A'] and len(stored['attempts'])==3
            checks.append('Correct-but-uncertain review, retry history and immutable first-attempt evidence')
            page.goto(base+'practice.html?q=MA-RETAKE-LABEL-001');page.wait_for_selector('#check-answer')
            for v in ('A','C','D'):page.check(f'input[name=answer][value={v}]')
            page.check('input[name=confidence][value=sure]');page.click('#check-answer')
            assert page.locator('#feedback h3').inner_text()=='Review this rule'
            page.click('#retry-question')
            for v in ('A','C','D','E'):page.check(f'input[name=answer][value={v}]')
            page.check('input[name=confidence][value=sure]');page.click('#check-answer')
            assert page.locator('#feedback h3').inner_text()=='Correct'
            checks.append('SATA rejects an incomplete set and accepts the exact correct set')
            page.evaluate("localStorage.setItem('oddments.mpje.ultimate-notes.v1','preserved-sentinel')")
            for q in data['questions']:
                page.goto(base+'practice.html?q='+q['id']);page.wait_for_selector('#question-title')
                if page.locator('#retry-question').is_visible():page.click('#retry-question')
                for a in q['answer']:page.check(f'input[name=answer][value={a}]')
                page.check('input[name=confidence][value=sure]');page.click('#check-answer')
                assert page.locator('#feedback h3').inner_text()=='Correct',q['id']
                assert page.locator('.rationale .verdict').count()==len(q['options'])
            assert page.evaluate("localStorage.getItem('oddments.mpje.ultimate-notes.v1')")=='preserved-sentinel'
            checks.append('All ten item keys render/grade correctly with every rationale; existing storage preserved')
            with page.expect_download() as event:page.locator('[data-export]').click()
            download=event.value;backup=evidence/'test-progress.json';download.save_as(backup)
            with page.expect_download() as event:page.locator('[data-export-csv]').last.click()
            event.value.save_as(evidence/'test-review.csv')
            ctx2=browser.new_context();second=ctx2.new_page();second.goto(base+'index.html');second.wait_for_load_state('networkidle')
            second.set_input_files('#import-progress',str(backup));second.wait_for_function("document.getElementById('backup-status').textContent.includes('Backup restored')")
            assert second.locator('#stat-answered').inner_text()=='10 / 10'
            checks.append('JSON export/restore and CSV download work')
            bad=evidence/'bad-backup.json';bad.write_text('{"schema":0,"attempts":[]}')
            second.set_input_files('#import-progress',str(bad));second.wait_for_function("document.getElementById('backup-status').textContent.includes('did not complete')")
            assert second.locator('#stat-answered').inner_text()=='10 / 10'
            stale=json.loads(backup.read_text())
            for a in stale['attempts']:a['revision']='old-revision'
            stale_file=evidence/'stale-backup.json';stale_file.write_text(json.dumps(stale))
            fresh_ctx=browser.new_context();fresh=fresh_ctx.new_page();fresh.goto(base+'index.html');fresh.wait_for_load_state('networkidle');fresh.set_input_files('#import-progress',str(stale_file));fresh.wait_for_function("document.getElementById('backup-status').textContent.includes('Backup restored')")
            assert fresh.locator('#stat-answered').inner_text()=='0 / 10'
            checks.append('Invalid backup preserves current progress; stale question revisions do not count')
            blocked_ctx=browser.new_context();blocked_ctx.add_init_script("Storage.prototype.getItem=function(){throw new Error('blocked')};Storage.prototype.setItem=function(){throw new Error('blocked')};")
            blocked=blocked_ctx.new_page();blocked.goto(base+'practice.html?q=MA-RETAKE-LABEL-002');blocked.wait_for_selector('#check-answer');assert blocked.locator('#storage-warning').is_visible()
            blocked.check('input[name=answer][value=B]');blocked.check('input[name=confidence][value=sure]');blocked.click('#check-answer');assert blocked.locator('#feedback h3').inner_text()=='Correct'
            checks.append('Blocked storage still permits in-memory practice with visible warning')
            nojs=browser.new_context(java_script_enabled=False);reader=nojs.new_page();reader.goto(base+'labeling.html');assert reader.locator('.lesson-section h2').count()>=8
            checks.append('Complete lesson and source links available without JavaScript')
            clean=browser.new_context(viewport={'width':1440,'height':1000});view=clean.new_page();view.goto(base+'index.html');view.wait_for_load_state('networkidle');view.screenshot(path=str(evidence/'retake-desktop.png'))
            for width in (390,768):
                view.set_viewport_size({'width':width,'height':844 if width==390 else 1024})
                for route in ('index.html','labeling.html','practice.html'):
                    view.goto(base+route);view.wait_for_load_state('networkidle');assert view.evaluate('document.documentElement.scrollWidth <= innerWidth'),(width,route)
                if width==390:view.screenshot(path=str(evidence/'retake-practice-mobile.png'));view.goto(base+'index.html');view.wait_for_load_state('networkidle');view.screenshot(path=str(evidence/'retake-mobile.png'))
            checks.append('390px phone and 768px tablet reflow; screenshot evidence saved')
            assert not errors,errors
            checks.append('No page JavaScript errors in desktop interaction run')
            browser.close()
    finally:server.shutdown();server.server_close()
    return checks

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--site',type=Path,default=ROOT/'site');parser.add_argument('--browser',action='store_true');parser.add_argument('--browser-executable',type=Path);parser.add_argument('--evidence',type=Path);args=parser.parse_args()
    data,checks=static(args.site.resolve());evidence=args.evidence or Path(tempfile.mkdtemp(prefix='ma-retake-qa-'))
    if args.browser:checks+=browser_checks(args.site.resolve(),data,evidence,args.browser_executable)
    result={'status':'PASS','checks':checks,'browser_tested':args.browser,'question_count':len(data['questions'])}
    if args.browser:(evidence/'verification.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))

if __name__=='__main__':main()
