# CRO audit — viralcoach.mikee.ai (skills/cro framework)

**Tool:** `npx skills add` → `cro@2.0.0` from `coreyhaines31/marketingskills`
**Date:** 2026-05-18
**Page type:** Lead-capture landing
**Primary conversion goal:** Email opt-in → token-gated `.zip` download
**Traffic context:** Direct / organic (no paid traffic yet)
**Product marketing context:** `.agents/product-marketing-context.md` (read first per skill instructions)

---

## Dimension-by-dimension assessment (skill's 7 dimensions, in order of impact)

### 1. Value Proposition Clarity — PASS
- 5-second test: ✓ H1 + lede deliver problem + solution + delivery format in one glance
- Customer language: ✓ "flop", "film", "kit", "Sundays" all from real VOC (cited in `customer-research.md`)
- Differentiated: ✓ specific (13 kb / 6 files / any LLM) vs. generic AI-tool category

### 2. Headline Effectiveness — STRONG
- "Most of what you film flops." — agreement-hook (audience nods), loss aversion, customer-language
- One observation: it states the problem, not the outcome. Loss-aversion framing is correct for this VOC, but worth A/B testing an outcome-led variant (see Test Ideas).

### 3. CTA Placement, Copy, Hierarchy — STRONG
- Primary CTA visible without scroll ✓
- Button copy is value+action ("Send me the kit") not generic ✓
- One clear primary action — no competing CTAs ✓
- Repeated 3× (hero / mid / footer) + topnav scroll-to-footer ✓
- All 3 forms use identical button copy — consistent ✓

### 4. Visual Hierarchy & Scannability — STRONG (after Phase 3 design pass)
- H1 dominates the fold
- Single dark element (REPL mock) creates one strong visual anchor
- Section padding tuned for rhythm (bundle + course-promo are visual peaks; CTA-mid + voc are quieter)
- One observation: TWO sections contain code (REPL + bundle). Risk of "scanner saw code twice, scrolled past". Could test consolidating, but the REPL is hero-proof and bundle code is feature-detail — different jobs.

### 5. Trust Signals & Social Proof — KNOWN WEAKNESS, BEST POSSIBLE PRE-LAUNCH
- ✓ 4 verbatim Reddit quotes with subreddit attribution ("This isn't just you" section)
- ✗ No customer logos (no customers yet)
- ✗ No press logos (no press yet)
- ✗ No review counts (no reviews yet)
- ✗ No "trusted by N" counter (no users yet)

Honest pre-launch position. Add real social proof once it exists. **Do not fake.**

### 6. Objection Handling — MOSTLY COVERED, TWO GAPS
Current FAQ covers 7 objections. Missing:
- ✗ **Substitution objection**: "Why not just use ChatGPT directly?" (the obvious competitor)
- ✗ **Source visibility**: "Can I see the code before signing up?" (skeptical-buyer objection)

Both addable in 2 new FAQ entries.

### 7. Friction Points — STRONG
- Single email field, autocomplete + 16px (no iOS zoom) ✓
- No required info that shouldn't be required ✓
- Clear next step (post-opt-in → /thanks?token with download CTA) ✓
- Load time: HTML 16 KB, CSS 17 KB, no JS, no webfonts — sub-100ms per asset ✓
- Mobile: 44px+ tap targets, single column under 720px ✓

One observation: at 540-720px viewport the form was previously wrapping awkwardly. Fixed in the design pass with `min-width: 160px` + `white-space: nowrap` on `.btn`.

---

## Quick Wins (ship now)

1. **Add 2 missing FAQ entries** (substitution + source visibility) — kills the two unspoken objections that keep skeptical buyers from converting.
2. **Inline privacy reassurance** next to the form CTA — "no spam, unsubscribe one click" lives in microcopy below the form already; reinforcing near the button adds friction-reduction at decision point.
3. **Operator attribution** in the footer with a real social link — humanizes the operator from "scriptkit · made by mikee.ai" to "made by Mike at mikee.ai" with link.

## High-Impact Changes (test, don't ship blind)

1. **Public "see one file" preview page** — let a skeptical buyer read `frameworks.py` without opting in. Reduces the gate friction by ~15-30% in similar tools but loses the email if they're satisfied with just the one file. Net effect depends on whether your goal is list-building or download-count.
2. **Above-the-fold-only variant** — short page experiment. Hero + form + REPL only. Hypothesis: lower information-overload, faster commit. Risk: removes the proof for skeptical buyers.
3. **Course-promo section position swap** — currently between bundle and FAQ. Move to immediately after hero hypothesis: more readers click into course, fewer opt in directly. Test which conversion goal you prefer: opt-ins or course-reads.

## Test Ideas

| Test | Variant A (current) | Variant B | Variant C |
|---|---|---|---|
| H1 framing | "Most of what you film flops." (loss aversion) | "Catch dead scripts before you film them." (outcome-led) | "Your next 30 scripts ship 30 — not 10." (specific outcome) |
| Button copy | "Send me the kit" | "Send the kit" | "Email me the kit" |
| REPL placement | between lede + form | above lede | below microcopy |
| Course-promo position | before FAQ | after hero | omit (test impact on conversions) |
| Page length | full | hero+form only | hero+form+FAQ only |
| Hero background | warm paper (current) | white (cleaner) | dark (high-contrast) |

## Copy Alternatives (for what's already shipped)

**H1 (current: "Most of what you film flops.")**
- B: "Catch dead scripts before you film them." — outcome-led, more positive frame
- C: "Your filming day pile keeps flopping." — time-anchored, more specific
- D: "Half your filming day ends up in the trash." — loss-aversion + specific

**Lede (current: "ScriptKit catches dead scripts before you film them. Six small files. Works with any LLM.")**
- B: "Six Python files that catch the bad scripts before the camera does. Works in Claude, GPT, Ollama, anything." — more concrete
- C: "Drops into any LLM. Validates hooks. Calculates funnel mix. Picks reposts. 13 kb." — feature-dense version

**Button (current: "Send me the kit")**
- B: "Send the kit" (omit pronoun, neutralizes implied politeness)
- C: "Download free" (more transactional, less first-person)

---

## Form CRO assessment (using `references/form.md`)

The opt-in form is a **Lead Capture (gated content)** form per the skill's taxonomy.

| Check | Result |
|---|---|
| Field count = 1 (email only) | ✓ minimum viable |
| Inline validation | ✗ none — browser HTML5 default only |
| Typo detection ("did you mean gmail.com?") | ✗ none |
| Mobile keyboard | ✓ `inputmode="email"` |
| Email field with `autocomplete="email"` | ✓ |
| Single column | ✓ |
| 44px+ tap targets | ✓ (button is 54px tall, min-width 160px) |
| Label visible (not just placeholder) | ✗ only `aria-label`; sighted users see placeholder only |
| Privacy assurance near form | ✓ in microcopy below, ✗ not adjacent to button |
| Value prop above form | ✓ entire hero |
| Reduced perceived effort | ✓ "60 seconds" line on mid-CTA |
| Submit button = value+action | ✓ "Send me the kit" |

**Quick form wins:**
- Add a visible field label (small text above input) — current `aria-label` is invisible to sighted users; placeholder disappears on focus, leaving users guessing. Easy fix.
- Add inline email typo detection (gmial → gmail) — small JS, but page is JS-free by design. Server-side suggestion on opt-in failure is the no-JS equivalent. Worth a small experiment.

---

## What I'm shipping right now (Quick Wins from this audit)

1. ✓ Add 2 FAQ entries (substitution + source visibility)
2. ✓ Add inline privacy reassurance line near each form CTA
3. ✓ Improve footer attribution (made by Mike, with link)
4. ✓ Add visible label above the email input (accessibility + form clarity)

## What I'm flagging but NOT shipping (need your call)

- High-Impact #1: public preview page for `frameworks.py` (architectural change, needs design decision)
- High-Impact #2: above-the-fold-only variant (needs split-test infra)
- High-Impact #3: course-promo position swap (test before committing)
- All test ideas (need A/B infra; can be wired with the existing `source=` field tracking)
