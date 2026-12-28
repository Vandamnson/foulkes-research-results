# Internal review

The [ordinary argument](Proof.md) and the [Koszul comparison](Syzygies.md) are research drafts. Neither has received independent mathematical review or formal verification.

## What the reduction uses

There is a single positive shear row. The sign of its correction is supplied by the [earlier hook theorem](../hook-classification/Proof.md#2-the-criterion-at-every-gap). The relation term at the very first site count can have negative multiplicities. In particular (5) in the main draft uses a sum of the first two contributions. At one trailing two the two hook multipliers are at least four, so the exceptional length three does not arise.

The new row at $J=1$ starts in module degree two. The sheaf in degree one has first cohomology, and ignoring it would remove the first bracket in the coefficient of $R_1$. In the proof of Lemma 3 the partial derivative in a site slot is normalized by $1/n$. The linear condition in the coefficient variable is necessary at the equality case $j=v$.

The free contribution is taken after removing precisely the Tor tail, with the top two free degrees read from the Euler numerator. The latter has no terms above $n$ even though the resolution of the occupied image can reach $n+2$. When four threes give the scalar exception in Section 5, the preceding site used there has index $J\ge1$, so the free term is available. The cancellation in Section 2 uses only the relation terms.

## Character comparisons

In the pencil proof the two chosen forms have independent directions, so every nonzero combination gives an injection by polynomial multiplication. Exactness at exterior degree zero is unnecessary. The infinitesimal action on the symmetric factor alone need not preserve the two bundles. Identity (8) is an assertion about the constant spaces in a fiberwise presentation. It suffices for the multiplicity bound. Weight four is reserved for the constants, because weight two can already be needed for the positive line degrees.

In the signed relation sum, the cutoff $K=0$ has only the genuineness conclusion of Lemma 1. It cannot occur at a possible negative scalar by parity. The small exception to the bound at weight four has $K=-2$, where weight two alone suffices.

## Reproduction and limits

* The [exterior check](layers.txt) covers 1,540 triples, using the [earlier classification](../exterior-drops/Proof.md#3-the-exterior-differences) outside the finite range. The [hook calculation](hooks.txt) uses the forward differences in (12) and verifies the small products directly.
* In [180 pencil tests](pencil.txt) use $r=X^B$, $t=Y^B$ and monomial bases. Ranks modulo 1000003 give lower bounds on the rational ranks of the stacked differentials and their product. Those ranks add up to the ambient dimension, and the product lands in the joint kernel. Thus the rank tests are exact on these inputs.
* The [algebra tests](algebra.txt) include 260 cancellations at one trailing two and 186 regroupings of the alternating expression with $J\ge2$, including all three cutoff values $-1,0,1$.
* The [ordinary tests](ordinary.txt) use nine tails. At each $s$ they recover the occupied terms by Koszul inversion on pure sites with the one-row correction removed, then invert in binary degree. They check genuineness of the free coefficients, both top free degrees and the first formula without a free part. They also compare 111 ordinary differences against the two-site lower bound. The extraction uses the earlier involution code and a radix larger than the dimension of the full symmetric power at the largest orders in each run.

The test in (2) of the main proof is sufficient. The argument for one trailing two does not establish its sign at arbitrary $w$.
