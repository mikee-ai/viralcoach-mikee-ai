# The 2 old posts worth reposting (and the 200 that aren't).

Months three onward, you're sitting on inventory. Every month adds 30 more posts to your back catalog. Most creators look at this pile, pick the ones that "did numbers", and repost them. Then they wonder why the repost only does a fraction of the original's views.

The bug is in the selection metric. Views aren't a quality signal for reposts. Saves and shares are.

## Why views lie about repost potential

A post with 100,000 views and a 0.1% save rate did something specific: it earned a lot of *passing* attention. The algorithm got it in front of a wide audience, that audience watched once, and nobody felt the need to come back.

A post with 12,000 views and a 4% save rate did something different: it earned *kept* attention. Hundreds of people decided this is worth bookmarking. Those are the posts that travel.

When you repost the 100k-view post, you re-circulate something that already maxed out its first-pass distribution. The algorithm has nothing new to learn. The repost dies.

When you repost the 12k-view post with high saves, you re-circulate something the audience signaled was *under*-circulated the first time. New audience finds it. New saves accrue. New shares. The algorithm picks up the second-wave signal. You hit double the original views with no new filming.

## The scoring function

```python
import math

def score(post):
    m = post.metrics
    views  = max(1, m.views)
    saves  = m.saves
    shares = m.shares
    return (
        0.5 * (saves  / views) +
        0.3 * (shares / views) +
        0.2 * (math.log10(views) / 10.0)
    )
```

Save rate weighted heaviest. Share rate second. Views barely register — log-scaled and capped — so they don't dominate.

The output is a single float per post. Sort descending. The top two are your reposts for the month.

## The eligibility gates

Not every high-scoring post is repost-ready. Three filters:

```python
REPOST_RULES = {
    "min_age_days":            60,   # don't repost newer than this
    "min_views_threshold":     5000, # must have earned at least some original distribution
    "min_save_rate":           0.005,
    "cooldown_days_per_clip":  90,   # don't repost the same clip more than once per quarter
}
```

The 60-day minimum is reach hygiene. Reposting too soon competes with the original's recommendations and dilutes both.

The 90-day cooldown is for the same clip. You can re-circulate it later, but not three weeks after the last re-circulation.

## The monthly ritual

First of the month:

```python
from repost_score import score, is_eligible

eligible  = [p for p in posts if is_eligible(p)]
ranked    = sorted(eligible, key=score, reverse=True)
this_month_reposts = ranked[:2]
```

Two reposts. Slot them into your posting schedule. The rest of the month is new content. Your filming load drops; your reach doesn't.

## What this looks like over a year

A creator filming one batch of 30 a month produces 360 scripts a year. With this filter you'll find 24 reposts worth running (two per month). Those 24 reposts plus 360 new scripts is your content for the year. Most creators are recirculating randomly and re-burning the 100k-view post with 0.1% save rate for the fourth time. Don't be that creator.

## Next

Lesson 7: **[Getting an LLM to stop sounding like an LLM.](/course/07-llm-stop-sounding-like-llm)**

The system prompt that produces speakable scripts, returns strict JSON, and refuses to generate any of the ten anti-hooks from lesson 2.
