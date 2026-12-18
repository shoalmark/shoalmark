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
    yield 'twice-tldr', 'tldr', MD, bullets, bullets + '\n\n' + bullets
    yield 'date', 'front-matter', MD, 'date: 2026', 'date: 2025'
    yield 'install', 'install', MD, BASE + '#install', BASE
    yield 'old-copy', 'forbidden-workbench', 'llms.txt', '# hail', '# workbench'
    products = 'products/index.html'
    yield 'zone-head', 'forbidden-workbench', products, '<title>', '<title>workbench '
    yield 'theme', 'theme-color', HOME, '</head>', '<meta name="theme-color" content="#0d1720"></head>'
    yield 'zone-leak', 'forbidden-workbench', products, '</main>', '<p>workbench</p></main>'
    yield 'stand-in', 'slot', 'imprint.html', '', 'stand-in'
    yield 'byte', 'forma', 'assets/pricke.svg', '#bccd8f', '#bccd8e'

    zone = '<div class="legacy" data-layer="legacy-zone"'
    end = '</div></main>'
    word = '<p>workbench</p>'
    source = (PUBLIC / products).read_text()
    wrapped = source.replace('<h2>A workbench', '<h2>A desk', 1)
    wrapped = wrapped.replace(zone, zone + '>' + word + '</div>' + zone, 1)
    yield 'spill', 'legacy-zone', products, end, '</main>' + word + '</div>'
    yield 'wrapped', 'legacy-zone', products, source, wrapped
    yield 'unclosed', 'legacy-zone', products, end, '</main>'
    yield 'nested', 'legacy-zone', products, end, zone + '></div>' + end
    yield 'twice', 'legacy-zone', products, '</main>', zone + '></div></main>'
    yield 'other', 'legacy-zone', products, zone, '<div class="legacy" data-layer="other"'
    yield 'zone-bytes', 'legacy-zone-bytes', products, 'A workbench', 'a workbench'

    blog = 'blog/index.html'
    agent = re.search('<link rel="alternate" type="text/plain"[^>]+>', home)[0]
    yield 'extra', 'alternates', blog, '</head>', agent + '</head>'
    yield 'attribute', 'meta-keys', HOME, 'property="og:type"', 'name="og:type"'
    title = re.search('<meta property="og:title"[^>]+>', home)[0]
    yield 'dup-meta', 'meta-keys', HOME, title, title * 2
    yield 'both-keys', 'meta-keys', HOME, 'property="og:type"', 'name="og:type" property="og:type"'
    yield 'dup-alternate', 'alternates', HOME, agent, agent + agent.replace('for agents', 'again')
    yield 'locale', 'og:locale', HOME, 'content="en_GB"', 'content="de_DE"'
    yield 'picture', 'relative', HOME, '<img ', '<img srcset="absent.png 2x" '
    yield 'preload', 'relative', HOME, '</head>', (
        '<link rel="preload" imagesrcset="assets/og-card.png 1x, absent.png 2x"></head>')
    yield 'agenthost', 'absolute', 'llms.txt', '- [hail](https://github.com/shoalmark/hail)', (
        '- <https://invalid.example/>')
    yield 'refdef', 'absolute', MD, '# hail', '[x]: https://invalid.example/\n# hail'
    yield 'bare', 'absolute', MD, '# hail', 'https://invalid.example/\n# hail'
    yield 'unread', 'link-form', MD, '# hail', '[x](bad link)\n# hail'
    yield 'video', 'relative', 'blog/hail-1.html', '', (
        '<head><meta property="og:video" content="hail-1/hail-1.mp4"></head>')

    yield 'feed', 'feed-bytes', FEED, '</channel>', '<link>https://invalid.example/</link></channel>'
    item = (HERE / 'hail-1-item.xml').read_text()
    edit = item.replace('<item>', '<item >').replace('<guid>', '<guid>x')
    feed = (PUBLIC / FEED).read_text()
    altered = feed.replace(item, '<!--' + item + '-->' + edit)
    altered = altered.replace('workbench', 'desk', 2).replace('desk', 'workbench', 1)
    yield 'altered', 'feed-bytes', FEED, feed, altered
    guid = '<guid>' + BASE + POST + '</guid>'
    yield 'dup-field', 'feed-bytes', FEED, guid, guid * 2
    yield 'icon', 'icons', HOME, '</head>', '<link rel="shortcut icon" href="assets/pricke.svg"></head>'

    yield 'why', 'nav-why', HOME, 'href="/#in-brief"', 'href="/#install"'
    yield 'anchor', 'in-brief', HOME, 'id="in-brief"', 'id="tldr"'
    yield 'docs', 'nav-docs', HOME, '/shoalmark/hail"', '/shoalmark/skills"'
    yield 'tracker', 'btn-open-the-tracker', products, 'https://tracker.shoalmark.tools/', BASE
    yield 'duplicate-id', 'fragment', POST, '</body>', '<span id="what"></span></body>'
    yield 'fragment', 'fragment', POST, 'href="#what"', 'href="#unknown"'
    yield 'agents', 'agent-guide', 'llms.txt', '[Blog]', '[News]'
    yield 'prompt', 'prompts', HOME, 'data-prompt="de"', 'data-prompt="fr"'
    yield 'language-choice', 'languages', HOME, 'data-set-lang="de"', 'data-set-lang="fr"'
    yield 'missing-file-inventory', 'inventory', 'robots.txt', '', None
    yield 'extra-file', 'inventory', 'stray.txt', '', 'stray'
    error = '404.html'
    section = re.search('<section class="bloghead">.*?</section>', (PUBLIC / error).read_text())[0]
    yield '404-head', '404-head', error, section, ''
    yield '404-products-css', '404-styles', error, '</head>', (
        '<link rel="stylesheet" href="/css/products.css"></head>')
    yield '404-title', '404-title', error, 'Not found · shoalmark', 'Not found.'

    brief = '<h2>In brief</h2>'
    yield 'entity', 'forbidden-workbench', HOME, brief, brief + '<p>A work&#98;ench for your agents.</p>'
    yield 'entity-hex', 'forbidden-workbench', HOME, brief, brief + '<p>wor&#x6B;bench</p>'
    yield 'refresh', 'refresh', HOME, '</head>', (
        '<meta http-equiv="refresh" content="0;url=https://invalid.example/"></head>')
    yield 'refresh-local', 'refresh', HOME, '</head>', (
        '<meta http-equiv="refresh" content="0;url=/"></head>')
    yield 'form', 'absolute', HOME, '</main>', (
        '<form action="https://invalid.example/"></form></main>')
    yield 'formaction', 'absolute', HOME, '<button ', '<button formaction="https://invalid.example/" '
    yield 'object-data', 'relative', HOME, '</main>', '<object data="absent.svg"></object></main>'
    yield 'ping', 'absolute', HOME, '<a ', '<a ping="https://invalid.example/" '
    yield 'ping-list', 'relative', HOME, '<a ', '<a ping="/ absent.html" '
    yield 'cite', 'absolute', HOME, '<blockquote ', '<blockquote cite="https://invalid.example/" '
    yield 'background', 'relative', HOME, '<body ', '<body background="absent.png" '
    yield 'manifest', 'relative', HOME, '<html ', '<html manifest="absent.appcache" '

    yield 'xlink', 'absolute', HOME, '</main>', (
        '<svg><use xlink:href="https://invalid.example/s.svg#x"/></svg></main>')
    yield 'style-attr', 'absolute', HOME, '</main>', (
        '<div style="background:url(https://invalid.example/x.png)"></div></main>')
    yield 'style-block', 'absolute', HOME, '</head>', (
        '<style>@import url("https://invalid.example/x.css");</style></head>')
    yield 'og-audio', 'absolute', HOME, '</head>', (
        '<meta property="og:audio" content="https://invalid.example/a.mp3"></head>')
    yield 'custom-address', 'absolute', HOME, '<body ', '<body data-note="see //invalid.example/" '
    yield 'style-relative', 'relative local-style', error, '<body ', '<body style="background:url(absent.png)" '
    yield 'quoted-import', 'relative', HOME, '</head>', '<style>@import "absent.css";</style></head>'
    yield 'zero-width', 'forbidden-workbench', HOME, brief, brief + '<p>A work\u200bbench for your agents.</p>'
    yield 'soft-hyphen', 'forbidden-workbench', HOME, brief, brief + '<p>A work&shy;bench for your agents.</p>'
    yield 'word-joiner', 'forbidden-workbench', HOME, brief, brief + '<p>work&#x2060;bench</p>'
    yield 'script-location', 'inline-script', HOME, '</body>', (
        '<script>location.href="https://invalid.example/"</script></body>')
    yield 'script-changed', 'inline-script', HOME, '<script>(function(){var r=', '<script>(function(){var s='
    yield 'style-elsewhere', 'local-style', HOME, '</head>', '<style>p{color:red}</style></head>'
    yield '404-extra-rule', 'local-style', error, '</style>', 'p{color:red}</style>'
    paper = '<main class="paper"></main>'
    yield '404-band-in-main', '404-head', error, section + paper, '<main>' + section + '</main>'

    for name, word in [
        ('tag-split', 'work<span></span>bench'),
        ('comment-split', 'work<!-- -->bench'),
        ('cgj', 'work\u034fbench'),
        ('fullwidth', 'ｗｏｒｋｂｅｎｃｈ'),
        ('wbr-split', 'work<wbr>bench'),
        ('enclosing-mark', 'work\u20ddbench'),
        ('fillers', 'work\u115f\u1160\u3164\uffa0bench'),
    ]:
        yield name, 'forbidden-workbench', HOME, brief, brief + f'<p>A {word} for your agents.</p>'
    yield 'onload-escaped', 'event-handler', HOME, '</main>', (
        '<img src="/favicon.ico" alt="" onload="location=\'https:\\/\\/invalid.example/\'"></main>')
    yield 'onclick-atob', 'event-handler', HOME, '</main>', (
        '<a href="/" onclick="location=atob(\'aHR0cHM6Ly9pbnZhbGlkLmV4YW1wbGUv\')">x</a></main>')
    yield 'srcdoc', 'event-handler', HOME, '</main>', (
        '<iframe srcdoc="&lt;script&gt;top.location=\'https:\\/\\/invalid.example/\'&lt;/script&gt;"></iframe></main>')
    yield 'empty-handler', 'event-handler', HOME, '<button ', '<button OnFocus '
    yield 'xlink-relative', 'relative', HOME, '</main>', (
        '<svg><use xlink:href="absent.svg#x"/></svg></main>')

    yield 'wrap-space', 'forbidden-German-Bight', HOME, brief, brief + '<p>Off the German\n  Bight.</p>'
    yield 'span-newline', 'forbidden-German-Bight', HOME, brief, (
        brief + '<p><span>German</span>\n<span>Bight</span></p>')
    yield 'alt-fullwidth', 'forbidden-workbench', HOME, brief, (
        brief + '<p><img src="/favicon.ico" alt="ｗｏｒｋｂｅｎｃｈ"></p>')
    yield 'value-cgj', 'forbidden-workbench', HOME, brief, (
        brief + '<p><input type="button" value="work\u034fbench"></p>')
    yield 'attribute-space', 'forbidden-German-Bight', HOME, brief, (
        brief + '<p aria-label="German&#9;  Bight"></p>')
    for name, markup in [
        ('svg-set-js', '<svg><a href="/"><set attributeName="href" '
                       'to="javascript:location=\'https:\\/\\/invalid.example/\'"/><text>x</text></a></svg>'),
        ('svg-animate-js', '<svg><a href="/"><animate attributeName="href" '
                           'values="javascript:location=1"/><text>x</text></a></svg>'),
        ('data-js', '<div data-x="JavaScript:1"></div>'),
        ('data-vbs', '<div data-x="prefix;VB&#9;ScRiPt :1"></div>'),
        ('animate-plain', '<svg><animate attributeName="x" to="1"/></svg>'),
        ('set-plain', '<svg><set attributeName="x" to="1"/></svg>'),
        ('motion', '<svg><animateMotion/></svg>'),
        ('transform', '<svg><animateTransform/></svg>'),
        ('discard', '<svg><discard/></svg>'),
    ]:
        yield name, 'event-handler', HOME, '</main>', markup + '</main>'

    yield 'base', 'base', HOME, '</head>', '<base href="/blog/"></head>'
    yield 'base-root-post', 'base', POST, '</head>', '<base href="/"></head>'
    yield 'base-absolute', 'base', HOME, '</head>', '<base href="https://shoalmark.tools/blog/"></head>'
    yield 'deep', '404-root', error, 'href="/index.html"', 'href="index.html"'
    yield 'deep-nav', '404-root', error, 'href="/products/index.html"', 'href="products/index.html"'
    yield 'deep-up-nav', '404-root', error, 'href="/blog/index.html"', 'href="../blog/index.html"'
    yield 'deep-install', '404-root', error, 'href="/index.html#install"', 'href="index.html#install"'
    yield 'deep-image', '404-root', error, '</header>', '<img srcset="favicon.ico 2x"></header>'
    yield 'orphan', '404-head', error, '</header>', '</header>Draft'
    yield 'space', 'end-tag', HOME, '</p>', '</ p>'
    for name, insertion in [
        ('C7-close', '<p>Example</ p>'),
        ('C7-stray', '</ x>'),
        ('end-tab', '<p>Example</\tp>'),
        ('end-space-both', '<p>Example</ p >'),
        ('end-div-space', '<div>Example</ div>'),
    ]:
        yield name, 'end-tag', HOME, '</main>', insertion + '</main>'
    marker = '**TL;DR:**'
    for name, insertion in [
        ('C4-raw', 'German <em>Bight</em>'),
        ('C4-link', 'German [Bight](index.html)'),
        ('history-link', 'German <a href="index.html">Bight</a>'),
        ('md-star', 'Off the German *Bight*.'),
        ('md-code-word', 'Off the German `Bight`.'),
        ('md-strike', 'German ~~Bight~~'),
    ]:
        yield name, 'forbidden-German-Bight', MD, marker, insertion + '\n\n' + marker
    for name, insertion in [
        ('10-list', '- ```html\n  <b>sample</b>\n  ```\n\n<video src="lost.mp4"></video>'),
        ('10-ordered', '1. ~~~sh\n   echo ok\n   ~~~\n\n<audio src="lost.mp3"></audio>'),
        ('20-quote-end', '> ```html\n> sample\n\n<video src="lost.mp4"></video>'),
        ('21-indent', '    <textarea>\n<video src="lost.mp4"></video>'),
        ('21-inline', '```<b>example</b>```\n\n<video src="lost.mp4"></video>'),
        ('23-indent', '    <audio src="lost.mp3"></audio>'),
        ('23-list', '- ~~~html\n  <audio src="lost.mp3"></audio>\n  ~~~'),
        ('23-quote', '> - ```html\n>   <video src="lost.mp4"></video>\n>   ```'),
        ('fence-unclosed', '```html\n<video src="clip.mp4"></video>'),
        ('tilde-fence', '> ~~~html\n> <audio src="example.mp3"></audio>\n> ~~~'),
        ('c6-quote-indent-script', '>     <script>\n> <video src="lost.mp4"></video>'),
        ('indent-then-live', '    Use <style> here\n<video src="lost.mp4"></video>'),
        ('tab-code', '\tcode'),
        ('indented-fence', '  ~~~html\nsample\n  ~~~'),
    ]:
        yield name, 'md-subset', MD, marker, insertion + '\n\n' + marker
    yield 'pt-before-body-end', 'relative', HOME, '</body>', (
        '<plaintext><img src="lost.png" alt=""></plaintext></body>')
    yield 'pt-clean-end', 'markup', HOME, '</body>', '<plaintext>note</body>'
    for name, tag in [
        ('textarea-markup', '<textarea><img src="lost.png" alt=""></textarea>'),
        ('iframe-markup', '<iframe title="x" src="/"><img src="lost.png" alt=""></iframe>'),
    ]:
        yield name, 'relative', HOME, '</main>', tag + '</main>'
    for name, rule, insertion in [
        ('quoted', 'relative', '> <video\n>   src="lost.mp4" controls></video>'),
        ('quoted-img', 'relative', '> <img\n> src="lost.png" alt="Photo">'),
        ('quoted-nested', 'relative', '>> <img\n>> src="lost.png" alt="Photo">'),
        ('list-wrapped', 'relative', '- <img\n  src="lost.png" alt="Photo">'),
        ('quoted-oneline', 'relative', '> <img src="lost.png" alt="Photo">'),
        ('code-script', 'relative', 'Use `<script>` here.\n\n<video src="lost.mp4"></video>'),
        ('code-style', 'relative', 'Use `<style>` here.\n\n<audio src="lost.mp3"></audio>'),
        ('code-comment', 'relative', 'Use `<!--` to start a comment.\n\n<video src="lost.mp4"></video>'),
        ('code-textarea', 'relative', 'Use `<textarea>` for input.\n\n<video src="lost.mp4"></video>'),
        ('fence-script', 'relative', '```html\n<script>\n```\n\n<video src="lost.mp4"></video>'),
        ('block-reset', 'relative', '<!--\n\n<video src="lost.mp4"></video>'),
        ('tilde-reset', 'relative', '~~~html\n<style>\n~~~\n<audio src="lost.mp3"></audio>'),
        ('rawmedia', 'relative', '<video src="missing.mp4"></video>'),
        ('raw-poster', 'relative', '<video poster="missing.png"></video>'),
        ('raw-audio', 'relative', '<audio src="missing.mp3"></audio>'),
        ('raw-img', 'relative', '<img src="missing.png">'),
        ('raw-source', 'relative', '<source srcset="../assets/og-card.png 1x, absent.png 2x">'),
        ('raw-css', 'relative', '<style>img{background:url(absent.png)}</style>'),
        ('titleurl', 'absolute', '[more](index.html "https://invalid.example/")'),
        ('wrap', 'forbidden-German-Bight', 'German  Bight'),
        ('md-wrap', 'forbidden-German-Bight', 'German\nBight'),
        ('md-wrap-indent', 'forbidden-German-Bight', '> German\n>   Bight'),
        ('md-entity', 'forbidden-workbench', 'work&shy;bench'),
    ]:
        yield name, rule, MD, marker, insertion + '\n\n' + marker

    for name, rule, address in [
        ('meta-comma', 'absolute', BASE + 'assets/og-card.png,'),
        ('meta-paren', 'absolute', BASE + 'assets/og-card.png)'),
        ('meta-root-missing', 'relative', '/assets/missing.png'),
    ]:
        yield name, rule, HOME, '</head>', (
            f'<meta property="og:image:secure_url" content="{address}"></head>')
    for name, rule, tag in [
        ('10-subdir', 'relative', '<meta itemprop="image" content="assets/missing.png">'),
        ('meta-subdir', 'relative', '<meta name="thumbnail" content="img/lost.webp">'),
        ('ms-tile', 'relative', '<meta name="msapplication-TileImage" content="/mstile-144x144.png">'),
        ('ms-config', 'relative', '<meta name="msapplication-config" content="/browserconfig.xml">'),
        ('itemprop-image', 'relative', '<meta itemprop="image" content="/assets/missing.png">'),
        ('meta-foreign', 'absolute',
         '<meta name="msapplication-config" content="https://invalid.example/browserconfig.xml">'),
        ('meta-dot', 'relative', '<meta http-equiv="custom" content=" ./favicon.ico, ">'),
        ('meta-parent', 'relative', '<meta property="custom" content="../missing.png">'),
    ]:
        yield name, rule, HOME, '</head>', tag + '</head>'
    yield 'player-stream', 'relative', HOME, '</head>', (
        '<meta name="twitter:player:stream" content="missing.mp4"></head>')
    yield 'whole-value', 'absolute', HOME, '<body ', f'<body data-card="{BASE}assets/og-card.png." '


def controls():
    yield 'space-controls', HOME, '</p>', '</p >'
    for name, insertion in [
        ('C7-close-ok', '<p>Example</p>'),
        ('end-newline-after', '<p>Example</p\n>'),
        ('end-attr', '<p>Example</p class="x">'),
        ('end-upper', '<p>Example</P>'),
        ('end-selfclose', '<p>Example</p/>'),
        ('end-empty', '<p>Example</></p>'),
    ]:
        yield name, HOME, '</main>', insertion + '</main>'
    yield 'srcpair', HOME, '<img ', (
        '<img srcset="https://shoalmark.tools/favicon.ico, /assets/og-card.png 2x" ')
    yield 'title-period', HOME, '</main>', '<p title="See https://shoalmark.tools/products/.">x</p></main>'
    marker = '**TL;DR:**'
    yield 'md-image-ok', MD, marker, '![x](../assets/og-card.png)\n\n' + marker
    yield 'raw-ok', MD, marker, '<img src="../assets/og-card.png" alt="">\n\n' + marker
    for name, insertion in [
        ('md-under', 'A _work_bench for agents.'),
        ('md-link-ok', 'See [the products](../products/) page.'),
        ('list-continued-ok', '- A step\n  continued here.'),
        ('fence-top-ok', '```html\n<video src="clip.mp4"></video>\n```'),
        ('md-codespan', 'Write `<img src="diagram.png">` in a page.'),
        ('md-fence', '```html\n<video src="clip.mp4"></video>\n```'),
        ('escape', r'Show \<video src="sample.mp4"> here.'),
        ('span-video', 'Use `<video src="demo.mp4">` here.'),
        ('quoted-ok', '> <img\n> src="../assets/og-card.png" alt="">'),
        ('double-span', 'Use `` ` <img src="example.png"> `` here.'),
    ]:
        yield name, MD, marker, insertion + '\n\n' + marker
    for name, tag in [
        ('meta-ratio-ok', '<meta name="x-ratio" content="16/9">'),
        ('meta-mime-ok', '<meta name="x-type" content="text/html">'),
        ('meta-subdir-ok', '<meta itemprop="image" content="assets/og-card.png">'),
    ]:
        yield name, HOME, '</head>', tag + '</head>'
    yield 'meta-prose-ok', HOME, '</head>', (
        '<meta name="keywords" content="See /products/ for the tracker."></head>')
    yield 'meta-ok', HOME, '</head>', (
        '<meta property="og:image:secure_url" content="https://shoalmark.tools/assets/og-card.png"></head>')
    yield 'quoted-url', HOME, '</main>', '<p title="See “https://shoalmark.tools/products/”.">x</p></main>'
    yield 'ping-empty', HOME, '<a ', '<a ping '


def changed_copy(scratch, label, file, old, new):
    folder = shutil.copytree(PUBLIC, scratch / label)
    path = folder / file
    source = path.read_text() if path.exists() else ''
    if old not in source:
        raise ValueError(label)
    if new is None:
        path.rename(scratch / 'omitted.txt')
    else:
        path.write_text(source.replace(old, new, 1))
    return folder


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
        folder = changed_copy(scratch, str(count), file, old, new)
        result = run(folder, '--deploy') if name == 'video' else run(folder)
        target = 'public' if rule == 'inventory' else file
        if result.returncode == 1 and all(f'FAIL {key} {target}:' in result.stdout
                                          for key in rule.split()):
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
    passed = 0
    for total, (name, file, old, new) in enumerate(controls(), 1):
        result = run(changed_copy(scratch, name, file, old, new))
        if result.returncode == 0 and result.stdout.endswith(' checks, 0 failed\n'):
            print(f'ok control {name}')
            passed += 1
        else:
            print(f'MISS control {name}')
    print(f'test_check_site: {count + 1} breaks, {refused} refused; {total} controls, {passed} passed')
    return int(refused != count + 1 or passed != total)


if __name__ == '__main__':
    raise SystemExit(main())
