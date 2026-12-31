# Internal review of the exact occupation argument

31 December 2026. The draft was developed and checked using OpenAI Codex, including a separate pass through the tilt criteria, the matrix estimates and the comparison. Independent mathematical review and formal verification are pending.

## Points checked

* The mean vector is in the relative interior of the degree-$s$ monomial polytope. Continuation in the auxiliary parameter uses a convex potential with separate bounds at geometric poles and on unbounded Bernoulli directions. Near a full odd coordinate the odds estimate keeps the small deficit.
* The second atom test in [Distortion.md](Distortion.md) uses the logarithmic range of the change in letter parameters. The degree-one case of the auxiliary estimate is stated separately. The quarter-product criterion in §8 uses only the zero-parameter law, where there is no change in the odds.
* The real and imaginary estimates in (6) allow noncommuting unitary translates. The atypical bound in (8) is applied to the positive character before inserting the auxiliary correction. The maximum principle for the canceled quotient uses a circle off the possible poles of its separate factors.
* In the central integral one common scalar rotation of the two letter blocks must be paired with a translation of the power angle. The exponent $sp-B+N$ of the auxiliary term makes this legitimate. The uncanceled part of the phase from the main tilt is bounded by $2DR_0$.
* The four costs in the harmonic estimate require empty labels of degrees $s-1$ and $s+1$. The latter can carry a larger individual weight if an odd letter is nearly full. The factor $1/d$ in §6 is retained. In §7 the paired bound uses the old alphabet alone. It applies also when the old even block is absent, with an immediate separate estimate in old degree zero.
* The examples use both parities of the width and the same exterior or symmetric choice for the two signed lists. Positive source multiplicity uses (12) directly on the old list.

## Reproduction

See the [check commands](README.md). The determinant comparisons use floating point arithmetic with an absolute tolerance of $10^{-14}$. Constant, generating coefficient, tilt, character and example tests use exact arithmetic. The large examples check the bounds, without directly computing the corresponding plethysm coefficients. The unrestricted conjecture remains open.
