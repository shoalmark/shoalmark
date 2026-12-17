"""Exercise check_site on independent scratch copies."""
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
PUBLIC = HERE / 'public'
HOME = 'index.html'
POST = 'blog/hail-2.html'
MD = 'blog/hail-2.md'
FEED = 'blog/feed.xml'
BASE = 'https://shoalmark.tools/'


def mutations():
    article = (PUBLIC / POST).read_text()
    home = (PUBLIC / HOME).read_text()
    for tag, key in re.findall(r'(<meta (?:name|property)="((?:og|twitter|article):[^"]+)"[^>]*>)',
                               article):
        yield key, key, POST, tag, ''
    for rule, name, marker in [
        ('canonical', POST, 'rel="canonical"'),
        ('ico', POST, 'sizes="any"'),
        ('svg', POST, 'type="image/svg+xml"'),
        ('markdown-link', POST, 'type="text/markdown"'),
        ('agent-link', HOME, 'type="text/plain"'),
    ]:
        tag = re.search('<link [^>]*' + re.escape(marker) + '[^>]*>', (PUBLIC / name).read_text())[0]
        yield rule, rule, name, tag, ''
    yield 'relative-image', 'og:image', POST, BASE + 'assets/og-card.png', '../assets/og-card.png'
    yield 'alternate', 'locale-alternate', HOME, '</head>', '<meta property="og:locale:alternate"></head>'
    yield 'language', 'forbidden-hreflang', HOME, '<html ', '<html hreflang="de" '
    yield 'placeholder', 'placeholder', HOME, 'href="/#in-brief"', 'href="#"'
    yield 'missing-file', 'relative', HOME, 'href="blog/index.html"', 'href="missing.html"'
    yield 'host', 'absolute', HOME, 'href="/#install"', 'href="https://invalid.example/"'
    yield 'card', 'repo-hail-vectors', HOME, '/hail-vectors"', '/hail-proofs"'
    badge = re.search(r'data-layer="src-hail-proofs".*?<span class="s">Open', home)[0]
    yield 'badge', 'proofs-open', HOME, badge, badge[:-4] + 'private until it opens'
    guid = '<guid>' + BASE + 'blog/hail-1.html'
    yield 'guid', 'historical-item', FEED, guid, guid[:-1] + 'x'
    yield 'xml', 'rss', FEED, '</rss>', ''
    yield 'eighth', 'sitemap', 'sitemap.xml', '</urlset>', '<url><loc>' + BASE + '404.html</loc></url></urlset>'
    yield 'robots', 'robots', 'robots.txt', 'Sitemap: ' + BASE + 'sitemap.xml\n', ''
    bullets = (PUBLIC / MD).read_text().split('**TL;DR:**\n\n')[1].split('\n\n')[0]
    yield 'twice', 'tldr', MD, bullets, bullets + '\n\n' + bullets
    yield 'date', 'front-matter', MD, 'date: 2026', 'date: 2025'
    yield 'install', 'install', MD, BASE + '#install', BASE
    yield 'old-copy', 'forbidden-workbench', 'llms.txt', '# hail', '# workbench'
    products = 'products/index.html'
    yield 'zone-head', 'forbidden-workbench', products, '<title>', '<title>workbench '
    yield 'theme', 'theme-color', HOME, '</head>', '<meta name="theme-color" content="#0d1720"></head>'
    yield 'zone-leak', 'forbidden-workbench', products, '</main>', '<p>workbench</p></main>'
    yield 'stand-in', 'slot', 'imprint.html', '', 'stand-in'
    yield 'byte', 'forma', 'assets/pricke.svg', '#bccd8f', '#bccd8e'


def run(folder, *options):
    command = [sys.executable, '-I']
    if sys.pycache_prefix:
        command.extend(['-X', 'pycache_prefix=' + sys.pycache_prefix])
    command.extend([str(HERE / 'check_site.py'), str(folder), *options])
    return subprocess.run(command, stdout=subprocess.PIPE, text=True)


def main():
    scratch = Path(tempfile.mkdtemp(prefix='site-check-'))
    clean = shutil.copytree(PUBLIC, scratch / 'clean')
    result = run(clean)
    if result.returncode or not result.stdout.endswith(' checks, 0 failed\n'):
        print(result.stdout)
        return 1
    print(result.stdout.splitlines()[-1])
    refused = 0
    for count, (name, rule, file, old, new) in enumerate(mutations(), 1):
        folder = shutil.copytree(PUBLIC, scratch / str(count))
        path = folder / file
        source = path.read_text() if path.exists() else ''
        if old not in source:
            raise ValueError(name)
        path.write_text(source.replace(old, new, 1))
        result = run(folder)
        if result.returncode == 1 and f'FAIL {rule} {file}:' in result.stdout:
            print(f'ok break {name}: refused by {rule}')
            refused += 1
        else:
            print(f'MISS break {name}')
    result = run(clean, '--deploy')
    failures = [line.split(':')[0] for line in result.stdout.splitlines() if line.startswith('FAIL ')]
    expected = ['FAIL slot ' + name for name in ('imprint.html', 'privacy.html', 'blog/hail-1.html')]
    if result.returncode == 1 and sorted(failures) == sorted(expected):
        print('ok break deploy: refused by slot')
        refused += 1
    else:
        print('MISS break deploy')
    print(f'test_check_site: {count + 1} breaks, {refused} refused')
    return int(refused != count + 1)


if __name__ == '__main__':
    raise SystemExit(main())
