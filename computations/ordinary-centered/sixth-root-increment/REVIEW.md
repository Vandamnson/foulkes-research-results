# Internal review

This draft was developed and checked using OpenAI Codex. Two separate reviews checked the new argument, including the parameters and the weight comparison. Checks of the earlier inputs were selective. Independent mathematical review and formal verification remain pending.

## Main points

* In [the argument](Proof.md), $X$ may be $N$ even when $a$ is much larger. The bounds on the resolution and the maximum exposed degree use the counts above the source floor. The upper constraint on $N$ in (1) is used to bound $N/X$ only when $X=a$.
* The number of retained markers exceeds the total that can be set aside before the last stage of determinant insertion. It is important to postpone polarization of the last group. The row deletion and determinant shifts leave this group untouched. The site eliminated in reassignment is one of the new small factors. Each substitution preserves the character of the old sites with zero increment. This proves the lower bound (5) on the remaining group.
* The larger new degree and all of its old occurrences stay away from the maximum. This is needed for (9) at prefixes containing no changed position. At the other endpoint the small old positions can be exchanged for omitted old occurrences. The margin in (9) grows with the suffix length. The total correction in a pattern can exceed the margin for a single position.
* Near the top, the [weight comparison](Weights.md) uses the input character on the whole block. The first three anchors and every auxiliary index in the minor substitutions are outside the last small positions. The weight increase on those positions is therefore only $q_n$ per coordinate.
* Farther down, we first fix a meeting partition. This makes the same gaps available on the two sides of the meeting level. The selected intervals are disjoint as sets of integers, even when the heights agree. Their individual widths add on an interlacing boundary. A common column weight for interpolation persists when heights vary because the two components of each substituted point use the same column weight.
* The reduced spacing can give distinct old chains with one output. At any step the residues of the old decrements are determined. Their sum bounds the number of remaining multiples of the spacing by $k-1$. Both the coarser counting proof and the sharper bound using the sum in each pair were checked. The proof only needs the coarser estimate.
* Theorem 2 applies at legal consecutive orders. Positivity for the first legal order is separate in §5. Reducing $b$ to $q$ when $b>q$ changes the first-row difference. The first alternative of the corollary then applies without any condition on the new first-row difference.

## Finite evidence

The [reproduction commands](README.md) run all checks with assertions enabled.

* [Spacing](spacing.py) enumerates 672,706 inputs to a single step and tests 960 complete chains. The graph and walk heights overlap in 768 of those chains. The constructed examples include 128 distinct old chains with identical initial weight and identical output. This attains the sharper ambiguity bound at one step for eight pairs.
* [Longer schedules](long_steps.py) uses up to 64 pairs and 25,600 steps. [Mixed minors](determinants.py) verifies full rank modulo $1000003$ with matrices of sizes 120 and 720 for three lists of heights.
* [Suffixes](suffix.py) checks all proper suffixes in 432 scaled instances and 18 at $m=100000$.
* [Scales](scales.py) checks 9,011 marker recurrences, five endpoints, 27 degree cases, 27 single-gap cases, 27 dyadic ranges and 14,300 spacing inequalities. [Endpoint checks](endpoints.py) use exact rational scales at three exponents divisible by six.

The scripts test the stated finite transformations and inequalities. Their success does not certify the theorems or any earlier draft. The unrestricted ordinary conjecture remains open.
