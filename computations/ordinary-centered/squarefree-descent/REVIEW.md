# Internal review

29 December 2026. The arguments here and in the project inputs await independent mathematical review and formal verification.

## Recovery

* On a test list, the criterion $\partial_\eta^2 q_i=0$ allows exponent zero or one in a common direction. The determinant character fixes their sum. Retaining all squarefree coefficients permits different sets of positions in different terms.
* The equations for $\ell=c\xi+\eta$ on the marked list have separate terms of $z$-degrees zero and one. The first exclusion in Lemma 2 gives the unique projective point. Only marked entries supply the linear terms in the chart of this point. The second exclusion ensures reducedness there. In [the calculation](projectors.txt) the example with two marked $ze^2$, two marked $z$ and an unmarked $f^4$ has just one direction but eventual corank two.
* The signed minors used before equivariance can vanish on other lists, which is allowed in (3). Equivariance uses a section on a closed orbit. The submodule of all admissible maps has a constant-rank evaluation image on that orbit. Lifting an invariant section through this submodule preserves admissibility.
* The scalar restrictions form a module over the image of the upstairs ring. The Nullstellensatz first supplies inclusion in the ideal they generate in the larger downstairs ring. Multiplying by a high enough additional power is what moves the coefficients into the image.
* For list length uniformity the short-list restriction and extension by ignoring entries both preserve admissibility. Taking the orthogonal projection away from the image can move a function out of the ideal power. Its short-list restriction still belongs to the short image, which suffices.
* Mark counts in a bundle are specified only in total. Each whole copy is a relative invariant of the same determinant power. Marking the first copy completely ensures the tangent exclusion even when the number of labels exceeds the number of brackets.

## Ordinary comparison

* At the receiver, $K=6(p+1)$ brackets use three powers of its column and force three other marks outside $S$. The remaining $K-6$ marks leave $h$ donors in $S$. This yields $|Z|=D_0+5-h$. A different receiver misses at least two entire groups forcing the same mark $u$.
* The common strict donors avoid five specified slots. The equal-degree reversal takes place after these donors have transferred and before applying the commutator. In the odd case $|Z|$ can be less than the complement width. One still obtains a repeated part with bounded exceptions, which is sufficient for the earlier comparison.
* The isolating substitution takes place after the receiver polynomial has been proved zero. Its first $a-r$ coordinates have cofactor degree $a-r-1$ in derivatives. All equated expressions use commuting differential operators. The additional brackets are paid for with disjoint copies of the original polynomial.
* For uniformity over all degrees, the finite list comes from the polynomial ring on a fixed number of rows. Taking multidegrees and averaging the multipliers preserves the support of each original factor. The final $B$ is chosen for the given vector. Nothing here proves injectivity of the averaged transfer, or squarefreeness of a second row.
* The rank-three checks include a six-label column list with rank 15 out of 40, and a seven-label list with rank 54 out of 62. All retained ranks use rational elimination. The example with five labels of degree three shows the potential loss in passing to two rows.
