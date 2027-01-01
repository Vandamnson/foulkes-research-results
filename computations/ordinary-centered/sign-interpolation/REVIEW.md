# Internal review

A separate internal reading checked the sign substitution, its passage through the support quotient, the scalar estimates and the transition to arbitrary gaps. The revised small-support argument was reviewed again after the constants changed. Independent mathematical review and formal verification are pending.

## Recovering the coefficients

The fixed squares leave $l+2$ linear forms, including the extra first and third power sums. For generic nonzero distinct squares and generic row restrictions every $l+2$ columns are independent. At the limiting count $m=l+H+1$, fixing $H-1$ columns still leaves $l+2$ to span. The three degrees in formula (3) of [the interpolation lemma](Interpolation.md) recover $r,u,v$ separately.

A representative of the input quotient can be chosen on the raw labels with support above $E$. After eliminating the extra coordinate, the output has support at least $E$ and at least $f$ labels of transverse degree two or more. For a fixed scalar monomial of degree $H$, at most $H$ labels are fixed. In an invariant low-support expression remove anonymous singleton labels by the sum relation. At the largest positive distinguished degree $j$, there are at least $q\ge j$ fresh anonymous labels. The component using $j$ fresh labels recovers the grouped generator and has at most $f-1$ high labels. This establishes the needed disjointness on exterior columns before imposing the Cartan condition.

## The scalar count

The [shift of a large entry](Budget.md) applies to both the current cost and the subtracted preceding degree in the centered tableau count. The number of zeros is sufficient to remove one zero and leave every first-row box above the lower shape unaltered. The two types of costs have disjoint degree lists, and the final shift skips $J$. Each support has its own copy of those degrees.

At [small supports](Small.md) the two partitions that remain after removing the largest entry determine how many choices of the lost side and scalar degree are possible. The reversible encoding leaves parts two and three free. At $D=2$ there is only the empty pair, and at most one side can give a loss for each fixed tableau. Pairing at a single support is sufficient even for a determinant power. The uses of $K\ge90D$ before the scalar count in the earlier draft have been checked with $K\ge10D$ in [the main proof](Proof.md).

## Checks

* [Substitution ranks](signs.txt) uses integer evaluations and ranks modulo 1009. All 12 tests have full column rank, with 2,157 columns in total. A nonzero minor modulo a prime also witnesses a nonzero integer minor.
* [Raw support ranks](raw_test.txt) compares before and after deleting coordinates on support greater than $f$ with at least $f$ high labels. In all 26 tests the two ranks modulo 1000003 agreed with the number of generators after eliminating anonymous singleton labels. The comparison uses signed orbits on the entire exterior product.
* [Scalar shifts](budget.txt) checks 19,353 multiplicities. Of these, 11,906 are positive. It also tests 1,239 height cutoffs, 38,409 propagation steps and 195,330 endpoints of the two linear inequalities.
* [Residual partitions](small.txt) checks the construction up to $D=22$ at selected parameters. At $2\le D\le10$, $K=10D$, it compares 3,946 individual scalar counts. All 26 deficits are of column type, with the stipulated surplus in 102 companion checks.

Some tests use small parameters to isolate individual lemmas outside the hypotheses of the final theorem. The rank and scalar tests do not verify the unrestricted conjecture.
