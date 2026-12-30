# Scope of the checks

The proposed argument underwent an internal review by separate Codex workers. All the proofs here and their local dependencies still require independent mathematical review.

## Issues examined

* Work on a whole translation kernel before taking its ambient coefficients. The singleton count and the low nonlinear profile are fixed only to test for a relation. Each input coefficient need not satisfy the translation equations.
* At a fixed output and threshold remove the separate degree $X$ before undoing the shift. The exclusion at $u+1$ prevents merging old levels. A new $y$ equal to an old degree is allowed. For two choices of $y$, a common active primitive would require an original donor of degree greater than $M$ even after tensoring with the spectators.
* The charge to a target counts possible distinct levels $X$ over all its presentations. The number of slots at one level never enters this charge. The number of slots enters the donor lower bound and the total shift.
* In [the all-height argument](Area.md) the number of high slots is bounded by a prefix test at every contributing type. The bound also applies to the ambient profiles before lifting. The resolution used to lift the filtration by singleton count has length at most $h-1$. The hypothesis involving $L-P-h-2$ allows the full resolution. In the changed case C the quadratic insertion, common transfer order and the labelled inequality must all be checked again.
* The prefix tests use zero padding. In the pure area specialization the floor and ceiling effects, including $p=1$, were checked separately.

## Reproduction

[The profile tests](counts.py) include 397,008 staircase assignments, 4,800 groups with different inserted degrees and 13,644 assignments for the original increments. They test the counting argument and the bounds on common primitive summands.

[The linear algebra tests](ranks.py) build the insertion columns with commutative high factors together with the simple raising equations. Full column rank modulo the prime 1,000,003 proves injectivity in characteristic zero for the tested matrices. The 57 allowed samples have 359 highest vectors by an independent Weyl character count. Ten controls outside the row bound have nonzero kernels by exact elimination. These are tests of the local independence assertion only.

[The numerical tests](middle.py) check 13,712 sizes starting at $2^{36}$ and 54,848 profile samples with integer arithmetic. They test both overlap ranges and the changed bounds in cases A, B and C. All samples are reproducible. None of the finite tests establishes an infinite inequality by itself.

## Rank check correction, 30 December 2026

The modular elimination in [ranks.py](ranks.py) now uses a fixed total order on coordinates. Taking the first entry of a changing dictionary could select a new pivot while an earlier pivot still occurred in the vector. The original implementation did not guarantee a valid rank calculation. Rerunning with ordered pivots reproduced the saved output exactly. This correction affects the finite check only.
