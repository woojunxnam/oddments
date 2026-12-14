"""Optional network verification of the reviewed federal XML edition."""
import gzip
import hashlib
import urllib.request
from xml.etree import ElementTree

AS_OF = '2026-12-10'
DIGESTS = {
    '1700.14': '10fb2c4bef0dea9fa3f25c4d4bac9288fd292a2af4dd5d8dccf7787c49c1b9a6',
    '1700.15': 'c6339bcb7da9aecbab643e9b8dff835ee54b7f52a3bcaf606f773cd6f6d6a76a',
    '1306.08': '7c6b8adb0176972c3f5856f3eded8ac3eaa13c6435b21a3a2132607ef20ac758',
    '1306.25': '922c66babbeae080c533bee692a57d36d5fa76e5fecff4d65c71dd054d2346e2',
    '1306.12': '885a2a0c08d8341fecc13127c96543e449c5ef9ffb56311a63f06ee82a0e8b95',
    '1306.13': '3c8d78a0e470c17ec8ea523a0bd6d190931de636b24cbccfea4045840debda4d',
    '1306.22': 'a5e73495a20f6c7d6cd86e5a3ceb5b2f955b9a2cbdc86fd080980a7a4833f805',
    '1306.23': 'e963664e0a96055fd6e8400e93d1bf69f98003932c8cde423004c2b718d8612a',
    '1306.14': '6b3b570028ca3de82baeaf16a31922b70d9ce416775d8c15f1b019034f6468d0',
    '1306.24': '54bc90642d2e763f294fccae54bfea5cbf9a5c88ed854f05546a10a139f50599',
    '290.5': 'e121ae961ef2b6c596efd5490bf96f1edfabaf1884e3aaa12d06b4852db16f7c',
}


def verify():
    for section, expected in DIGESTS.items():
        title = 16 if section.startswith('1700.') else 21
        url = f'https://www.ecfr.gov/api/versioner/v1/full/{AS_OF}/title-{title}.xml?section={section}'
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
