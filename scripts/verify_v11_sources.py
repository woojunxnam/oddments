"""Optional network verification of the reviewed federal XML edition."""
import gzip
import hashlib
import urllib.request
from xml.etree import ElementTree

AS_OF = '2026-12-10'
DIGESTS = {
    '1306.14': '6b3b570028ca3de82baeaf16a31922b70d9ce416775d8c15f1b019034f6468d0',
    '1306.24': '54bc90642d2e763f294fccae54bfea5cbf9a5c88ed854f05546a10a139f50599',
    '290.5': 'e121ae961ef2b6c596efd5490bf96f1edfabaf1884e3aaa12d06b4852db16f7c',
}


def verify():
    for section, expected in DIGESTS.items():
        url = f'https://www.ecfr.gov/api/versioner/v1/full/{AS_OF}/title-21.xml?section={section}'
        request = urllib.request.Request(url, headers={'Accept-Encoding': 'gzip'})
        with urllib.request.urlopen(request, timeout=30) as response:
            body = response.read()
        if body.startswith(b'\x1f\x8b'):
            body = gzip.decompress(body)
        root = ElementTree.fromstring(body)
        assert section in ''.join(root.itertext())
        assert hashlib.sha256(body).hexdigest() == expected, url
        print('PASS', url)


if __name__ == '__main__':
    verify()
