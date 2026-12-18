"""Verify build artifacts without relying on external sites."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import sys
import fitz

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from content import content, LOCALES, FULL_NAME, LINK, PUBLIC_PORTFOLIO

class CheckHTML(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.anchors, self.paths, self.downloads = [], [], [], []
        self.external = set()
        self.headings = 0

    def handle_starttag(self,tag,attrs):
        a = dict(attrs)
        if tag == 'h1':
            self.headings += 1
        if 'id' in a:
            self.ids.append(a['id'])
        if tag == "img":
            assert 'alt' in a
        if 'download' in a:
            self.downloads.append((a["download"],a["href"]))
        for key in ('href','src','data-demo'):
            if key not in a:
                continue
            dest = a[key]
            uri = urlparse(dest)
            if uri.scheme:
                assert uri.scheme in ('mailto','https'),dest
                if tag=='a':
                    self.external.add(dest)
            elif dest.startswith('#'):
                self.anchors.append(uri.fragment)
            else:
                self.paths.append(uri.path)

dist = ROOT/'dist'
for lang in LOCALES:
    info = content(lang)
    folder = dist / info["folder"]
    checker = CheckHTML()
    page = (folder/'index.html').read_text(encoding='utf-8')
    checker.feed(page)
    assert checker.headings == 1
    assert len(checker.ids) == len(set(checker.ids))
    assert set(checker.anchors).issubset(checker.ids)
    assert len(checker.downloads) == 2
    assert set(LINK.values()) <= checker.external
    for name,href in checker.downloads:
        assert name == info['file'] and (folder / href).resolve() == dist/'cv'/name
    for path in checker.paths:
        file = (folder/path).resolve()
        if file.is_dir():
            file = file / 'index.html'
        assert file.is_relative_to(dist) and file.is_file(),file
    text = ''
    links = []
    with fitz.open(dist/'cv'/info['file']) as pdf:
        assert len(pdf)==2 and pdf[0].get_images()
        for sheet in pdf:
            assert abs(sheet.rect.width-595.28)<.5 and abs(sheet.rect.height-841.89)<.5
            for word in sheet.get_text('words'):
                assert word[0]>27 and word[2]<sheet.rect.width-27,word
                assert word[1]>12 and word[3]<sheet.rect.height-12,word
            for link in sheet.get_links():
                assert link.get('uri') and sheet.rect.contains(link['from'])
                assert sheet.get_textbox(link['from']+(-2,-4,2,3)).strip()
                links.append(link['uri'])
            text += sheet.get_text()
    assert set(links) == checker.external | ({info['url']} if PUBLIC_PORTFOLIO else set())
    text=' '.join(text.split())
    for term in [FULL_NAME,info["title"],"2027","2025","OpenStruct","Python","Arcadis","deepTube","TCE-MA","Corsini Engenharia","Cruzeiro do Sul"]:
        assert term in text, term
    for item in info["jobs"]+info["engineering"]:
        assert item['span'] in text and item['span'] in page, item['span']
    print(lang, 'OK · 2 A4 pages ·',len(links),'clickable links ·',len(set(links)),'distinct destinations')
