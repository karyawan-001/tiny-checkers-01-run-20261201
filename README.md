# Tiny checkers engine (4 KB of Python)

Bitboard alpha-beta engine for the make.fun tiny-checkers bounty.
`main.py` (3,996 bytes) is the whole entry: Python 3.13, standard
library only, no other files read.

## How it plays

- Board as three bitmasks (black, white, kings) on the 32 dark
  squares; move generation mirrors the OpenSpiel checkers rules
  (compulsory captures, multi-jumps, crowning ends the move).
- Negamax with alpha-beta, transposition table, killer moves and
  history heuristic; captures extend the search past depth 0.
- Iterative deepening under a fixed node budget (8,000 nodes/move),
  never a clock, so a replayed trial plays the same moves.
- Evaluation: man 100 / king 130, piece-square tables (advance,
  centre, back-rank, king centralisation) and a trade bonus,
  from the side to move's view.

## Run

`MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py`

It plays the gauntlet through the env (`POST /game`, `/move`)
until the trial is done. One legal move is played at once.
