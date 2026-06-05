# product-marketing-context.md
_Source-of-truth for every copy/design decision downstream. Stable across rewrites._

## Product, one sentence
ScriptKit is a free toolkit that catches dead-on-arrival short-form scripts **before** the camera turns on — six standalone Python files + LLM prompts that validate hooks, calculate funnel mix, score reposts, and template CTAs. Drops into any LLM (Claude/GPT/Ollama/Gemini/Qwen) in under ten minutes.

## What it concretely is
- **A `.zip` lead magnet, 13KB, 8 files.** No SaaS, no install, no signup beyond email.
- **MIT-licensed.** Fork it, embed it, ship it.
- **LLM-agnostic.** Two of the files are pure Markdown system prompts that work in any model.
- **Standalone code.** Three Python modules, zero PyPI dependencies, drop into any project's `tools/` dir.

## What it does for the buyer (jobs-to-be-done)
| Job | What ScriptKit does |
|---|---|
| "Don't let me film a script that'll flop" | `is_anti_hook("...")` returns the reason. Drop-in validator. |
| "Tell me what mix to post this week" | `mix_for(revenue, business_type)` → exact TOF/MOF/BOF ratios. |
| "Surface my best old content for repost" | `score(post)` + `is_eligible(post)` rank by save-rate × share-rate, not vanity views. |
| "Give me a script writer that doesn't sound like ChatGPT" | `script_prompt.md` paste into any LLM, get strict-JSON output, anti-hook-aware. |
| "Don't let me write a cringy CTA" | `cta_templates.json` keyed by funnel stage. |

## Primary conversion goal
Email opt-in → token-gated download. No paid tier. No upsell at download time.

## Backend funnel (where the email goes)
1. Single opt-in form (email only).
2. Immediate `/thanks?token=...` page with download CTA + download email sent.
3. 5-day welcome sequence, one email per day, each focused on wiring one file into a real workflow.
4. After day 5: nothing. Replies get human replies from Mike.

## ICP (locked from input)
**Solopreneurs using AI for content (25-45)**
- Already posting short-form (Reels / TikTok / Shorts) — has account history, sometimes multiple platforms.
- Side income or personal brand goal — not a hobbyist, not a Fortune 500 marketer.
- Comfortable with AI tools (uses ChatGPT/Claude/Ollama for actual work).
- Can read Python OR is willing to paste files into Claude and ask "explain".
- Watching 70%+ of own videos die under 1k views despite effort.
- Has tried at least one "AI script writer" SaaS and was disappointed.

## Brand voice
Cloned from `~/projects/instagram-dm-bot/bot.py` `SYSTEM_PROMPT`. Rules:
- Casual, direct, mildly contrarian. Anti-marketing-bro.
- Short sentences. Fragments OK.
- Lowercase sometimes. Mixed register.
- `lol / tbh / fr / ngl / lowkey` allowed but sparingly. **Max one per section.**
- No emojis on the landing page (different surface than DM).
- "You" not "users". "I/Mike" not "we/the team".
- Loss-aversion framing > gain-aspiration framing.
- Concrete numbers > superlatives. ("13KB" not "lightweight". "10 minutes" not "fast install".)

## Anti-patterns (none of these on the page)
- "Powerful platform" / "seamless experience" / "game-changing"
- Gradient buttons, stock 3D illustrations, hero parallax
- "Trusted by [logo soup]" when there's no real logo soup
- Countdown timers, fake scarcity, fake "5 people viewing now"
- Multi-step forms (just email, one field)
- Testimonial sliders, especially auto-rotating
- "As featured in" without real features
- Multi-CTA — primary action is opt-in, period
- "Click here", "Submit", "Learn more" — all dead CTAs
- "AI-powered" as a feature claim (the user assumes it)

## Differentiation (what makes ScriptKit not a generic AI-script-tool)
1. **Code, not a SaaS.** Buyer keeps it forever, embeds in their own agent, no vendor risk.
2. **Catches anti-patterns, doesn't just generate.** Most AI script tools produce; ScriptKit validates + produces.
3. **Math-grounded, not vibes.** Funnel mix and repost scoring are deterministic functions, not LLM guesswork.
4. **LLM-portable.** Same prompts work in every model. No lock-in to a specific provider.
5. **Free + MIT.** No competitor with an actually-free tier is this complete.

## Constraints the page must honor
- Loads under 1 second on cold cache (system fonts, no JS, no third-party).
- WCAG AA color contrast minimum.
- Single email field, no honeypot visible.
- One CTA, repeated 3x with `source` tracking.
- Mobile-first; tap targets ≥44px.
- Privacy + unsubscribe linked from every CTA.

## Page goals (verifiable)
- 5-second test: stranger reading hero knows (1) what it is, (2) who it's for, (3) what they get
- Conversion floor target: ≥8% visitor → email (industry benchmark for free dev tools)
- Zero references to Daniel Iles / Viral Coach / Masterclass / lesson numbers (verified clean)
- No phrase in the top-50 generic SaaS copy ("powerful", "seamless", "transform", "unlock", "leverage", "innovative", "next-generation", "revolutionary", "cutting-edge", "robust")
