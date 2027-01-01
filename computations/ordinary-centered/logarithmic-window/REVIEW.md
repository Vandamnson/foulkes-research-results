# Internal review of the logarithmic estimates

This is an internal review by the drafting system and additional model instances. The new arguments and their earlier inputs are awaiting independent mathematical review. There is no formal verification.

## Parameters and dependencies

The [preceding two-row comparison](../transverse-weights/Proof.md#1-statements) reduces the ranges needed here. For $\lambda_3\le a$ it gives a logarithmic gap and variation, an $O((\log a)^3)$ third-row deficit, a lower bound $K\ge a/4$ eventually, and a polylogarithmic $k$. Under the separate low-variation hypothesis only the upper bound for $k$ is required in the large-excess branch. For that branch the median and $k=o(a)$ follow from the earlier [polynomial-gap corollary](../corner-response/Proof.md#1-statements). No first-row margin is imposed in the binary construction.

Two review passes on the integrated assignment and comparison arguments found no obstruction. The input proofs, including the earlier centered reduction, projection-to-orbit bookkeeping, and symmetric binary covariants, were treated as hypotheses. The checks focused on the changes specified below.

## Simultaneous projection

The deletion rate includes a square. The inverse estimate controls the conditional square of a directional quadratic form even with one pinned index. This makes the bound on the expected directional maximum integrable. In the coupling argument the pinned rate is hypothetical, and the timing comparison is imposed only until the delay threshold is reached. The conditions used to test that pinned path do not depend on the pinned exponential threshold.

The good time event in Gram may depend on the scalar data. Its probability $1/25$ leaves more than $1/50$ after the matrix and count losses, without independence. The matrix grid gives additive error $o(\alpha)$. Compression respects the original isotypic projectors, and the comparison with the complement in a rectangle is made after adjoining a separate block. The local Gaussian event is invariant under both unitary groups on the selected block, so the tail bound passes from a highest polynomial to the entire indicated subspace. The union cost $O(T\log K)$ is smaller than the exponential rate $\alpha Q$.

## Scalar positions

The fixed-interval design may move only zero-cost indices earlier. The grouped-color design keeps the zero group fixed, and within any group the assigned color is at most $1.01$ times the input color. The key strip bounds are $1.01\cdot1.21\cdot0.68<0.9\cdot0.95$ and $0.81\cdot0.95-1.01\cdot0.68>0.95/20$. The catalogue counts all exponent lists before removing exceptions. The assigned position with its color recovers the old tag. The low-density proof for small excess uses the [smaller residual degree estimate](../carrying-exponents/Proof.md#2-reduction-to-a-scalar-estimate).

In the few-class argument, the split block is free of symmetry on the source side and carries the required sign character on the target side. The ratio interpolants in Small use $b'(b'-1)$ linear factors in squared minors. Padding to $(b')^2$ uses exactly the removed columns. The fixed test matrix is invertible on a dense open set of orbits.

## Deficient sets

The larger deficient set is retained as indexing data even if the same raw weight occurs for two different sets. Each deficient label receives one transfer from each added direction. It keeps a scalar position no higher than its original exponent. The binary reserves have even total at each site. Fixing the sizes, sums, number of rich labels, total scalar cap and string order costs a polynomial, making test counts uniform. The projection on the smallest set acts only inside the complementary map. The outer probes are inverted before passing to the quotient by powers of the binary coordinates. The remaining inverses use coefficient fields disjoint from the truncated variables.

An early graph description would have disallowed every edge touching the deficient set. This is too strong. The final construction combines those sites into one vertex for matching, forbidding just the edges with both endpoints there. The [finite test](nested_check.txt) includes instances where incident edges are necessary.

## Scope of the checks

During development a small assignment example with $T=2000$ and nine geometric stages did not have the claimed spare capacity after rounding. The proof uses $J(C+1)=o(T)$. The final example with $T=10000$ checks the required rounding allowance explicitly. This illustrates why the asymptotic comparisons are not finite cutoffs. See [the reproduction instructions](README.md) for all checks.
