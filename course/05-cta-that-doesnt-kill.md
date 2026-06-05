# The CTA that doesn't kill your engagement.

Every direct ask spends equity. Some asks spend a lot. Some spend a little. Most creators don't know the difference, so they spend the same on every ask, every video. The audience gets tired. Engagement craters. The creator blames the algorithm.

It's not the algorithm. It's the cost-per-ask.

## The equity model

Imagine every post puts something in or pulls something out of a savings account. Value-first posts (you teaching, you showing, you entertaining) put in. Direct asks (buy this, click this, comment this) pull out. The account balance is your brand equity.

Posts that pull more than they put in shrink your equity. Shrink it enough and your audience stops engaging — and the algorithm uses engagement as a quality signal. So shrinking equity *also* shrinks reach. The two compound.

## What a TOF CTA should be

Nothing.

Top-of-funnel posts are reach plays. You're showing up in front of strangers who don't know you. Their consent to keep watching is conditional. Ask for *anything* — even a follow — and you've broken the contract.

The right TOF CTA is no CTA. Let the content recruit. The good ones will come find your profile on their own.

## What a MOF CTA should be

Soft. A nudge to interact with the content, not with you.

| ✅  Save this for later. | Costs almost nothing. Algorithm reads saves as quality. |
| ✅  Share with someone who needs this. | Almost zero ask. Generates new audience. |
| ✅  Comment SCRIPTKIT and I'll DM you the toolkit. | Manychat-routed. Free thing on the other end. |

The shared property: the ask is to do something that benefits the *viewer*, with no commitment to *you*. The audience pays a microsecond; you gain audience signal and conversion plumbing.

## What a BOF CTA should be

Direct — but to a free thing, not the paid offer.

A common mistake is the direct-to-checkout CTA: "Click the link to book a $10K coaching call." Reach for short-form is high but conversion is low — most of your reach won't be ready to buy. You're spending equity on the 99% who'll never click.

The fix: front the funnel with a free thing.

> Comment SCRIPTKIT and I'll DM you the toolkit. Then read the welcome email.

That's the entire ScriptKit CTA, by design. The toolkit is free. It costs you zero. It costs the viewer one email. It starts the relationship.

## The templates ScriptKit ships

`cta_templates.json` keys CTA templates by funnel stage:

```json
{
  "top":    ["(no CTA — content does the recruiting)",
             "Follow for more {niche} content."],
  "middle": ["Save this for later.",
             "Share with someone who needs to hear this.",
             "Comment '{KEYWORD}' and I'll send you the free {LEAD_MAGNET}."],
  "bottom": ["Comment '{KEYWORD}' to get the {LEAD_MAGNET}.",
             "Free training material linked in bio.",
             "DM me '{KEYWORD}' to start."]
}
```

The script-writer system prompt uses these automatically when generating BOF copy.

## The rule that saves you the most

Never run two BOF posts back to back.

Sandwich every ask with at least two gives. Three is better. Your weekly mix should *feel* like a creator who happens to sometimes sell things, not a salesperson who happens to make content.

## Next

Lesson 6: **[The 2 old posts worth reposting (and the 200 that aren't).](/course/06-the-two-old-posts)**

Why view count is a vanity metric for repost selection. The save-rate × share-rate scoring function. The 60-day-90-day cooldown that keeps you from burning out a clip.
