# Site notes

Context and decisions behind the AriesLinter website, so the next person (or the next AI session) does not have to rediscover them. The site itself is in `../docs/`; this folder holds its source. Product truth is in `PRODUCT.md`, the visual system in `DESIGN.md`.

## What the site is
A bilingual (English and Brazilian Portuguese) one-page site for the tool, served by GitHub Pages from `docs/`. Static HTML, CSS and a small JS file; no build step is needed to serve it. `python3 site/build.py` regenerates both pages from `site/build.py` (copy and layout) and `site/src/data.py` (the 17 smells, links, survey numbers).

## Where the content comes from
Nothing on the site is invented. Every claim traces to one of:
- the README of this repository (smells, installation, limitations, the Checkstyle command);
- the check classes in `src/main/java` (the messages shown in the hero editor, such as "Sleepy Test detected: never use 'sleep' in tests.");
- the SBES CTIC 2026 paper "From Reactive to Preventive" (evaluation table, survey percentages, 335-method oracle, 10 Apache projects, 17 participants);
- the SBES 2025 Tools Track record (authors, pages, DOI).

Numbers to keep exact: precision 1.00 on all 17 smells; recall 1.00 on 16, Mystery Guest 0.90 (9 TP, 1 FN); 94.1% found real-time detection useful; 88.2% prefer it to post-hoc detection and would use it; only 35.3% rated installation easy. The page shows the installation figure on purpose.

## Decisions taken
- **Audience:** Java developers and students first; researchers second. Install is the main action, research is the proof.
- **Direction:** dark, warm ground with orange as the linter warning; the wavy underline is the signature. Chosen against the references the author liked (ESLint for directness, Biome for well-separated information, Taste Skill for real product evidence). Not chosen: the cream-and-orange first draft.
- **Install safety:** the page follows the README (download the installer, read it, then run it) and does not show `curl | python3`.
- **Honesty:** known limitations have their own section and appear again in the affected smell panels (for example Ignored Test detects `@Ignore` but not `@Disabled`).
- **Hero editor is HTML, not a screenshot.** It is labeled "example". The author decided not to replace it with real captures.
- **Author naming:** the site uses "Rafael Rocha" everywhere (author's decision). The 2026 PDF is hosted exactly as submitted.
- **CTIC 2026:** shown as accepted, with an honorable mention (confirmed by the author).
- **Not on the site, by design:** sponsors, logos, download counts, testimonials beyond the paper's quote.

## How it was checked
Reviewed with a design critique (about 23/40 on the first draft, which led to the rebuild), then the new build was checked at 1440 and 390 px, in both themes: no horizontal overflow, text contrast at or above 4.5:1 in the dark theme (and in the light theme after darkening the orange), keyboard-operable tabs, working copy buttons, no console errors, all internal links valid. Two bugs found and fixed along the way: a long command overflowing its column, and a label attribute on `<body>` that was mistaken for a copy button.

## Final review
An independent finish review (screenshots at 1440 and 390 px, taken in a real browser with reduced motion) returned six material fixes, all applied and re-scored as resolved: no orange kicker above card titles; the 17 cryptic recall chips replaced by plain text; code snippets no longer clipped on phones; all 17 smells visible on phones; a sourced closing line instead of an install-time claim; one consistent spelling of the advisor's name. Not covered by that review: the Portuguese page and the light theme were checked only by measurement (contrast), not by eye.

## Known gaps / ideas
- The social image `docs/assets/og.png` was drawn with system fonts, so it does not use the site's typefaces.
- Not done: a real-screenshots section (decided against), a full accessibility audit with a screen reader.
- The detector flags three "cramped padding" warnings on full-width sections; they are false positives (the padding lives on the elements).
