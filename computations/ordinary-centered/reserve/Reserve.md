# Reserving sites for a polynomial lift of ordinary Foulkes multiplicities

Local proof draft, 14 December 2026. Characteristic zero. Independent review pending.

Let $a<b$, $d=b-a$, $\lambda\vdash ab$. Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$. We assume $\ell(\lambda)\le a$ and pad with zero parts, since otherwise $S=0$. Let $\rho$ be the decreasing sequence of positive deficits below $b$ and $\delta$ the decreasing sequence of positive excesses above $b$. Thus
\[
              c=|\rho|=|\delta|
\]
counts the boxes moved from the rectangle $(b^a)$. For positive $c$ let $r=\ell(\rho)$ and $w=\rho_1=b-\lambda_a$. Set $E_d(u)=2\lceil\max(d,u)/2\rceil$.

**Theorem A.** For even $b$ and $c>0$ put $L=\min(a,\lfloor c/2\rfloor)$. The ordinary comparison $T\ge S$ holds whenever
\[
                 b\ge 2(d+r+L)-1,\qquad
                 b\ge E_d(L)+E_d(w).                              \tag{3}
\]
One can decrease $L$ to the maximal number of factors contributing to the prescribed labels in (4) below, with zero source if there are none. For odd $b$, $S=0$ already for $c\le a-2$.

**Corollary.** For all $a<b$, the comparison holds when
\[
                            2c\le a-d .
\]
For example when $d\le a/3$ it permits $c\le a/3$. At fixed $d$ the earlier polynomial lift in [Slices.md](../dual-count/Slices.md) pays $2D$ units of outer degree per box for a determinant weight $D$ determined by the gap. The present construction avoids this dependence in the coefficient of $c$.

We will also give a lower bound involving rectangular multiplicities. This is a development of the mixed tensor method. The new steps are a shear correction by determinants on unmarked sites and a restriction lemma in the dual letters.

## 1. Models for the two multiplicities

We recall the representation facts used in the proof. Set $X=\mathbb C^r$, $Y=\mathbb C^{\ell(\delta)}$. In particular $r+\dim Y\le a$. On $j$ sites use positive letters $U\oplus X$ and negative letters $Y$ where $\dim U=e$ and $(j,e)=(a,0)$ for the source and $(b,d)$ for the target. In coordinates we have matrices $U_0,X_0,Y_0$ with $j$ columns and the indicated numbers of rows. Write $Z$ for the stack of $U_0$ and $X_0$. Give each positive variable site weight one and each negative variable site weight minus one at its site. Require site weight $e$ at every site, permutation character $\operatorname{sgn}^b$, and the highest type $(\det^b,\rho,\delta)$ under the row groups, omitting $U$ for the source. Impose invariance under $X_0\mapsto X_0+H U_0$ for all $H$, along with the usual within-block raising conditions. Finally take the quotient by the ideal of entries of $Z Y_0^{\mathsf t}$.

The resulting dimension is $S$ or $T$ respectively. For clarity, in each bidegree the orthogonal complement of this ideal for the Fischer inner product is the kernel of all contractions $\sum_i\partial_{z_{hi}}\partial_{y_{ki}}$. This complement is stable under the positive and negative row groups and the site group, since the contraction equations are stable. Thus it models the quotient equivariantly. The calculation in Section 2 of [Slices.md](../dual-count/Slices.md) gives the claimed multiplicities. In brief, positive and negative Cauchy decompositions followed by these contractions retain the site representation of highest weight $((b^e,\rho),0,\ldots,0,-\delta_{\ell(\delta)},\ldots,-\delta_1)$. This is $\det^b\otimes(\mathbf S_\lambda\mathbb C^j)^*$. The required weight and permutation character therefore compute the ordinary plethysm by Cauchy. To prove independence of candidate vectors in the quotient it suffices to prove their independent restrictions to $ZY_0^{\mathsf t}=0$. This does not require a radical-ideal assertion.

For even $b$ the source has upper bound
\[
 S\ \le\ \sum_{\substack{m_2,m_3,\ldots\ge0\\
                    \sum s m_s=c,\ \sum m_s\le a}}
    [s_\rho(X)s_\delta(Y)]
                   \prod_{s\ge2} h_{m_s}[h_s(X)h_s(Y)].          \tag{4}
\]
One proof is to work before contraction in the symmetric algebra on the one-site spaces $\operatorname{Sym}^s X\otimes\operatorname{Sym}^s Y$, $s\ge0$. The site-summed contractions act as derivations on this algebra, translating the $s=1$ generators independently by multiples of the scalar generator, which they fix. A common-kernel vector is determined by restricting to the slice where those $s=1$ generators vanish and the scalar generator equals one, by density and homogeneity of outer degree $a$. This gives (4), retaining the count $\sum m_s\le a$. For odd $b$ the exterior algebra occurs instead, and at least $a-c$ scalar sites would be needed. Two such factors force zero.

Call a list $(m_s)$ in (4) a profile and let $l=\sum m_s$. Its coefficient counts simultaneous highest polynomials $f(X_0,Y_0)$ on a fixed set $S_0$ of $l$ sites, with prescribed equal positive and negative degrees $s\ge2$ at each, invariant under permutations within the groups of equal degree. This follows by taking the symmetric powers in (4). Nonzero coefficients require both $r\le l$ and $\ell(\delta)\le l$ by horizontal Pieri in each alphabet. In particular we may suppose $r\le L$ when proving the corollary.

## 2. Reserving determinant factors

Choose a common even number $p$ with
\[
                      p\ge\max(d,L),\qquad
                      b-p\ge\max(d,w).                            \tag{5}
\]
The second condition of (3) permits this choice. For a fixed assignment of the degrees in the profile to sites in $S_0$, choose a block of $p$ sites containing $S_0$. Its complement is a reserve of $b-p$ unmarked sites.

For even $j\ge d$ let $\mathcal I_j$ denote the polynomials in $j$ columns of $U_0$, of degree $d$ at each column, invariant under column permutations and transforming by $\det^j$ under the row group. This nonzero space has dimension $[s_{(j^d)}]h_j[h_d]$ by the rectangular existence argument of Section 1 of Slices. Its elements are linear combinations of products of $j$ maximal minors. Indeed matrix Cauchy identifies the full space of row character $\det^j$ with the irreducible slot module of shape $(j^d)$. The orbit of a power of one maximal minor spans it, and Cauchy–Binet expands every translate into products of minors. Keep only products of the prescribed multidegree.

Choose $P\in\mathcal I_p$ on the first block and $Q\in\mathcal I_{b-p}$ on the reserve. Assume both are nonzero. Each product in a fixed expansion of $Q$ has at least $w$ maximal minors, counted with multiplicity, using only the reserve. Moreover
\[
                     \operatorname{Av}_{\mathfrak S_b}(P Q)\ne0.
                                                                    \tag{6}
\]
Indeed column symmetrization of the two blocks is multiplication of nonzero vectors in $\operatorname{Sym}(\operatorname{Sym}^d U)$, an integral domain. We need no assertion that a single determinant product has nonzero average.

## 3. Making a marked polynomial invariant under the shears

Expand $f$ from Section 1 as a linear combination of products of $w$ initial-row minors of $X_0$ using marked columns, with coefficients polynomial in the marked $Y_0$. To verify this, Cauchy identifies the $X$-highest space of type $\rho$ with the irreducible Schur representation on the marked sites. A product of initial-row minors of heights $\rho'_1,\ldots,\rho'_w$ with initial column sets is a nonzero vector of that space. Its changes of site basis span, and Cauchy–Binet and multidegree projection give the asserted products. All $X$ operations can be made by a fixed linear choice of representatives on this finite-dimensional space, acting trivially on $Y$. This keeps the $Y$-highest conditions.

In each term of $P Q f$, pair the $w$ marked minors with $w$ distinct occurrences of reserve minors in $Q$. Replace a pair of height $h$ and reserve size $d$ by
\[
 \det (U_{0,I})\ \det (X_{0,[h],J})
        \quad\longmapsto\quad
 \det\begin{pmatrix} U_{0,I}&U_{0,J}\\
           X_{0,[h],I}&X_{0,[h],J}\end{pmatrix},                \tag{7}
\]
with reserve columns $I$ first and marked columns $J$ last. These sets are disjoint. Each new determinant is invariant under the shears and has the correct highest row character. At every column the positive degree is unchanged, so after accounting for the untouched negative letters the net site weight is $d$. Setting $X_0$ to zero on every unmarked site recovers exactly $P Q f$, by a block triangular determinant. This works regardless of the choices of pairings. Use fixed linear choices throughout.

Now symmetrize over all $b$ sites. Denote the result by $\Phi(f)$. It has the required highest conditions before the incidence quotient. To recover the input, project to the originally assigned list of $Y$ degrees, zero off $S_0$. Then set $X_0$ to zero on every unmarked site. The answer is
\[
        \frac{|\Gamma|}{b!}\, f\
                              \operatorname{Av}_{\Gamma}(P Q),  \tag{8}
\]
where $\Gamma$ is the stabilizer of the assigned list. In fact only its permutations survive the degree projection, and the specialization commutes with this group. The input $f$ is $\Gamma$-invariant. The polynomial multiplying $f$ in (8) is nonzero because its full average is nonzero by (6). Thus the symmetrized map is injective before the quotient. Distinct profiles have disjoint $Y$ multidegree orbits. This proves simultaneous independence before imposing the incidence equations.

## 4. Why imposing the incidence equations preserves independence

Every $Y$ monomial of every $\Phi(f)$ uses at most $L$ sites, with every occupied site having degree at least two. No occurrence of a $Y$ variable was changed in (7). For a generic choice of $Z$ all its $(d+r)$-column minors are nonzero. Apply [Restriction.md, Lemma 1](Restriction.md) with $n=b$, $t=d+r$ and $l=L$. By the first inequality of (3), restriction to $Z Y_0^{\mathsf t}=0$ is injective on the space containing the $Y$ polynomials in question at **every such fixed $Z$**. Thus any linear combination vanishing under the incidence equations was already zero for generic $Z$ and arbitrary $Y_0$, hence identically zero. This step is after symmetrization. The recovery operation in (8) itself need not descend to the quotient.

The lower bound on $T$ is therefore the entire right side of (4). This proves Theorem A. If $2c\le a-d$, then $b\ge2d+2c$, $r\le L\le c/2$ when $S>0$, and $w\le c$. For $c>0$ and nonzero source we have $L,w\ge1$, so $E_d(L)+E_d(w)\le 2d+L+w\le2d+2c$. This proves the corollary for even $b$. For odd $b$ and $a\ge2$ we have $c\le a-2$ whenever $2c\le a-d$, except possibly $a=2$ where $c=0$ and the same bound holds. The rectangle $c=0$ follows for even $b$ from the same rectangular existence theorem in dimension $a$ and for odd $b$ from the determinant sign when $a\ge2$. At $a=1$ the ordinary comparison is equality.


## 5. Additional copies

In (5) one can use all of $\mathcal I_p$ with a fixed nonzero $Q$. Multiplication by $Q$ in (6) is injective. Hence averaging over $\Gamma$ in (8) is injective on this space too. The $f$ use only $X_0,Y_0$ and the averaging coefficients only $U_0$, so the evaluation is injective on the tensor product. One may instead fix $P$ and use all of $\mathcal I_{b-p}$. It follows that the right side of (4) may be multiplied by
\[
                         \max(\dim\mathcal I_p,\dim\mathcal I_{b-p})
\]
as a lower bound on $T$.

There is a different way of obtaining extra copies, valid also for $d=1$. We record the exact formulation for [Compression.md](Compression.md). Let $L$ be any positive integer satisfying (3) and choose (5) with $p>d$. Use only profiles of length at most $L$ in the following lower bound, without imposing any maximum length on the source. A *pair* in a profile is a pair of consecutive degrees $s,s+1$, each of multiplicity exactly one. If $H_{\mathbf m}$ denotes a summand of (4), then
\[
                 T\ \ge\ \sum_{l\le L}
                   (1+\#\text{pairs in }\mathbf m)\,H_{\mathbf m}.       \tag{9}
\]
The sum here and below is over profiles of the prescribed total degree $c$. There is no need for $l\le a$ in the lower-bound construction.

To see (9) label the two distinguished sites by $i,j$, in order of increasing degree. Keep the $Y$-degrees as before, but exchange their two $X$-degrees in the input by interchanging the two sites in $X_0$ only. This gives the very same dimension of highest vectors, since both sites are individually fixed by the stabilizer $\Gamma$. To restore the desired site weights, transfer one degree in $P$ from $i$ to $j$ by
\[
                        D_{ji}=\sum_h u_{hj}\partial_{u_{hi}}.
\]
Then $D_{ji}P\ne0$. Otherwise by symmetry all off-diagonal transfer operators kill $P$, which would make $P$ invariant under the right $\mathrm{SL}_p$ action (the off-diagonal elementary one-parameter subgroups generate it). This group is transitive on the full row rank $d$ by $p$ matrices for $p>d$, since one can adjust determinant on a complementary space. Our polynomial is nonconstant, a contradiction.

To see that $\operatorname{Av}_\Gamma((D_{ji}P)Q)$ is nonzero, average further over all permutations fixing just $i,j$. The polynomial $D_{ji}P$ is symmetric in the other $p-2$ sites of its block. With the coordinates of $i,j$ as coefficients the further averaging is multiplication by $Q$ in the symmetric algebra on $\operatorname{Sym}^d U$, hence injective.

Apply (7) and (8) with this changed first block and the exchanged input. After the recovery specialization the positive $X$-degrees on the marked sites detect the pair exchanged and distinguish it from the unchanged copy. Even pairs sharing one endpoint yield distinct lists. Lemma 1 still applies simultaneously because the support and degree restrictions on $Y$ were unchanged. This proves (9).

