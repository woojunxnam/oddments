"""Retrieve scoped HOLD evidence without modifying findings or release status."""
import argparse
import concurrent.futures
import csv
import gzip
import hashlib
import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlsplit
from urllib.request import Request, urlopen
from xml.etree import ElementTree

from bs4 import BeautifulSoup


ROOT = Path('docs/retake-v11')
HOSTS = {'www.mass.gov', 'malegislature.gov', 'www.ecfr.gov', 'uscode.house.gov',
         'www.govinfo.gov', 'www.deadiversion.usdoj.gov', 'www.fda.gov',
         'www.cdc.gov', 'vaers.hhs.gov'}


def endpoint(url):
    assert urlsplit(url).scheme == 'https' and urlsplit(url).hostname in HOSTS
    match = re.fullmatch(r'https://www.ecfr.gov/(?:current|on/2026-12-10)/title-21/section-([0-9.]+)', url)
    if match:
        return 'https://www.ecfr.gov/api/versioner/v1/full/2026-12-10/title-21.xml?section=' + match[1]
    return url


def retrieve(url):
    target = endpoint(url)
    entry = dict(source=url, retrieved=target, result='RECHECK', sha256='', detail='')
    try:
        with urlopen(Request(target, headers={'Accept-Encoding': 'gzip'}), timeout=20) as response:
            body = response.read()
            entry['retrieved'] = response.url
            assert urlsplit(response.url).hostname in HOSTS
        if body.startswith(b'\x1f\x8b'):
            body = gzip.decompress(body)
        entry['sha256'] = hashlib.sha256(body).hexdigest()
        if body.startswith(b'%PDF'):
            assert b'%%EOF' in body[-4096:]
            entry['detail'] = 'PDF'
        elif '.xml?' in target:
            section = target.split('section=')[-1]
            xml = ElementTree.fromstring(body)
            assert section in ' '.join(xml.itertext())
            entry['detail'] = '2026-12-10 XML section ' + section
        else:
            assert not urlsplit(target).path.endswith(('.pdf', '/download'))
            doc = BeautifulSoup(body, 'html.parser')
            title = ' '.join(doc.title.stripped_strings) if doc.title else ''
            assert len(doc.get_text(strip=True)) > 500
            assert not re.search('captcha|access denied|just a moment|not found|request rejected', title, re.I)
            entry['detail'] = title[:150] or 'HTML'
        entry['result'] = 'RETRIEVED_ONLY'
    except Exception as exc:
        entry['detail'] = f'{type(exc).__name__} {exc}'[:180]
    return entry


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('output', type=Path)
    parser.add_argument('--retry-failed', action='store_true', help='Retry failed sources in the same snapshot')
    args = parser.parse_args()
    findings = json.loads((ROOT / 'hold-review.json').read_text(encoding='utf8'))
    owners = defaultdict(list)
    for key, finding in findings.items():
        assert finding['independent'] == 'PENDING' and finding['examDate'] == 'HOLD'
        for url in set(finding['sources'].values()):
            owners[url].append(key)
    retained = {}
    if args.retry_failed:
        with args.output.open(encoding='utf8') as f:
            retained = {r['source']: r for r in csv.DictReader(f) if r['result'] == 'RETRIEVED_ONLY'}
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(lambda url: retained.get(url) or retrieve(url), sorted(owners)))
    for row in rows:
        row['requirements'] = '|'.join(sorted(owners[row['source']]))
    with args.output.open('w', encoding='utf8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    unresolved = [row for row in rows if row['result'] != 'RETRIEVED_ONLY']
    print(len(findings), 'scoped records;', len(rows), 'URLs;', len(unresolved), 'retrieval issues')
    for row in unresolved:
        print(row['source'], row['detail'])
    raise SystemExit(bool(unresolved))
