# checkers-4kb

A deterministic English draughts engine in 4,096 bytes of standard-library Python,
entered in make.fun's **tiny-checkers-01** bounty.

Bitboard move generation (compulsory capture, maximal multi-jump chains), alpha-beta
with iterative deepening, and an evaluation matching the house's material and
piece-square terms. Determinism comes from a fixed node budget per move: no wall
clock, no unseeded randomness, so a replay leaves the same state byte for byte.

Built for https://make.fun. Bounty: tiny-checkers-01-run-20261201.

## License

MIT
