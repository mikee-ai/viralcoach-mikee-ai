# Getting an LLM to stop sounding like an LLM.

If you've ever asked Claude or GPT to write a TikTok script, you know the problem. The output is *fine*. Perfectly grammatical. Faintly British in cadence. Suspiciously balanced. Reads like it was generated, because it was.

You can't post it. Or you can, and the comments will say "this sounds like ChatGPT wrote it." Which kills the engagement signal. Which kills the reach. Which kills the post.

The fix isn't to abandon LLMs. It's to give them the right system prompt.

## What stock LLMs do wrong

By default, an LLM writing a short-form script will:

1. Start with a "hook" that describes the video instead of being the video.
2. Use Latinate words ("utilize", "various", "demonstrates", "leverages") that nobody says out loud.
3. Pad with transition phrases ("Now, let's dive into…", "First and foremost…", "It's important to note that…").
4. Write five-clause sentences that you'd never speak.
5. End with a generic CTA — "Don't forget to like and subscribe!" — that costs equity for no payoff.

Every one of these is a learnable pattern. You can prompt them out.

## What the system prompt has to do

ScriptKit's `script_prompt.md` is the system prompt to paste into the model. It runs about 200 lines and enforces:

- **Hook rules.** First three seconds must give value, not describe the video. The ten anti-patterns from lesson 2 are listed explicitly as forbidden.
- **Brevity rules.** Speaking voice. 6th-grade reading level. Sentences under 12 words. No filler transitions.
- **Funnel-stage discipline.** The prompt accepts a `funnel_stage` parameter and writes for that stage only. TOF outputs have no CTA. BOF outputs route to a free lead magnet.
- **CTA discipline.** The "buy now" / "click here" / "don't forget" patterns are forbidden. Stage-appropriate CTAs only.
- **Equity awareness.** The prompt knows to default to value-giving content. Asks are explicit, sparing, and routed indirect when possible.
- **Strict JSON output.** Returns `{hook, body, ending, cta, full, notes}`. You parse it in your agent. No prose around the JSON, no markdown fences.

## Using it

Paste the file into the system prompt slot of any model. Then send a request:

```
TOPIC: how AI is changing solopreneur content workflows
AUDIENCE: solopreneurs 25-45 trying to scale without a team
FUNNEL_STAGE: middle
LENGTH_SECONDS: 45
```

The model returns:

```json
{
  "hook": "I run my whole content engine with three Python files...",
  "body": "...",
  "ending": "...",
  "cta": "Save this for the next time you batch-film.",
  "full": "...",
  "notes": "MOF — pure value, soft save CTA. Hook leads with specific count (three files), not 'in this video I'll show you'."
}
```

You take `full` to the teleprompter. Done.

## The validation step

After the LLM returns its draft, pipe `hook` through `is_anti_hook()` from lesson 2. If it flags, re-prompt with the reason. The model is usually right on the second try.

```python
from anti_hook import is_anti_hook

flagged, why = is_anti_hook(draft["hook"])
if flagged:
    retry_with_reason(why)
```

Most models converge within two tries. By the third, your prompt+validation loop produces scripts indistinguishable from a creator who can write.

## Portability

`script_prompt.md` is just Markdown. Works in Claude, GPT, Ollama, Gemini, Qwen, Mistral — anything with a system-prompt slot. No vendor lock-in. No API wrapper.

## Next

Lesson 8: **[Ads without sounding like an ad.](/course/08-ads-without-sounding)**

The paid-traffic variant. Why ad scripts need different structure than organic. Compliance flags the system prompt produces automatically.
