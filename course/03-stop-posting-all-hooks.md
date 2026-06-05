# Stop posting all hooks. Stop posting all asks.

Every short-form post sits in one of three buckets:

- **Top of funnel** — broad-appeal content. Earns views. Asks for nothing.
- **Middle of funnel** — niche-specific value. Builds trust. Asks for nothing direct.
- **Bottom of funnel** — direct ask. Converts. Asks for everything.

Most creators figure this out, then make the next mistake: they post all top-of-funnel and wonder why nothing converts. Or they post all bottom-of-funnel and wonder why nobody follows. Some post 50/50 and wonder why everyone unfollows after one offer post.

You don't need a 50/50 mix. You need the right ratio — and the right ratio is different for what you sell.

## What the mix should actually be

A coaching business with a warm audience: roughly 20% top of funnel, 64% middle, 16% bottom. Most of your job is building trust because trust is the bottleneck on coaching sales.

A product business: completely different. Around 25% top, 10% middle, 65% bottom — because you don't need much trust to buy a $30 product. Trust is the bottleneck on services and coaching, not on commodity goods.

A SaaS, info product, or service business sits between those two. Same input — your monthly revenue and business type. Same function returns the mix.

```python
from frameworks import mix_for

mix_for(75_000, "coaching")
# FunnelMix(top=0.30, middle=0.55, bottom=0.15)

mix_for(75_000, "product")
# FunnelMix(top=0.25, middle=0.10, bottom=0.65)

mix_for(75_000, "saas")
# FunnelMix(top=0.30, middle=0.30, bottom=0.40)
```

Five business types: coaching, service, product, SaaS, info product. Switch one parameter, get a different mix.

## How to use this in a real week

Plan ten posts. Pull the mix for your stage:

```python
ratios = mix_for(monthly_revenue_usd=12_000, business_type="coaching")
stages = ratios.pick(10)
# ['top', 'top', 'top', 'middle', 'middle', 'middle',
#  'middle', 'middle', 'bottom', 'bottom']
```

You now have ten stage labels. Each one is a post slot. Write the topic to match the stage.

A top slot looks like "the 3 mistakes I made when I quit my job to do this full-time" — broad appeal, no ask, builds reach.

A middle slot looks like "the exact onboarding sequence I run for new clients" — niche specific, demonstrates expertise, builds trust.

A bottom slot looks like "comment SCRIPTKIT and I'll DM you the toolkit free" — direct ask, low equity cost because the ask is for a free thing.

## What about brand-new accounts

New accounts ramp differently. Months 1-2: 100% top of funnel. Months 3-4: bias hard to middle. Steady state arrives in month 5+. The ramp is encoded too:

```python
from frameworks import NEW_ACCOUNT_RAMP
```

Three phases. Pick the one matching your account's age. The phase tells you the mix.

## Next

Lesson 4: **[How to write less, say more.](/course/04-write-less-say-more)**

The brevity rule. Why scripts that "read well" usually film badly. The single test that catches verbal fluff before you record.
