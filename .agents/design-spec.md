# design-spec.md
_Phase 3 output. Taste-driven-core + web-typography + creative-direction in one spec. Goal: this page does not look like a Tailwind template._

---

## 3a — Taste-driven core (design moves)

### The one signature move
A **massive editorial H1**, set in a serif display face with a tight negative-leading line break, that takes up ~30% of the hero's vertical. The kind of headline you'd see on the cover of a magazine, not on a SaaS landing. It signals "this is a piece of writing", not "this is a funnel page".

```
Most of what
you film flops.
```

— set at **clamp(48px, 8vw, 96px)**, line-height 0.95, letter-spacing -0.02em, serif.

Everything else on the page is sans-serif. The contrast between the editorial H1 and the workmanlike body sets the tone: this is opinionated writing, not stock SaaS copy.

### Section weight hierarchy (intentional, not equal)

Current page is a stack of equally-weighted sections — Tailwind template tell. Fix:

| Section | Visual weight | Why |
|---|---|---|
| Hero | **Heavy** | Editorial H1, paper background, lots of breathing room |
| Section 2: Reddit quotes | **Medium-heavy** | Quote block treatment, indented, attribution in monospace |
| Section 3: What changes | Medium | The promise grid (already works visually) |
| Section 4: Before/after | **Medium-heavy** | The table is the moment of clarity — give it air |
| Section 5: Mid CTA | Light | Brief, low-key |
| Section 6: Built for one specific person | Medium | Two-column split |
| Section 7: What's in the zip | **Medium-heavy** | Code samples become the visual centerpiece — this is the "show me the goods" moment |
| Section 8: FAQ | Light | Collapsed by default, low visual weight |
| Section 9: Footer CTA | Light | Final, brief |

Rhythm goal: visual heart-beat, not metronome. **The hero and section 7 are the two visual peaks** of the page. Everything else supports them.

### The one inline visual (no images needed)

Instead of stock hero illustration: **a small inline code mock** below the H1, showing the killer demo.

```
┌───────────────────────────────────────────────────────────┐
│  >>> from anti_hook import is_anti_hook                   │
│  >>> is_anti_hook("Stick around till the end of this!")   │
│  (True, 'delays the value; audience tunes out')           │
│                                                            │
│  >>> is_anti_hook("Apple keeps 87% of customers")          │
│  (False, None)                                             │
└───────────────────────────────────────────────────────────┘
```

Pure HTML + monospaced font + a thin border. No JS. ~50 lines of HTML/CSS. Shows the buyer EXACTLY what the tool does in 3 seconds, no abstraction.

Placement: directly under the hero CTA, above the eyebrow. It's the proof, not decoration.

### Color palette (refine current)

Current: `--ink: #0d0d10`, `--accent: #d63b1d`, `--paper: #ffffff`, `--paper-2: #f5f4f0`. Good bones.

Refinements:
- Add `--ink-display: #0a0a0c` (slightly darker for the H1 — extra contrast against the big size)
- Add `--quote-rule: #d63b1d` (the same accent, used as a 3px left-border on Reddit quote blocks — signature visual move)
- Add `--code-bg: #1a1a1d` (dark code mock in the hero — ONE dark element on a light page = striking)
- Add `--code-text: #e6e4dd` (warm white for code text)
- Add `--code-accent: #ffb340` (warm amber for code highlight — REPL prompt + return values)

Two-tone strategy: warm-paper everywhere except the hero code mock, which is dark+warm. The dark code mock becomes the page's visual exclamation point.

---

## 3b — Web typography spec

### Font stack (no webfonts, per Phase 1 perf constraint)

```css
/* Body — sans, system stack */
--font-sans: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto,
             "Helvetica Neue", Helvetica, Arial, sans-serif;

/* Display — serif, system stack with editorial fallbacks */
--font-display: ui-serif, "Iowan Old Style", "Apple Garamond",
                Baskerville, "Times New Roman", Georgia, serif;

/* Mono — system mono */
--font-mono: ui-monospace, "JetBrains Mono", SFMono-Regular,
             Menlo, Consolas, monospace;
```

`ui-serif` resolves to:
- macOS/iOS: New York
- Windows: Cambria
- Linux: DejaVu Serif / Times

All three are high-quality editorial faces. No download cost.

### Type scale (modular, 1.250 minor-third)

```
H1 display (hero)    clamp(48px, 8vw, 96px)   serif    0.95 line   -0.02em letter
H2 section heads     clamp(28px, 4vw, 40px)   serif    1.15 line   -0.015em letter
H3 card titles       18px                     sans     1.30 line   -0.005em letter
Body large (lede)    19px                     sans     1.55 line    0       letter
Body                 17px                     sans     1.55 line    0       letter
Small                14px                     sans     1.50 line    0       letter
Tiny                 12px                     sans     1.45 line   +0.02em letter (uppercase eyebrows)
Mono (code)          14.5px                   mono     1.55 line    0       letter
```

### OpenType features (where supported)

```css
:root {
  font-feature-settings:
    "kern" 1,    /* kerning */
    "liga" 1,    /* standard ligatures */
    "calt" 1;    /* contextual alternates */
}

/* Tabular numbers — for the Before/After table only */
.before-after td { font-variant-numeric: tabular-nums; }

/* Old-style figures — for the editorial H1 numbers (if any) */
.hero h1 { font-variant-numeric: oldstyle-nums; }

/* Small-caps eyebrow */
.eyebrow {
  font-variant-caps: small-caps;
  letter-spacing: 0.08em;
}
```

### Punctuation — smart quotes, em-dashes, real ellipses

Replace ALL straight quotes / hyphens with proper marks in the rendered HTML:
- `'` → `'` (apostrophe)
- `"…"` → `"…"` (double quotes)
- `--` → `—` (em-dash)
- `...` → `…` (ellipsis)
- Spaces around em-dashes: hair space (`&hairsp;`) on either side, not full space

Specifically the H1: `Most of what you film flops.` (no quotes, but the period stays).

### Widow + orphan prevention

- All section H2s use `text-wrap: balance` (good support in 2026)
- Body paragraphs use `text-wrap: pretty` (prevents lonely last-line words)
- Card titles: use `&nbsp;` to glue the last two words

```css
h2 { text-wrap: balance; }
p { text-wrap: pretty; }
```

---

## 3c — Creative direction (visuals)

### Decision: no stock illustrations, no AI hero art

Per Phase 1 anti-patterns: "no stock SaaS gradients", "page doesn't look like a Tailwind template". Stock 3D/illustration art (Notion-style blobs, Figma-style avatars, Spline 3D renders) IS the Tailwind-template look. Cutting them entirely.

### Assets we DO need

| Asset | Format | Where | What it shows |
|---|---|---|---|
| Hero inline code mock | HTML+CSS, not image | Under hero CTA | The `is_anti_hook(...)` demo |
| Favicon | SVG (current) | Browser tab | Single glyph: stylized `>` cursor or a wordmark "sk" |
| OG image | SVG → 1200×630 PNG | Twitter/FB shares | Wordmark + H1: "Most of what you film flops." Black ink on warm paper. No icons. |

### OG image spec

```
1200 × 630px, warm paper background (#f5f4f0)
Top-left: small wordmark "scriptkit" (16px monospace, muted)
Center: massive editorial H1 in serif:
   "Most of what
   you film flops."
   (88px, line-height 0.95, dark ink, left-aligned, centered as block)
Bottom-left: small URL "viralcoach.mikee.ai" (14px monospace, muted)
Bottom-right: small accent dot (12px, #d63b1d)

Aspect: feels like a magazine cover, not a sales page.
```

### What we don't add

- ❌ Hero illustration / 3D render / Lottie animation
- ❌ Customer-logo soup (we have no customers)
- ❌ "Featured in" press logos (we haven't been)
- ❌ Product screenshots in laptop/phone mockups
- ❌ Author headshot in hero (it goes in the footer if anywhere)

---

## SUCCESS CHECK (template requirement)

> _"page does not look like a Tailwind template. Layout has intentional hierarchy, not a stack of equal-weight sections."_

| Check | Status |
|---|---|
| One signature design move (editorial serif H1) | ✓ specified |
| Two visual peaks, not even rhythm (hero + section 7) | ✓ specified |
| Custom typography (serif/sans/mono pairing, OpenType, balance/pretty wrapping) | ✓ specified |
| Inline code mock instead of stock hero art | ✓ specified |
| No gradients, no 3D illustrations, no logo soup | ✓ confirmed |
| OG image spec (one asset, magazine-feel) | ✓ specified |
| Performance budget preserved (no webfonts added) | ✓ system stack only |
| Color palette refined (3 new tokens for depth without bloat) | ✓ specified |

**Counter-check:** if I dropped this page into a "spot the Tailwind template" game, the editorial H1 + dark inline code mock + Reddit quote treatment alone would disqualify it. The cumulative tell of section 2 (real Reddit voice) + section 7 (real function names) further breaks the SaaS-template gestalt.
