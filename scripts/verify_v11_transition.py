"""Read-only comparison of the published rule and DEA timetable. Never updates eligibility."""
import hashlib
import re
from urllib.request import urlopen

from bs4 import BeautifulSoup

RULE = 'https://www.govinfo.gov/content/pkg/FR-2026-12-02/html/2026-24421.htm'
TIMETABLE = 'https://www.deadiversion.usdoj.gov/telemedicine.html'
EXPECTED_RULE = '646232794ceb8c74131bfe051a42eea92c817a195d706a1e3280e88746077aa1'


def fetch(url):
    with urlopen(url, timeout=40) as response:
        payload = response.read()
    digest = hashlib.sha256(payload).hexdigest()
    print(digest, url)
    text = BeautifulSoup(payload, 'html.parser').get_text(' ', strip=True)
    return digest, ' '.join(text.split())


def compare():
    digest, rule = fetch(RULE)
    if digest != EXPECTED_RULE:
        raise SystemExit('HOLD changed official rule payload. Recheck the operative text.')
    _, timetable = fetch(TIMETABLE)
    table = timetable.split('Compliance Timetable', 1)[1].split('Training', 1)[0]
    rows = re.split(r'21 CFR (13[0-9.]+(?:\(i\)\(2\))?) ', table)
    entries = dict(zip(rows[1::2], rows[2::2], strict=True))
    checks = [
        ('1304.04(i)(2)', '(2) Beginning on January', 2028),
        ('1304.60', 'Sec. 1304.60 Pharmacy', 2028),
        ('1304.61', 'Sec. 1304.61 Special', 2032),
        ('1306.47', 'Sec. 1306.47 Additional', 2028),
        ('1307.42', 'Sec. 1307.42 Temporary', 2027),
        ('1307.43', 'Sec. 1307.43 Temporary', 2027),
    ]
    starts = [rule.rindex(label) for _, label, _ in checks] + [rule.rindex('Signing Authority')]
    assert starts == sorted(starts)
    for i, (section, _, year) in enumerate(checks):
        section_text = rule[starts[i]:starts[i+1]]
        date = f'August 15, {year}' if section.startswith('1307.') else f'January 1, {year}'
        assert date in section_text, section
        if section.startswith('1307.'):
            if 'August 15, 2028' not in entries[section]:
                raise SystemExit(f'HOLD {section} timetable changed. Reconcile before use.')
            print('HOLD', section, 'published 2027 / timetable 2028')
        else:
            assert date in entries[section]
            print('MATCH_DATE_ONLY', section, date)
    print('HOLD independent review, later amendments and exam-day applicability')


if __name__ == '__main__':
    compare()
