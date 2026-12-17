"""Check the served tree against the site and deployment contracts."""
import argparse
import hashlib
import re
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit, unquote

HERE = Path(__file__).resolve().parent
BASE = 'https://shoalmark.tools/'
GIT = 'https://github.com/shoalmark/'
REPOS = ['hail', 'hail-vectors', 'hail-proofs', 'hail-releases', 'skills']
EXTERNAL = {GIT + repo for repo in REPOS} | {'https://tracker.shoalmark.tools/'}
POST = 'blog/hail-2.html'
OLD = 'blog/hail-1.html'
SLOTS = [OLD, 'imprint.html', 'privacy.html']
PAGES = ['index.html', 'products/index.html', 'blog/index.html', POST]
CARD = BASE + 'assets/og-card.png'
ALT = 'The share card: Give agents the work. Keep the decision.'
TITLE = 'hail v0.2.0: give agents the work, keep the decision'
BULLETS = [
    '- hail v0.2.0 is available today: the open protocol, the command line and skills v2.0.0.',
    '- A hail is one plain-text record: who asks, what was checked, and who decides.',
    '- A check reports what it found and rules on nothing. What only you can decide waits for you.',
]


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__()
        self.in_head = False
        self.meta = {}
        self.links = []
        self.refs = []
        self.layers = {}
        self.theme_colors = []
        self.in_body = False
        self.zone_depth = 0
        self.zone_start = self.zone_end = None
        self.feed(source)
        self.close()

    def outside_legacy_zone(self, source):
        # Keep the opening tag and resume at the matching close, even with nested divs.
        if self.zone_end is None:
            return source
        lines = source.split('\n')

        def offset(position):
            line, column = position
            return sum(len(s) + 1 for s in lines[:line - 1]) + column

        position, length = self.zone_start
        return source[:offset(position) + length] + source[offset(self.zone_end):]

    def handle_endtag(self, tag):
        if tag == 'body':
            self.in_body = False
        if tag == 'div' and self.zone_depth:
            self.zone_depth -= 1
            if not self.zone_depth:
                self.zone_end = self.getpos()
        if tag == 'head':
            self.in_head = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ('head', 'body'):
            self.in_head = tag == 'head'
        if tag == 'body':
            self.in_body = True
        if tag == 'div' and self.in_body and not self.in_head:
            if self.zone_depth:
                self.zone_depth += 1
            elif (self.zone_start is None and a.get('class') == 'legacy'
                  and a.get('data-layer') == 'legacy-zone'):
                self.zone_start = self.getpos(), len(self.get_starttag_text())
                self.zone_depth = 1
        if tag == 'meta' and (a.get('name') or '').lower() == 'theme-color':
            self.theme_colors.append((a.get('content') or '').strip().lower())
        if self.in_head and tag == 'meta':
            key = a.get('property') or a.get('name')
            if key:
                self.meta.setdefault(key, []).append(a.get('content', ''))
        if self.in_head and tag == 'link':
            self.links.append(a)
        for key in ('href', 'src', 'poster'):
            if key in a:
                self.refs.append(a[key] or '')
        if tag == 'a' and 'data-layer' in a:
            self.layers[a['data-layer']] = a.get('href')

    def value(self, key):
        values = self.meta.get(key, [])
        return values[0] if len(values) == 1 else ''

    def targets(self, rel, **attrs):
        return [a.get('href') for a in self.links if a.get('rel') == rel
                and all(a.get(k) == v for k, v in attrs.items())]


def canonical(name):
    return BASE + name.removesuffix('index.html')


def head(name, page, source, check):
    def link(rule, rel, target, **attrs):
        seen = page.targets(rel, **attrs)
        check(rule, name, seen == [target], seen)

    link('ico', 'icon', '/favicon.ico', sizes='any')
    link('svg', 'icon', '/assets/favicon.svg', type='image/svg+xml')
    check('icons', name, len(page.targets('icon')) == 2, page.targets('icon'))
    if name not in PAGES + SLOTS:
        return
    url = canonical(name)
    link('canonical', 'canonical', url)
    expected = {'og:type': 'website', 'og:site_name': 'shoalmark', 'og:url': url,
                'og:image': CARD, 'og:image:alt': ALT, 'twitter:card': 'summary_large_image'}
    if name in PAGES:
        expected.update({'og:image:width': '1200', 'og:image:height': '630', 'og:locale': 'en_GB'})
        check('locale-alternate', name, 'og:locale:alternate' not in page.meta, 'present')
        if name == 'index.html':
            link('agent-link', 'alternate', BASE + 'llms.txt', type='text/plain',
                 title='llms.txt — for agents')
        if name == POST:
            expected.update({'og:type': 'article', 'article:published_time': '2026-12-17'})
            link('markdown-link', 'alternate', 'hail-2.md', type='text/markdown')
        for field in ('title', 'description', 'image', 'image:alt'):
            value = page.value('og:' + field)
            expected['twitter:' + field] = value
            expected.setdefault('og:' + field, value)
    elif name == OLD:
        image = BASE + 'assets/blog-hail-1.png'
        expected = {'og:type': 'article', 'article:published_time': '2026-11-09',
                    'color-scheme': 'light dark', 'og:image': image, 'twitter:image': image,
                    'og:image:alt': page.value('twitter:image:alt'),
                    'twitter:card': 'summary_large_image'}
        for key in ('twitter:title', 'twitter:description'):
            expected[key] = page.value(key)
        link('markdown-link', 'alternate', 'hail-1.md', type='text/markdown')
        link('rss-link', 'alternate', 'feed.xml', type='application/rss+xml')
        video = page.value('og:video')
        check('og:video', name, urljoin(url, video) == BASE + 'blog/hail-1/hail-1.mp4', video)
    else:
        desc = ('Imprint' if name == 'imprint.html' else 'Privacy notice') + ' · shoalmark'
        expected.update({'description': desc, 'og:description': desc})
        check('generator', name, 'generator' not in page.meta, 'generator present')
        check('legacy-css', name, not any(re.search(r'modern/main|shoalmark\.css', x or '')
                                          for x in page.targets('stylesheet')), 'legacy CSS')
        if name == 'privacy.html':
            body = source.partition('</head>')[2]
            for key in ('localStorage', 'shoalmark-theme', 'shoalmark-prompt-lang'):
                check(key, name, key in body, 'missing')
    for key, value in expected.items():
        check(key, name, value and page.value(key) == value, page.meta.get(key))


def references(name, refs, files, check):
    missing, other = [], []
    for ref in refs:
        if ref in EXTERNAL:
            continue
        try:
            url = urlsplit(ref)
            absolute = bool(url.scheme or url.netloc)
            target = unquote(urlsplit(urljoin(BASE + name, ref)).path).lstrip('/')
        except ValueError:
            other.append(ref)
            continue
        if not target or target.endswith('/'):
            target += 'index.html'
        if absolute and not ref.startswith(BASE):
            other.append(ref)
        elif not ref or (target not in files and target not in SLOTS):
            (other if absolute else missing).append(ref)
    check('placeholder', name, '#' not in refs, 'bare #')
    check('relative', name, not missing, missing)
    check('absolute', name, not other, other)


def manifests(files, description, item, check):
    name = 'blog/feed.xml'
    raw = files.get(name, b'')
    try:
        feed = ET.fromstring(raw)
    except ET.ParseError:
        feed = ET.Element('invalid')
    check('rss', name, feed.tag == 'rss' and feed.get('version') == '2.0', feed.tag)
    channel = {'title': 'shoalmark · blog', 'link': BASE + 'blog/',
               'description': 'Notes from building hail, the open protocol for people and agents.'}
    for key, value in channel.items():
        seen = feed.findtext('channel/' + key)
        check('channel-' + key, name, seen == value, seen)
    links = feed.findall('channel/{http://www.w3.org/2005/Atom}link')
    check('self', name, any(a.get('rel') == 'self' and a.get('href') == BASE + name
                            for a in links), 'missing self link')
    items = feed.findall('channel/item')
    order = [x.findtext('link') for x in items]
    check('order', name, order == [BASE + POST, BASE + OLD], order)
    blocks = re.findall(b'<item>.*?</item>', raw, re.S)
    check('historical-item', name, len(blocks) == 2 and blocks[1] == item, 'different item bytes')
    for key, value in {'title': TITLE, 'description': description, 'guid': BASE + POST,
                       'pubDate': 'Thu, 17 Dec 2026 00:00:00 +0000'}.items():
        seen = feed.findtext('channel/item/' + key)
        check('post-' + key, name, seen == value, seen)

    name = 'sitemap.xml'
    try:
        site = ET.fromstring(files.get(name, b''))
        locations = [x.text or '' for x in site.findall('.//{*}loc')]
    except ET.ParseError:
        locations = []
    check('sitemap', name, sorted(locations) == sorted(map(canonical, PAGES + SLOTS)), locations)
    robots = f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n'
    check('robots', 'robots.txt', files.get('robots.txt') == robots.encode(), files.get('robots.txt'))

    name = 'blog/hail-2.md'
    md = files.get(name, b'').decode(errors='replace')
    front = (f'---\ntitle: "{TITLE}"\ndate: 2026-12-17\ncanonical: {BASE + POST}\n'
             f'description: "{description}"\n---\n')
    check('front-matter', name, md.startswith(front), md[:120])
    counts = [md.count(x) for x in BULLETS]
    check('tldr', name, counts == [1, 1, 1] and md.count('**TL;DR:**') == 1
          and '**TL;DR:**\n\n' + '\n'.join(BULLETS) in md, counts)
    check('install', name, f'[All the ways to install]({BASE}#install)' in md, 'missing link')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--deploy', action='store_true')
    args = parser.parse_args()
    total = failed = 0

    def check(rule, name, passed, seen):
        nonlocal total, failed
        total += 1
        if passed:
            print(f'ok {rule} {name}')
        else:
            failed += 1
            print(f'FAIL {rule} {name}: {repr(seen)[:200]}')

    files = {}
    for name in SLOTS:
        path = args.folder / name
        present = path.is_file() if args.deploy else path.exists() or path.is_symlink()
        check('slot', name, present == args.deploy, 'present' if present else 'missing')
    for path in sorted(args.folder.rglob('*')):
        name = path.relative_to(args.folder).as_posix()
        if path.is_file() and (args.deploy or name not in SLOTS):
            files[name] = path.read_bytes()
    for name in PAGES + ['404.html', 'llms.txt', 'favicon.ico', 'assets/favicon.svg']:
        check('required', name, files.get(name), 'missing or empty')

    changes = (HERE / 'CHANGES-FROM-FORMA.md').read_text()
    listed = set(re.findall(r'^- \x60([^\x60]+)\x60', changes, re.M))
    for line in (HERE / 'FORMA-SHA256SUMS').read_text().splitlines():
        digest, original = line.split(None, 1)
        if original not in listed:
            name = original.removeprefix('public/')
            actual = hashlib.sha256(files.get(name, b'')).hexdigest()
            check('forma', name, digest == actual, actual)

    item = (HERE / 'hail-1-item.xml').read_bytes()
    description = ''
    for name, data in files.items():
        suffix = Path(name).suffix.lower()
        if suffix in ('.png', '.woff2', '.ttf', '.ico', '.mp4', '.webm', '.jpg'):
            continue
        if name == 'blog/feed.xml':
            data = data.replace(item, b'', 1)
        source = data.decode(errors='replace')
        text = source
        if suffix == '.html':
            page = Page(source)
            check('theme-color', name, '#0d1720' not in page.theme_colors, page.theme_colors)
            if name == 'products/index.html':
                text = page.outside_legacy_zone(source)
        for token in ('German Bight', 'wreck', 'workbench', 'preview.png', 'hreflang'):
            count = text.lower().count(token.lower())
            check('forbidden-' + token.replace(' ', '-'), name, count == 0, count)
        if suffix == '.html':
            head(name, page, source, check)
            references(name, page.refs, files, check)
            if name == POST:
                description = page.value('og:description')
            if name == 'index.html':
                layers = ['shoalmark-hail', *REPOS[1:4], 'skills-v2-0-0']
                for layer, repo in zip(layers, REPOS):
                    seen = page.layers.get('src-' + layer)
                    check('repo-' + repo, name, seen == GIT + repo, seen)
                card = re.search(r'data-layer="src-hail-proofs"[^>]*>(.*?)</a>', source, re.S)
                badge = re.search(r'<span class="s">(.*?)</span>', card[1], re.S) if card else None
                label = re.sub('<[^>]+>', '', badge[1]).strip() if badge else ''
                check('proofs-open', name, label == 'Open', label)
                check('in-brief', name, 'id="in-brief"' in source, 'missing anchor')
        elif suffix in ('.md', '.txt'):
            references(name, re.findall(r'\]\(([^)]+)\)', source), files, check)
        elif suffix == '.css':
            references(name, re.findall(r"""url\(['"]?([^'")]+)""", source), files, check)
    manifests(files, description, item, check)
    print(f'check_site: {total} checks, {failed} failed')
    return int(bool(failed))


if __name__ == '__main__':
    raise SystemExit(main())
