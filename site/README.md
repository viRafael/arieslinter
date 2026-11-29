# Site source

The website (English and Brazilian Portuguese) is generated into `../docs/` and served by GitHub Pages.

```bash
python3 site/build.py   # standard library only; rewrites docs/index.html and docs/pt/index.html
```

- Text and the 17 smell entries live in `site/src/data.py` and `site/build.py`.
- Styles and behaviour are plain files in `docs/assets/` (`style.css`, `app.js`).
- The editor mock in the hero is HTML, not a screenshot. Replace it with real captures when available.

More context lives next to this file: `PRODUCT.md` (who it is for and what may be claimed), `DESIGN.md` (the visual system) and `NOTES.md` (decisions and how the site was checked). They are kept in `site/` on purpose: everything in `docs/` is published on the website.
