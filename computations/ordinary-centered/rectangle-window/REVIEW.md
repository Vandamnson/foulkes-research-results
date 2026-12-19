# Review record

Internal check of [Moving a row and more from a Foulkes rectangle](Comparison.md), 19 December 2026. No independent expert review or formal proof is claimed.

## Dependencies and range

The [mixed identity](../mixed-center/Mixed.md) is used in the dual site convention. For site number $n$, reference width $c$ and original inner degree $f$, the required degree difference is $c-f$ and the sign is $\operatorname{sgn}^c$. The sum of the two row counts is at most $n$. The quotient and its harmonic representative are interchanged by orthogonal projection. The [ground invariant lemma](../unequal-rows/Ground.md) supplies the even blocks after the first.

The case $\lambda_a\ge13q$ in (1) and (21) invokes [the earlier transfer result](../disjoint-transfer/Surplus.md). The uniform corollaries use [interpolation](../slot-interpolation/main.tex) for large gaps. The statements and parameter substitutions were checked. These earlier project drafts have not been independently certified or fully re-audited here. Proposition 4 does not require the transfer or interpolation estimates.

The [external stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex) supplies surjectivity onto the product-of-forms evaluations in degree $n\ge d(d-1)$. Both uses require this particular evaluation map. An abstract inequality of multiplicities would be insufficient. Nothing in the paper claims the original canonical map is injective throughout the proposed ordinary range.

## Even width

* In Lemma 3 minimality of the derivative order is essential. It permits all differentiations in the same pivots and forces the preceding gradient to be normal along the entire linear space. The free columns of degree at least two are counted before substitution. Substitution can add new columns but cannot remove any of those existing powers. The argument applies to a linear combination of profiles at once.
* After the $X$ degrees are fixed, the site stabilizer fixes the two marked positions separately. This is why both selected degrees must occur once. The second copy exchanges the $Y$ columns and transfers one $A$ letter in the opposite direction. The altered determinant factor is averaged only over permutations fixing the ordered pair.
* The test polynomial may depend on each minor product. The averaged multiplier must be the same for all those tests. The block sizes are fixed and the averages remove dependence on the other positions. The pair stays in block 1. In (15) every correction raises the block-weighted $Y$ degree. This compares the two copies simultaneously. The $Y$ degrees at individual sites in block 0 are tested only after these corrections are excluded.
* The assignment counts all minors meeting a suffix of blocks. A minor crossing a cut counts once and consumes at least one occurrence in that suffix. The initial block leaves $\beta_1-m$ requests, even if $M>b$. The required capacity is controlled by the first row of $\beta$.
* In splitting a short profile, the retained degrees are forbidden for each new part. Repeated retained parts keep their original symmetry. The small entries and the fixed triple give the factorial upper bound on the number of possible splittings with one output. The two sets of polarized columns are specialized to their respective diagonals independently.
* Proposition 6 applies to the last quotient only. Its Pieri bound uses a nonzero column degree component of a highest vector, which is still highest. It gives no guarantee for the earlier shear projection.

## Odd width

* At width $b$ the alternating mode count concerns a single nonzero monomial. Changing to $c=b+1$ makes the site symmetry ordinary. Excluding the last row from $\sigma$ is necessary for $e+v-h=d$.
* At $D=1$ the three selected bidegrees have no free core choices. Balancing at $D=d$ keeps bidegrees unchanged. At general $D$ the ordered parameters for the last translation have denominator dividing the product of both determinants and the last scalar. The preliminary lift is homogeneous of site degree $b_0$ after padding. Its total core degree is $d(b_0+1)$ including the auxiliary tensor.
* In Lemma 5 the cofactor replacement gives degree $(d-1)m$ per row after the diagonal average. Multiplication by the missing determinant power makes the row permutation average legitimate. A common multiplier comes from a finite-dimensional annihilator argument for all coefficients, so it preserves the dimension of the injected space. The sign cancels because $m+n=b+1$ is even.
* The effective inequality (21) uses $w\le6K+43q+4$ directly. The more restrictive square-root hypothesis in (1) is unnecessary here.

## Recomputations

See [the reproduction commands](README.md#reproduction). Full rank over the indicated prime field certifies full rank over the rationals for the integer matrices in [restriction.py](restriction.py). The deficient quartic example also has an independent dimension upper bound. [The pairing calculation](pairings.py) expands the two Gram matrices for a fixed ordered $X$ profile, before the quotient. [The moment script](moments.py) uses the factorial pairing with a determinant power to integrate holomorphic monomials, then solves the entire family of equations by rational elimination. The control where the equations are inconsistent lies below the lemma's hypotheses.

[The examples](examples.py) expand contractions and mixed raising factors before extracting the two smaller highest weights. Pure core factors are counted separately. With two core letters the number of products of $n$ quadratic monomials of weight $(i,j)$ is $1+\lfloor\min(i,j)/2\rfloor$ when $i+j=2n$. The ten smaller checks compare this extraction with both mixed cycle recursion and direct plethysm. The four larger entries use only the new extraction. [The splitting calculation](splitting.py) tests the arithmetic and constructs one large split. Neither these checks nor the other finite tests establish the asserted general bounds.
