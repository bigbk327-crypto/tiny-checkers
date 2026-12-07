# Tiny checkers engine

An English draughts engine in a single Python file (4,046 bytes): negamax
search with alpha-beta pruning, a transposition table, iterative deepening
under a fixed node budget (never a clock, so replays match), capture
quiescence, and a piece-square evaluation. The node budget shrinks as the
no-capture ply count climbs, keeping long games inside the thinking clock.
Written for the make.fun tiny-checkers bounty; rules follow the env
(compulsory captures with free choice, men capture forward only, crowning
ends the move, 40 quiet plies draw).
