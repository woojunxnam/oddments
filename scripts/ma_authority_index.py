"""Compare public authority indexes with MA Learn. Index hits never confer legal approval."""

from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import re
import argparse
from urllib.parse import unquote, urljoin
from urllib.request import Request, urlopen

from bs4 import BeautifulSoup
from ma_learn_scope import audit_data, data, V10, ROOT, save, rows
from pathlib import Path


def section_numbers(identifier):
    if '-' not in identifier:
        return [identifier]
    first, last = identifier.split('-')
    part, n = first.split('.')
    return [f'{part}.{i:02d}' for i in range(int(n), int(last.split('.')[1])+1)]


def public_index(folder, download):
    import fitz
    families, original, matrix, _, held, lessons, *_ = audit_data()
    prior = data(V10/'census/source-gap-index-p1k.json')
    urls = {f'ma-scope-{k}.html':families[k]['url'] for k in ('B05','B06','B07')}
    urls.update({'ma-scope-247.html':families['B01']['url'],
                 'ma-scope-board.html':prior['board']['sourceURL'], 'ma-scope-dcp.html':prior['dcp']['sourceURL']})
    fed = prior['federal']['parts']
    for part in fed:
        urls[f'ma-cfr-{part["part"]}.html'] = part['indexURL']
    ma = prior['massachusetts105']['chapters']
    for part in ma:
        urls[f'ma-scope-{part["chapter"]}.pdf'] = part['url']
    for rule in original.values():
        m = re.search('/doc/247-cmr-([0-9]+)-',rule['sourceURL'])
        if m:
            urls['ma-scope-247-'+m[1]+'.pdf'] = rule['sourceURL'].split('#')[0]

    def fetch(file):
        req = Request(urls[file])
        if file.startswith('ma-cfr'):
            req.add_header('User-Agent', 'Mozilla/5.0 (compatible; MA-study-source-check/1.0)')
        with urlopen(req,timeout=35) as response:
            body = response.read()
        assert len(body)>1000 and (file.endswith('html') or body.startswith(b'%PDF')),file
        (folder/file).write_bytes(body)

    if download:
        folder.mkdir(parents=True,exist_ok=True)
        with ThreadPoolExecutor(3) as pool:
            list(pool.map(fetch, sorted(urls)))

    out = []
    def add(group, file, identifier, status, prior_status='', ids=(), link=None, evidence=''):
        pattern = re.compile(r'(?<![\d.])' + re.escape(identifier.split()[-1]) + r'(?!\d)')
        hits = [target for target, lesson in lessons.items() if pattern.search(lesson['citation']) and
                (group=='B02' or (group=='B01' and '247 CMR' in lesson['citation']) or
                 (group=='B03' and '105 CMR' in lesson['citation']) or (group=='B10' and '21 CFR' in lesson['citation']))]
        out.append(dict(group=group, citation=identifier, indexStatus=status, priorStatus=prior_status,
                        source=link or urls[file], candidateRules='|'.join(sorted(ids)),
                        heldCandidates='|'.join(sorted(set(ids)&held.keys())),
                        relatedTargets='|'.join(sorted({s for i in ids if i in matrix for s in matrix[i]['noteTargets'].split('|') if s})),
                        citationCandidates='|'.join(hits),
                        evidenceHash=sha256(evidence.encode()).hexdigest() if evidence else ''))

    def html(name):
        return BeautifulSoup((folder/name).read_bytes(),'html.parser')

    def pdf(name):
        with fitz.open(folder/name) as doc:
            return ' '.join(' '.join(p.get_text() for p in doc).split())

    for part in fed:
        file = f'ma-cfr-{part["part"]}.html'
        soup = html(file)
        edition = re.search(r'up to date as of (\d+/\d+/\d+)',soup.get_text(' ',strip=True))
        assert edition, file
        blocks = {i:n for n in soup.select('div.section[id]') for i in section_numbers(n['id'])}
        old = {s['citation'].split()[-1]:s for s in part['sections']}
        for key in sorted(set(old)|set(blocks)):
            item = old.get(key,{})
            node = blocks.get(key)
            text = ' '.join(node.get_text(' ',strip=True).split()) if node else ''
            status = ('MISSING' if not node else 'PLACEHOLDER' if 'xxx' in text[:90] else
                      'RESERVED' if '[Reserved]' in text[:90] else 'PRESENT')
            add('B10',file,'21 CFR '+key,status+' '+edition[1],item.get('disposition','NEW'),
                item.get('candidateIds',[]),evidence=text)

    for part in ma:
        file = f'ma-scope-{part["chapter"]}.pdf'
        text = pdf(file)
        for item in part['sections']:
            key = item['citation'].split()[-1]
            add('B03',file,item['citation'],'NUMBER_FOUND' if key in text else 'MISSING',
                item['disposition'],item['candidateIds'],evidence=text)

    for a in html('ma-scope-247.html').select('a[href*="/regulations/247-"]'):
        part = int(re.search(r'247-CMR-(\d+)00-',a['href'])[1])
        file = f'ma-scope-247-{part}.pdf'
        text = pdf(file)
        sections = sorted(set(re.findall(rf'(?<!\d){part}\.\d\d(?=:)',text)))
        assert sections,file
        for sec in sections:
            ids = [k for k,v in original.items() if v['sourceURL'].split('#')[0]==urls[file] and sec in v['exactCitation']]
            add('B01',file,'247 CMR '+sec,'PRINTED_NUMBER',ids=ids,evidence=text)

    for k,lo,hi in [('B05',22,25),('B06',24,42),('B07',1,30)]:
        file = f'ma-scope-{k}.html'
        for a in html(file).select('a[href*="/Section"]'):
            number = unquote(a['href'].split('/Section')[-1])
            m = re.match(r'\d+',number)
            if not m or not lo<=int(m[0])<=hi:
                continue
            link = urljoin(urls[file],a['href'])
            ids = [key for key,v in original.items() if unquote(v['sourceURL'].split('#')[0])==unquote(link)]
            s = a.get_text(' ',strip=True)
            add(k,file,'§'+number,'REPEAL_INDEX' if 'repealed' in s.lower() else 'INDEX_ONLY',ids=ids,link=link,evidence=s)

    old_codes = {s['code'] for s in prior['board']['entries']+prior['dcp']['circulars'] if s['code']}
    seen = set()
    for key in ['board','dcp']:
        file = 'ma-scope-'+key+'.html'
        for a in html(file).select('a[href]'):
            s = ' '.join(a.get_text(' ',strip=True).split())
            m = re.search(r'\b(20\d\d-\d\d|\d\d-\d{1,2}-\d\d\d)\b',s)
            if not m or m[1]=='2026-27' or m[1] in seen:
                continue
            code = m[1]
            seen.add(code)
            ids = [k for k,v in original.items() if code in v['sourceURL'] or code in v['exactCitation']]
            add('B02',file,code,'NUMBERED_LINK','IN_INDEX' if code in old_codes else 'ADDITIONAL',
                ids,link=urljoin(urls[file],a['href']),evidence=s)
    for code in sorted(old_codes-seen):
        add('B02','ma-scope-board.html',code,'MISSING','IN_INDEX')
    return out


def verify(records):
    from collections import Counter
    print(Counter(r['group'] for r in records))
    print('Missing', [r['citation'] for r in records if r['indexStatus'].startswith('MISSING')])
    print('Additional', [r['citation'] for r in records if r['priorStatus'] in ('ADDITIONAL','NEW')])
    assert len({(r['group'],r['citation']) for r in records}) == len(records)
    assert all(r['source'].startswith('https://') for r in records)
    assert all(r['evidenceHash'] and not r['indexStatus'].startswith('MISSING') for r in records)
    lessons = {r['target'] for r in rows(ROOT/'sections.csv')}
    assert all(t in lessons for r in records for key in ('relatedTargets','citationCandidates')
               for t in r[key].split('|') if t)


if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--folder',type=Path,help='Private local working directory for primary-source copies')
    parser.add_argument('--download',action='store_true')
    parser.add_argument('--write',action='store_true')
    opt=parser.parse_args()
    if opt.folder:
        records=public_index(opt.folder,opt.download)
        verify(records)
        save('authority-index',records,opt.write)
    else:
        assert not opt.download and not opt.write
        records=rows(ROOT/'authority-index.csv')
        verify(records)
