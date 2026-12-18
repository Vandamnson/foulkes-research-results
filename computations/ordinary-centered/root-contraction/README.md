# Ordinary Foulkes by comparing generators

Local research drafts, 13 December 2026. Byline blank for review. Independent mathematical review and any formal verification remain pending. **The unrestricted ordinary conjecture remains open here.** These arguments do not establish injectivity of a canonical transfer map.

## Main development

Take $a\le b$ and $\lambda=(A,B,\nu)\vdash ab$. The comparison is always from $h_a[h_b]$ to $h_b[h_a]$.

**For arbitrary lengths**, [Adjacent.md](../super-characters/Adjacent.md) gives a quotient representation for every third part at most two at gap one. [Shifted.md](../super-characters/Shifted.md) gives a positive formula for binary weight coefficients at every gap in the same tail range. It proves individual inequalities when the top two rows are sufficiently far apart. Moving the centers to zero in that formula would change the coefficients.

**For three rows**, [Three.md](../super-characters/Three.md) proves the individual inequalities for $(A,B,3)$ at every gap by a positive Gaussian decomposition. [Four.md](../super-characters/Four.md) treats $(A,B,4)$ at every gap by five Laurent identities and nine small checks, using the known result for $a\le4$.

**For any fixed tail**, [Interpolation.md](../super-characters/Interpolation.md) bounds the Laurent support after normalizing both orientations by a factorial ratio. It gives a finite test of proposed identities for $a,b\ge |\nu|$. The test requires a proposed formula with controlled support. It cannot extrapolate signs alone.

**For full length**, [Width-four.md](Width-four.md) extends the full-length result to every $\lambda_3\le4$ at all gaps. For third part four it uses a finite verification and a propagation argument that increases the number of threes. The other notes provide the reductions used there.

1. [Width-three.md](Width-three.md) gives an all-gap proof draft when $\lambda$ has exactly $a$ rows and $\lambda_3\le3$. The key case has all tail entries three except a single final one or two. There can be an extra source generator in degree $a+1$. The calculation proves an upper bound on those generators, finds enough independently usable target copies, and propagates the comparison to every larger degree. The target multiplicities are certified for all $a\ge5$ by finite differences with a proved quasipolynomial bound. Small outer degrees use [Ikenmeyer, Corollary 1.4 and introduction](https://arxiv.org/pdf/1509.04957#page=2).
2. [Generators.md](Generators.md) gives the general finite sufficient test at full length for $m=|\nu|\ge a$. For third part four let $\nu=(4^p,3^s,2^t,1^r)$. The all-gap conclusion holds if $r\ge3$ or $p-t-r$ is outside $[-3,1]$. Within that strip only the first extra degree needs comparison. All its profiles through $a=10$ pass the stated test. [Split-row.md](Split-row.md) constructs a projected subspace proving the comparison throughout the strip for $t\ge40$. The residual patterns $p\le42$, $r\le2$, $t\le39$ are addressed by [Width-four.md](Width-four.md).
3. [Incidences.md](Incidences.md) proves generation under two conditions on the incidences of the large minors. It works also with missing rows and is used in the first draft.
4. [Contraction.md](Contraction.md) uses a restriction map to obtain a rational Catalan factor in adjacent comparisons. The odd-tail result under coprimality uses [Stucky, Theorem 1.2](https://arxiv.org/pdf/1812.04578#page=2). The pole example explains the limitation of cancellation alone.
5. [Parity.md](Parity.md) handles odd tail size under the mixed-rectangle hypotheses of [Mixed.md](../common-roots/Mixed.md). For odd gap $d=b-a$ it proves the comparison through $h+(d-1)/2\le128$, where $h=a-\ell(\lambda)$. It uses a finite calculation on exterior powers and has no coprimality restriction.
6. [One-two.md](../super-characters/One-two.md) is independent of the full-length reduction. It gives an exact ordinary difference at $(A,B,2,1^{k-1})$ of any allowed length, and proves positivity at gap one, gap $k$, and a coprime range.

The bundled copies of [Many.md](../common-roots/Many.md) and [Mixed.md](../common-roots/Mixed.md) correct a shuffle argument in the earlier review archive. A displacement of one at the final transverse index can coexist with a displacement of two at the beginning. Counting the inversions of the first binary index repairs both proofs under their original hypotheses. The source examples for this issue are included in the shuffle enumeration below.

## Reproduction

Run from this directory with Python 3.10 or later and assertions enabled. No external packages are used.

~~~sh
python3 -B reproduce.py
~~~

This checks SHA-256 hashes, runs each calculation below, and compares the output byte for byte. It can take several minutes. The earlier package in the neighboring directory has its own reproduction script. Its seven comparisons were rerun after the shuffle correction.

| Output | Evidence |
|---|---|
| [exchange.txt](exchange.txt) | All 580 propagation starts, lower bounds for the shorter tails, and three direct comparisons. |
| [involution.txt](involution.txt) | Separate ordinary Weyl calculation for all three direct fallbacks. |
| [adjacent.txt](../super-characters/adjacent.txt) | Symbolic Laurent identity, character comparisons by involution and by ordinary cycle traces. |
| [four.txt](../super-characters/four.txt) | Five polynomial certificates, nine residual checks and ordinary comparisons for a third row of size four. |
| [three.txt](../super-characters/three.txt) | Symbolic identities and ordinary comparisons for a third row of size three. |
| [shifted.txt](../super-characters/shifted.txt) | Kernel telescoping and two checks of the full shifted formula, including length beyond the source. |
| [one_two.txt](../super-characters/one_two.txt) | Quotient and factorization checks with two ordinary character calculations. |
| [placement.txt](placement.txt) | Coefficient signs, including a zero before and nonzero value after the two-square correction. |
| [width_three.txt](width_three.txt) | Positive initial values and nonnegative forward differences on every residue class in the theorem. |
| [width_four.txt](width_four.txt) | Exterior branching for 5,980 profiles and the remaining target checks through outer degree ten. |
| [split.txt](split.txt) | Direct coefficient expansion after splitting one row, integer bounds and sample Gaussian checks. |
| [checks.txt](checks.txt) | Separate cycle and Weyl computations, direct shuffle and incidence enumeration, contraction identities on free and projected modules. |
| [parity.txt](parity.txt) | 8,128 successive exterior differences tested with exact integer coefficients. |
| [probe.txt](probe.txt) | Coprime quotients and an abstract example showing that cancellation is insufficient. |

## Review priorities

Review the source and target constructions independently. In the source, the Koszul argument bounds cokernels and need not give a minimal generating set. In the target, the independence argument uses the projection retaining positive transverse degree at every site. An inequality between unprojected spaces in the first new degree would not by itself justify multiplying it onward. For width three, also check the two-double-site contribution to (5) and the sign of the second equation term in (6). For width four, check the restriction of an exterior power of a symmetric square, the specialization that forces every square site, and the tensor-product rank assertion in Section 3 of the split-row construction.

In [Width-four.md](Width-four.md) check the exchange of a low site with the last determinant site, the exceptional alternating correction in Section 2.3, and the rank argument for fixed independent binary vectors in Section 2.4. The finite arithmetic rests on the uniform propagation in Section 5.

The current method at full length does not compare the generator spaces for general $q$ and does not infer a bound for arbitrary shorter partitions. A failure of any of the sufficient tests would require separate work on the actual multiplicity difference.
