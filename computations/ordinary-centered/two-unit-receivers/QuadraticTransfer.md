# Simultaneous quadratic transfers to symmetric receiver sites

Let $a\to\infty$, and work with polynomial letters $x_{\alpha i}$ and dual
letters $y_{\beta i}$ at sites $i$, in the Fischer norm. Write
$d_i=\deg_{x_i}-\deg_{y_i}$ for a signed degree, and $K_i$ for the
corresponding unsigned sum. Put
$$
 E_{p,i}=\sum_\alpha x_{\alpha p}\partial_{x_{\alpha i}}
            -\sum_\beta y_{\beta i}\partial_{y_{\beta p}},
 \qquad E_{p,i}^+=\sum_\alpha x_{\alpha p}\partial_{x_{\alpha i}} .
$$
The operators $E_{p,i}$ generate the rational site action. In particular
they and their adjoints commute with all row actions, all pair contractions,
and their adjoints.

## 1. Statement

Take $k\ge1$ ordered donor sites $D$, of signed degree $d+L$
at each, and $N\asymp a$ ordinary sites of signed degree $d$ on
which the vectors transform by a fixed permutation character. Other ordered
sites are allowed. Suppose $\sum K_i\le M$, $M=a^{1+o(1)}$,
$|d|=a^{o(1)}$ or $d=0$. Choose $m\le N/2$ fixed distinct ordinary
sites $R$, and a positive integer $u$. Put $w=\lceil 2M/N\rceil+2u$.
Write $v\to\infty$ for a margin satisfying
$$
 kL-2um\ge kv,\qquad (k+w+2)(w+1)+|d|=o(v).
 \tag{1}
$$

For one common symmetric $k\times k$ matrix $G$ of indeterminates put
$$
 T(G)=\prod_{p\in R}\bigg(\sum_{i,j\in D}G_{ij}E_{p,i}E_{p,j}\bigg)^u.
 \tag{2}
$$
Then the system of coefficient maps of $T(G)$ is jointly injective.
Each coefficient preserves both permutation characters on $R$ and on
the unused ordinary sites. It raises every receiver to signed degree
$d+2u$, and every coefficient has a fixed new signed degree at each
donor. There are at most $(um+1)^{k(k+1)/2}$ coefficients.

A concrete instance uses $k\asymp a^{.17}, L\asymp a^{.40}$,
$u=1$, $v=a^{.22}$, $m=\lfloor k(L-v)/2\rfloor$. The signed
surplus remaining at donors has sum $kL-2m=O(a^{.39})$.
The total logarithmic cost of polynomially many choices for each donor,
each entry of $G$, and each unit of residual surplus is $O(a^{.39}\log a)$.

## 2. Positive transfers and a commutator

First retain only $E^+$. Fix a receiver $p$, and set
$$
 E_i=E^+_{p,i},\quad F_i=E_i^*=E^+_{i,p},\quad H_{ij}=E^+_{i,j},
 \quad N_p=E^+_{p,p},\quad A_{ij}=H_{ij}-\delta_{ij}N_p,\quad
 D_p=\sum_i E_i^2.
$$
Both $D_p$ and the corresponding transfers at other receivers commute
with the orthogonal group $O(k)$ acting on positive donor letters alone.

The standard matrix-unit commutators give
$$
 [F_i,D_p]=2\sum_j E_j(A_{ij}-\delta_{ij}),\quad
 [D_p^*,D_p]=4\sum_{i,j}E_j(A_{ij}-2\delta_{ij})F_i
                    +2\sum_{i,j}A_{ij}^2-2\sum_i A_{ii}.
 \tag{3}
$$
Indeed $[F_i,E_j]=A_{ij}$,
$[A_{ij},E_j]=-2\delta_{ij}E_j$, and
$[F_i,A_{ij}]=-2\delta_{ij}F_i$.

Consider $f$ with positive donor degree $n$, positive receiver degree
$\ell$, and orthogonal type occurring in some $\wedge^b\mathbb C^k$
(including $b=0$). We claim
$$
 \langle f,[D_p^*,D_p]f\rangle/\|f\|^2
 \ge 2(n-k\ell)^2/k-2k^2-2n-4(2k+\ell+1)\ell(n+k).
 \tag{4}
$$
For the quadratic contribution use the identity
$$
 \sum_{ij} A_{ij}^2=\sum_{ij} A_{ij}A_{ji}
                         +\sum_{i<j}(H_{ij}-H_{ji})^2.
$$
The first sum dominates $\sum_i A_{ii}^2\ge(n-k\ell)^2/k$.
On the given orthogonal type each $H_{ij}-H_{ji}$ has operator norm
at most one by the exterior representation. This proves the bound for
the last two terms of (3).

For the first term of (3) write $v_i=F_i f$. The matrix
$\sum_\alpha(\partial_{x_{\alpha j}}^*\partial_{x_{\alpha i}})_{j,i}
=(H_{ji})_{j,i}$ is positive. In the expression
$\sum_{i,j}\langle v_j,H_{ij}v_i\rangle$, replacing $H_{ij}$
by $H_{ji}$ costs at most $2k\sum_i\|v_i\|^2$. Indeed the space
spanned by $F_i$ applied to the given orthogonal isotypic space is
a quotient of copies of $\mathbb C^k\otimes\wedge^b\mathbb C^k$.
Each $H_{ij}-H_{ji}$ has norm at most two there by the tensor action,
so Cauchy–Schwarz gives this cost. Also $N_p v_i=(\ell-1)v_i$.

Finally,
$$
 \sum_i\|v_i\|^2\le \ell(n+k)\|f\|^2.
$$
To see this, $\sum_i E_iF_i$ on the positive tensor power with site
weights as fixed above is $k\ell$ times the identity plus a sum swapping
the site labels at one donor slot and one receiver slot. Its matrix in
the tensor word basis has row and column sums $\ell(n+k)$. Restriction
to simultaneous symmetric powers with the Fischer norm preserves the bound.
This proves (4).

## 3. A common positive donor matrix suffices

Fix any positive total degree on donors at least $k(L+d)$, and on
each receiver a positive degree at most $\lceil 2M/N\rceil$. The joint
kernel of all coefficients of the positive analogue $T^+(G)$ of (2)
is stable under the donor $GL(k)$, since conjugation changes the common
symmetric matrix by congruence. Only the aggregate donor degree is fixed
at this step. All negative letters are spectators.

If this kernel is nonzero it contains a polynomial irreducible
$S_\lambda\mathbb C^k$. Each such irreducible contains a nonzero
orthogonal type coming from an exterior power. Indeed, increase every
odd row of $\lambda$ by one to obtain an even partition $\gamma$,
adding a vertical strip of size $b$. By Pieri,
$S_\lambda\otimes\wedge^b$ contains $S_\gamma$. The last module
contains an orthogonal invariant. On $k\times k$ matrices take the
product of the leading Gram minors of orders $i$ with exponents
$(\gamma_i-\gamma_{i+1})/2$, where $\gamma_{k+1}=0$.
It has highest weight $\gamma$ for the opposite matrix action (choosing
the Borel for leading minors) and is nonzero at the identity. Matrix
Cauchy decomposition gives the assertion. Self-duality of exterior
powers under the orthogonal group finishes the argument.

Choose such a nonzero orthogonal type in the kernel and specialize $G=I$.
Apply one factor $D_p$ at a time. The orthogonal type persists. At
each step $n\ge kv+kd$, $\ell\le w$, so (1) implies that (4) is
positive, since the leading term is $(2+o(1))n^2/k$ and each error is
$o(n^2/k)$. Thus
$\|D_p f\|^2=\|D_p^* f\|^2+\langle f,[D_p^*,D_p]f\rangle>0$.
Successive applications give a nonzero result contrary to the kernel
condition. This proves joint injectivity of $T^+(G)$, including on
any individual donor weight.

## 4. Passing to rational sites

Given a nonzero input choose among its monomials one minimizing
$\sum_i K_i^2$. At least $N/2$ ordinary sites have
$K_i\le \lceil 2M/N\rceil$. By permutation symmetry we may take
our prescribed $R$ among them. Retain the entire nonzero component
with this profile $K$, hence with these specified positive and
negative degrees at every site. By §3 some coefficient of $T^+(G)$
acts nontrivially. Project the corresponding coefficient output
of $T(G)$ to the original negative degrees at every site.

A term containing negative-letter transfers would have to come from
a monomial whose negative degrees were smaller at donors by their
numbers of negative transfers, and larger at receivers by the corresponding
numbers. The signed input degrees are fixed, so the unsigned degrees shift
by twice these numbers. Every shifted donor degree is still at least
$L+d$ and every shifted receiver degree at most $\lceil 2M/N\rceil+4u$.
By (1), moving unsigned units from the former to the latter strictly reduces
the sum of squares, impossible by minimality. Thus the projection recovers
precisely the nonzero positive output of §3. No quotient by nonsymmetric
receiver orderings has been used.

## 5. Residual charges and polar normalization

For a fixed nonzero coefficient any donor signed pattern with aggregate
$kd+R_*$, $R_*=kL-2um$, can be balanced on the ordered donors.
Repeatedly transfer one unit from a site of largest signed degree to one
of smallest signed degree when their gap is at least two. The rational
site $\mathfrak{sl}_2$ implies injectivity on that weight space, since for
$d_i>d_j$ one has
$$
 \|E_{j,i}f\|^2=\|E_{i,j}f\|^2+(d_i-d_j)\|f\|^2.
$$
Once balanced, move each remaining unit above $d$ onto a different
fixed unused ordinary site, by the same inequality, provided $R_*\le N-m$.
The auxiliary ordered sites now have signed degree $d+1$. Both large
remaining permutation classes still have their original characters.

The direct sum $T$ of coefficient maps followed by these fixed balancing
operations has an isometric polar part on the original input sector
$P$ of signed degrees and ordinary permutation character, given by
$$
 U=T P(PT^*TP)^{-1/2}
$$
with inverse taken on $P$. The formal row intertwinings are exact
for $U$ as well. Indeed $P$, $T$, $T^*$ commute with all
the row and contraction operators and their adjoints. To avoid taking
an inverse beyond the degree range, define the inverse square root
to be zero on the kernel in each finite total degree separately.
A commuting degree-changing operator preserves each eigenspace,
including the zero eigenspace, between these degrees. This proves
all intertwinings, and joint injectivity gives isometry through degree
$M$. No per-site cap on the new vector is asserted.
