# Ordinary Foulkes three boxes above mean two

Research draft of 1 January 2027, developed with OpenAI Codex. Proposed proof over $\mathbb C$. Independent mathematical review and formal verification are pending.

Let $1\le a\le b$ and $\lambda=(A,B,\nu)\vdash ab$, with $m=\ell(\nu)$. Set
$$
 f=\#\{i:\nu_i=1\},\quad N=\sum_{i=1}^m(\nu_i-2)_+,\quad
 \rho=\nu-(1^m),\quad k=\ell(\rho).
$$

**Theorem.** If $m\ge48,\ |\nu|=2m+3$ and $f\ge12$, then
$$
                    [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
There is no restriction on the gap or on the two leading rows beyond the partition conditions. Indeed $N=f+3$ and $k=m-f=m+3-N$. Thus the hypothesis on the ones is exactly $N\ge15$. The two extremes $\nu=(m+4,1^{m-1})$ and $\nu=(m+3,2,1^{m-2})$ are both included.

## Proof and organization

In the binary calculation a site is occupied when it contains a letter beyond the first two. Fix the number of occupied sites and compare the two binary characters. The new issue relative to [the preceding layer](../two-above-mean/Proof.md) is that multiplication between successive twists of the first cohomology can be nonzero. The comparison must account for the image of this multiplication.

1. For $k\ge5$ the [main comparison](PlusThree.md) applies. At the first count $s=m+2$, [the calculation with alternating sites](Fermion.md) identifies the multiplication as a map factoring through binary contraction. [The binary inequality](MarkedString.md) gives the required sign, including its two boundary shifts. At $s=m+3$, [the equality case for the projection](SecondSlice.md) treats the extra cohomology row. At larger counts the earlier projection applies. [The consecutive twists](ThreePair.md) give the comparison for the relation terms.
2. For $2\le k\le4$ and $\rho_1\le m+1$, the [supplement on the site cap](CapRestore.md) restores a coefficient lost when a positive site reaches its degree bound. It also treats a generator above the usual generation range.
3. The remaining cases have $\rho_1>m+1$. Since $|\rho|=m+3$, the list is $(m+3)$ and $(m+2,1)$. The [endpoint argument](Ends.md) proves the comparison in both cases. This exhausts the partitions under consideration. $\square$

The comparison is for ordinary multiplicities. It does not assert injectivity of the canonical map or cover every tail of size $2m+3$. The [reproduction instructions](README.md) identify the finite certificate in the endpoint argument and two supplementary tests.
