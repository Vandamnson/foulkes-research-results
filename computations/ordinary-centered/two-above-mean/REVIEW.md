# Internal review of the two-box comparison

This is a working proof and a reproducibility record. The review was internal to the project, including separate Codex readings of the arguments and reruns of the finite computations. There is no claim of external peer review or formal verification.

## Mathematical checks

* The terminal shuffle restriction in [TwoFirst §1](TwoFirst.md#1-the-determinant-and-the-shear-calculation) uses $N-2\ge8$. In [LineSlice](LineSlice.md) the projection is on the non-outer factors. The exterior pure-site factor is retained in full. The strict inequality $s>R$ is needed to remove the cap on the horizontal homology, so this argument starts above the minimum.
* At the minimum the extra cohomology row and the later generator for $\rho=(s)$ both enter the Euler formula. We checked the negative-twist identity for the generator, the shift of the $C_{s-1}$ term, and the first moment removed by the hook comparison. [TwoFirst §5](TwoFirst.md#5-two-small-multiplicities-at-a-hook) specifies the order of transfers in the enhanced three-part profiles. In particular strictness for the largest part uses the still unused transfers to the smaller parts.
* The two positive differences in [TwoRank §2](TwoRank.md#2-two-positive-differences) use $k\le R/2$. The proof separates the $M=3$ term before applying the alternating sum with a cubic polynomial. The comparison after shifting $m$ in [PlusTwo](PlusTwo.md) instead uses $r\ge4$ and $N+C_*>19$. These hypotheses cannot simply be dropped.
* In the remaining range $k\le N$ and $N+C_*\le19$, a coarse monomial count alone leaves three candidates. [PlusTwo §3](PlusTwo.md#3-the-remaining-moments) excludes these by the strip bound and the budget outside the first letter. The exact moment test follows that exclusion. It tests Euler moments and would need adjustment if the centered increments were present.
* For the hook steps in [Omega §4](Omega.md#4-verifying-the-step-sign), each array entry used for a sign is a difference of multiplicities. The dimension bound $2^N N^3$ at $N\le502$ keeps these signed differences well within 576 bits. The recurrence uses modular additions and subtractions, with no sign decision on unbounded intermediate representatives.

## Computation and dependencies

The [reproduction guide](README.md) gives the commands and links to shared routines. The files include exact certificates as well as bounded checks of symbolic identities. The identities and all unbounded ranges still require the arguments in the text. The tests here do not audit every theorem or computation in the earlier drafts on which this comparison depends.
