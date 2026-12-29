# Review of the simultaneous receiver argument

Internal review by OpenAI Codex, with separate agent readings of the initial argument and a further pass through the assembled proof and sharper constants. Independent mathematical review and formal verification are pending.

## The two kinds of tensor

Differentiation in Section 2.1 is on the dual space, so each derivative leaves a vector output. The exponents on the first $N$ rows have the required row sums. The column deficits are $c$ on the first $N$ columns and $R-N$ on the rest, summing to $cR$. The truncated polynomial identity holds over the algebraic closure, including matrix sizes larger than the characteristic. The resulting coefficient is nonzero over the integers. Even $R$ gives the same sign for every assignment of the missing letters.

The receiver arguments are vectors, so Section 2.2 is necessary to get a functional on them. All alternating sets together use an even number of determinants, including empty sets completed by basis columns. Each symmetric sublist uses the squarefree functional. The total number of complementary letters is the same for every color. In each Specht copy the polytabloid has nonzero coefficient at its own tabloid after the row-segment average, and the projected orbit span is closed under all argument permutations after taking translates. This handles multiplicities. The probe normalizations in (2) are given explicitly, since rescaling clean probes multiplies the value by the product of their scalars.

## Changes of receiver set

The proof uses no formula for the value of a test at an arbitrary changed probe. In Section 4 a hit in a block on as many labels as its order forces all full hits into that block. In the first support test, if the hits avoid the auxiliary blocks, each affected test uses at least $(G-3)/2$ full probes. In the second, the pair count leaves at most one extra old probe to track when a distinguished extra label is a receiver. At the intended receiver set all remaining donors and the extension cost $gX$ agree with the cofactor rule. The transfer and cofactor rules are inherited from the [earlier draft](../varying-penultimate/Proof.md#1-ordinary-profiles-and-transfers).

The two-list coefficient uses the same real coefficients in both factors. The independent column multinomials produce an actual sum of squares with a positive constant term. For the revised constants, (5) gives the three lower bounds on spare occurrences per supplying group or anchor. Each exceeds $2.6W$, and the cost is below $2.1W$ per supplier. The two-anchor case needs a separate all-auxiliary block for each of those anchors. In the other cases one of the two supplying groups is untouched. This yields two tests whose prepended columns all supply $x$. Among them at least one is evaluated at clean probes and excludes any displaced receiver.

The [five finite tests](README.md) address distinct ingredients. They cannot by themselves verify the general theorem or the previous results on which it depends. The proof gives no linear-cost construction of (2).
