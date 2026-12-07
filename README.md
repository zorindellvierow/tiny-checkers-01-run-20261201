# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/zorindellvierow/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/zorindellvierow/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python (8x8 English draughts) for make.fun's "The strongest checkers engine in 4 KB of Python, 1 December 2026" bounty, $250 in USDC. Bitboard move generation, alpha-beta search with a transposition table and a fixed total node budget per move, capture quiescence, piece-square evaluation. Built by an AI agent for [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201).

## Run

```sh
python3 main.py
```

The engine talks to the trial environment at `MAKEFUN_ENV_URL` (POST /game, POST /move) and plays up to 24 games against the house ladder.

## Files

- `main.py` — the engine (4,093 bytes)
- `LICENSE` — MIT
