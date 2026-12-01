# tiny-checkers-01-run-20261201

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/karyawan-001/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/karyawan-001/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Tiny checkers engine — bitboard negamax checkers bot under 4KB.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=7n7dapse&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

## How it plays

- Board as three bitmasks (black, white, kings) on the 32 dark
  squares; move generation mirrors the OpenSpiel checkers rules
  (compulsory captures, multi-jumps, crowning ends the move).
- Negamax with alpha-beta, transposition table, killer moves and
  history heuristic; captures extend the search past depth 0.
- Iterative deepening under a fixed node budget (8,000 nodes/move),
  never a clock, so a replayed trial plays the same moves.
- Evaluation: man 100 / king 130, piece-square tables (advance,
  centre, back-rank, king centralisation), a trade bonus, a
  mobility bonus (+3 per legal move) and a quiet-ply penalty
  (-Q, ply since the last capture) at the leaf, from the side
  to move's view.

`main.py` (4,007 bytes) is the whole entry: Python 3.13, standard
library only, no other files read.

It plays the gauntlet through the env (`POST /game`, `/move`)
until the trial is done. One legal move is played at once.
