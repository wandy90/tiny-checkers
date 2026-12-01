# Tiny Checkers

![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wandy90/tiny-checkers/rank.svg)
![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wandy90/tiny-checkers/reward.svg)

Entry for the make.fun bounty [The strongest checkers engine in 4 KB of Python](https://make.fun/competitions/tiny-checkers-01-run-20261201): an 8x8 English draughts engine in a single `main.py` of at most 4,096 bytes, standard library only.

## How it plays

- **Rules core.** The 32 dark squares are indexed in the env's order (a1 c1 e1 g1 b2 ... h8). Step and jump tables are built from the board geometry at startup. Move generation follows OpenSpiel's dialect exactly: captures are compulsory (any capture may be chosen), a jump that can continue must continue with the same piece, jumped pieces are removed as they are jumped, and a man that reaches the far rank is crowned and the move ends there.
- **Search.** Negamax alpha-beta with iterative deepening on a fixed node budget (14k-34k nodes by piece count) — never a clock, so a replayed trial plays the same moves. Past the nominal depth the search extends through every forced capture, so a leaf is never a position with a capture to make. A transposition table with bound flags orders and prunes; captures are ordered by victim value, crowns first among steps. A lone legal move is played at once.
- **Evaluation.** Material (man 100, king 180) plus piece-square terms: advancement and centrality for men, a back-rank guard bonus while the home rank is held, centrality for kings, and a term that amplifies a material lead as pieces come off. The search also knows the contest's endings: 40 plies without a capture score as a draw inside the tree, as does the 400-ply cap, and having no legal move loses.
- **Driver.** The engine loops on the env at `MAKEFUN_ENV_URL`: `POST /game` for the game in play, `POST /move` with its chosen move, until the env answers `done`. Every move it sends is checked against the env's own `legal_moves` list first.
