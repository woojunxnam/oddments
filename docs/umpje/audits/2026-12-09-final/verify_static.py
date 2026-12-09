"""Check UMPJE static HTML and internal destinations; no legal or browser claims."""
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote
from lxml import html

ROOT = Path(__file__).resolve().parents[4] / 'site' / 'umpje'
BASE = 'https://woojunxnam.github.io/oddments/umpje/'
pages = {p.name: html.fromstring(p.read_bytes()) for p in sorted(ROOT.glob('*.html'))}
errors = []
internal = 0
external = set()
tables = 0
unwrapped = []
for name, doc in pages.items():
    ids = doc.xpath('//@id')
    for ident, count in Counter(ids).items():
        if count > 1:
            errors.append({'file': name, 'type': 'duplicate_id', 'id': ident, 'count': count})
    if doc.get('lang') != 'en':
        errors.append({'file': name, 'type': 'html_language'})
    if not doc.xpath('//meta[@name="viewport"]'):
        errors.append({'file': name, 'type': 'missing_viewport'})
    if len(doc.xpath('//main')) != 1 or len(doc.xpath('//h1')) != 1:
        errors.append({'file': name, 'type': 'main_or_h1_count'})
    for node in doc.xpath('//a[@href]'):
        raw = node.get('href')
        resolved = urlsplit(urljoin(BASE + name, raw))
        if resolved.netloc != 'woojunxnam.github.io' or not resolved.path.startswith('/oddments/umpje/'):
            if resolved.scheme in ('http', 'https'):
                external.add(resolved.geturl())
            continue
        target = unquote(resolved.path[len('/oddments/umpje/'):]) or 'index.html'
        if target not in pages:
            errors.append({'file': name, 'type': 'missing_page', 'href': raw})
            continue
        internal += 1
        if resolved.fragment and not pages[target].xpath('//*[@id=$x or @name=$x]', x=unquote(resolved.fragment)):
            errors.append({'file': name, 'type': 'missing_fragment', 'href': raw})
    for table in doc.xpath('//table'):
        tables += 1
        if not table.xpath('ancestor::*[contains(concat(" ", normalize-space(@class), " "), " table-scroll ")]'):
            unwrapped.append({'file': name, 'id': table.get('id'), 'caption': ''.join(table.xpath('.//th[1]//text()'))[:90]})
    for node in doc.xpath('//link[@href] | //script[@src]'):
        raw = node.get('href') or node.get('src')
        resolved = urlsplit(urljoin(BASE + name, raw))
        if resolved.netloc == 'woojunxnam.github.io' and resolved.path.startswith('/oddments/umpje/'):
            asset = unquote(resolved.path[len('/oddments/umpje/'):])
            if not (ROOT / asset).is_file():
                errors.append({'file': name, 'type': 'missing_local_asset', 'asset': raw})
result = {'parent_public_commit': '1078840f63bc3aea2a7afcbfb76fb493bec8434d', 'scope': 'Corrected working content; see review file hashes', 'html_files':len(pages), 'internal_links_checked':internal, 'out_of_scope_urls_not_exhaustively_tested':len(external), 'tables':tables, 'tables_without_scroll_wrapper':unwrapped, 'errors':errors, 'limits':['Parsed static HTML, not a complete conformance/accessibility audit.', 'Out-of-scope URLs, including MA pages and official external sources, are inventoried, not exhaustively fetched.', 'Scroll containers are source structure; actual mobile rendering is not established.']}
Path(__file__).with_name('static_qa.json').write_text(json.dumps(result, indent=2)+'\n')
print(json.dumps(result, indent=2))
raise SystemExit(bool(errors))
