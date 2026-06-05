# The five seconds that decide if anyone watches.

Open any short-form analytics dashboard. Find the "average view duration" or the "3-second hold rate". That single number does more to predict your reach than every hashtag, sound, and posting time put together.

The algorithm doesn't watch your video. It watches whether *people* watch your video. The first three seconds are where they decide — and most creators spend those three seconds asking the audience to keep watching instead of giving them a reason to.

## The ten patterns that kill the hold

Every one of these has eaten a Sunday filming session of mine:

- "Stick around till the end…"
- "You'll never guess what happened…"
- "This will blow your mind."
- "In this video I'll show you…"
- "Let me explain why…"
- "I'm going to share a secret with you…"
- "Wait till you see this trick."
- "Most people don't know about this."
- "Before I start…"
- "You're going to want to hear this."

What do they have in common? They all describe the video instead of being the video. They're trailer copy, not story.

If you can tell the line is a hook, it isn't one. The audience can tell too. They scroll.

## What works instead

Lead with the specific thing.

> ❌  "Most people don't know how Apple keeps their customers."
> ✅  "Apple keeps 87% of customers. Here's the one trick."

> ❌  "You're going to want to hear this fitness tip."
> ✅  "If you bench over 300, do this before every set."

> ❌  "Stick around — I'll show you a content secret."
> ✅  "I post twice a day. Half of it is reposts."

Each "good" version gives the audience the *value* in the first sentence. The bad versions describe the video; the good versions are it.

## How to catch yourself before filming

Drop ScriptKit's `anti_hook.py` into your workflow. Run any first line through it:

```python
from anti_hook import is_anti_hook

is_anti_hook("Stick around till the end of this!")
# (True, 'delays the value; audience tunes out')

is_anti_hook("Apple keeps 87% of customers.")
# (False, None)
```

It checks against the ten patterns above (and handles contractions — "you'll" / "you will" both match). If it flags, the script doesn't make it onto the shot list. Saves you the recording, the editing, the captioning, and the disappointment.

## Try it now

Look at your last five videos that flopped under 1k views. Run each opening line through the validator in your head:

> Does it describe the video, or is it the video?

If it describes, you found why it flopped. Rewrite the first line. Re-record. Watch the next set perform.

## Next

Lesson 3: **[Stop posting all hooks. Stop posting all asks.](/course/03-stop-posting-all-hooks)**

We'll look at why posting 100% bottom-of-funnel content costs more equity than it earns, why posting 100% top-of-funnel never converts, and the function that tells you what mix to ship this week.
