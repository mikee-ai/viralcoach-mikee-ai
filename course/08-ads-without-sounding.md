# Ads without sounding like an ad.

Organic short-form earns its watch. Paid short-form *buys* the impression — but it still has to earn the next three seconds. The audience didn't choose to see your ad. They were minding their business, and Meta interrupted them with your face.

This makes ad scripts a different problem than organic. You can't lean on parasocial trust (the viewer has never seen you). You can't lean on the algorithm (you paid to skip it). What's left is the script itself, working harder than an organic script ever has to.

## The structural difference

Organic short-form can open with pure value. Ad short-form needs a *targeted* hook — one that calls out the specific person and the specific pain in the first second.

A weak ad hook: "Hey solopreneurs! I'm going to show you how to grow."

A strong ad hook: "If your last 10 reels averaged under 1,000 views, this is for you."

The second one filters. Most viewers swipe past — *correctly* — because they're not the target. The few who are stop. The targeted-stop conversion rate is way higher than the broad-stop conversion rate, and you only pay for impressions either way.

## The body has to do three jobs

Organic body content can teach one thing. Ad body content has to:

1. **Acknowledge the pain.** Show you understand the viewer's specific frustration.
2. **Present the offer.** What's the thing? What does it do? Why is it different from the obvious alternatives?
3. **Use social proof.** Real numbers, real names, real outcomes. Ad audiences don't have parasocial history with you — proof is doing the trust work.

All three in 30-45 seconds, in speaking voice, without sounding like a script.

## The CTA

Direct. Unambiguous. One call to action. No "and don't forget to follow too" — that's organic-creator instinct, and it dilutes the ad.

- "Click the link, comment KEYWORD, sign up for the free thing." Pick one.
- The link to the free thing, not the paid offer. Same equity principle as organic (lesson 5): warm them up with a free product first.

## The compliance gate

Ad platforms — especially Meta — reject ads that make unverified claims. Things like:

- "Cure" or "treat" for health products
- "Guaranteed income" / "make $X" for business products
- Before/after physical-transformation claims
- "Lose X pounds in Y days"

ScriptKit's `ad_prompt.md` is tuned for this. The generated output includes a `compliance_notes` field that flags any line in the body that might trip platform review:

```json
{
  "hook": "If your reels average under 1k views, this is the toolkit.",
  "body": "...",
  "cta": "Comment SCRIPTKIT for the free download.",
  "compliance_notes": "Line in body: 'guaranteed to 10x your reach' — flagged. Reword to 'designed to improve your reach.' Meta will reject unverified performance guarantees."
}
```

You don't get auto-compliance — the model can't promise your specific ad will run. But you get auto-review, which catches the obvious issues before the ad ever leaves your machine.

## Audience details the prompt needs

`ad_prompt.md` accepts:

```
AUDIENCE: solopreneurs 25-45 already running content
OFFER: ScriptKit — free 6-file Python toolkit
PAIN_POINTS: filming videos that flop, AI tools that produce garbage
DESIRES: scripts that actually work, code they can keep
SOCIAL_PROOF: 500 creators using it (only if true)
INDUSTRY: content / digital products
FORBIDDEN_CLAIMS: ["guaranteed views", "viral", "Y% growth"]
```

The richer your inputs, the tighter the output.

## What this saves you

Most creators write ad copy by guessing, ship it, watch Meta reject half the variants, rewrite, resubmit, watch some get approved, run them, watch them underperform, and rotate. A week of ops.

The prompt collapses the first three steps. You write copy that probably won't get rejected (compliance gate), that's targeted (acknowledges-pain hook), and that has a clean CTA (one ask, free thing). The rotation cycle gets shorter. The CPL drops.

## Next

Lesson 9: **[Why your reach craters when you take a week off.](/course/09-reach-craters-week-off)**

The platform-trust score nobody can see. The 60% reach-drop pattern. Why two posts a week beats six posts then silence.
