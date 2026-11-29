# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Stack

Static HTML, CSS and vanilla JS, no build step, deployed on GitHub Pages from the `viRafael/arieslinter` repository (`docs/` folder). Bilingual: English and Brazilian Portuguese.

## Users

Primary: Java developers and computing students who write JUnit tests and want to stop shipping test smells. They arrive from a link (the SBES / CBSoft talk, the GitHub repo) and decide in seconds whether the tool is for them, then install it.
Secondary (confirmed as lower priority): researchers and reviewers who want the papers, the dataset and the evaluation numbers.

## Product Purpose

AriesLinter detects 17 types of test smells in Java test code in real time, inside the editor, as the developer types. It is built on Checkstyle, so it needs no changes to production code and runs in any editor or CI that can run Checkstyle with third-party modules. It exists to move test smell detection from reactive (after the code is written) to preventive (while it is written).

## Positioning

Existing detectors (tsDetect, JNose, RAIDE) analyze test code after it is written, from a command line or a separate step. AriesLinter reports smells while the test is being written, through the Checkstyle integration already present in VS Code and IntelliJ, with 17 smell types.

## Operating Context

Developers use it inside VS Code (and forks: Insiders, VSCodium, Cursor, Windsurf, Antigravity), IntelliJ IDEA, or the Checkstyle command line in CI. Installation is a Python 3.8+ script (`install.py`) that downloads SHA-256-pinned JARs, writes `checkstyle.xml` and configures the IDE; it needs Java 11+. README recommends downloading the script, reading it, then running it. Checkstyle 10.23.1 is pinned.

## Capabilities and Constraints

- 17 smells: Assertion Roulette, Conditional Test Logic, Constructor Initialization, Duplicate Assert, Empty Test, Exception Handling, General Fixture, Ignored Test, Magic Number, Mystery Guest, Redundant Assertion, Redundant Print, Resource Optimism, Sensitive Equality, Sleepy Test, Unknown Test, Verbose Test.
- Each report gives class, method and line plus a descriptive message.
- Known limitations (from the README, must be stated, not hidden): tests are recognised by simple annotation name (`@Test`); JUnit 3 and TestNG are not recognised; Ignored Test detects only JUnit 4 `@Ignore`, not JUnit 5 `@Disabled`; Verbose Test uses a fixed 30-line threshold; several checks have known false positives (Magic Number flags 0/1, Mystery Guest flags `@TempDir`, Assertion Roulette counts non-literal messages as missing).
- The SBES 2025 tool paper describes an earlier version with fewer smells; the current tool has 17.
- MIT license. Repository: https://github.com/viRafael/arieslinter

## Brand Commitments

Name: AriesLinter. Lab: AriesLab, Instituto de Computação, Universidade Federal da Bahia (UFBA). Work done under a PIBIC/CNPq scholarship. Plain, honest academic voice: state numbers as measured, never inflate. The author is Rafael Rocha (sole developer of the tool); advisors Tássio Virgínio and Ivan Machado.

## Evidence on Hand

- SBES 2025 Tools Track paper (Recife, pp. 990-995): "AriesLinter: Sniffing Test Smells Before They Happen". Official record (sol.sbc.org.br) lists six authors in order: Rafael Rocha, Eronildo Junior, Tássio Virgínio, Larissa Rocha, Carla Bezerra, Ivan Machado. DOI https://doi.org/10.5753/sbes.2025.11576, PDF https://sol.sbc.org.br/index.php/sbes/article/view/37089/36874. The 2025 paper is listed exactly as the official record prints it ("Rafael Rocha", also in its BibTeX); the site uses "Rafael Rocha" everywhere (author's decision); the hosted 2026 PDF is kept exactly as submitted. The paper has six authors, but the tool itself is developed by one person, Rafael Rocha.
- SBES CTIC 2026 (CBSoft 2026, 8-11 Sept 2026, São Paulo) paper, accepted and awarded an honorable mention (confirmed by the author): "From Reactive to Preventive: Real-Time Test Smell Avoidance with Linting", Vieira, Virgínio, Machado. PDF hosted on the site at `docs/assets/papers/from-reactive-to-preventive-ctic-2026.pdf`.
- Replication package and dataset: https://zenodo.org/records/20945473 ; demo video: https://doi.org/10.5281/zenodo.15484942
- Detection study: 10 Apache Software Foundation projects, curated oracle of 335 test methods, inspected by three researchers (JNose used only to find candidates). Precision 1.00 on all 17 smells; recall and F1 perfect on 16 of 17; Mystery Guest recall 0.90 (9 TP, 1 FN, 0 FP), F1 0.95.
- Developer study: 17 UFBA participants (7 undergraduate, 7 master's, 3 PhD), convenience sample. 94.1% found real-time detection useful or very useful; 76.5% definitely yes it improves test development; 70.6% definitely yes it encourages refactoring while writing; 88.2% prefer real-time over post-hoc; 88.2% would use it, 11.8% might. Installation: 5.9% very easy, 29.4% easy, 47.1% neutral, rest difficult.
- Three participant quotes in the paper (usable with attribution as anonymous participants).
- Absent, never to be fabricated: real screenshots of the tool in an editor (the author will supply them later; reserve space), logos of companies, sponsors, download counts, stars-based social proof, testimonials beyond the paper's.

## Product Principles

1. Say what was measured, and its limits, in the same place. Limitations and the Mystery Guest miss are shown, not buried.
2. Show the tool doing its job (smells flagged in a test file) before explaining it.
3. Installation is the main action and must be safe and reproducible: read-the-script-first, pinned checksums, real commands, copyable.
4. Research evidence is proof, linked to the real artifacts (paper, dataset, video).
5. English and Portuguese are equal; neither is a translation afterthought.

## Accessibility & Inclusion

Readable on phones (many visitors arrive from a conference link), keyboard operable, visible focus, text contrast at least WCAG AA, motion respects `prefers-reduced-motion`. Brazilian Portuguese and English both fully supported.
