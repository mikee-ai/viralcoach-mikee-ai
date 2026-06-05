# How to write less, say more.

You write a script. It reads well. You hit record. It films terribly.

This is the most common gap between draft and deliverable in short-form. The script was written in writing voice. Your camera demands speaking voice. They're not the same language, and the gap costs you takes.

## Why writing voice flops on camera

Writing voice is built for re-reading. Reading is asynchronous — the audience controls speed, can scroll back, can pause. So writing rewards complete clauses, parenthetical asides, careful word choices.

Speaking voice has to work on first hearing. The audience can't scroll back. They can scroll *forward* — past your video. So speaking rewards short clauses, no parentheticals, repetition for emphasis, and zero throat-clearing.

Watch what happens when a writer pivots to short-form for the first time. They'll write something like:

> "There are a number of reasons why content creators often find themselves struggling to maintain consistent engagement on their posts, and one of the primary causes — which I'll be exploring in detail in this video — relates to the way that audiences process information on mobile devices."

That's a perfectly competent paragraph. It films like cement.

The same idea, in speaking voice:

> "Why your engagement keeps tanking — your scripts read like essays. Phones aren't built for essays."

Two sentences. Same point. Films cleanly. Saves four seconds of viewer time. Saves your editor a half-hour of cuts.

## The one test that catches this

Before you film, read every script out loud — start to finish, full pace. Do not read silently. Out loud.

If you stumble, the script's bad. Cut.
If you reach for breath mid-sentence, the sentence is too long. Split it.
If a word feels weird saying ("various", "numerous", "myriad", "leverage", "utilize"), it's a writing-voice word. Replace with the speaking word ("a lot of", "many", "use").
If you can drop a whole sentence without changing the meaning, drop it.

## The rules ScriptKit ships with

The `frameworks.py` file includes a brevity-rule reference card:

```python
from frameworks import BREVITY_RULES

# {'voice': 'Write in speaking voice, not writing voice. Read scripts out loud.',
#  'cut_rule': 'Cut the fluff, keep the stuff. First-pass edit removes whole sentences.',
#  'time_to_value': 'Get to the value FAST. Explain the topic in the first 5 seconds.',
#  'value_to_time': 'Every second must justify the next. Make them want to rewatch.',
#  'reading_level': 'Target 6th-grade reading level (Flesch-Kincaid ≤ 7).',
#  'no_cheap_shots': "Don't hide info or speak too fast — make it rewatchable, not annoying.",
#  'single_sentence_test': 'If the only value you have fits in one sentence, the topic is not deep enough for a video.'}
```

Print it. Tape it next to your camera.

The script-writer system prompt (`script_prompt.md`) bakes all of these in — your LLM will produce speakable copy by default.

## The cheapest win in this whole course

Tomorrow, before you film: read every script out loud. Track which ones make you stumble. Either cut them or rewrite them. You'll cut 30-40% of what you wrote.

You'll film fewer scripts. The ones you film will perform better. Filming day will be shorter and the output will ship.

## Next

Lesson 5: **[The CTA that doesn't kill your engagement.](/course/05-cta-that-doesnt-kill)**

Why "click the link if you're serious" reads as begging. Why TOF posts shouldn't have a CTA at all. The template pool keyed by funnel stage.
