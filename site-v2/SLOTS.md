# Private deploy slots

The deploy copies these pages from the Owner’s own folder. The repository never holds them. Paths are relative to the served folder. All three use the site ICO and SVG links.

- `imprint.html` uses “Imprint · shoalmark” for description and og:description.
- `privacy.html` uses “Privacy notice · shoalmark” for both descriptions and discloses localStorage keys `shoalmark-theme` and `shoalmark-prompt-lang`.

Both legal pages drop the Zensical generator and legacy modern/main and shoalmark.css styles. Each uses its absolute https://shoalmark.tools/ URL for canonical and og:url, og:type website, og:site_name shoalmark, og:image https://shoalmark.tools/assets/og-card.png, og:image:alt “The share card: Give agents the work. Keep the decision.” and twitter:card summary_large_image.

- `blog/hail-1.html` retains its historical body, canonical https://shoalmark.tools/blog/hail-1.html, og:type article, article:published_time 2026-11-09, text/markdown alternate hail-1.md, RSS alternate feed.xml, og:video hail-1/hail-1.mp4 and Twitter card, title, description, image and image alt. Use color-scheme light dark and drop the old #0d1720 theme-color. Both og:image and twitter:image use https://shoalmark.tools/assets/blog-hail-1.png with matching descriptive alt text.

The deploy supplies every relative target of `blog/hail-1.html`, including `blog/hail-1.md` and the figures and films under `blog/hail-1/`. The public source for the figures and films is `blog/posts/hail-1/` in this repository. The link rule in `--deploy` checks these files. Phase B runs the success case with D16’s pages.

The deploy inventory admits the three slot pages and the files they reference, including media named in head metadata. Each referenced local file must exist. Phase B compares visible disclosures and retained head fields against the filed D16 expectations.
