# Internal review of the even-degree argument

Codex and reviewing agents checked the mathematical arguments on 1 January 2027. Several reviewing agents also developed parts of the project. Independent refereeing and formal verification remain open.

## Proof dependencies

* The full and next heights use the earlier [determinant descent](../critical-factor/Descent.md) and [critical-height theorem](../critical-height/Height.md). The intermediate-height step uses the [odd theorem](../alternating-critical/Proof.md) at $d-1$ and induction at $d-2$. The odd argument does not use this even case.
* The reviewers checked the projection at the highest pair power, the five possible Casimir differences and both exchange signs. They rechecked the forbidden extensions after the family was enlarged to all $0\le i\le P$. This covers $m=d-1=5$ in the same proof.
* For the rectangle the disjoint-row argument uses a common twist in the letter dimension before padding two more rows. The extremal projection has denominator $j!(3)_j$. The two intermediate row restrictions for the binary and tall types are different, so the tests cannot cancel each other.
* The proof of the first type checks the exceptional relation $P=q(q+3)-1$ and the unique possible six-slot row. Two reviewers checked the algebraic [path calculation](ZPath.md), including $q=1$, the blocked order of two raises and the ratio from centrality. The propagation argument retains a zero part in each common block, as required in [the overlap lemma](ManyOverlap.md).

## Separate calculations

These checks are supplementary. They do not implement the entire induction.

* [extraction.py](extraction.py) computes columns of the original transfer in divided monomial bases modulo $1000003$. It tests every sorted weight on three letters in degrees two and four and four weights in degree six. Across the 55 weight spaces, the observed nullities agree with the binary rectangle weight multiplicities. No higher rectangle fits in three letters in those degrees except the coincident type in degree two.
* [paths.py](paths.py) tests 100 pairs of Gelfand–Tsetlin exchanges, 1,040 containments of horizontal strips and 179 nonzero minimal projections. The raising and lowering operations use [Molev, Theorem 2.3](https://arxiv.org/pdf/math/0211289#page=11). The tests check both the indicated coefficient and the vanishing after raising a projected vector.
* [six.py](six.py) independently excludes an intermediate-height candidate at $d=6$ using the second extraction with one slot omitted. Its three fixed slots have type $(6,6,6)$ and the first remaining donor must extend this to $(6+p,6,6,4-p)$, $p=1,3$. Subsequent rows are all horizontal four-strips of total height at most five. The script imposes alternation of successive donors by either exchange or the two allowed spins $1,3$ at equal degree four. Each final linear system has zero kernel. Both primes exceed all factorial indices and differences of shifted entries. Full column rank modulo either prime lifts to characteristic zero for the combined system.
* [z_projector.py](z_projector.py) performs the [rational-function calculation](Z.md) separately at $q=1,3$ and uniformly at $q=t+5$. The comparison signs and the nonzero rational function are verified directly. The proof in [ZPath.md](ZPath.md) avoids this computation.
