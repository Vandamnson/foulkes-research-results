# One deficit and one excess at gap two

Research draft, 14 December 2026. Independent review pending.

**Proposition 4.** Let $b=a+2$ be even and $2\le c\le b-5$. At
\[
                   \lambda=(b+c,b^{a-2},b-c)
\]
the ordinary Foulkes comparison holds. More precisely, the target multiplicity is at least the number of partitions of $c$ with no part one.

The latter number bounds the source by [Reserve.md, (4)](../reserve/Reserve.md) with $\rho=\delta=(c)$. To prove the lower bound we use the first family of [Profiles.md](../reserve/Profiles.md). For each partition with multiplicities $m_h$ of parts $h\ge2$, let $l=\sum m_h$ and $m_0=b-l$. We have $2(2+1)+2l-1\le b$. It therefore suffices to find one copy of type $(b,b,c)$ in
\[
                 \bigotimes_{h\ge0}
             \operatorname{Sym}^{m_h}(\operatorname{Sym}^{h+2}\mathbb C^3).
                                                                    \tag{23}
\]
The negative alphabet is one-dimensional. Distinct partitions give independent contributions after the incidence quotient by the cited restriction result.

Profiles may be added and their highest weights added row by row. Indeed all these spaces are components of the integral domain
$\operatorname{Sym}(\bigoplus_{h\ge0}\operatorname{Sym}^{h+2}\mathbb C^3)$, and the product of two nonzero highest vectors is a nonzero highest vector. This works also when the two profiles use the same degree.

For each pair of equal parts $h,h$, use them together with $2h-2$ blank sites. They supply weight $(2h,2h,2h)$. In fact $\operatorname{Sym}^2(\operatorname{Sym}^{h+2}\mathbb C^3)$ contains $(2h,4)$ by the symmetric square identity, since $h\ge2$. Its complement in this rectangle is $(2h,2h-4)$, an even shape in $\operatorname{Sym}^{2h-2}(\operatorname{Sym}^2\mathbb C^3)$ by the symmetric matrix identity. Duality gives the rectangle in their tensor product.

Remove such pairs until $u$ distinct parts $h_1,\ldots,h_u$ of sum $C$ remain. The residual site count $B=b-(c-C)$ is even, with $B-C=b-c\ge5$. In particular $B\ge C\ge2u$, so the required blank sites exist. We want the remaining weight $(B,B,C)$. With $u=0$ it is an even partition on the remaining quadratic sites. Otherwise start with $(B,B-2u)$ on the $B-u$ quadratic sites, again an even partition. The residual skew diagram has second row of length $2u$ at the right edge and third row of length $C$ at the left edge. Their overlap has size
\[
                            v=\max(0,C+2u-B).
\]
A Littlewood–Richardson filling with content $(C+2u-v,v)$ puts ones throughout the upper row and in the lower row except for twos in its last $v$ boxes. The overlap is exactly those boxes, and $v\le2u$ gives the lattice condition. This two-row content dominates the decreasing rearrangement of $(h_i+2)_i$, since
\[
                     \max_i(h_i+2)\le C+2
                          \le \min(C+2u,B)=C+2u-v.
\]
Young's rule therefore puts this constituent in the tensor product of the remaining distinct symmetric powers. The Littlewood–Richardson rule gives $(B,B,C)$ as required. Restoring the paired blocks proves (23) and the proposition. $\square$

The symmetric square identity here follows by Pieri on two equal symmetric powers. The component with second row $j$ has swap sign $(-1)^j$ by its highest vector with $j$ determinant factors. For the symmetric matrix identity only existence for two even rows is needed. In a symmetric matrix of variables, powers of its first entry and of the leading two by two determinant give the required highest vectors.

