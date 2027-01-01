# Which predecessor rows can occur?

Work over $\mathbb C$. Put $X_{n,b}=\operatorname{Sym}^n(\operatorname{Sym}^b V)$, and let $K_{n,b}$ be the kernel of its canonical map to $X_{b,n}$. Write $x_{n,b}(\lambda)$ and $k_{n,b}(\lambda)$ for Schur multiplicities in $X_{n,b}$ and $K_{n,b}$, respectively. Use stable dimensions. Let $b\ge n\ge2$, $\lambda\vdash nb$, $\ell(\lambda)=n$, $l=\lambda_n$, and $t=\min(l,n)$.

## 1. A projection onto one last part

On the highest space of type $\lambda$, perform the common transfer of [the theorem](Top.md). Decompose the old slots of the output into isotypic parts and keep only shapes $\nu$ with
$$
                     \nu_n=l-t=\max(l-n,0).                            \tag{1}
$$
This projection is injective except for [the exceptional line](Top.md#6-the-exact-loss-on-the-exceptional-line). There it has kernel of dimension one, and including also $\nu_n=1$ restores injectivity.

Indeed the transfer is letter equivariant and its output lies in $\operatorname{Sym}^n V\otimes X_{n,b-1}$. By Pieri, $\lambda/\nu$ is a horizontal strip of size $n$. On each old-slot type, the largest last-coordinate degree of the receiver in a nonzero highest vector is exactly $l-\nu_n$. To see this, at the largest such degree the old-slot coefficients are annihilated by every raise from the last letter. A receiver raise could contribute at that degree only from a higher degree. The common kernel of those old-slot raises on a single old type has last-letter degree $\nu_n$. In fact any nonzero weight slice in this common kernel can be further raised among the first $n-1$ letters to reach a highest vector without changing the last-letter degree. This is the [old-slot calculation](../pair-orders/Orders.md#4-several-receivers-and-the-number-of-last-letters). Distinct old types cannot cancel since their projections commute with changes in the receiver.

For $f=x$ or $k$ we obtain
$$
 f_{n,b}(\lambda)\le
    \sum_{\substack{\lambda/\nu\text{ horizontal of size }n\\
                      \nu_n=\max(l-n,0)}} f_{n,b-1}(\nu)
             + \mathbf 1_{\text{exceptional type}} .                 \tag{2}
$$
For $K$, this follows because a polynomial vanishing on split forms still vanishes when one factor is prescribed and the cofactor is split. Equivalently, common transfer on that kernel has old-slot coefficients in $K_{n,b-1}$, by polarization. Each allowed strip has multiplicity one. The exceptional term can be omitted for $K$ whenever the exceptional line is outside $K_{n,b}$.

When $l<n$, (1) requires **every box of the last row** in the strip. Interlacing forces the previous shape to have exactly $n-1$ rows. When $l\ge n$ the only permitted strip consists of $n$ boxes in the last row. This was already the conclusion of [the earlier estimate](../pointed-interpolation/Pointed.md#7-how-many-letters-must-come-from-the-last-row) in that range. The projection is before symmetrizing the receiver with the old slots.

## 2. Rank and ordinary consequences

For each nonzero vector of type $\lambda$ the tensor rank of its transfer across the two factors is at least
$$
                        \binom{n+t'-1}{t'},
$$
where $t'=t$ except at the exceptional type, where $t'=t-1$. This holds also in larger dimensions. The closed projective locus of any smaller rank is invariant under letter changes and would contain a highest line, by successive diagonal and raising limits. At a highest line the span of receiver coefficients is stable under upper triangular substitutions and contains a monomial with at least $t'$ occurrences of the $n$th letter. Keep $t'$ such positions, raise everything else to the first letter and vary those positions among the first $n$ letters. This gives all monomials of degree $t'$ times the first letter to power $n-t'$.

For the ordinary comparison, adjunction of the two canonical maps gives
$$
                 x_{b,n}(\lambda)-x_{n,b}(\lambda)
                    = k_{b,n}(\lambda)-k_{n,b}(\lambda) .
$$
Thus it suffices for the right side of (2) for $k$ to be at most $k_{b,n}(\lambda)$. In particular at every adjacent pair, vanishing of the smaller square kernel on the listed predecessors suffices. Proving the comparison of kernels in general remains an additional step.
