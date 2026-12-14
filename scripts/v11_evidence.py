"""Inspect the actual source URL per pending item. Access does not establish legal validity."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
from urllib.parse import urldefrag, urlparse
from urllib.request import urlopen
from urllib.error import HTTPError, URLError
from zoneinfo import ZoneInfo

from bs4 import BeautifulSoup
import fitz

root = Path('docs/retake-v11')
catalog = json.loads(Path('site/retake/speed-run/catalog.json').read_text(encoding='utf8'))
with (root / 'inventory.csv').open(encoding='utf8') as f:
    pending = {x['recordId'] for x in csv.DictReader(f)
               if x['kind'] == 'speed' and x['disposition'] == 'UNINSPECTED'}
counts = Counter(q.get('source', packet['source']) for packet in catalog['sets']
                 for q in packet['questions'] if q['id'] in pending)
rules = [x for p in sorted(Path('docs/retake-v10/census').glob('*.json'))
         for x in json.loads(p.read_text(encoding='utf-8-sig')).get('requirements', [])]
today = datetime.now(ZoneInfo('America/New_York')).date().isoformat()


def inspect(key):
    source = catalog['sources'][key]
    url = urldefrag(source['url'])[0]
    assert urlparse(url).scheme == 'https'
    linked = [r for r in rules if urldefrag(r.get('sourceURL') or '')[0] == url]
    result = dict(source=key, url=url, accessed=today, items=counts[key], sameUrlRules=len(linked),
                  heldAtUrl=sum(r['legalStatus'] == 'HOLD' for r in linked), status='HOLD',
                  finalUrl='', sha256='', pages='', title='', textLength='')
    try:
        with urlopen(url, timeout=20) as response:
            result['finalUrl'] = response.geturl()
            body = response.read()
        result['sha256'] = hashlib.sha256(body).hexdigest()
        if body.startswith(b'%PDF'):
            with fitz.open(stream=body, filetype='pdf') as doc:
                content = ' '.join(page.get_text() for page in doc)
                result['pages'] = len(doc)
                title = ' '.join(content.split())[:120]
        else:
            html = BeautifulSoup(body, 'html.parser')
            title = html.title.get_text(strip=True) if html.title else ''
            content = (html.find('main') or html).get_text(' ', strip=True)
        result.update(title=title, textLength=len(content))
        if len(content) > 200 and not any(term in title.lower() for term in
                                         ['error', 'access denied', 'request access', 'not found', 'captcha']):
            result['status'] = 'TEXT_RETRIEVED_UNREVIEWED'
    except HTTPError as exc:
        result['status'] = 'HTTP_' + str(exc.code)
    except (TimeoutError, URLError, ValueError, RuntimeError) as exc:
        result['status'] = type(exc).__name__
    return result


if __name__ == '__main__':
    with ThreadPoolExecutor(max_workers=4) as pool:
        rows = list(pool.map(inspect, sorted(counts)))
    with (root / 'source-access.csv').open('w', encoding='utf8', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=rows[0], lineterminator='\n')
        writer.writeheader()
        writer.writerows(rows)
    print(today, len(rows), sum(counts.values()), Counter(row['status'] for row in rows))
