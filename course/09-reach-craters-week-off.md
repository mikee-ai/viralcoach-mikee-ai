# Why your reach craters when you take a week off.

The most common content burnout story goes like this:

> "I took two weeks off, and my reach dropped 60%. Now I'm terrified to ever take a break again."
> — r/ContentCreation

This is a real effect. Every platform does some version of it. It's not punishment. It's accounting.

Understanding it will let you take breaks without paying for them.

## What's actually happening under the hood

Platform algorithms don't have a "this creator is on vacation" signal. What they have is a continuously-updated estimate of *how reliably you produce content that holds attention*. That estimate moves with every post.

When you post consistently for months, the estimate climbs. The platform allocates you reach commensurate with the estimate. When you stop posting, the estimate doesn't *drop* immediately — but new posts from active creators climb past you. Your relative ranking falls. Your reach falls with it.

So the 60% reach drop after two weeks off isn't the algorithm being mad at you. It's the algorithm having two weeks of fresh data from everyone else, while having no new data from you.

## The cadence math

The platform's ranking is a moving average — it weights recent posts more than old ones. The half-life depends on the platform, but it's roughly:

- TikTok: ~7-10 days
- Instagram: ~14-21 days
- YouTube Shorts: ~21-28 days

Inside the half-life, your previous estimate dominates. Outside it, you start to fade.

This is why posting once a week, indefinitely, dramatically outperforms posting six times a week for a month then going silent. Six-then-silence trains the algorithm to expect you, then breaks the contract. Once-a-week-forever holds the estimate steady.

## The repost lever

This is where lesson 6's repost scorer earns its keep.

When you do need to take a break — illness, family, batch-filming day — reposts keep the estimate alive. From the algorithm's perspective, a repost is still a post: new comments, new saves, new shares accrue. The ranking signal doesn't know it's a repost (unless you explicitly mark it as one, which most platforms don't).

A creator filming one batch a month plus running two reposts a month effectively posts six times a month with one filming day. That's the cadence ScriptKit's frameworks default to.

```python
from frameworks import cadence_for_revenue

cadence_for_revenue(75_000)
# CadenceTarget(new_per_day=1.0, repost_per_day=1.0)
```

For most stages, the recommended cadence already includes a meaningful repost component. The system is designed to let you take breaks.

## The plan-ahead trick

The cleanest way to take a real week off is to plan for it.

1. Batch-film 8-10 extra scripts the previous filming day.
2. Schedule them across the off-week (Vista Social, Postiz, Later — any scheduler).
3. Slot one repost into the off-week from the repost scorer's top-2.
4. Disappear.

From the algorithm's perspective, you didn't disappear. From your perspective, you took a real week off.

## When to ignore the cadence rule

Once you're well over 100k followers and posting daily for a year, the half-life math weakens. The estimate has enough history that a week off doesn't drop you 60% — it drops you maybe 10-20%, and bounces back when you resume.

Below 100k followers and within the first year, the math is brutal. The reach drop is real. Plan accordingly.

## Next

Lesson 10: **[Building the agent that runs without you.](/course/10-the-agent-that-runs)**

The final lesson. Putting all six files together into one workflow your AI agent can run on a cron job. The end state where you film one day a month and ship every day.
