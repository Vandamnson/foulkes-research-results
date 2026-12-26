# Internal review of the harmonic lift

Self-review of [the proposed bound](Proof.md) and [the family](Family.md). Independent mathematical review and formal verification remain pending.

## 1. Model and indices

The two reference differences are $c-b=1$ and $c-a=2$. The target has an extra zero row from padding to $b$, hence a first positive part $c$. The other distinguished row contributes $c-e$. The combined degree in the target core including the auxiliary factor is $2b+v-h+e=2c$. The $\det^c$ extraction is taken on the joint harmonic and shear kernel since that space is stable under the core group. It singles out the desired irreducible multiplicity, with no factor from the dimension of that irreducible.

The limit uses all the unrestricted brackets of (1). An upper bound on $S$ follows by the slice argument at every width. For the assertion of equality we need the separate source lift. The count used to detect independence is the number of brackets containing negative letters, and survives setting all the extra ground coordinates to zero. A higher-count term can land in another list. Reading a hypothetical relation in its least count avoids assuming disjoint supports for the full polynomials.

The only external cases in the odd comparison are $e\ge2$ and $g=0$, covered by the cited project drafts. The even assertion depends on the separate column argument. The unrestricted ordinary comparison and the rank of a canonical map are outside the conclusions of this proof.

## 2. Contractions and poles

The factorial in the replacement following (3) is needed when a contraction lowers the negative degree. At $t=1$ the corresponding centered power has vanishing leading term. The special linear formula uses the slice $G=0$, which is preserved by the contraction operators. Normalizing $Z$ is legitimate because the ground coefficients in that normalization are annihilated by all contractions. The mixed commutator introduces a $C$ operator, already zero on the slice.

The denominator estimate for an entire alternating column uses the explicit rank-one summand over the localization at $\Delta$. For a paired position of a linear bracket the literal replacement alone need not satisfy the harmonic equations. The additional term in (7) makes it harmonic on the slice, and the factor $Q(U,r)$ removes one inverse in the pole calculation. For two pairs in one nonlinear bracket, multilinearity lets the two copies of (10) act on distinct slots. A linear bracket is touched by at most one pair. Thus the denominator calculation never calls for two simultaneous replacements in (6). The construction lifts a chosen spanning basis individually. Independence is detected by the same assignment (13) on the entire algebra.

The [rational examples](shear.py) use a four-dimensional positive space, a height-two column and two singleton columns. They compare a triangular change, an arbitrary prescribed shear and finite translations by the contraction operators on the two cubic coordinates. Varying one ground coordinate at ten negative integers tests a polynomial of degree at most eight. This is a finite diagnostic. In development the two negative controls were invisible after the final contraction of cubics in the tested examples. The script therefore also tests the expression before that contraction, where omitting (7) changes the result under translations, and omitting (9) breaks the degree bound. The proof uses the corrections before projection.

## 3. Degrees and the binary projection

Among the $t=1$ brackets, any with two chosen singleton positions would have to miss the first column. At most $x$ such brackets exist. Excluding the first column even when it has height one is why (8) uses $\max(1,\sigma_2)$. The numerical bound includes the auxiliary degree when pairing odd degrees and reserves two degrees three only when available. The last table uses $2p\le4$ and records all exceptions to the general estimate. The [list test](budget.py) checks a relaxation using only the necessary number of nonempty positive slots.

The full scalar of (4) is normalized before placing directions into groups. At (13) each odd direction contributes a single unpaired coordinate. This includes the auxiliary letter. The parity of the group sums makes both exponents $r$ even. The nonvanishing assertion uses the inequality on their **sum**, since either group separately could leave too few terms to meet the other group. The [binary test](determinants.py) also checks that the pairing vanishes beyond this inequality on the same specialization.

In the family, first-column alternation imposes the exterior powers on the negative side. The height test in the vertical Pieri rule forces every added box to make a new row. The two degree-eight invariants used in the last step are checked on the restricted locus $F=QU$ at fixed $Q=uw$. Independence on arbitrary quintics alone would not suffice.

## 4. Finite character check

The [calculation](hooks.py) uses the finite [mixed expression](../binary-stability/Comparison.md#3-character-extraction-at-finite-width) before taking the small Schur coefficients. Evaluate the two alphabets at formal differences $z-u$ and $x-y$. In the first alphabet a nonempty hook gives
$$
            s_{(p,1^q)}[z-u]=(z-u)z^{p-1}(-u)^q ,
$$
and a shape containing a two-by-two square gives zero. This follows by expanding in a one-letter alphabet and a negative one-letter alphabet, which removes a vertical strip leaving one row. At fixed size, summing the coefficients with $z$ exponent less than $p$ telescopes to the required multiplicity times $(-1)^{q+1}$. The second alphabet works the same way. A positive monomial contributes a reciprocal factor to a symmetric algebra and a negative monomial a numerator. Exterior correction factors reverse these signs.

For a binary constituent of total degree $2k+2$ the balanced swap invariant contributes exactly for even first part, and finite width also requires first part at most $b+1$. The script takes consecutive weight differences before this cutoff. An early check omitted a possible positive core exponent from the exterior correction involving $H\otimes X$. The range now includes $v$ extra positions. All [15 comparisons](hooks.txt) agree with the earlier independent weight and orbit enumerations, including direct ordinary plethysm at the smallest width. The three larger examples use the specialized hook method only.
