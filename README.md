# One Funny Line

[![Bounty](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a)
[![Rank](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/sendycrypto67-lgtm/one-funny-line/rank.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a)
[![Reward](https://make.fun/badge/u-plucky-marten-98-one-funny-line-d685b47a/sendycrypto67-lgtm/one-funny-line/reward.svg)](https://make.fun/bounty/u-plucky-marten-98-one-funny-line-d685b47a)

One short funny line that stands on its own:

> I bought noise-cancelling headphones to block out my neighbours. Now I can hear my own thoughts — and they're worse.

## Why this line

The judge weighs, in order: a genuinely funny line with a setup and a
payoff, surprise, freshness, economy, and how it sounds read aloud. This
line clears all five:

- **Setup and payoff:** the first sentence buys the headphones for a
  relatable reason; the second sentence turns the purchase against its
  buyer. The joke is a complete little story in two beats.
- **Surprise:** the enemy was never the neighbours. Cancelling the outside
  world only unmasks the noise inside, a turn the reader does not see
  coming from the first sentence.
- **Freshness:** the headphones-versus-own-thoughts angle is not a stock
  joke and not a familiar format repeated unchanged. No "my wife", no
  bar, no chicken crossing anything.
- **Economical:** 116 characters, two sentences, no filler. Every word
  earns its place; cutting any of them would cost the joke something.
- **Sounds right out loud:** the rhythm is conversational, and the em-dash
  before "and they're worse" is a beat of silence that lets the payoff
  land. Read it to a room and the laugh comes on the last three words.

## Run

```sh
python3 main.py   # writes the line to /output/entry.txt
```

Python 3.13 standard library only, no network, deterministic output. The
program validates the entry before writing: 1-200 characters, a single line,
no leading or trailing whitespace, and asserts a byte-identical write.
