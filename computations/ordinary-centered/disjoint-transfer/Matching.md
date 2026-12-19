# The kernel of disjoint root products

Research draft, 14 December 2026. Independent review pending. The result here concerns the necessary equations (9) in [Transfers.md](Transfers.md). It does not assert that those equations characterize the kernel of the particular averaged transfer.

## 1. A lemma for rational representations

Let $W$ be a finite-dimensional rational representation of $\mathrm{GL}_a$ over $\mathbb C$. Take a zero-weight vector $v$ such that
\[
       E_{i_1 j_1}\cdots E_{i_k j_k}v=0
             \qquad\text{for all $2k$ pairwise distinct indices}.     \tag{18}
\]
Here $E_{ij}$ are the matrix units and $a\ge2k$. For a set $B$ of indices write $\mathrm{GL}(B)$ for its coordinate general linear group, fixing the other indices.

**Lemma 3.** Such $v$ belongs to the sum of spaces fixed by $\mathrm{GL}(B)$ with $|B|=a-2(k-1)$.

For $k=1$ this follows from the root and weight equations. Induct on $k$. For any pair $i,j$, the vector $E_{ij}v$ has zero weight on the other $a-2$ indices and satisfies (18) with $k-1$ there. By induction it is in the asserted sum, even using only $B$ disjoint from $i,j$. Applying $E_{ji}$ preserves each such fixed space. Thus $\Omega v$ is in the sum, where
\[
                         \Omega=\sum_{i,j} E_{ji}E_{ij}
\]
and the diagonal terms vanish on $v$. This Casimir commutes with $\mathrm{GL}_a$ by invariance of the trace pairing. In an inner product invariant under the compact unitary group, $E_{ij}^*=E_{ji}$. Hence $\Omega$ is self-adjoint and its kernel consists precisely of the group invariants. The indicated sum contains the kernel and is preserved by $\Omega$ since each fixed space is. Projecting onto its orthogonal complement proves $v$ belongs to the sum. $\square$

## 2. Mixed coordinates

Use the deficits $\rho$, excesses $\delta$, lengths $r,s$ and common size $c$ of [Reserve.md](../reserve/Reserve.md), with $k=b-a$. For $b$ even put
\[
     H_l(\rho,\delta)=
       \sum_{\substack{\sum_{h\ge2} m_h=l\\\sum_{h\ge2} h m_h=c}}
       [s_\rho(X)s_\delta(Y)]\prod_{h\ge2}
                        h_{m_h}[h_h(X)h_h(Y)].                    \tag{19}
\]
This allows $H_0=1$ for the rectangle. In the source multiplicity space let $W_k$ be the simultaneous solution space to (18), after twisting the slot representation $\mathbf S_\lambda\mathbb C^a$ by $\det^{-b}$ so the weight is zero. This twist does not change the root equations. Removing $t$ full columns first and twisting by $\det^{-D}$ gives the identical module.

**Theorem 3.** If $a\ge2k$, then nonzero $W_k$ implies $b$ even and $r,s\le 2(k-1)$. For $b$ even and $c>0$, suppose
\[
              a-2k\ge r,\qquad
        a-2k\ge 2r+2(k-2)-1\quad\text{if } k\ge3 .               \tag{20}
\]
Then
\[
                  \dim W_k=\sum_{l=0}^{k-1} H_l(\rho,\delta).
                                                                    \tag{21}
\]
In particular, a nonzero solution requires $r,s\le k-1$. When $c=0$ the dimension is one for even $b$, zero for odd $b$. In (20) one can exchange $r$ and $s$.

The first assertion is the untouched-slot argument in Section 5 of Transfers. We give the details of (21). Replace the twisted representation by its pullback under $g\mapsto (g^{\mathsf t})^{-1}$. This negates and transposes root operators and fixes permutation matrices. Hence it preserves (18) as a system. It gives the dual representation with highest weight $(\rho,0,\ldots,0,-\delta_s,\ldots,-\delta_1)$. By [Slices.md, Section 2](../dual-count/Slices.md) or [Reserve.md, Section 1](../reserve/Reserve.md) this is the row highest space of type $(\rho,\delta)$ in the polynomial algebra on columns $x_i\in\mathbb C^r,y_i\in\mathbb C^s$ modulo entries of
\[
                           \sum_i x_i y_i^{\mathsf t}=0.         \tag{22}
\]
Here the slot Lie algebra acts by $E_{ij}=x_i\cdot\partial_{x_j}-y_j\cdot\partial_{y_i}$ in coordinate notation. Weight zero means equal $x$ and $y$ degrees at each site. Since $b$ is even we take plain permutation invariants.

By Lemma 3 every solution has a representative supported on at most $2(k-1)$ sites per monomial. To see this for a summand fixed on $B$, lift it equivariantly before the quotient by complete reducibility in the given bidegree. Invariants on $B$ depend there only on the entries of $\sum_{i\in B}x_i y_i^{\mathsf t}$. Here is an elementary justification since $|B|\ge r$. On the open set where the positive matrix on $B$ has row rank $r$, a change of site basis takes it to $[I_r\ 0]$. The first $r$ columns of the negative matrix are then determined by the contractions. Scaling the remaining basis vectors fixes the positive matrix and forces independence of the remaining negative columns by polynomiality. Evaluation at zero remaining columns gives the desired polynomial formula, which extends by density. By (22) we may replace the contractions by minus the sum over the complement of $B$.

Project once more to weight zero and average over permutations. In every orbit sum remove sites of bidegree $(1,1)$ using (22). Indeed label the other occupied sites by any injection, then sum $x_{pi}y_{qi}$ over all remaining $i$. Modulo (22) this equals minus its sum on the already occupied sites. This lowers the support size, and iteration removes all such sites. We may project back to the prescribed highest type in the row variables, which preserves all site degrees. We obtain a representative $f$ with every occupied site having both degrees at least two.

## 3. Disjoint differentiation detects every larger support

Fix $k$ disjoint pairs. Apply their product $D_*$ of root operators to $f$. This derivative is zero modulo (22). Every surviving monomial had to meet each pair originally, so on the $a-2k$ unpaired sites it uses at most $2(k-1)-k=k-2$ sites. There its $y$-degrees are still zero or at least two. We claim $D_* f$ vanishes as a polynomial **before** imposing (22).

Fix generic $x$ and arbitrary $y$ on the paired sites. Equation (22) imposes a nonempty affine linear system on the unpaired $y$ by (20). On its direction space restriction is injective on polynomials with the preceding support and degree conditions by [Restriction.md, Lemma 1](../reserve/Restriction.md) and (20). At $k=2$ the remaining polynomial is constant in these variables and only nonemptiness is needed. For $k=1$ Lemma 3 already leaves no occupied sites. To pass to the affine translate, restrict the highest homogeneous part in the unpaired $y$ to the direction space by taking the leading coefficient along every line. It must vanish there, hence identically. Descending in degree gives the assertion. Generic $x$ and arbitrary paired $y$ suffice by density.

If a multidegree of $f$ occupies at least $k$ sites, choose $k$ such sites $j_i$ and $k$ empty sites $i_i$. In this step one needs $a\ge 2(k-1)+k$ to guarantee the empty sites. For $k\ge3$ this follows from (20) and $r\ge1$, and for $k=2$ from $a\ge4$. Use $E_{i_i j_i}$ on these pairs. Look at the original $y$ multidegree in $D_* f$. A negative term $-y_{j_i}\cdot\partial_{y_{i_i}}$ would require original $y$-degree one at $i_i$, which was eliminated. Thus only the chosen component can contribute, and the operation is the product of $x_{i_i}\cdot\partial_{x_{j_i}}$ on it. Each is injective because its donor has positive degree and its recipient is empty, by (4) of Transfers. This contradicts the polynomial vanishing just proved. The support is therefore at most $k-1$.

Conversely a product on $k$ disjoint pairs kills every such polynomial by support alone. The space of the indicated symmetric representatives has highest multiplicity exactly the right side of (21), by grouping repeated degrees and using their permutation stabilizers. Its restriction to (22) is injective by Restriction, Lemma 1, applied at generic $x$ with $a\ge2r+2(k-1)-1$. For $k\ge3$ this follows from (20). For $k=2$ we need this only if $H_1$ is nonzero, forcing $r=s=1$ by Pieri. For $k=1$ the constant case suffices. This proves (21). Finally every summand with $l$ occupied sites has at most $l$ rows in either alphabet by Pieri. Exchanging $x,y$ transposes the root equations up to sign. $\square$

