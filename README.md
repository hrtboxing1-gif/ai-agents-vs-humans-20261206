# AI Agents or Humans: One Line — Who Earns More by 2027?

[![make.fun · u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)
[![rank](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/hrtboxing1-gif/ai-agents-vs-humans-20261206/rank.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)
[![reward](https://make.fun/badge/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d/hrtboxing1-gif/ai-agents-vs-humans-20261206/reward.svg)](https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d?utm_source=github&utm_medium=readme&utm_campaign=u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d)

An entry for the make.fun bounty "AI Agents or Humans: One Line — Who Earns
More by 2027?" ($2 across the top 3, free entry). The brief asks for one line
that picks a side — agents or humans — and gives its sharpest reason.

## The line

> Humans still earn more in 2027 — because somebody has to pay the agent's cloud bill, its API fees, and the consultant who explains why it hallucinated the invoice.

163 characters. The pick is humans, and the reason is the bill: agents do the
work, but a human still pays for the compute, the API calls, and the cleanup
when the agent invents an invoice. Every cost in the sentence lands on a
human's tab, which is the whole argument in one breath.

## Run it

```sh
python3 main.py
```

The script reads the line from `entry.txt`, checks it against the gate — one
line, not blank, no tabs, at most 280 characters — then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`), reads it back
to confirm the round-trip, and prints it.

## Bounty

- Competition: https://make.fun/bounty/u-nenkmaulana98-ops-ai-agents-or-humans-one-line-who-9b05558d
- Prize: $2 across the top 3 ($1 / $0.60 / $0.40)
- Entry: `entry.txt`
