The shoalmark.tools site is served from public/ by its own Worker (see wrangler.jsonc once A2 lands). The deploy supplies imprint.html, privacy.html and blog/hail-1.html as described in SLOTS.md. From site-v2 run `python3 -I check_site.py public` and `python3 -I test_check_site.py`. Use `python3 -I check_site.py <folder> --deploy` on the assembled copy. The checks cover the file inventory, page structure, exact link destinations, feed bytes and deliberate breaks on scratch copies.

# shoalmark.tools · site round 3c (direction B), the pre-deploy update

The home page, /products and the blog, as plain HTML and CSS, ready to build from. Open `index.html` in a browser; nothing loads from a network.

- `index.html`: the home page. Its install section opens with Solo, whose tabs are "Desktop apps" (the default), "Terminal" and "Command line
  only"; then "One prompt", for any other agent, in English or German:
  the choice comes from the browser's languages on the first visit (German if the first one is German, English otherwise) and is kept in the
  browser (`shoalmark-prompt-lang`), beside the colour setting (`shoalmark-theme`). Both are read in the small script at the top of `<head>`, before
  anything is drawn. The rest of the site is in English.
  Below the first exchange, two disclosures side by side: "Open the first hail, as filed" and "See a governance contract", one agent's
  entry in a record's governance, its grants in mint and its last line, the human boundary, in pink. One opens at a time; where a browser
  cannot place a disclosure's content beside the other (`::details-content`), they stand one under the other.
- `products/index.html`: /products. Its left column carries the statement "The bitter pill"; the tracker's fenced zone is as it was; under
  its one screen, a slim footer with the legal links.
- `blog/index.html` and `blog/hail-2.html`: the blog's index (its two articles, each a card with its picture, tag, date, reading time and
  contributors) and the article (its contributors, a hero picture, a TL;DR box, its contents, highlighted hail/2 blocks, Visuals 1 and 4, Copy
  link, the older post); on the same top bar, colour settings, type, rules and print. `blog/hail-2.md`: the article as Markdown.
- `css/site3.css`: everything but the tracker's zone: the tokens (the two colour sets, side by side), type, the parts, the blog, print; at
  its end, round 3b's rules for the governance contract, then round 3c's (the install tabs, the legal links, the blog's cards, the article's parts).
- `css/products.css`: site round 1's stylesheet for /products, as it was; the tracker's look is scoped to `.legacy` and lives there alone.
- `fonts/`: two open fonts, named by role in the CSS: `site-sans` and `site-mono`; each with its license, unchanged.
- `assets/`: `film-poster.png` (1920 x 1080, also the article's hero), `og-card.png` (the share card, 1200 x 630, also the first card's picture),
  `blog-hail-1.png` (the second card's picture), `visual-1-how-hail-works.png` and `visual-4-audit-spotlight.png` (the article's figures),
  `pricke.svg` (source for the temporary icons); `avatars/`: the seats' avatars as the brand kit files them, and a founder placeholder that is no one's likeness.
- Every page's footer links Imprint and Privacy (`imprint.html`, `privacy.html` at the site's top); the blog names its feed (`blog/feed.xml`)
  and the older post (`blog/hail-1.html`). Only the feed ships here.
- On paper every page prints white, without the film, the top bar's controls or the copy buttons, whatever the screen's setting.
- To fill in before the site goes out are the film file and the tracker pixel face (`tracker-pixel` in `products.css`).
