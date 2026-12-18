# A polynomial number of rows

Local research draft prepared with OpenAI Codex on 16 December 2026. The proof awaits independent mathematical review. Neither a formal verification nor a priority claim is intended.

[Proposed theorem and main proof](Theorem.md). For some $\kappa>0$, all sufficiently large $a$, every $b\ge a$ and all partitions $\lambda$ of $ab$ with $\ell(\lambda)\le a^\kappa$, the draft gives
\[
                 [s_\lambda]h_b[h_a]\ge [s_\lambda]h_a[h_b].
\]
The claim is about ordinary characteristic-zero multiplicities. It provides no numerical exponent or onset and leaves the unrestricted conjecture open. For example, it would cover height $\lceil\exp(\sqrt{\log a})\rceil$ eventually with arbitrary row lengths. It does not cover the full range up to height $a$.

## How the three arguments fit together

An infinite obstruction at every positive exponent would give failures along a sequence of subpower heights. This allows fixed powers of the height in error estimates while still requiring control at growing dimension. The proof is split into three directories.

1. [A subquadratic second row](../growing-height/Theorem.md). The count filtration gives a lower bound with a prescribed horizontal strip. If the third row is too small to make this bound effective, [an exact cancellation](../growing-height/Singleton.md) leaves a positive two-box term up to a small error. The common analytic issue is the Weyl alternation. The proof uses complex displacement and division at colliding row parameters in [Short](../growing-height/Short.md) and [Alternation](../growing-height/Alternation.md).
2. [The quadratic scale](../quadratic-scale/Theorem.md). The homogeneous proof treats ties involving the first row. Reductions by rectangles and the interval comparison force the parameters to $b=a^{1+o(1)}$, $\lambda_2=a^{2+o(1)}$, $\lambda_3=a^{1+o(1)}$ and a count radius within a negative power of $a$ of one.
3. [The present argument](Theorem.md). Instead of a count Gaussian at the singularity, hold fixed the number of sites using secondary letters. The other sites have an exact Gaussian binomial coefficient. Summing the central window gives two distinct relative increment constants, and a real variation estimate compares them along the paths from the common diagonal.

Earlier local inputs include the [binary comparison](../binary-asymptotics/Connected.md), [column and short-row cancellation](../binary-asymptotics/Growing-tails.md), [rectangular multiplication](../arbitrary-leading-rows/Blocks.md) and [interval inequality](../large-leading-rows/Interval.md). For the external finite reductions see [Peng, Sections 2.1–2.2](https://hexagonmath.org/pdf/2612.01518v1#page=3). The distinction between the two constants also occurs in [Peng, Section 7.3](https://hexagonmath.org/pdf/2612.01518v1#page=19). For the large-gap cutoff see [Peng, Theorem 1.2](https://hexagonmath.org/pdf/2612.00293v2#page=1).

## Review priorities

* [Axis](Axis.md) replaces the empty-mode singularity by an exact count. The discrete matching error in (4) matters even when a positive fraction of sites are empty.
* [Secondary](Secondary.md) needs simultaneous control over the count and spatial phases. Only modes using at least one secondary letter enter here. Check that the covariance lower bound needs only the first and second powers of one secondary letter in addition to the individual letters. Check also that the layer estimate retains $u^{f+1}$ outside the integration box.
* [Conditional](Conditional.md) extracts signed coefficients. The central Gaussian error is additive for each count, then relative after summation. The additional site and the additional layer must each be compared with the same base multiplicity.
* [Propagation](Propagation.md) treats the gap between a saddle at the target and a saddle on the diagonal. The inverse Hessian estimate first controls a weighted sum, then uses the individual equations for letters with small slopes. This step needs uniform bounds when some lower rows stay bounded.
* [Theorem](Theorem.md) uses the resulting relative increments. A positive fixed lower bound on the gap between the two constants is unnecessary. Its lower bound by an inverse subpower dominates the relative error.

## Reproduction

Extract the archive intact, enter this directory and run `python3 -B reproduce.py --height` with Python 3.10 or newer and assertions enabled. This runs the three stages above, checking their manifests and recorded outputs. Running without the flag checks the manifest and the tests in this directory. `--inherited` also requests the older stages, some of which take substantially longer. Floating-point rounding in the printed diagnostics may vary by platform. Rebuild with `python3 -B package.py`.

* [Exact comparisons](increments_check.txt) include 12,792 Gaussian polynomial recurrence checks and 28 triples of a base multiplicity and its two increments. The independent calculation uses full weight extraction with two binary letters. Individual signed terms can be negative.
* [Axis tests](axis.txt) use real radii at three transition scales up to $a=65{,}536$. They compare the central pure occupation and layer factors with the predicted values. These are not Schur multiplicities.
* [Three-row tests](three.txt) compute exact adjacent increments and the predicted factors at the diagonal. At $a=512$, $\mu=(5778,15)$ the ratio of the actual increments is about $1.03866$ and that of the predicted ones is about $1.03617$. The individual actual increments are only about 85 percent of the predictions. This finite discrepancy prevents using the leading term alone as a certificate at that size.

All test records concern explicit identities and diagnostics. They cannot establish the uniform asymptotic claims.

