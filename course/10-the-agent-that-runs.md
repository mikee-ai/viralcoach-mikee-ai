# Building the agent that runs without you.

You've seen the six pieces. This is how they fit together into one workflow your AI agent runs on a schedule.

The end state: you film one day a month and the system ships every day.

## The full loop

Once a week (or once a day, depending on cadence target):

```python
from frameworks import mix_for, cadence_for_revenue, NEW_ACCOUNT_RAMP
from anti_hook import is_anti_hook
from repost_score import score, is_eligible
import json, pathlib

# Operator profile — your audience, offer, current revenue
OP = {
    "monthly_revenue_usd": 75_000,
    "business_type": "coaching",
    "audience": "solopreneurs 25-45 using AI for content",
    "offer": "1-on-1 AI growth coaching, $2k for 3 months",
}

# 1. PLAN — what mix to post this week
ratios = mix_for(OP["monthly_revenue_usd"], OP["business_type"])
stages = ratios.pick(7)
# ['top', 'top', 'middle', 'middle', 'middle', 'middle', 'bottom']

# 2. DRAFT — generate one script per stage with your LLM
script_prompt = pathlib.Path("script_prompt.md").read_text()
ctas = json.loads(pathlib.Path("cta_templates.json").read_text())

drafts = []
for stage in stages:
    raw = your_llm(
        system=script_prompt,
        user=f"TOPIC: {pick_topic(stage, OP)} "
             f"AUDIENCE: {OP['audience']} "
             f"FUNNEL_STAGE: {stage} "
             f"OFFER: {OP['offer']} "
             f"LENGTH_SECONDS: 45 "
             f"CTA_OPTIONS: {ctas[stage]}"
    )
    drafts.append(json.loads(raw))

# 3. VALIDATE — drop any hook that flags
for d in drafts:
    flagged, why = is_anti_hook(d["hook"])
    if flagged:
        d["status"] = f"REJECT — {why}"
    else:
        d["status"] = "OK"

ok = [d for d in drafts if d["status"] == "OK"]
print(f"This week: {len(ok)} scripts to film, {len(drafts)-len(ok)} rejected.")

# 4. REPOST — pick from inventory
posts = load_your_past_posts()
eligible = [p for p in posts if is_eligible(p)]
ranked = sorted(eligible, key=score, reverse=True)
this_weeks_reposts = ranked[:2]

# 5. SHIP — push to your scheduler (Vista Social, Postiz, etc.)
publish_queue.extend(ok)
publish_queue.extend(this_weeks_reposts)
```

That's the whole loop. About 40 lines of glue code on top of the six files in ScriptKit.

## What you still do

- **Film.** The agent can't be your face. One filming day a month produces the 30 scripts.
- **Approve.** Look at the drafts before they ship. Reject any that don't sound like you. Re-prompt.
- **Reply to DMs.** The Manychat keyword flow handles the lead magnet automatically. Real conversations are still you.
- **Decide the offer.** ScriptKit doesn't tell you what to sell. It tells you how to script around whatever you're selling.

## What the agent does instead

- Planning the weekly mix.
- Drafting the scripts.
- Validating the hooks.
- Picking the reposts.
- Routing the CTAs.
- Scheduling the posts.
- Tracking what worked.

That used to be your Sunday. It's now a cron job.

## The trust step

The first few weeks, don't fully delegate. Run the agent's outputs side-by-side with what you would have written. When you stop being able to tell the difference, increase the autonomy. When the agent's hooks start outperforming yours on save-rate, fully delegate.

This is how the loop closes. The system filters bad scripts. The bad scripts never get filmed. The filming day shrinks. The good scripts ship. The reach climbs. The DMs come in. You spend the saved time on the parts of the business that actually need you.

## You're done with the course.

The ten lessons cover the model. The six files implement it. The toolkit is free.

Get it now. Wire it up. Take next Sunday off.
