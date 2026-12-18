"""Check the served tree against the site and deployment contracts."""
import argparse
import hashlib
import html
import re
import unicodedata
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape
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


HOME = 'index.html'
PRODUCTS = 'products/index.html'
BLOG = 'blog/index.html'
ERROR = '404.html'
ZONE_HASH = 'c4fb2e6989f7eac6c96395f78f815d08cab074e4b4063cf2f280652bf1c293f8'
PROMPTS = {
    'en': '35b2bd913f269742f1f2722d2b2557c2f2fc1cf452c27a8638cf0d9adc8b4659',
    'de': 'aaf258f3b719c7adc68b969b2c1f5534ff8d3d55442b91f768737e0bd6c32c87',
}
VOID = set('area base br col embed hr img input link meta param source track wbr'.split())


def candidates(value):
    # A URL ends at whitespace. A trailing comma also ends a descriptorless candidate.
    while value:
        value = value.lstrip()
        match = re.match(r'\S+', value)
        if not match:
            break
        url = match[0]
        value = value[match.end():]
        yield url.rstrip(',')
        if not url.endswith(','):
            value = value.partition(',')[2]


URL_ATTRIBUTES = {'href', 'xlink:href', 'src', 'poster', 'action', 'formaction',
                  'cite', 'background', 'manifest'}
URL_METADATA = {
    'og:url', 'twitter:image', 'twitter:image:src', 'twitter:player', 'twitter:player:stream',
    *(f'og:{media}{suffix}' for media in ('image', 'video', 'audio')
      for suffix in ('', ':url', ':secure_url')),
}
META_ADDRESS = re.compile(r'(?:\.{0,2}/|[a-z][a-z0-9+.-]*://)\S*', re.I)
META_FILE = re.compile(r'(?![a-zA-Z][a-zA-Z0-9+.-]*:)\S+/[^\s/]*\.[A-Za-z][A-Za-z0-9]{0,7}')
WHOLE_ADDRESS = re.compile(r'(?:[a-z][a-z0-9+.-]*:)?//\S+', re.I)
TRAILING = '.,;:!?)"\'”’»'
ADDRESS = re.compile(r"""(?:[a-z][a-z0-9+.-]*:)?//[^\s"'<>()]+""", re.I)
CSS_REFERENCE = re.compile(
    r'''(?:\burl\s*\(\s*|@import\s*)(?:"([^"]*)"|'([^']*)')|\burl\s*\(\s*([^\s'")]+)''',
    re.I,
)
INLINE_HASHES = {
    '9423a9837bcabc48f84f722b499229615360ac1895ae823d7f978cc48f37fc0c',
    '0b87b7480bafce262a926fbfeda81e99b931863e5b5c7f51ae863d71ae3e6d1e',
    '9bb0677737ae4014afb3afa16b15f703c75282e5406a96661434f17fa2df3747',
}
ERROR_STYLE = (
    '.notfound{min-height:100vh;display:flex;flex-direction:column}'
    '.notfound main.paper{flex:1}'
    '.bloghead .sub a{text-decoration:underline;text-underline-offset:3px}'
)


def css_references(text):
    return [match[match.lastindex] for match in CSS_REFERENCE.finditer(text)]


def local_content(name, page, check):
    scripts = [hashlib.sha256((node.text or '').encode()).hexdigest()
               for node in page.root.iter('script') if 'src' not in node.attrib]
    unknown = set(scripts) - INLINE_HASHES
    check('inline-script', name, not unknown, sorted(unknown))

    styles = list(page.root.iter('style'))
    attributes = page.root.findall('.//*[@style]')
    if name == ERROR:
        head = page.root.find('.//head')
        # Preserve whitespace separating selectors while ignoring formatting.
        css = ' '.join((styles[0].text or '').split()) if styles else ''
        css = re.sub(r'\s*([{}:;])\s*', r'\1', css)
        valid = (len(styles) == 1 and not styles[0].attrib and css == ERROR_STYLE
                 and head is not None and styles[0] in head
                 and any(page.starts[link] < page.starts[styles[0]] for link in head.findall('link')
                         if link.get('href') == '/css/site3.css'))
    else:
        valid = not styles
    check('local-style', name, valid and not attributes, 'unexpected or missing page styles')


SVG_ANIMATION = {'set', 'animate', 'animatemotion', 'animatetransform', 'discard'}


def as_read(text):
    normalized = unicodedata.normalize('NFKC', text)
    visible = ''.join(c for c in normalized if unicodedata.category(c) not in ('Cf', 'Mn', 'Me')
                      and c not in '\u115f\u1160\u3164\uffa0')
    return ' '.join(visible.split()).lower()


class Page(HTMLParser):
    """Keep element ancestry for wiring and source offsets for byte comparisons."""

    # Keep raw text identical across HTMLParser versions, including MarkdownHTML.
    CDATA_CONTENT_ELEMENTS = ('script', 'style')
    RCDATA_CONTENT_ELEMENTS = ()

    def set_cdata_mode(self, elem, **kwargs):
        # Newer parsers also request this directly for plaintext.
        if elem in self.CDATA_CONTENT_ELEMENTS:
            super().set_cdata_mode(elem, **kwargs)

    def __init__(self, source):
        super().__init__()
        self.source = source
        self.lines = [0] + [m.end() for m in re.finditer('\n', source)]
        self.root = ET.Element('document')
        self.stack = [self.root]
        self.starts = {}
        self.ends = {}
        self.mismatches = []
        self.bad_end_tags = []
        self.meta = {}
        self.bad_meta = []
        self.outside_head = []
        self.links = []
        self.refs = []
        self.theme_colors = []
        self.text_parts = []
        self.handlers = []
        self.feed(source)
        self.close()
        for node in self.root.iter('style'):
            self.refs.extend(css_references(node.text or ''))

    def source_offset(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def raw(self, node):
        if node not in self.ends:
            return ''
        return self.source[self.starts[node]:self.ends[node]]

    def layer(self, key):
        return self.root.findall(f'.//*[@data-layer="{key}"]')

    def handle_data(self, data):
        node = self.stack[-1]
        node.text = (node.text or '') + data
        # Keep document order, including text after an inline element or comment.
        if node.tag not in ('script', 'style'):
            self.text_parts.append(data)

    def parse_endtag(self, i):
        if not self.cdata_elem and self.rawdata[i + 2:i + 3].isspace():
            # A space after the slash starts a bogus comment, not a close.
            self.bad_end_tags.append(self.getpos())
            end = self.rawdata.find('>', i + 2)
            if end < 0:
                end = len(self.rawdata)
            self.handle_comment(self.rawdata[i + 2:end])
            return min(end + 1, len(self.rawdata))
        return super().parse_endtag(i)

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if self.stack[-1].tag != tag:
            self.mismatches.append(tag)
            return
        node = self.stack.pop()
        self.ends[node] = self.source.find('>', self.source_offset()) + 1

    def handle_starttag(self, tag, attrs):
        a = {key: value or '' for key, value in attrs}
        node = ET.SubElement(self.stack[-1], tag, a)
        self.starts[node] = self.source_offset()
        in_head = any(parent.tag == 'head' for parent in self.stack)
        if tag not in VOID:
            self.stack.append(node)
        if len(a) != len(attrs):
            self.mismatches.append('duplicate attribute on ' + tag)
        metadata_url = False
        if tag == 'meta':
            if a.get('name', '').lower() == 'theme-color':
                self.theme_colors.append(a.get('content', '').strip().lower())
            for attr in ('property', 'name'):
                if attr not in a:
                    continue
                key = a[attr].lower()
                if key.strip() in URL_METADATA:
                    metadata_url = True
                required = 'property' if key.startswith(('og:', 'article:')) else 'name'
                if key.startswith(('og:', 'article:', 'twitter:')) or key == 'description':
                    if (not in_head or attr != required or ('name' in a and 'property' in a)
                            or key in self.meta or len(a) != len(attrs)):
                        self.bad_meta.append(key)
                if in_head:
                    self.meta.setdefault(key, []).append(a.get('content', ''))
        if tag == 'link':
            self.links.append(a)
            if not in_head:
                self.outside_head.append(a.get('href'))
        if tag in SVG_ANIMATION:
            self.handlers.append(tag)
        for key, value in attrs:
            if key.startswith('on') or key == 'srcdoc':
                self.handlers.append(key)
            if value:
                compact = re.sub(r'[\x00-\x20]', '', value).lower()
                if 'javascript:' in compact or 'vbscript:' in compact:
                    self.handlers.append(f'script URL in {key}')
            value = value or ''
            if key in URL_ATTRIBUTES or (tag == 'object' and key == 'data'):
                self.refs.append(value)
            elif (tag == 'meta' and key == 'content'
                  and (metadata_url or META_ADDRESS.fullmatch(value.strip())
                       or META_FILE.fullmatch(value.strip()))):
                self.refs.append(value.strip())
            elif key == 'ping':
                self.refs.extend(value.split())
            elif key in ('srcset', 'imagesrcset'):
                self.refs.extend(candidates(value))
            elif WHOLE_ADDRESS.fullmatch(value.strip()):
                self.refs.append(value.strip())
            else:
                self.refs.extend(url.rstrip(TRAILING) for url in ADDRESS.findall(value))
                if key == 'style':
                    self.refs.extend(css_references(value))

    def value(self, key):
        values = self.meta.get(key, [])
        return values[0] if len(values) == 1 else ''

    def related(self, rel):
        return [a for a in self.links if rel in a.get('rel', '').lower().split()]

    def targets(self, rel, **attrs):
        return [a.get('href') for a in self.related(rel)
                if all(a.get(k) == v for k, v in attrs.items())]

    def outside_legacy_zone(self, check):
        markers = self.layer('legacy-zone')
        legacy = [n for n in self.root.iter() if 'legacy' in n.get('class', '').split()]
        mains = self.root.findall('.//body//main')
        valid = (len(markers) == len(mains) == 1 and markers == legacy
                 and markers[0].tag == 'div' and markers[0] in mains[0]
                 and markers[0] in self.ends and mains[0] in self.ends
                 and self.ends[markers[0]] < self.ends[mains[0]] and not self.mismatches)
        check('legacy-zone', PRODUCTS, valid, (len(markers), len(legacy), self.mismatches))
        digest = hashlib.sha256(self.raw(markers[0]).encode()).hexdigest() if valid else ''
        check('legacy-zone-bytes', PRODUCTS, digest == ZONE_HASH, digest)
        if digest != ZONE_HASH:
            return self.source
        return self.source[:self.starts[markers[0]]] + self.source[self.ends[markers[0]]:]


def canonical(name):
    return BASE + name.removesuffix('index.html')


def head(name, page, source, check):
    def link(rule, rel, target, **attrs):
        seen = page.targets(rel, **attrs)
        check(rule, name, seen == [target], seen)

    check('meta-keys', name, not page.bad_meta, page.bad_meta)
    check('markup', name, not page.mismatches, page.mismatches)
    check('icon-source', name, not any('pricke.svg' in unquote(a.get('href', '')).lower()
                                       for a in page.links), 'old icon')
    allowed = []
    if name == HOME:
        allowed.append(('text/plain', BASE + 'llms.txt'))
    if name in (BLOG, POST, OLD):
        allowed.append(('application/rss+xml', 'feed.xml'))
    if name in (POST, OLD):
        allowed.append(('text/markdown', name.split('/')[-1].replace('.html', '.md')))
    seen = [(a.get('type', ''), a.get('href', '')) for a in page.related('alternate')]
    check('alternates', name, sorted(seen) == sorted(allowed), seen)
    check('head-links', name, not page.outside_head, page.outside_head)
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
        expected['description'] = page.value('description')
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


def wiring(name, page, files, check):
    def layer_link(layer, target, rule=None):
        seen = [node.get('href') if node.tag == 'a' else None for node in page.layer(layer)]
        check(rule or layer, name, seen == [target], seen)

    def group(layer, targets):
        nodes = page.layer(layer)
        seen = [a.get('href') for node in nodes for a in node.iter('a')]
        check(layer, name, len(nodes) == 1 and seen == targets, seen)

    for prefix in ('nav-', 'sheet-'):
        layer_link(prefix + 'why', '/#in-brief')
        layer_link(prefix + 'docs', GIT + 'hail')
    prefix = '' if name == HOME else '/' if name == ERROR else '../'
    legal = [prefix + 'imprint.html', prefix + 'privacy.html']
    group('legal', legal)
    footer = page.root.findall('.//footer//a')
    check('slot-links', name, [a.get('href') for a in footer[-2:]] == legal, 'wrong legal links')
    if name in (HOME, BLOG, POST):
        targets = [a.get('href') for a in footer[1:4]]
        check('footer', name, targets == ['/#in-brief', '/#install', GIT + 'hail'], targets)
    if name == PRODUCTS:
        layer_link('btn-open-the-tracker', 'https://tracker.shoalmark.tools/')
        group('crumb', ['/products/'])
    if name == BLOG:
        group('card-lead', ['hail-2.html'] * 3)
        group('card-hail-1', ['hail-1.html'] * 3)
    if name == POST:
        titles = [node.text for node in page.root.findall('.//head/title')]
        check('article-title', name, titles == [page.value('og:title')], titles)
        layer_link('post-markdown', 'hail-2.md')
        group('post-more', ['index.html', 'hail-1.html'])
    if name == HOME:
        layer_link('btn-why', '/#in-brief')
        group('panel-direct', [GIT + 'hail-releases'])
        layers = ['shoalmark-hail', *REPOS[1:4], 'skills-v2-0-0']
        for layer, repo in zip(layers, REPOS):
            layer_link('src-' + layer, GIT + repo, 'repo-' + repo)
        labels = [n.text.strip() for card in page.layer('src-hail-proofs')
                  for n in card.findall('span[@class="s"]') if n.text]
        check('proofs-open', name, labels == ['Open'], labels)
        sections = [(n.tag, n.get('id')) for n in page.layer('sec-tldr')]
        check('in-brief', name, sections == [('section', 'in-brief')], sections)
        buttons = [(n.tag, n.get('data-set-lang')) for n in page.root.findall('.//*[@data-set-lang]')]
        check('languages', name, buttons == [('button', 'en'), ('button', 'de')], buttons)
        prompts = [(n.get('data-prompt'), hashlib.sha256(page.raw(n).encode()).hexdigest())
                   for n in page.root.findall('.//*[@data-prompt]')]
        check('prompts', name, prompts == list(PROMPTS.items()), prompts)
        answer = page.root.find('.//section[@data-layer="sec-tldr"]//dd')
        paragraph = ''.join(answer.itertext()) if answer is not None else ''
        links = [(repo, GIT + repo) for repo in REPOS[:-1]]
        links.extend([('skills v2.0.0', GIT + 'skills'), ('shoalmark', BASE),
                      ('Blog', BASE + 'blog/'), ('Products', BASE + 'products/'),
                      ('Tracker documentation', 'https://tracker.shoalmark.tools/')])
        expected = '# hail v0.2.0\n\n' + paragraph + '\n\n'
        expected += ''.join(f'- [{label}]({url})\n' for label, url in links)
        check('agent-guide', 'llms.txt', paragraph and files.get('llms.txt') == expected.encode(),
              'title, answer or links differ')
    if name == ERROR:
        body = page.root.find('.//body')
        children = [node for node in body if node.tag != 'script'] if body is not None else []
        band = ('<section class="bloghead"><div class="bw"><p class="eyebrow">shoalmark.tools</p>'
                '<h1>Not found.</h1><p class="sub">Go to the <a href="/">home page</a> or read '
                'the <a href="/blog/">blog</a>.</p></div></section>')
        valid = (body is not None and body.get('class') == 'site blog notfound'
                 # handle_data appends child tails to the parent text.
                 and not (body.text or '').strip()
                 and [node.tag for node in children] == ['header', 'section', 'main', 'footer']
                 and page.raw(children[1]) == band
                 and page.raw(children[2]) == '<main class="paper"></main>')
        check('404-head', name, valid, 'missing heading or navigation')
        check('404-title', name, page.root.findtext('.//head/title') == 'Not found · shoalmark',
              'wrong title')
        styles = page.targets('stylesheet')
        check('404-styles', name, styles == ['/css/site3.css'] and
              not any('products.css' in ref for ref in page.refs), styles)


def markdown_inline_text(text):
    """Read inline content for legacy words, keeping the original for link checks."""
    text = re.sub(r'!?\[([^\]]*)\](?:\([^)]*\)|\[[^\]]*\])', r'\1', text)
    text = re.sub(r'(?<!`)(`+)(?!`)(.*?)(?<!`)\1(?!`)', r'\2', text, flags=re.S)
    text = re.sub(r"""</?[A-Za-z](?:[^<>"']|"[^"]*"|'[^']*')*>""", '', text)
    text = re.sub(r'(?:\*{1,3}|~~)(?=\S)|(?<=\S)(?:\*{1,3}|~~)', '', text)
    # Keep underscores between word characters, including runs in identifiers.
    text = re.sub(r'(?<!\w)_+(?=\S)|(?<=\S)_+(?!\w)', '', text)
    return as_read(html.unescape(text))


def unquote_markdown(text):
    return re.sub(r'(?m)^[ \t]*(?:>[ \t]*)+', '', text)


FENCE = re.compile(r'(~{3,}|`{3,})(.*)')
CONTAINER = re.compile(r'(?:>|(?:[-*+]|\d+[.)])[ \t]+)[ \t]*')


def markdown_lines(text):
    """Validate before removing containers. Yield prose and its aligned HTML mask."""
    fence = None
    for number, line in enumerate(text.splitlines(keepends=True), 1):
        content = line.rstrip('\r\n')
        if fence:
            if fence.fullmatch(content):
                fence = None
            elif content.startswith(run):
                # An info string here can hide a missing closer before the next block.
                raise ValueError(f'line {number}: ambiguous fence inside code')
        else:
            body = content.lstrip(' \t')
            while marker := CONTAINER.match(body):
                body = body[marker.end():]
            opener = FENCE.fullmatch(body)
            if opener:
                if body != content or '`' in opener[2]:
                    raise ValueError(f'line {number}: unsupported fence')
                run = opener[1]
                fence = re.compile(run[0] + '{' + str(len(run)) + r',}[ \t]*')
            else:
                # List continuations in this subset use fewer than four columns.
                # Each quote marker consumes at most one following space.
                inner = content
                while quote := re.match(r' {0,3}> ?', inner):
                    inner = inner[quote.end():]
                if inner.strip() and re.match(r' {4}| {0,3}\t', inner):
                    raise ValueError(f'line {number}: indented code')
                prose = unquote_markdown(line)
                yield prose, prose
                continue
        yield line, re.sub(r'[^\r\n]', ' ', line)
    if fence:
        raise ValueError('unclosed fence')


def mask_code(text):
    """Keep offsets stable while separating inline code examples from live HTML."""
    def blank(value):
        return re.sub(r'[^\r\n]', ' ', value)

    # A shorter or longer run inside a span is literal, not a closing delimiter.
    def inline(block):
        runs = list(re.finditer(r'`+', block))
        next_run = {}
        ends = {}
        for run in reversed(runs):
            if run[0] in next_run:
                ends[run.start()] = next_run[run[0]]
            next_run[run[0]] = run.end()
        result = []
        pos = 0
        for run in runs:
            start = run.start()
            if start >= pos and start in ends:
                result.extend((block[pos:start], blank(block[start:ends[start]])))
                pos = ends[start]
        result.append(block[pos:])
        return ''.join(result)

    blocks = re.split(r'(\r?\n[ \t]*\r?\n)', text)
    masked = ''.join(inline(block) for block in blocks)
    return re.sub(r'(?<!\\)((?:\\\\)*)\\<', r'\1  ', masked)


class MarkdownHTML(Page):
    """Collect HTML references and mask parsed tags before scanning Markdown prose."""

    def __init__(self, source):
        self.tags = []
        super().__init__(source)

    def handle_starttag(self, tag, attrs):
        raw = self.get_starttag_text()
        # Leave autolinks and angle-bracketed link destinations to Markdown.
        start = self.source_offset()
        if (re.fullmatch(r'<[a-zA-Z][\w+.-]*:[^<>\s]+>', raw)
                or re.search(r'\](?:\(|:)\s*\Z', self.source[:start])):
            return
        super().handle_starttag(tag, attrs)
        self.tags.append((start, start + len(raw)))


def text_links(source, name, check):
    """Accept the site's Markdown subset and flag unparsed link syntax."""
    refs = []
    if name.endswith('.md'):
        try:
            lines = list(markdown_lines(source))
        except ValueError as error:
            check('md-subset', name, False, str(error))
            return None
        check('md-subset', name, True, '')
        source = ''.join(line for line, _ in lines)
        masked = mask_code(''.join(mask for _, mask in lines))
        # Keep code in the Markdown and bare URL scans. Only hide literal HTML openers.
        prose = list(source)
        for match in re.finditer(r'<(?:a|img|source)\s', source, re.I):
            if masked[match.start()] != '<':
                prose[match.start()] = ' '
        has_base = False
        for block in re.finditer(r'(?:^[^\S\n]*\S[^\n]*(?:\n|\Z))+', masked, re.M):
            raw = MarkdownHTML(block[0])
            has_base |= raw.root.find('.//base') is not None
            refs.extend(raw.refs)
            for start, end in raw.tags:
                prose[block.start() + start:block.start() + end] = ' ' * (end - start)
        check('base', name, not has_base, 'base element')
        source = ''.join(prose)

    def collect(match):
        refs.append(match[1].strip('<>'))
        # A quoted title is prose, so keep it for the bare URL scan.
        return match[2] if match.lastindex == 2 else ' '

    target = r'(<[^<>\n]+>|[^\s()<>]+)(?:\s+"([^"]*)")?'
    rest = re.sub(r'\]\(\s*' + target + r'\s*\)', collect, source)
    rest = re.sub(r'(?m)^\s*\[[^\]\n]+\]:\s*' + target + r'[ \t]*$', collect, rest)
    rest = re.sub(r'<([a-zA-Z][\w+.-]*:[^<>\s]+)>', collect, rest)
    rest = re.sub(r'https?://[^\s<>()"\x60]+', lambda m: collect_url(m, refs), rest, flags=re.I)
    unknown = re.search(r'\]\s*(?:\(|:|\[)|<(?:a|img|source)\s|https?://', rest, re.I)
    check('link-form', name, not unknown, unknown[0] if unknown else '')
    return refs


def collect_url(match, refs):
    refs.append(match[0].rstrip(TRAILING))
    return ''


def references(name, refs, files, pages, check):
    missing, other, fragments = [], [], []
    local = set()
    for ref in refs:
        if ref in EXTERNAL:
            continue
        if name in ('fonts/LICENSE-sans.txt', 'fonts/LICENSE-mono.txt'):
            if ref == 'http://scripts.sil.org/OFL' or (
                    name == 'fonts/LICENSE-sans.txt' and ref == 'https://github.com/rsms/inter'):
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
            continue
        local.add(target)
        if not ref or (target not in files and target not in SLOTS):
            (other if absolute else missing).append(ref)
        if url.fragment:
            ids = [n.get('id') for n in pages[target].root.iter()] if target in pages else []
            if ids.count(unquote(url.fragment)) != 1:
                fragments.append(ref)
    if name == ERROR:
        wrong = [ref for ref in refs if not (ref.startswith('/') and not ref.startswith('//'))
                 and ref not in EXTERNAL and not ref.startswith(BASE)]
        check('404-root', name, not wrong and not other, wrong or other)
    check('placeholder', name, '#' not in refs, 'bare #')
    check('relative', name, not missing, missing)
    check('absolute', name, not other, other)
    check('fragment', name, not fragments, fragments)
    return local


def expected_feed(article, item):
    title = article.value('og:title').removesuffix(' · shoalmark blog')
    links = article.targets('canonical')
    url = links[0] if len(links) == 1 and links[0] else ''
    prefix = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
<title>shoalmark · blog</title>
<link>{BASE}blog/</link>
<description>Notes from building hail, the open protocol for people and agents.</description>
<atom:link href="{BASE}blog/feed.xml" rel="self" type="application/rss+xml"/>
<item>
<title>{escape(title)}</title>
<link>{escape(url)}</link>
<guid>{escape(url)}</guid>
<pubDate>Thu, 17 Dec 2026 00:00:00 +0000</pubDate>
<description>{escape(article.value('og:description'))}</description>
</item>
'''.encode()
    return prefix + item + b'\n</channel>\n</rss>\n', len(prefix)


def manifests(files, description, check):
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
    actual_files = set()
    for path in sorted(args.folder.rglob('*')):
        name = path.relative_to(args.folder).as_posix()
        if path.is_symlink():
            check('inventory', name, False, 'symbolic link')
            continue
        if path.is_file():
            actual_files.add(name)
        if path.is_file() and (args.deploy or name not in SLOTS):
            files[name] = path.read_bytes()
    for name in PAGES + ['404.html', 'llms.txt', 'favicon.ico', 'assets/favicon.svg']:
        check('required', name, files.get(name), 'missing or empty')

    inventory = {ERROR, 'llms.txt', 'favicon.ico', 'assets/favicon.svg', 'robots.txt',
                 'sitemap.xml', 'blog/feed.xml', POST, 'blog/hail-2.md'}
    changes = (HERE / 'CHANGES-FROM-FORMA.md').read_text()
    listed = set(re.findall(r'^- \x60([^\x60]+)\x60', changes, re.M))
    for line in (HERE / 'FORMA-SHA256SUMS').read_text().splitlines():
        digest, original = line.split(None, 1)
        if (original.startswith('public/') and
                original not in ('public/blog/post.html', 'public/blog/post.md')):
            inventory.add(original.removeprefix('public/'))
        if original not in listed:
            name = original.removeprefix('public/')
            actual = hashlib.sha256(files.get(name, b'')).hexdigest()
            check('forma', name, digest == actual, actual)

    item = (HERE / 'hail-1-item.xml').read_bytes()
    pages = {name: Page(data.decode(errors='replace')) for name, data in files.items()
             if name.endswith('.html')}
    article = pages.get(POST, Page(''))
    expected, start = expected_feed(article, item)
    feed = files.get('blog/feed.xml', b'')
    check('feed-bytes', 'blog/feed.xml', feed == expected, 'different feed bytes')
    end = start + len(item)
    historical = feed[start:end] == item
    check('historical-item', 'blog/feed.xml', historical, 'different item bytes')

    for name, data in files.items():
        suffix = Path(name).suffix.lower()
        if suffix in ('.png', '.woff2', '.ttf', '.ico', '.mp4', '.webm', '.jpg'):
            continue
        if name == 'blog/feed.xml' and historical:
            data = data[:start] + data[end:]
        source = data.decode(errors='replace')
        text = source
        if name == PRODUCTS:
            text = pages[name].outside_legacy_zone(check)
        versions = [text.lower()]
        if name in pages:
            decoded = html.unescape(text).lower()
            versions.append(decoded)
            versions.append(''.join(c for c in decoded if unicodedata.category(c) != 'Cf'))
            # Only the token checks exclude the verified Products zone.
            reader = Page(text) if name == PRODUCTS else pages[name]
            versions.append(as_read(''.join(reader.text_parts)))
            # Separate values so a token cannot straddle two unrelated attributes.
            versions.append('\n'.join(as_read(value) for node in reader.root.iter()
                                      for value in node.attrib.values()))
        elif suffix == '.md':
            unquoted = unquote_markdown(text)
            versions.append(as_read(html.unescape(unquoted)))
            versions.append(markdown_inline_text(unquoted))
        elif suffix == '.txt':
            versions.append(as_read(text))
        for token in ('German Bight', 'wreck', 'workbench', 'preview.png', 'hreflang'):
            counts = [version.count(token.lower()) for version in versions]
            check('forbidden-' + token.replace(' ', '-'), name, not any(counts), counts)
        if name in pages:
            page = pages[name]
            check('base', name, page.root.find('.//base') is None, 'base element')
            check('end-tag', name, not page.bad_end_tags, page.bad_end_tags)
            check('event-handler', name, not page.handlers, page.handlers)
            local_content(name, page, check)
            refresh = any(meta.get('http-equiv', '').strip().lower() == 'refresh'
                          for meta in page.root.iter('meta'))
            check('refresh', name, not refresh, 'refresh directive')
            check('theme-color', name, '#0d1720' not in page.theme_colors, page.theme_colors)
            head(name, page, source, check)
            local = references(name, page.refs, files, pages, check)
            if args.deploy and name in SLOTS:
                inventory.add(name)
                inventory.update(local)
                check('slot-targets', name, local <= files.keys(), sorted(local - files.keys()))
            if name in PAGES + [ERROR]:
                wiring(name, page, files, check)
        elif suffix in ('.md', '.txt'):
            refs = text_links(source, name, check)
            if refs is None:
                continue
            references(name, refs, files, pages, check)
            if name == 'blog/hail-2.md':
                check('older-link', name, refs.count('hail-1.html') == 1, 'missing older post')
        elif suffix == '.css':
            references(name, css_references(source), files, pages, check)
    check('inventory', 'public', actual_files == inventory, sorted(actual_files ^ inventory))
    manifests(files, article.value('og:description'), check)
    print(f'check_site: {total} checks, {failed} failed')
    return int(bool(failed))


if __name__ == '__main__':
    raise SystemExit(main())
