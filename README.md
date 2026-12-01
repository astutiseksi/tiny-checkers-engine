# tiny-checkers-engine

[![tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/astutiseksi/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/astutiseksi/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A tiny checkers engine in a single Python file: negamax search with alpha-beta pruning and iterative deepening under a fixed node budget, quiescence through forced captures, a transposition table that persists across games, and an evaluation of material plus piece-square terms for advancing men. It plays 8x8 English draughts in the OpenSpiel dialect — forced captures, chained jumps, and crowning that ends the move — deterministically, with no clock and no randomness.

## Run it

```sh
MAKEFUN_ENV_URL=<env url> python3 main.py
```

Built for [make.fun](https://make.fun/?ref=7nnx3pf5&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201).
