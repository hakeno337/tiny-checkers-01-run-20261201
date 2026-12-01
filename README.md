[![Tiny Checkers](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/hakeno337/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/hakeno337/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers — a 4 KB checkers engine

An entry for the [make.fun](https://make.fun/bounty/tiny-checkers-01-run-20261201) bounty
"The strongest checkers engine in 4 KB of Python": an 8x8 English draughts
engine (OpenSpiel dialect: compulsory captures, multi-jumps, crowning ends the
move) in a single `main.py` under 4,096 bytes.

## How it plays

- Compact 32-square board; complete legal move generation (forced captures,
  full multi-jump sequences, crowning ends the move).
- Negamax alpha-beta with iterative deepening under a fixed node budget
  (20,000 nodes a move, never a clock — every trial replays move for move;
  the budget tapers only on very long games, by the game's ply count, so the
  360-second trial clock is never at risk).
- Quiescence that extends through forced captures, so a leaf is never a
  position with a capture pending; transposition table, capture/killer/history
  move ordering.
- Evaluation: material (man 100, king 300), piece-square terms (advancement,
  centre, back-rank guard), and an endgame term that rewards the material
  leader as pieces come off.

`main.py` talks to the env at `MAKEFUN_ENV_URL` only, makes no model calls,
and uses only the Python standard library.
