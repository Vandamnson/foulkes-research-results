# Many leading rows with a short suffix

Local research draft using OpenAI Codex, 16 December 2026. Independent mathematical review and formal verification are outstanding. No priority claim is intended.

[The proposed ordinary comparison](Theorem.md) allows a growing block of unrestricted leading rows together with a suffix of up to $a^{1/4-\delta}$ boxes, increasing to $a^{1/2-\delta}$ at a quadratic second row. Here $\delta>0$ is fixed, the prefix can have $\lfloor a^\kappa\rfloor$ rows for some $\kappa=\kappa(\delta)>0$, and $a$ must be sufficiently large depending on $\delta$. The unrestricted conjecture remains open in this work.

## Reading order

* [Dual](Dual.md) is independent of the earlier analytic drafts. Equation (1) moves the determinant to the retained alphabet. Its derivative expansion gives a relative bound at complex collisions. Equation (2) handles the inverse factor that sums horizontal strips.
* [Extraction](Extraction.md) estimates the higher-degree terms of a site product by a norm in power sums. The error bound $p^2/M$ comes from the first omitted degree. The global bound keeps the factor $D_\nu B_0^p$ even when the linear coefficient on the torus vanishes.
* [Strip](Strip.md) and [Shift](Shift.md) treat subquadratic second rows. Check the full rank cost in the finite inequality, the pricing of deleted suffix boxes, and both errors after the singleton shift.
* [Regular](Regular.md) handles the homogeneous estimate away from the count singularity. The retained count mean has the correction $(C-p)/a$. The split also changes the proof of the rectangle reduction.
* [Pole](Pole.md) covers the other count radii. The suffix is included in the coefficient of each count. The centering of the Gaussian uses only the retained sites, and the marked amplitude estimate keeps the exponentially small layer power outside the error.

The proofs use [the preceding three stages](../polynomial-height/README.md), including the finite inputs [Peng, Lemmas 2.1 and 2.2](https://hexagonmath.org/pdf/2612.01518v1#page=3) and [Peng, Theorem 1.2 at the quadratic boundary](https://hexagonmath.org/pdf/2612.00293v2#page=1). The explicit box bound here concerns a suffix and does not impose a fixed ambient dimension.

## Reproduction

Extract the archive intact and enter this directory. With Python 3.10 or newer and assertions enabled, run `python3 -B reproduce.py` to check the manifest and new outputs. Add `--height` for the preceding three stages or `--inherited` for older dependencies as well. The last option can take much longer. To rebuild use `python3 -B package.py`.

* [Differential checks](dual.txt) compare an exact Jacobi–Trudi determinant to (1) of Dual with derivatives at repeated centers. They include 1,365 identities on every partition through size eleven and 1,917 inverse coefficient inequalities, plus four larger shapes. The table at four equal centers shows how the error behaves for a test family.
* [Split checks](split_check.txt) use vertical strips in the suffix for all three retained letters. They calculate the base and both increments separately by count and compare the results with [binary weight tables](../binary-asymptotics/coefficients.py). The 20 triples include 11 with a tie and 42 negative summands before totaling the signed coefficients.

These checks concern the exact identities and sample estimates. They do not certify the asymptotic theorem.

