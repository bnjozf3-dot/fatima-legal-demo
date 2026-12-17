**Live demo: https://fatima-legal-demo.bnjozf3.workers.dev**

# fatima-legal-demo

Demo site for **فاطمة للاستشارات القانونية** (Fatima Legal Consultancy, Dubai) — Arabic-first, RTL, four pages: الرئيسية، الخدمات، من نحن، تواصل.

The site is a review demo for the office. Every fact, figure and service on it comes from the office's own material (the seven licensed activities, two working languages, the team of 25, the office address). Nothing is invented.

## What is in here

```
index.html  services.html  about.html  contact.html   generated pages (Arabic, default)
en/                                                   English mirror
assets/          images, fonts (self-hosted), v6.css, arch.js
styles.css       base styles (header, footer, forms)
app.js           shared behaviour
_src/build6.py   page generator: HEAD, FOOTER, components, PAGES -> writes the four pages
_src/mobshot.py  CDP 390x844 full-length screenshots
_src/measure.py  CDP block/type measurements at 390
i18n/            translation keys
robots.txt  sitemap.xml  favicon.png  wa-glyph.svg
```

## Build the pages

```bash
python3 _src/build6.py     # rewrites index.html, services.html, about.html, contact.html
```

`_src/build6.py` is the single source of the page markup. Do not hand-edit the generated HTML.

## Run locally

```bash
python3 -m http.server 8899
# then open http://127.0.0.1:8899/
```

Absolute asset paths (`/assets/...`) mean the site must be served from a web root, not opened as a file.

## Screenshots and measurement

```bash
python3 _src/mobshot.py http://127.0.0.1:8899/index.html /tmp/page.png ".m-header{position:static!important}"
python3 _src/measure.py http://127.0.0.1:8899/index.html
```

Both use headless Chrome over the DevTools protocol at 390x844.

## Deploy

Static hosting, no build step on the host. Upload the site root as a zip to Cloudflare Pages (project `fatima-legal-demo`) and to the Workers static-assets service (`fatima-legal-demo`), so both mirrors carry the same build:

- https://fatima-legal-demo.pages.dev
- https://fatima-legal-demo.bnjozf3.workers.dev

The hero film is **not** in this repository (see below). It is served from the deployment at `/assets/film-brand.mp4`; without it the hero shows its poster and the play button.

## Video

`assets/film-brand.mp4` is a 90.9 s narrated brand film, 1920x1080, H.264 High + AAC, faststart. It is excluded from this repository for size; add it separately if the repository should be self-contained.

## Notes

- No trackers, no analytics, no external requests. Fonts are self-hosted (Alexandria 900 for display, IBM Plex Sans Arabic for text).
- `noindex` everywhere: this is a review demo.
- Arabic is the source language; the English mirror is generated from `i18n/keys.json`.
