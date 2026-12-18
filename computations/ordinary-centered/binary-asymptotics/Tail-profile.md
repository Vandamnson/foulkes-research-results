# A comparison using the first rows of the tail

Local research draft, 13 December 2026. Characteristic zero. Independent review pending. Use the notation and results of [Partition-shift.md](Partition-shift.md), abbreviated PS. All assertions are about ordinary multiplicities.

Let $\lambda=(A,B,\nu)\vdash ab$, $a<b$, $m=|\nu|$, $w=\nu_1$ and $W_j=\sum_{v=1}^j\nu_v$ with zero padding. We can suppose $w\ge2$, since column and empty tails give equality. Define
\[
       G=2a-m,\qquad R=B+m,\qquad I=\left\lceil 8R/G\right\rceil
       \quad\text{when }G>0.
\]

**Theorem.** For all sufficiently large $a$, either of the following conditions implies
$[s_\lambda](h_b[h_a]-h_a[h_b])\ge0$.
\[
\begin{array}{ll}
 \mathrm{A}.& a-m-2w\ge 100\sqrt B\log a,\\[2pt]
 \mathrm{B}.& G\ge400\sqrt B\log a,\qquad W_{4I}\le G/32.
\end{array}
\]
The logarithms are natural. There is no upper bound on $b$. Under either condition the relative estimate at the end of PS holds, with exact equality to zero if the indicated leading coefficient vanishes.

For B, a simpler sufficient pair of conditions is
\[
     G\ge 400\sqrt B\log a,\qquad w(B+m)\le G^2/10^5 .
\]
Indeed $4Iw\le32Rw/G+4w$ and $w\le\sqrt{Rw}$. In particular if $0<\delta<2$ is fixed, $m\le(2-\delta)a$, $B=o(a^2/\log^2 a)$ and $w(B+m)=o(a^2)$ along a sequence with $a\to\infty$, the comparison holds eventually. For $B=O(a)$ this permits $w=o(a)$.

## 1. Where to stop the expansion

Under A use PS (1) with $m<a$, as justified in its proof. For B with $m\le G/32$ we already have PS Theorem 1, since $m\le 2a/33$ and $G\le2a$. In the remaining case of B, $m>G/32$ and $W_{4I}\le G/32$ imply that $\nu$ has more than $4I$ rows, so
\[
                     I\le G/128,\qquad w\le G/32<a.
\]

**Claim.** Under these remaining hypotheses it suffices to sum PS (1) over $0\le i,h\le I$ for the coefficient in question.

First, even when $m\ge a$, the inner-power formula in PS applies after projection to $s_\nu$. Terms of type $h_p(X)$, $p>c$ for inner degree $c$, are invisible here. Each occurrence forces width at least $p$ by Pieri, as symmetric and exterior powers are summands of tensor powers. More explicitly, in the formal alphabet $H/(1-q)-q^{c+1}H(X/q)/(1-q)$ keep only types $p\le c$ in both parts, giving the true alphabet. Restoring the other types by multiplying by their symmetric and alternating series cannot affect the projection. Every signed summand of the other factors is still a polynomial character up to a scalar, and $w\le c$.

For an orientation $(l,c)\in\{(b,a),(a,b)\}$ keep the middle degree $j$ of PS, so that initially $j+h\le l$. In the expansion
\[
        \mathcal S[yH_+/(1-q)]
           =\prod_{u\ge0,\ p\ge1}\mathcal S[yq^u h_p]
\]
record $N$, the number of copies of type $p=1$ counting multiplicity, and $T$, the sum of their levels $u$ with multiplicity. Then
\[
       j\le(m+N)/2,\qquad N\le W_L+T/L\quad(L\ge1).                \tag{6}
\]
In fact the first $L$ levels of singletons give a product of at most $L$ one-row characters, hence only shapes with at most $L$ rows. These must fit inside $\nu$ by Littlewood–Richardson. Every other singleton costs at least $L$ units of level. The statement holds for each contributing choice before taking signed sums.

After expanding $1/(q)_{l-j-h}$, a necessary condition to contribute at $B$, including multiplication by $Q$, is
\[
        R\ge i(l-j-h)+\binom{i+1}2+(c+1)h+T.                     \tag{7}
\]
Indeed at most $m$ negative powers of $q$ can be supplied by the substitutions $X/q$ apart from the explicit shift $-ij$ already counted. With $j+h\le l$, we have $T\le R$ and $h\le R/a\le I/4$. Thus $N\le W_{4I}+R/(4I)\le G/16$. It follows that
\[
        l-j-h\ge (G-N)/2-h> G/4 ,
\]
so $i\le4R/G\le I$. This proves the cutoff on the allowed terms.

We must also justify restoring the forbidden terms when summing over $j$ to get $P_i$. For $i\le I$, without assuming $j+h\le l$, (7) gives
\[
       R\ge iG/2+(a-i)h+T-iN/2 .
\]
Consequently $T\le R+IN/2$, and (6) yields
\[
               N\le G/32+G/32+N/8,\qquad N\le G/14.              \tag{8}
\]
Hence $h\le 2R/a\le I/2$ and again $l-j-h>G/4$. No forbidden term contributes at this cutoff. Summing first over $j$ is therefore legitimate, proving the claim without assuming convergence of an unrestricted reordering.

The same bound (8) applies after the cancellations giving the positive version of $P_i$ for $i\ge1$, taking $u=t+i$ for its levels $t$. Its surviving singleton levels are a subset of the levels used above, and (7) still holds with $j$ the number of remaining generators. It continues to hold when the exterior factors in $C_h$ are bounded by tensor powers while retaining the shift from the scalar exterior part. For $i=0$ use $P$ after removing the vector mean in $C_h$ as below. Then $T\le R$ directly. These observations bound the singleton count in every summand used to estimate the coefficient, even after the positive enlargements.


## 2. Reassigning levels

Let $r=i+h\ge2$. The terms $i=h$ cancel, so omit them. We compare each positive product, with its exponent $\alpha_{i,h}$ from PS included, to $P_1=P+S$. The available levels in $P_1$ are $1,2,\ldots$ for singletons and $-1,0,1,\ldots$ for types $p\ge2$. We keep the shifts $il+hc$ separate.

For $i\ge1$, use PS (1a) and (1b). Fix $k$ of the $h$ exterior factors of positive transverse degree. After replacing the exterior power by a tensor power, and bounding the scalar denominator as in PS, the series is bounded by
\[
       (1-q)^{-h}\ q^{i+\binom{h-k-i+1}{2}-(i-1)k}
                    P_i\, H_+(X/q)^k .                            \tag{9}
\]
Give the $k$ ordered factors slots $s=1,\ldots,k$. Use the following placements.

* An extra factor of size $p$ in slot $s$ goes to level $s$ if $p=1$ and $s-2$ if $p\ge2$.
* Original generators of size $p\ge2$ shift up by $i+k-1$, so their levels start at $k-1$.
* Original singleton levels $-i,\ldots,-2$ go to $k+1,\ldots,k+i-1$ in order. Levels $t\ge1$ go to $t+k+i-1$.

For $i=0$ use
\[
        E(X/q) C_h\preceq H(X/q)^{h-1}(1-q)^{-h}
\]
from the mean decomposition in PS. Indeed the alternating space after removing the mean sits inside the polynomials on $h-1$ vector sites and $h$ scalar variables. Here take $k=h-1$ slots, allowing empty slots, place extras by the same rule, and shift the original singletons of $P$ by $h-1$ and its other generators by $h-2$. The available levels start as required. The prefactor in the numerator is $q^h$.

For fixed $i,h,k$ these assignments are injective on the choices of types and multiplicities. Inspect the singleton levels $1,\ldots,k$ and the higher-type levels $-1,\ldots,k-2$ to recover each extra factor or its absence. No original generator uses those positions. The remaining multiplicities recover the original ones. The tensor product of representations is unchanged, including the symmetric powers belonging to a generator with multiplicity.

Let $D$ be the rise of degree in this placement, subtracting the exponent of the numerator prefactor in (9), or subtracting $h$ when $i=0$. Count the cost $i-1$ for each extra factor in (9), retaining the saving of at least $i$ at the end. For an extra of size $p\ge2$ the resulting cost is at most $p+r-3$, since its original degree is $-p$. For an extra singleton the cost is at most $r$ and at most one slot exceeds $r-1$. When $i=0$ the same bounds hold directly. The original higher-type generators each rise by at most $r-1$, and each original singleton rises by at most $r-1$ except for the $i-1$ negative levels, which may rise by two more.

Under A, at most $w$ singletons can be present at any one level by Pieri. The one possible excess unit on the extra singletons is paid by the retained saving, which is at least one. Since $p+r-3\le(r-1)p$ for $p\ge2$,
\[
                      D\le (r-1)(m+2w).                          \tag{10}
\]

Under B, for $r\ge3$ the stronger inequality $p+r-3\le(r-1)p/2$ holds for $p\ge2$. For $r=2$ there is at most one extra, occurring only at $i=0,h=2$, and the excess over $p/2$ is at most $w/2$ since $p\le w$ by Pieri. Charge $(r-1)/2$ per box first. The excess on the $N$ original singletons is at most $((r-1)/2+2)N$. The excess on extra singletons is at most $2(r-1)I$ since $k\le I$. Thus for terms contributing at $B$,
\[
 \begin{split}
         D&\le(r-1)(m/2+5N/2+2I+w/2)\\
          &\le (r-1)(m/2+G/4) ,
 \end{split}                                                       \tag{11}
\]
using (8), $I\le G/128$, $w\le G/32$. Nothing is asserted about summands at arbitrarily high degrees under B.

## 3. Comparison with the first term

Write $D_r$ for the floor of the bound in (10) or (11). One factor $1/(1-q)$ records the unused part $D_r-D$. The scalar factors in (9) cost $(1-q)^{-h}$, with the same bound for $i=0$, and $(q)_i^{-1}\preceq(1-q)^{-i}$. By Section 2 of PS,
\[
           [s_\nu]P_1\preceq3(1-q)^{-2}S_\nu.
\]
Thus the cost of both orientations at order $r$ is at most
\[
       6(r+1)^2\ [q^B]\,
       q^{ra-D_r} Q(1-q)^{-r-3} S_\nu ,                            \tag{12}
\]
allowing at most $r+1$ choices of $k$ for each pair. As in PS the slack factor absorbs any further shift from $il+hc-ra\ge0$. For B this reasoning uses only those summands in the enlarged products capable of contributing at $B$ before placement. The bound follows by embedding this subset in the full right side, including its slack coordinate.

For every monomial $q^s$ of $S_\nu$ the available index $X=B-a-1-s$ is at most $B$ since $m<2a$. The loss relative to the first summand of PS (2) is
\[
        \Delta_r=(r-1)a-D_r-1
          \ \ge\ 90(r-1)\sqrt B\log a
\]
for large $a$, by either hypothesis. If $X<\Delta_r$ there is no cost. Otherwise the partition estimate of PS Section 3 shows that the ratio to $[q^X]Q$ is bounded by
\[
          C(r+1)^2 a^{2r+10-90(r-1)},
\]
using $B+1\le a^2$ eventually. These bounds sum to $o(1)$. This proves the theorem.

The restriction in B is used to exclude many singleton factors at low levels. When the first $O((B+m)/G)$ rows of the tail carry too many boxes, this particular estimate on $N$ no longer gives the needed separation. For $m\ge 2a$ even the baseline charge of one level per two boxes in (11) would use up the separation.

