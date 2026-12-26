# Internal review

Self-review of [the proposed comparison](Proof.md) and [the root lemma](Roots.md). Independent review and formal verification are pending. The proof uses the earlier disjoint transfer, signed model, padding, interpolation, gap and interval drafts. The tests below do not independently validate those inputs.

## Boundaries of the reduction

The even consecutive case with $t=2,3$ uses two earlier results to exclude different boundary configurations. At $k=h$ the full exterior power may have a persistent stabilizer, even when the distance tests are strict. This case goes to the [upper offset two](../upper-two/Proof.md) before applying the root lemma. At an opposite-parity equality the smaller shifted degree has odd parity. In dimension $f=3$ the rank bound excludes degree three. Thus the degree-four estimates apply in that dimension despite the different parity in the earlier statement.

The contradiction by subsequences gives no numerical onset. In the reduction to a single omitted row the upper bound on newly counted lengths uses the fixed $K$ and sublinear total excess. The convergence of the penultimate length uses the new result for every fixed positive margin. Neither conclusion applies directly with growing offsets.

## Stabilizers

The root lemma uses the maximal torus of the connected compact stabilizer, with the row basis also diagonalizing the moment. For a crossing root at a class of size two, both the root and its adjoint must kill the vector. This gives two independent constraints when the outside space has dimension two. The special unitary group on that outside plane then fixes the vector. A diagonal torus in it commuting with the original maximal torus places the plane on two actual coordinate positions. Omitting this last step would only give a statement in a potentially different basis.

For the unequal two-position calculation, if $|P|>|Q|$ and $|P|\ge h+2$, an exchange using a letter in $Q\setminus P$ might give a negative *low* set when $Q$ is low. The proof instead uses the size difference to find a letter of $P$ outside $Q$ and the pair class. The deletion from $P$ and addition to $Q$ then both have high size. At $|P|=h$ the two operations have different sizes and the low outputs are counted separately.

The support calculation tests a stronger numerical bound counting every negative one-step replacement compatible with the class restrictions, even if no root realizes it. Its finite grid fixes sorted row values in $[-2,2]$ and runs over zero levels containing a high subset, with variation and a negative subset. Larger supports are sampled. The explicit tie samples allow multiple low singletons. The implication $k=4$ needs the rank-one low sector of the application.

## The exceptional point and the equations

In the equality case the high size is three and the order of the moment eigenvalues can be restored by a unitary permutation. The replacement point uses distinct row coordinates and orthogonal core forms. The two pure-cube and mixed cubic contributions to the core moment are weighted using unit monomials. Their common stabilizer must preserve the low line and its perpendicular plane. This leaves only scalar core action even at repeated moment eigenvalues.

For the upper endpoint $h=k-1$, the constants in the previous equation argument were stated in a larger dimension range. The new application checks the rank, available copies at each pivot, omission for parity, finite-order avoidance and dimension margin separately. At four positions the linear coefficients alone leave a one-dimensional kernel in the last contraction system. The joint minor includes cubic coefficients. The order projection and recovery of the input use the earlier ordered normalization unchanged.
