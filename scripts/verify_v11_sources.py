"""Optional network verification of the reviewed federal XML edition."""
import gzip
import hashlib
import urllib.request
from xml.etree import ElementTree

AS_OF = '2026-12-10'
DIGESTS = {
    '164.522': 'dd168aa62e03f9d4d1e71cfc9d9c7e4431f50ff7eb224ef00e910f9639fa7c14',
    '7.3': 'a7557ffb7d4c6b1656de74307ed0b864708d298f9aa31d7e4ceab5664e1e87cc',
    '1305.12': 'a790c38a362dc5fe50cbca775d9716045d293bd54bd3d0849d150a3cc8294152',
    '1305.13': '2409b89d8ca478dacccd1e9da6ecbb49a038204eddc7bacbfd11ffc6eb1c8598',
    '1304.11': '50032984d5bb035d03020dff8136d59abec34606640b9ad0dd82e4dd205c06d2',
    '1301.75': '02b8c9d02791abe78fc3679196d0c281576a055d30e34f6993d5d2e23b6d8f08',
    '1301.76': 'd7745ce8acbcf7a721c5144b8bed7e321e039e7586dc95e186f0a49cf938c6f6',
    '1317.30': 'c298e27cbffb00c9c8f07134e7938be7208e25364da5e94dc728fd3338f76f2f',
    '1317.40': '09e72f09a8ef225806c2e697cd7a68ce2a7ebf3bb19e933f62b9cb9273290f1e',
    '1317.75': '32dabbe96a994f64028ad095547bc5902deaae0e7546c53b30b4a2f02689498b',
    '1308.12': 'f11a15fe575932a1ddedc512eae8ed0d4e450eb074b54ede3ee35b5c5dcc86cd',
    '1308.13': '366c126e9ef3c6811f9ba71e3ccff2e49f33835a9c85e890ea09a31c3f462013',
    '1308.14': '87b3fe7569ae0c52b164614a8ae61aa0fc13e4131d3a67f58aecea654212a07b',
    '1308.15': '06c2cc3b18a78ddb20a8f2f60ab20f25068cee9314b45287dcee4f75615ccb9e',
    '1314.25': 'ec0350c5eba2f32f8c791352cb6dd78753a2cd490cd2447e2eec54ce65eca7a5',
    '1314.30': 'd8f40cf4d14ed751b299476c885efdb22c3b1d516d649f81b2ebfb07d29aa1f9',
    '1314.35': '6e9b32cd01ec1360a19f6c4ae282357eb134b309e9438a3b10a71b47e620f1b2',
    '1306.03': '99df25a1d674e7aa1020b3eb5f52116f335e460eca512275ff4f843b1b40b7d6',
    '1306.04': '57f18043a769f9e2d88b5591d91216959c83a2c76e67edc2677448f6621a3fbb',
    '1306.05': '495c846b4e95ca5cb5b4481ef0638922fa7146fcbae90b5bc2ab58db285db3a9',
    '1306.11': '855b97be359381bb35b19445dcb71e5c4e5c71226a2ddb7aeb7961242720ea2c',
    '290.10': 'fedc0aba6cc7306863f3ecd0c39b21b98ce6709ebce57a6857332803786e74b1',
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
        title = 45 if section.startswith('164.') else 16 if section.startswith('1700.') else 21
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
