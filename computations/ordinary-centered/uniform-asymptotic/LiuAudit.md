# Review of the bounded-excess input

The external result reviewed here for the first reduction is Theorem A of Mingchang Liu,
[*Foulkes inequalities near a rectangle*](https://hexagonmath.org/pdf/2612.05492v3#page=1).
For each fixed $C>0$ it gives
$$
 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
 \quad\text{if}\quad
 0\le b-a\le C\log a,\qquad
 \sum_{i=1}^a(\lambda_i-b)_+\le Ca\log a
$$
for all sufficiently large $a$, with $\lambda\vdash ab$. For more than
$a$ nonzero rows the left side vanishes. The onset may depend on $C$.

This is a mathematical reading of the proof, with selected steps recomputed.
I read the [first version](https://hexagonmath.org/pdf/2612.05492v1) in
§§2–4, §7, §8 and Appendices A and B, and checked the estimate (5.1)
where it is used. I also checked that the [second version](https://hexagonmath.org/pdf/2612.05492v2#page=1) states the same Theorem A. I compared the relevant passages of the first version with the
[third version](https://hexagonmath.org/2612.05492v3), including its
expanded explanations of the exchange estimate and the assignment sums.
I found no obstruction to the stated application. This review does not
certify every intermediate estimate independently or provide a formal
verification. This review does not cover the quantitative Theorem B or §9. The
second reduction in the main proof uses Corollary 9.1, which depends on
Theorem B as well as Theorem A.

## What was checked

* The split between Proposition 7.1 and Theorem 8.1 uses one fixed positive
  exponent chosen after $C$. At the boundary either part applies. The
  case $a=b$ is equality. Choosing this exponent gives no effective
  finite cutoff.
* In [§§2–4](https://hexagonmath.org/pdf/2612.05492v3#page=3) I checked
  the determinant character, the truncated Koszul gap and its use for
  additivity, the two interlacings, and the width test. In particular
  harmonicity is used in the power-sum cancellation before splitting into
  local degrees. In [§7](https://hexagonmath.org/pdf/2612.05492v3#page=21),
  the small-degree application takes $K_0=a^{3.1\tau}$ and
  $H_0=\lceil a^{4\tau}\rceil$. Then $H_0^2K_0/a=o(1)$ and
  $K_0H_0/\alpha_1=O(a^{-10.9\tau})$ using $\alpha_1\ge a^{18\tau}$.
  The transfer estimates and the gap on the low positions apply at every
  intermediate charge. I checked the recovery costs in the three terminal
  cases, especially §7.7. The random choices are averaged with the old
  lower state fixed. The ratio in the changed-hole sum is
  $a^{o(1)}H^2a^{-\tau/2}=o(1)$, and in the small-angle marker exchange
  the two powers sum to $-0.3\tau+o(1)$ on the $H\log a$ scale.
* In [§8](https://hexagonmath.org/pdf/2612.05492v3#page=33) I checked
  the two cuts, the exceptional small crossings, the signs of the fresh
  determinant and the inversion in §8.3. A permutation of the new letters
  gives sign exponent $w+p+q\equiv A\pmod 2$. After inversion a mixed
  difference in $D-h$ variables needs at least
  $\lceil(D-h)/2\rceil$ one-leg or two-leg factors. This is the reason
  the estimates apply to the alternating sum. A relative estimate for
  each unsigned moment separately would not suffice.
* For §§8.4–8.7 and [Appendix A](https://hexagonmath.org/pdf/2612.05492v3#page=60)
  I checked the normalization of the full cell, the occupation bounds
  on the same frame, the sparse shift, and the support accounting in the
  contraction. In the exchange estimate of §8.5, one uses the trivial
  unitary bound below $100D'/\tau$. Above it the exponent after the
  dimension cost is at most
  $(-0.22+\tau/4+5\tau)\tau D''<0$.
  For the prescribed long list in A.1 the exact first-axis occupations
  can be conditioned on by complementary unitary equivariance. The
  resulting scalar squares sum to the initial success probability.
  In A.3 a mixed collision keeps the derivative on the left of the
  creation. The estimate on the number of locations applies to the sum
  over distinct assignments, before separating collision terms. In A.4
  the second position count acts on that resulting vector, so it needs no
  support claim about an individual collision. The term with two hard
  steps on an admitted site has the same leading coefficient $2$ as
  the correction with opposite sign. The open sparse index bounds are
  taken in Hilbert norm.
* For the remaining crossings I checked the degree and parity conditions
  in [§8.8](https://hexagonmath.org/pdf/2612.05492v3#page=48) and
  [Appendix B](https://hexagonmath.org/pdf/2612.05492v3#page=74).
  In the binary case the net order at the rank-one divisor is at least
  $(a-K-\sigma_1-\tau_1)/2$. In the cofactor argument the marker
  degree at a root exceeds the extracted ordinary degree by one,
  eliminating every permutation that moves the root set. The transfer
  at equality uses both directions of a two-letter string.
