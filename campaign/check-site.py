"""Validate the public build offline, using only the Python standard library."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree
import json

root = Path(__file__).resolve().parents[1] / 'public'
base = 'https://kidsbeforeclicks.au/'
pages = {base + path.relative_to(root).as_posix()[:-10]: path
         for path in root.rglob('index.html')}
locations = [item.text for item in ElementTree.parse(root / 'sitemap.xml').iter()
             if item.tag.endswith('}loc')]
assert sorted(locations) == sorted(pages), 'Sitemap differs from generated pages'


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links, self.ids, self.canonicals = [], set(), []
        self.headings = 0
        self.feed(path.read_text())
        self.close()

    def handle_starttag(self, tag, attrs):
        data = dict(attrs)
        if 'id' in data:
            assert data['id'] not in self.ids, data['id']
            self.ids.add(data['id'])
        if tag == 'h1':
            self.headings += 1
        if data.get('rel') == 'canonical':
            self.canonicals.append(data['href'])
        for key in ('href', 'src'):
            if data.get(key):
                self.links.append(data[key])


reports = {url: Page(path) for url, path in pages.items()}
for url, report in reports.items():
    assert report.headings == 1 and report.canonicals == [url], url
    assert '{{' not in pages[url].read_text(), url
    for link in report.links:
        target = urlsplit(urljoin(url, link))
        if target.hostname != 'kidsbeforeclicks.au':
            continue
        dest = root / target.path.lstrip('/')
        if dest.is_dir():
            dest /= 'index.html'
        assert dest.is_file(), (url, link)
        if target.fragment:
            assert target.fragment in reports[base.rstrip('/') + target.path].ids, (url, link)
for slug in ('contact', 'video-prizes', 'online-grooming', 'scary-videos', 'photo-request', 'online-coercion', 'sit-with-them',
             'parental-controls', 'principals', 'parents-and-citizens'):
    assert 'measurement.js' not in pages[base + slug + '/'].read_text(), slug

for slug, video in [('who-is-playing', 'qjz_07-DvE0&t=7475s'), ('first-minute', 'YJEvA7Plr78&t=19s')]:
    url = base + slug + '/'
    html = pages[url].read_text()
    assert 'measurement.js' not in html and '<iframe' not in html, slug
    assert f'/{slug}/' in reports[base].links, slug
    assert {'tel:000', 'https://www.accce.gov.au/report'} <= set(reports[url].links), slug
    watch = 'https://www.youtube.com/watch?v=' + video
    assert watch in reports[url].links, slug
    assert f'href="{watch.replace("&", "&amp;")}">Adults only' in html, slug

for source, targets in {
    '': ['/parental-controls/', '/contact/', '/video-prizes/'],
    'video-prizes/': ['/in-game-purchases/', '/youtube-shorts/', '/#guides', '/contact/'],
    'in-game-purchases/': ['/video-prizes/'],
    'youtube-shorts/': ['/video-prizes/'],
    'contact/': ['/online-coercion/', 'tel:000'],
    'photo-request/': ['/storypark-privacy/#group-stories'],
    'school-photo-consent/': ['/storypark-privacy/#group-stories'],
    'storypark-privacy/': ['/photo-request/', '/school-photo-consent/#remove-photo'],
    'first-minute/': ['/who-is-playing/', '/online-coercion/'],
    'who-is-playing/': ['/first-minute/', '/roblox-parental-controls/'],
    'schools/': ['/principals/', '/parents-and-citizens/'],
    'principals/': ['/school-newsletters/#week-one', '/sit-with-them/'],
    'parents-and-citizens/': ['/principals/', '/sit-with-them.pdf'],
    'parental-controls/': ['/roblox-parental-controls/'],
}.items():
    for target in targets:
        assert target in reports[base + source].links, (source, target)
apps = json.loads(Path(__file__).with_name('apps.json').read_text())
assert len({app[0] for app in apps}) == len(apps)
assert all(app[-1] in reports[base + 'school-apps/'].links for app in apps)
assert f'directory of {len(apps)} services' in pages[base].read_text()
print(f'{len(pages)} pages and {len(apps)} directory listings checked')
