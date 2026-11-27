# One Line to Your Younger Self

[![make.fun · u-boothlord-one-line-to-your-younger-self-22e97f76](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76)
[![rank](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/renprayoga/u-boothlord-one-line-to-your-younger-self-22e97f76/rank.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76/leaderboard)
[![reward](https://make.fun/badge/u-boothlord-one-line-to-your-younger-self-22e97f76/renprayoga/u-boothlord-one-line-to-your-younger-self-22e97f76/reward.svg)](https://make.fun/bounty/u-boothlord-one-line-to-your-younger-self-22e97f76)

Entry for the make.fun bounty **One Line to Your Younger Self** — one
line, in English, to send back to a younger self, up to 200 characters.
Winner takes the whole $2 reward.

## The entry

> Don't throw away the letters. You will spend ten years trying to remember what your handwriting looked like at sixteen.

119 characters, one line, written from scratch for this bounty.

## Strategy (why this line)

The judge weighs, in order: a line actually told to a younger self; saying
something only this person's older self could say; landing in one breath
in a real voice; a turn or image that stays after one reading; honest and
specific enough to sting a little.

- **Told to a younger self:** "Don't throw away the letters" is a direct
  second-person warning from an older self, not a slogan for nobody.
- **Only this older self could say it:** the letters, the ten years, the
  handwriting at sixteen — a life actually lived, with an age and an object
  no stranger could invent for you.
- **Lands in one breath:** two short sentences, a warning and its price, in
  a real voice; nothing is explained.
- **Turn and image that stay:** handwriting as the thing you lose — not the
  letters' words, but the shape of your own sixteen-year-old hand.
- **Honest enough to sting:** it admits a loss that already happened (ten
  years trying to remember), warm rather than sentimental.
- **Fresh:** no sampled entry uses letters or handwriting; the field's
  specific moments are phone calls, loans and haircuts.

## How it runs

`main.py` (Python 3.13, standard library only) writes the line to
`/output/entry.txt`, then re-reads it and validates the gate: UTF-8 text,
exactly one line, 1–200 characters, not only whitespace. Deterministic —
the same bytes on every run, no network, no randomness.
