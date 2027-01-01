# Internal review

The following checks apply to this research draft. The reviewers were other model instances. This is an internal mathematical audit with finite tests. External mathematical review and formal verification remain pending.

## Scope and dependencies

* The assembly uses the earlier [polynomial-gap corollary](../corner-response/Proof.md#1-statements), [covering criterion](../all-height-excess/Cover.md), and [midpoint theorem](../carrying-exponents/Proof.md). The proof here is conditional on their correctness. The $k<E/3$ branch uses only the first version of the midpoint test.
* For $q\le a$ the covering area really is $B-a$. The first two rows coincide in the example family, including at zero deficit $E$. The size, even parts, positivity of the source and the median formula were rechecked separately. At small parameter values the formulas need not give a partition. The family assertion in Section 4 is eventual.
* Small variation with unrestricted $q$ gives $q=O(a\log a)$ in the failure reduction. It does not imply that every shape with $q>a$ has small variation.

## Checks on the two constructions

Two separate reviews covered the one-coordinate calculation, the marked averages and the large-variation proof. The coordinate threshold uses the complement in width $a$. The line degree agrees with the maximal raw degree even in the centered realization. It suffices to project at one site on invariant vectors. Interlacing loses at most $2a$ in total variation, so the stabilizer estimate is available. The trace estimate uses [the earlier real flag calculation](../carrying-exponents/Variation.md#1-the-trace-of-a-permutation).

In the bounded-$k$ case the centered site count is $j=b-1$, the rank is $j-1=b-2$ and the remaining scalar degree is $B-a$. The [marked lift](../marked-restriction/Proof.md#1-the-restriction-theorem) applies with the roles of $a,b$ exchanged. There is strict spare degree at each site, so its boundary condition is vacuous. The shear degree can equal $a$. Keeping the product of the two adjacent cap sizes in the scalar dimension bound covers the transition at $k=1/2$. The entropy ratio is at most $27/8<4$ in the limit under consideration.

The small-variation argument was checked first with one donor for both anchors and then with the distributed transfer. The grid changes preserve the required means, covariance bounds, common rotation for positive costs, and the independent terminal sample in [Stages](../carrying-exponents/Stages.md). The torus weights are preserved through the nested projections. Exceptional and peeled classes admit a decoder at fixed output and record. The first added row keeps enough weight at $y$ to treat all deficient sites.

For the distributed transfer the two donor groups have size $m=o(a)$ each. Existence of disjoint groups is an eventual requirement. A binary specialization is used on the matrix alone. It isolates one pair and preserves independence on the entire sum of supported weight spaces. Each infinitesimal correction cancels hits to already changed slots. Transfer and filter costs add to $2t$ per ordinary site, including sites outside both groups. The auxiliary degrees are kept until contraction with the tags. The binary spanning and variance bounds come from [Center](../carrying-exponents/Center.md).

## Finite checks and corrections

During development a test initially treated every small input from the asymptotic family as legal, and another assumed disjoint donor sets existed even with very small transfer parameters. The final grid test checks both thresholds. The first implementation of Weyl extraction used the opposite shift in the weight. The corrected shift is $\lambda_i-i+\pi(i)$, and triangular extraction by horizontal strips independently reproduces the reported values. These were test issues. No proof step uses the initial numerical output.

See [the replay instructions and scope of each test](README.md). Finite examples cannot certify the uniform asymptotic statements.
