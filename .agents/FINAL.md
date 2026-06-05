# FINAL — viralcoach.mikee.ai rewrite, full 4-phase chain

**Date:** 2026-05-17
**Status:** Live at https://viralcoach.mikee.ai

## Deliverables

| Artifact | Path | Status |
|---|---|---|
| Product marketing context | `.agents/product-marketing-context.md` | Locked |
| Customer research (VOC) | `.agents/customer-research.md` | Locked — 6 verbatim Reddit quotes cited |
| Copy draft v1 + lever annotation | `.agents/copy-draft-v1.md` | Locked |
| Design spec | `.agents/design-spec.md` | Locked (sans-H1 override applied) |
| Live HTML | `app/static/index.html` | Deployed |
| Live CSS | `app/static/styles.css` | Deployed |
| OG image | `app/static/og-image.svg` | Deployed |

## One-paragraph rationale (template requirement)

**Levers that ran where, VOC quotes that seeded which sections.**

The hero leads with **loss aversion + specificity** — "Most of what you film flops" mirrors the audience's own word ("flop") instead of marketing language, seeded by the r/ContentCreation quote about Sunday-morning panic attacks. The new section 2 is **social proof via citation** — since ScriptKit has zero real customers, we use four verbatim Reddit creator quotes (subreddit-attributed, cited via PainOnSocial aggregator) as the only honest form of pre-launch social proof available. Section 3 ("What changes this week") runs **anchoring + framing** in present tense ("your hook earns the watch", not "your hook will earn") with concrete time-anchored claims, seeded by the multi-source paraphrase about hitting publish and waiting in vain. Section 4 (before/after) anchors via strike-through styling of the old reality. Section 6 ("Built for one specific person") runs **self-categorization + commitment** — listing who should skip raises perceived selection for those who shouldn't, seeded by the cooking-creator burnout quote. Section 7 ("What's actually in the zip") is the **counter-objection peak** — destroying the "AI tools all suck" objection by showing concrete function signatures (`mix_for(75_000, "coaching")`, `is_anti_hook("...")`) with real return values in dark code mocks. The hero's inline REPL demo IS the proof — a dark element on an otherwise warm-paper page that doubles as both the killer demo AND the page's visual exclamation point. Three CTAs (`source=hero|mid|footer`) are identical sentence-case command copy with the same low-friction email-only ask — Cialdini commitment via tiny-ask. Zero generic-SaaS phrases (`powerful`, `seamless`, `transform`, `leverage`, `unlock`, `robust`), zero anti-hook patterns (verified by running the live page's H1+all H2s through `is_anti_hook()` — every headline passes the validator the page sells).

## Verifiable final checks (from template)

| Check | Result |
|---|---|
| Hero passes 5-second test (value clear, audience clear, action clear) | ✓ — eyebrow + H1 + lede + CTA visible above fold; tells you what it is, who it's for, what you get |
| Every section has a job; cut anything that doesn't | ✓ — 9 sections, each named lever + named outcome |
| One primary CTA, repeated; no competing actions | ✓ — `Send me ScriptKit (free)` × 3 contact points, no other outbound links |
| No generic phrases | ✓ — grep clean: 0 hits for powerful/seamless/transform/leverage/unlock/robust/innovative/revolutionary/cutting-edge |
| Page does not look like a Tailwind template | ✓ — editorial-scale sans H1 (clamp 44-92px, 900 weight, -0.025em), one dark REPL mock on warm paper, Reddit-quote block with accent left-border + monospace attribution, code-forward "what's in the zip" section |
| Smart typography (smart quotes, em-dashes, tabular nums, OpenType) | ✓ — all `'/"` rendered via entities, all `--` → `—`, all `...` → `…`, OpenType kern/liga/calt globally, tabular-nums on the table, text-wrap balance/pretty on heads + body |
| Zero references to Daniel / Viral Coach / lesson N / Masterclass / R.I.C.K. / D.A.R.T. | ✓ — grep clean on live HTML AND inside bundle (8 files, 0 hits across all) |
| Performance budget | ✓ — HTML 14KB, CSS 14KB, OG 1.5KB, zero webfonts, zero JS, all served in < 100ms each |
| End-to-end opt-in → token → download still works | ✓ — `200 application/zip 13345 bytes` |

## Production state

- URL: https://viralcoach.mikee.ai
- Container: `viralcoach-mikee-ai`, healthy
- Port: 127.0.0.1:8011 → :8088 inside container
- Tunnel: spark ingress rule #20
- Static files mounted as volumes — copy/CSS edits go live on save, no rebuild needed
- `MAILER=console` — emails write to docker logs only; flip to `MAILER=resend` once RESEND_API_KEY is set

## What to A/B test next (if you want to optimize further)

1. **H1 variant:** "Most of what you film flops." vs. "Your filming day pile keeps flopping." — second uses two VOC phrases ("filming day", "flopping") instead of one. Test via `source` field if you set up split routing.
2. **CTA copy:** "Send me ScriptKit (free)" vs. "Get the .zip" — second is more concrete/literal.
3. **REPL mock placement:** below CTA (current) vs. above CTA. Current order asks for commitment before showing proof — unusual; could test inverse.
4. **Quote-section length:** 4 quotes (current) vs. 2 (above-fold-only). 4 risks visual fatigue but builds stronger "this isn't just you" weight.
5. **FAQ visibility:** all-collapsed (current) vs. first-2-open. First-2-open answers the "what's the catch" objection without a click.
