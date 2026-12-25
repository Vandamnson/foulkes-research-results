# Changing the counts in the free algebra

Companion to [Theorem 1](Proof.md). We prove the counting lemma of [Section 3](Proof.md#3-the-two-inputs-to-the-comparison). We use $r$ fixed, $d\ge\max(r+1,4)$ fixed or tending to infinity with $d=O(\log a)$, $J\asymp a$, $E=o(a)$, and $B_*=\lceil a^{3/4}\rceil$. Write $p_t=t-1+i-j$ and $D_{t,i,j}=\dim\operatorname{Sym}^{p_t}\mathbb C^t$ for a site of type $(i,j)$. Write $p=p_d$, $D=D_{d,i,j}$. The row and deficit letters give $Z_{ij}=\operatorname{Sym}^j W\otimes\bigwedge^iY$.

## 1. Available target coordinates

First count vectors **after** the restriction in the lemma, with no spread condition. We will then take a subspace of the full algebra with small spread mapping onto a sufficiently large space after restriction.

When $d$ is fixed, on each pure type $i\ge2$ use at most $\lfloor D/3\rfloor$ of the allowed coordinates, chosen from the mixed core monomials. This leaves enough for a copy of the old factor, since
$$
  D_{r,i,0}\le\binom{p+d-3}{d-2}
       =D\frac{p(d-1)}{(p+d-1)(p+d-2)}\le D/3 .
$$
For pure linear sites $D-d\ge D_{r,1,0}$. For $(0,1)$ the available dimension $\binom{2d-3}{d-2}-d$ is at least the old dimension for $r\ge3$, and for $(1,1)$ we have $\binom{2d-2}{d-1}-1\ge\binom{2r-2}{r-1}$. These are [the pivot inequalities](../paired-sites/Slice.md#4-embedding-and-returning-to-polynomial-solutions), omitting $(0,1)$ on the binary source. All other mixed types can use their whole core spaces.

When $d\to\infty$, all types we use have $p_r\ge0$ and $p\ge d-r$. The core monomials supported on more than $d/4$ letters give at least $0.3D$ coordinates and eventually contain at least twice the old dimension, uniformly in the types. This follows by [the support and ratio bounds](../full-rows/Spread.md#4-growing-dimension). In fact the old to full dimension ratio tends to zero uniformly, and we use this stronger observation below.

Let $D_1=D_{r,1,0}$. Choose a fixed even integer $k\ge4$, depending only on $r$, so large that at pure type $k$ there are at least
$$
                      D_{r,k,0}+D_1(D_1+4)                        \tag{1}
$$
available coordinates even with the fixed-dimensional cap. This holds since the dimension at $d=\max(4,r+1)$ grows in $k$ with strictly higher degree than at $r$, and the full dimension increases in $d$.

A **color** will just mean a fixed core basis coordinate at a given type. Disjoint sets of colors give separate copies of $Z_{ij}$. When we use many colors to record a tensor product, we use a separate set for each position. This gives an injection even at odd types, by fixing a product order in disjoint sets of exterior generators. All changes of variables in the free counting argument respect $\mathrm{GL}(Y)\times\mathrm{GL}(W)$.

## 2. Recording many linear sites

In the source separate all pure linear sites. By exterior Cauchy their summands are
$$
                  \mathbb S_\nu\mathbb C^{D_1}
                              \otimes\mathbb S_{\nu'}Y,\qquad
                      \nu=(h_1,\ldots,h_{D_1}) .
$$
Discard zero summands. We have $\dim\mathbb S_\nu\mathbb C^{D_1}\le\prod_s(1+h_s)^{D_1}$ by Weyl's formula.

At fixed $\nu$, embed $\mathbb S_{\nu'}Y$ into $\bigotimes_s\bigwedge^{h_s}Y$ by the highest constituent. Write $h_s=kq_s+t_s$, $0\le t_s<k$. There is an injection
$$
             \bigwedge^{h_s}Y\ \hookrightarrow\
          \operatorname{Sym}^{q_s}(\bigwedge^kY)\otimes
                                           \bigwedge^{t_s}Y .      \tag{2}
$$
Indeed exterior multiplication is onto in the reverse direction, with the symmetry in the $q_s$ factors since $k$ is even. Split equivariantly. Use one distinct linear color per $s$ for the last factor. At type $k$ use $D_1+4$ colors per $s$ from the reserve in (1). By ordinary Cauchy, the single-row component gives the first factor of (2) with multiplicity
$$
                   \binom{q_s+D_1+3}{D_1+3}
                     \ge c_r(1+h_s)^{D_1+3}.
$$
This includes $q_s=0$ after choosing the constant small enough. Compared to the old core dimension this supplies a factor of at least
$$
                        c'_r\prod_s(1+h_s)^3 .                    \tag{3}
$$
It suffices to realize these copies independently within each fixed $\nu$. We will sum the source bounds over $\nu$. There are now fewer than $kD_1$ pure linear sites, and all other sites in (2) have degree $k$.

## 3. Splitting a large exterior power

Separate also the source sites in the range
$$
                       i>B_*,\qquad j\le i/2 .                    \tag{4}
$$
Fix the list of their bidegrees in a canonical order, with repetitions, of length $m$. Temporarily allow the ordered tensor product of the $m$ sites. This contains the correct supercommutative component by symmetrization or antisymmetrization within each type. The product of old core dimensions for this list is at most $(C_r a^{r-1})^m$ since $i\le J=O(a)$.

Fix $K=12r+24$. For a site in (4) divide the $i$ row positions as evenly as possible among
$$
                         q=K\lceil i/B_*\rceil
$$
pieces. Divide the $j$ positions independently as evenly as possible among the same pieces. Write $(i',j')$ for a resulting pair of sizes. Eventually
$$
         B_*/(3K)\le i'\le B_* ,\qquad
           j'\le 2i'/3,\qquad i'-j'\ge B_*/(9K).
$$
This follows from $B_*/(2K)\le i/q\le B_*/K$ and rounding by at most one. In particular the new types admit source dimensions and $i'>k$. The natural map from the tensor product of the $Z_{i'j'}$ to $Z_{ij}$ by exterior and symmetric multiplication is surjective, by monomials. Use an equivariant section.

The total number of pieces is at most $2KJ/B_*=O_r(a^{1/4})$. For each piece take $\lfloor a^{r/2}\rfloor$ separate colors, disjoint from all other pieces of that type and from the old coordinates reserved for unchanged sites. Indeed at these types $D\ge c_r B_*^r$ by taking the dimension at $r+1$ and using $i'-j'\ge B_*/(9K)$. In fixed dimension $D_{r,i',j'}/D\to0$ uniformly since $i'-j'\to\infty$, also when $j'=0$ and we only use a third of $D$. In growing dimension Section 1 supplies the same margin. Finally $r/2+1/4<3r/4$ for $r\ge2$. This proves availability even if all pieces have identical bidegrees.

Per old site, the available copies divided by its old core dimension are at least
$$
               \frac{\lfloor a^{r/2}\rfloor^K}{C_r a^{r-1}}
                          \ge a^5                                \tag{5}
$$
eventually. No counting of distinct rearrangements of the pieces is needed.

## 4. Summing and the new counts

All source sites outside the two separated sets use unchanged copies in the target, independently of the recorded entries. Thus for each fixed $\nu$ and fixed list in (4), the new free space contains the indicated multiples of the original two-alphabet representations. This follows by tensoring the inclusions with the free algebra on the unchanged coordinates, keeping only the counts and weights that occur. In particular we can take highest types $\tau,\beta$ after making the inclusions. The old core actions were discarded in the upper bound (1) of the main proof.

Let $N'$ denote the total free target dimension on the allowed coordinates with these two highest types, taking all counts subject to the following conditions. Use only types with $p_r\ge0$, at most $kD_1$ pure linear sites, pure row degree per site at most $B_*$, and row degree per site at most $\max(B_*,2E)$ throughout. For the fixed-dimensional case use only the specified $\lfloor D/3\rfloor$ colors on pure degrees at least two. These spaces contain all the constructed copies. Indeed any unchanged site with $i>B_*$ has $i<2j\le 2E$. In all cases
$$
                  n_0\le J/2+kD_1+E=J/2+o(a) .                   \tag{6}
$$

The contribution to $N$ for fixed $\nu$ and list is at most $C_r N'a^{-5m}\prod_s(1+h_s)^{-3}$ by (3) and (5). This remains true for arbitrary simultaneous counts on the unchanged types, because their color sets are disjoint from the reserved ones within this one choice. Different choices need not give independent images. There are at most $(C_r a^2)^m$ lists since $i\le J$ and $j\le E$. The geometric series in $m$ is bounded, and the sum over the $h_s$ is bounded by $(\sum_{h\ge0}(1+h)^{-3})^{D_1}$. Consequently
$$
                              N'\ge c_r N .                       \tag{7}
$$

## 5. Small spread before restriction

Decompose by the new site counts per bidegree and then use matrix Cauchy. On each factor with $n=n_{ij}$ sites and partition $\rho\vdash n$ this gives the core module $\mathbb S_\rho P_{d,i,j}$ and the Schur module on $Z_{ij}$ of label $\rho$ or $\rho'$ according to even or odd $i$. The required two highest types can be taken on the product of all the latter modules. Restricting core coordinates induces precisely the corresponding Schur projections, by functoriality. Work only with labels contributing to $N'$. In particular $\ell(\rho)\le D/3$ on fixed-dimensional pure degrees at least two. In estimating ranks we may use **all** mixed core monomials at such a pure type as the restricted space, since this only increases its Schur dimension.

For clarity recall [the compressed trace estimate](../full-rows/Spread.md#1-a-trace-estimate-with-a-restriction). Write $A\subset\operatorname{Sym}^{p}F$ for a permutation-stable monomial span of dimension $B$. The mean core Casimir compressed to $\mathbb S_\rho A$ is at most
$$
                          3p(p+d)n(1+n/B).
$$
Such bounds add under tensor products. A threshold $v$ with summed bound at most $v^2/4$ gives a subspace of spread at most $v$ **in the full product**, retaining rank at least half the restricted dimension upon projection back to the indicated coordinates. It suffices that we estimate the full allowed monomial span after the specified deletions. The arbitrary color choices inside it in Sections 1–4 need not be stable.

For growing $d$ take all the allowed core monomials on each factor. We have $B\ge0.3D$ and the minimum $B$ grows at least exponentially in $d$. Also
$$
    \sum np=O(da),\qquad
    \sum np(p+d)=O\big(d^2a+J\max(B_*,2E)\big)=o(a^2)
$$
by $p\le d+i$ and the row cap. Finally $\sum n^2p(p+d)/B\le 3(\sum np)^2/\min B=o(a^2)$ since $p\ge d-r$. This gives spread $o(a)$ and at least half the required dimension.

For fixed $d$, choose a large fixed cutoff $I>d+1$. On $p\ge I$ use the full allowed monomial space, of dimension at least $D-d$. We have $\sum np=O_d(a)$ and $\max p=o(a)$. The sum of the first terms in the trace bound is $o(a^2)$, and the other terms sum to $O_d(a^2)/(\binom{I+d-1}{d-1}-d)$. Thus for $I$ large enough we may retain half at spread $\epsilon a/3$. On $p<I$ the factors with deficits and the pure linear factors have total degree $O_{d,I}(E+kD_1)=o(a)$. They can be kept directly on the surviving coordinates.

It remains to treat the finitely many pure types with $i\ge2$ and $p=d-1+i<I$. Let $A$ be the span of mixed monomials in $P=\operatorname{Sym}^p F$. For each $1\le h\le D/3$ there is a nonzero core special linear invariant in $\mathbb S_{(w^h)}P$ whose image in $\mathbb S_{(w^h)}A$ is nonzero, for one fixed $w$ after taking common powers. Here is the change to [the balanced plane argument](../full-rows/Spread.md#2-fixed-dimension-and-bounded-pure-degrees).

The cyclic rotation of the letters has at least $D/3$ mixed monomials in full orbits, by the short-period count there for $p\ge d+1$, $d\ge4$. In the dual space reserve the orbit of the exponent vector $(p-2,2,0,\ldots,0)$, which has size $d$ and no two members differing by one letter replacement. Write $h=ud+s$ with $1\le s\le d$. Take $u$ other full orbits and $s$ orthonormal Fourier combinations on the reserved orbit. This is possible since the available count is a multiple of $d$ at least $h$. The diagonal trace is balanced and the off-diagonal trace vanishes. A positive-degree invariant nonzero on the Plücker vector exists by [the balanced orbit argument](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms). Pullback to frames gives the required rectangle by matrix Cauchy. It survives the deletion since the frame itself uses only mixed monomials.

Apply the [successive-difference construction](../full-rows/Spread.md#2-fixed-dimension-and-bounded-pure-degrees) with these rectangles. From the column count $b_h=\rho_h-\rho_{h+1}$ remove $w\lfloor(1-q)b_h/w\rfloor$, leaving a partition $\mu$ with $|\mu|\le q n+O_{d,I}(1)$. Multiply back the corresponding invariants on the initial rows of the matrix Cauchy domain. This embeds $\mathbb S_\mu P$ into $\mathbb S_\rho P$ with spread at most $p|\mu|$. Upon restriction, the product is still nonzero on the smaller matrix space and multiplication there is injective in a polynomial domain. Thus the restricted rank is at least
$$
          \dim\mathbb S_\mu A
                \ge q^{D(D-1)/2}\dim\mathbb S_\rho A
$$
by Weyl dimension. Taking the same fixed $q>0$ sufficiently small on these finitely many types bounds their total spread by $\epsilon a/3$. This retains a fixed positive fraction.

All restrictions, projections and multiplications used in this section respect the indicated multiplicity spaces and preserve the final site profile of each summand. Distinct Cauchy labels remain separate under restriction. Summing the ranks and using (7) proves the counting lemma. $\square$
