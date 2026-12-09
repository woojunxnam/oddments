"""Validate navigation without changing any learner records."""
import argparse
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

class HubParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.pages = set()
        self.links = []
        self.topics = 0
        self.tabs = set()
    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if "id" in attrs:
            assert attrs["id"] not in self.ids, f"Duplicate id: {attrs['id']}"
            self.ids.add(attrs["id"])
        if "data-page" in attrs:
            self.pages.add(attrs["id"])
        if "data-topic" in attrs:
            self.topics += 1
        if "data-tab" in attrs:
            self.tabs.add(attrs["data-tab"])
        if tag in ("a","link") and attrs.get("href"):
            self.links.append(attrs["href"])
        if tag == "script" and attrs.get("src"):
            self.links.append(attrs["src"])

def check(site):
    parser = HubParser()
    parser.feed((site / "index.html").read_text(encoding="utf-8"))
    assert parser.pages == parser.tabs == {"home","learn","practice","review","archive"}
    assert parser.topics == 33
    for link in parser.links:
        u = urlsplit(link)
        if u.scheme or u.netloc:
            continue
        if not u.path:
            assert u.fragment in parser.ids, link
            continue
        target = site / u.path
        if target.is_dir():
            target = target / "index.html"
        assert target.is_file(), f"Broken hub link: {link}"
    forms = [urlsplit(x).query for x in parser.links if "mock-120" in x and "?form=" in x]
    assert sorted(forms) == ["form=" + letter for letter in "ABCDEFGH"]
    korean = [x for x in parser.links if x.startswith("notes/#chapter/")]
    assert len(korean) == len(set(korean)) == 33
    legacy = (site / "legacy.html").read_text(encoding="utf-8")
    for element in ("study-guide-button","question-panel","history-panel","export-study-data","clear-curated"):
        assert f'id="{element}"' in legacy
    for path in ("notes/index.html","notes/notes.js","notes/refresh.js"):
        assert 'href="#return"' not in (site / path).read_text(encoding="utf-8"), path
    assert "location.replace(location.href.split('#')[0]+'#refresh')" in (site / "notes/notes.js").read_text(encoding="utf-8")
    print(f"Study hub: {len(parser.links)} link references, 33 topics, A–H form routes, preserved legacy controls.")


def check_umpje(site):
    folder = site / "umpje"
    pages = {p.name: p for p in folder.glob("*.html")}
    expected = {"index.html", "ma-comparisons.html"} | {f"chapter-{i:02d}.html" for i in range(30)} | {f"appendix-a{i:02d}.html" for i in range(1, 9)}
    assert expected <= pages.keys(), f"Missing UMPJE pages: {sorted(expected - pages.keys())}"
    parsed = {}
    for name, path in pages.items():
        reader = HubParser()
        reader.feed(path.read_text(encoding="utf-8"))
        parsed[name] = reader
    checked = 0
    for name, reader in parsed.items():
        for link in reader.links:
            u = urlsplit(link)
            if u.scheme or u.netloc:
                continue
            target = (folder / u.path).resolve() if u.path else pages[name].resolve()
            if target.parent != folder.resolve() or target.suffix != ".html":
                continue
            assert target.name in parsed, f"{name}: missing UMPJE target {link}"
            if u.fragment:
                assert u.fragment in parsed[target.name].ids, f"{name}: missing UMPJE anchor {link}"
            checked += 1
    print(f"UMPJE: {len(parsed)} HTML pages, {checked} internal HTML references checked.")

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--site", type=Path, default=Path(__file__).resolve().parents[1] / "site")
    args = parser.parse_args()
    check(args.site)
    check_umpje(args.site)
