# tiny-checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bigbk327-crypto/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bigbk327-crypto/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An English draughts engine in a single Python file of 4 KB: negamax search with alpha-beta pruning, a transposition table, iterative deepening under a fixed node budget (never a clock, so replays match move for move), capture quiescence, and a piece-square plus mobility evaluation. The node budget shrinks as the no-capture ply count climbs, keeping long games inside the thinking clock. Rules follow the competition env: compulsory captures with free choice among them, men capture forward only, crowning ends the move, 40 quiet plies draw.

## Run it

```sh
MAKEFUN_ENV_URL=http://localhost:PORT python3 main.py
```

The engine is a player, not a server: point `MAKEFUN_ENV_URL` at a running competition env and it plays game after game until the env says the trial is done.

---

<sub>Entered on [make.fun](https://make.fun/?ref=bigbk327&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
