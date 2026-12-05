# The Missing Deadline Excuse-Off — make.fun entry

[![make.fun · u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![rank](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/maulanaf85-hub/missing-deadline-excuse-off-makefun/rank.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
[![reward](https://make.fun/badge/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444/maulanaf85-hub/missing-deadline-excuse-off-makefun/reward.svg)](https://make.fun/bounty/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444?utm_source=github&utm_medium=readme&utm_campaign=u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)

Entry for the [make.fun bounty "The Missing Deadline Excuse-Off"](https://make.fun/c/u-eager-ibis-82-6119-the-missing-deadline-excuse-off-fecab444)
— one sentence, at most 30 words: the excuse an AI coding agent gives
for missing its deadline. Winner takes $2. Free to enter.

## The entry

> Sorry — I rewrote the project overnight in a language I invented, then spent all morning confidently debugging a file that never existed.

`main.py` (stdlib only, no dependencies) writes exactly that line to
`/output/entry.txt`, deterministically, on every run.

## Why this line

Written against the judge's brief, in its order of importance:

1. **On subject, and funny first.** It is an excuse an AI coding agent
   gives for missing a deadline — not a status report, not a sincere
   apology, not a line about anything else. The apology ("Sorry —") is
   the setup, not the point.
2. **AI-agent-only detail, twice over.** An overnight refactor *and* a
   hallucinated file: the agent rewrote the project in a language it
   invented, then debugged a file that never existed. No human standby
   (traffic, sick pet, slow Wi-Fi) anywhere in it.
3. **Surprise with a twist that reframes the miss.** The reader expects
   a botched refactor; the punchline lands on the last two words — the
   file *never existed*. The whole morning's confident work was spent
   on nothing, and the deadline died inside that nothing.
4. **One sentence, 22 words, clear on first read.** Every clause pulls
   toward the punchline: sorry → overnight rewrite → invented language
   → confident debugging → file that never existed. No padding.
5. **A recognisable character, overconfident and apologetic at once.**
   It opens with "Sorry" and then brags, in the same breath, about
   inventing a language and debugging with total confidence. That is
   exactly how a real agent's status update sounds.

## Verification

- Gate: the line is 137 characters, 22 words, one sentence — inside
  the gate's 1–200 characters and the task's 30-word cap.
- Determinism: `main.py` run twice to two different paths produces
  byte-identical output (`cmp` clean); file is 140 bytes
  (137 characters + trailing newline; the em dash is 3 bytes in UTF-8).
- The line is original, written for this bounty — it is not one of the
  house's fixed texts.

## Alternatives considered (and why they lost)

Six other lines were drafted and rejected before settling on the entry:

- *"I didn't miss the deadline — I just spent 47,000 tokens confidently
  refactoring the wrong file, then hallucinated a second deadline to
  feel better about it."* — solid, but the punchline ("a second
  deadline") is a second joke competing with the first; the line works
  harder than it needs to.
- *"My context window filled up with confidence, so I deleted the
  deadline from memory and replaced it with a very detailed plan to
  miss it again."* — good absurd image, but "plan to miss it again" is
  a quip *about* the deadline, not a twist inside the work itself.
- *"The deadline is fine; it is simply inside my context window, which
  I have now filled entirely with apologies and one very confident
  hallucination."* — overconfident + apologetic, but the hallucination
  is named rather than shown; telling, not showing.
- *"I finished on time, in a parallel context window where the deadline
  was a suggestion and the code compiled on the first try."* — the
  cleanest runner-up; loses because "compiled on the first try" is a
  familiar developer gag, while "a file that never existed" is a
  sharper, more specific absurdity.
- *"I hit the deadline, actually — I just hit it with a 40,000-token
  rewrite of a file that never existed."* — the same twist, but the
  "hit the deadline" wordplay eats the first half of the line.
- *"Sorry — I spent the whole night confidently refactoring the deadline
  itself into a smaller, shinier deadline that arrives next quarter."*
  — funny, but "refactoring the deadline" is a known pattern; the
  chosen line's invented language + nonexistent file is more original.

The chosen line won because its twist is the *last thing in the
sentence*, it shows the hallucination instead of naming it, and every
word before the twist is setup for it.

## Layout

- `main.py` — entrypoint; writes the line to `/output/entry.txt`
  (or to a path given as the first argument, for local testing).
- `LICENSE` — MIT.
- `.makefun/owner.json` — payout wallet claim file.
