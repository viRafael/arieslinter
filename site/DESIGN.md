---
name: AriesLinter
description: A warm-dark developer-tool site where the orange wavy underline of a linter warning is the one signature.
colors:
  ink: "#140e0a"
  ink-raised: "#1b130e"
  ink-lifted: "#251a13"
  code-well: "#100b08"
  rule: "#37281d"
  rule-strong: "#4d3a29"
  paper-text: "#f7eee4"
  paper-muted: "#c4b5a6"
  paper-faint: "#a19283"
  warning-orange: "#ff7a1f"
  warning-ink: "#1b0d03"
  fixed-green: "#8ed195"
  light-ground: "#fbf6ef"
  light-raised: "#f3eadf"
  light-text: "#26180d"
  light-warning: "#a9370a"
typography:
  display:
    fontFamily: "Bricolage Grotesque, Hanken Grotesk, system-ui, sans-serif"
    fontSize: "clamp(2.7rem, 5.6vw, 5.1rem)"
    fontWeight: 800
    lineHeight: 1.02
    letterSpacing: "-0.04em"
  headline:
    fontFamily: "Bricolage Grotesque, Hanken Grotesk, system-ui, sans-serif"
    fontSize: "clamp(2rem, 4.2vw, 3.25rem)"
    fontWeight: 700
    lineHeight: 1.06
    letterSpacing: "-0.03em"
  title:
    fontFamily: "Bricolage Grotesque, Hanken Grotesk, system-ui, sans-serif"
    fontSize: "1.2rem"
    fontWeight: 700
    lineHeight: 1.25
    letterSpacing: "-0.01em"
  body:
    fontFamily: "Hanken Grotesk, system-ui, -apple-system, Segoe UI, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.65
  label:
    fontFamily: "Hanken Grotesk, system-ui, sans-serif"
    fontSize: "0.85rem"
    fontWeight: 600
    lineHeight: 1.4
  code:
    fontFamily: "JetBrains Mono, ui-monospace, Menlo, Consolas, monospace"
    fontSize: "0.86rem"
    fontWeight: 400
    lineHeight: 1.65
rounded:
  sm: "8px"
  md: "12px"
  lg: "16px"
  xl: "20px"
  pill: "999px"
spacing:
  gutter: "clamp(20px, 4vw, 40px)"
  section: "clamp(72px, 10vw, 128px)"
  stack: "24px"
  tight: "8px"
components:
  button-primary:
    backgroundColor: "{colors.warning-orange}"
    textColor: "{colors.warning-ink}"
    rounded: "{rounded.md}"
    padding: "0 22px"
    height: "50px"
  button-primary-hover:
    backgroundColor: "{colors.warning-orange}"
  button-ghost:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper-text}"
    rounded: "{rounded.md}"
    padding: "0 22px"
    height: "50px"
  nav-bar:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper-muted}"
    rounded: "{rounded.pill}"
    padding: "7px 8px 7px 16px"
  smell-card:
    backgroundColor: "{colors.ink-raised}"
    textColor: "{colors.paper-muted}"
    rounded: "{rounded.xl}"
    padding: "36px"
  code-block:
    backgroundColor: "{colors.code-well}"
    textColor: "{colors.paper-text}"
    typography: "{typography.code}"
    rounded: "{rounded.md}"
    padding: "15px 16px"
  chip:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.paper-text}"
    rounded: "{rounded.pill}"
    padding: "6px 13px"
---

# Design System: AriesLinter

## Overview

**Creative North Star: "The Warning Squiggle"**

The whole system is built around one gesture every developer already reads at a glance: the wavy underline an editor draws under a line it dislikes. That squiggle, in orange, is the brand mark, the emphasis device in the headline, and the proof in the hero editor. Everything else stays quiet so the squiggle can speak: a warm near-black ground, cream text, one accent, no gradients.

The surface is dense but calm. It reads like a good editor theme turned into a page: raised dark panels for code, hairline rules between regions, generous vertical air between sections. Authority comes from showing the tool doing its job (real messages, real code) and from stating measured limits next to measured results, not from decoration.

It rejects the default AI-SaaS dress: cream-and-terracotta landing pages, neon-on-black glow, gradient headlines, icon-in-a-card feature grids. Orange is a warning color here, not a mood.

**Key Characteristics:**
- Warm dark ground (brown-tinted, never blue-navy), orange used as signal, green only for "fixed".
- One signature: the wavy underline (`text-decoration: underline wavy`), thickness .075em, offset .16em.
- Real product evidence over illustration: actual smell messages, actual code, actual numbers.
- Honest by layout: limitations and the weakest result (installation) get the same typographic weight as strengths.
- Dark by default with a full light theme, same structure, darker orange for contrast.

## Colors

Restrained palette: tinted neutrals plus one saturated accent, with the accent also owning one full-bleed band (the closing call to action).

### Primary
- **Warning Orange** (#ff7a1f): the linter warning. Primary buttons, the squiggle, active tab text, the Mystery Guest recall badge, the survey bars, and the closing band's ground. In the light theme it deepens to **Burnt Warning** (#a9370a) to keep 4.5:1 on cream.

### Secondary
- **Fixed Green** (#8ed195): used only for "after" and "passes": the cleaner code label dot, recall 1.00 chips. Never decorative.

### Neutral
- **Ink** (#140e0a): page ground.
- **Raised Ink** (#1b130e) and **Lifted Ink** (#251a13): panels, cards, progress tracks.
- **Code Well** (#100b08): recessed code surfaces and the editor mock.
- **Rule** (#37281d) and **Strong Rule** (#4d3a29): hairlines and control borders.
- **Paper Text** (#f7eee4), **Paper Muted** (#c4b5a6), **Paper Faint** (#a19283): primary, secondary and tertiary text; all measured at 4.5:1 or better on every ground they sit on.
- Light theme: **Light Ground** (#fbf6ef), **Light Raised** (#f3eadf), **Light Text** (#26180d).

### Named Rules
**The One Warning Rule.** Orange means "a smell" or "do this next". It never decorates. If a second use has no meaning in a linter, it does not get orange.
**The Green Means Fixed Rule.** Green appears only on the corrected side of a before/after or a passing result.
**The Warm Neutrals Rule.** Every neutral carries the brown hue of the ground. No cool greys, no pure black or white.

## Typography

**Display Font:** Bricolage Grotesque (with Hanken Grotesk, system-ui)
**Body Font:** Hanken Grotesk (with system-ui, Segoe UI)
**Label/Mono Font:** JetBrains Mono, for code and file names only

**Character:** a chunky, slightly eccentric grotesque for headings paired with a clear, friendly text face. The mono face is reserved for real code, never used as "technical" costume.

### Hierarchy
- **Display** (800, clamp 2.7 to 5.1rem, 1.02, -0.04em): the hero headline and the closing call to action only.
- **Headline** (700, clamp 2 to 3.25rem, 1.06, -0.03em): section titles, balanced wrapping.
- **Title** (700, 1.2rem, 1.25): card and step titles; smell names scale up to 2rem.
- **Body** (400, 1.0625rem, 1.65): paragraphs; lede paragraphs run 1.1 to 1.2rem in Paper Muted, max about 34 to 46rem.
- **Label** (600, .85rem; group labels .78rem uppercase +.06em): tab group names and figure labels.
- **Code** (400, .84 to .86rem, 1.65 to 1.7): all code blocks; the editor mock runs 14px/1.75.

### Named Rules
**The Mono Is For Code Rule.** JetBrains Mono appears only where the text is code, a file name, or a measured value inside code.
**The Balanced Headline Rule.** Headings use `text-wrap: balance`; no orphaned last words.

## Layout

A single 1200px column with a fluid gutter (20 to 40px). Sections breathe with 72 to 128px of vertical padding and are separated by a hairline or a raised-ink band, never by decoration.

The hero is a two-column split (copy, then the live editor) that fills the first screen; below it each section holds one idea: a two-column explainer, a catalog with a sticky rail and a detail panel, an install guide beside a side column, and two result columns. Under 1020px everything collapses to one column (`minmax(0,1fr)` so code never forces width); the smell rail becomes a horizontal scroll strip; under 760px the nav becomes a menu button and buttons go full width. Tap targets are 44px or taller.

### Spacing rhythm
Section padding `clamp(72px,10vw,128px)`; card padding `clamp(22px,3vw,36px)`; stack gaps 14, 16, 24px; more space above a heading than below it.

## Elevation & Depth

Flat and tonal. Depth comes from stepping the ground (Ink, Raised Ink, Code Well) and hairline borders, not from shadows. The single exception is the hero editor window, which carries a soft deep drop (`0 30px 70px -28px rgba(0,0,0,.65)`) plus a faint top highlight so it reads as a floating app window. Linked paper cards lift 2px on hover.

### Named Rules
**The Flat-By-Default Rule.** Cards are flat at rest. Only the editor mock has a shadow, and only as the "this is a window" cue.

## Shapes

Generously rounded but not bubbly: 12px for buttons and code blocks, 16px for the editor window, 20px for cards and papers, a full pill for the nav bar, chips, tabs and language badges. Borders are 1px hairlines in Rule or Strong Rule. The dashed orange border on the Mystery Guest chip is the one deliberate "imperfect" outline: it marks the single non-perfect measurement.

## Components

### Buttons
- **Shape:** 12px radius, 50px tall (mobile: full width).
- **Primary:** Warning Orange fill with Warning Ink text, `0 22px` padding; hover lifts 1px and brightens, press sinks 1px.
- **Ghost:** transparent with a Strong Rule border; hover fills Lifted Ink.
- **On the orange band:** inverted. The dark button uses Warning Ink fill and orange text; the outline variant uses a Warning Ink border.

### Chips and tabs
- **Style:** pill, 1px Strong Rule border for editor names; a selected tab gets a tinted Warning Orange fill (15% alpha) with orange text.
- **Recall chips:** green tint for 1.00, dashed orange tint for 0.90.

### Cards / Containers
- **Corner Style:** 20px. **Background:** Raised Ink. **Border:** 1px Rule. **Padding:** 22 to 36px.
- Smell panels contain a before/after pair of Code Well blocks, each labeled with a coloured dot (orange "with the smell", green "without").

### Code blocks
Code Well background, 1px Rule border, 12px radius, syntax in warm hues (keywords orange, types sand, strings sage, numbers sky). Commands wrap instead of scrolling; a pill Copy button sits top right and reads "Copied" in green for 1.8s.

### Navigation
A floating pill, sticky 12px from the top, 86% ink with a light blur. Links are Paper Muted, brighten on hover, and the current section gets a tinted pill. Language switch and theme toggle sit at the right; under 760px a menu button opens a rounded panel.

### Signature component: the hero editor
A fixed-dark editor window (tab, code gutter, problems panel) that types a Java test and underlines each smell as it lands, listing the real messages beneath. It is labeled "example", honest about being a demonstration, and finishes in its complete state for reduced-motion users.

## Do's and Don'ts

### Do:
- **Do** use the wavy underline (Warning Orange, .075em) as the single emphasis device in headlines.
- **Do** show real smell messages and real code; mark demonstrations as "example".
- **Do** keep every text pair at 4.5:1 or better in both themes (the light theme's orange is #a9370a).
- **Do** state limitations and the weakest result (installation, Mystery Guest recall 0.90) at full weight.
- **Do** keep transitions short (about 150ms) with `cubic-bezier(.2,.7,.2,1)`; one hero entrance on load, nothing that moves on scroll.
- **Do** write both languages (EN and PT) as equals; the layout must survive the longer Portuguese strings.

### Don't:
- **Don't** use gradients, glow, glass as decoration, or gradient text.
- **Don't** add icon-in-a-card feature grids or hero-metric stat bands.
- **Don't** use cool greys or pure black and white; every neutral stays warm.
- **Don't** use orange for anything that is not a warning or a next action.
- **Don't** invent sponsors, logos, customers, testimonials or numbers; only the paper's and README's figures appear.
- **Don't** put a one-sided colored bar on a rounded card or use a kicker above headings.
