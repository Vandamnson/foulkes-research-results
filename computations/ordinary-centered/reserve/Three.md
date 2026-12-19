# At most three boxes per row

Local proof draft, 14 December 2026. Characteristic zero. Independent review pending. The result concerns the ordinary inequality.

Let $a<b$, $d=b-a$, and $\lambda\vdash ab$ of length at most $a$, padded with zeros. Assume
\[
                           |\lambda_i-b|\le3\quad(1\le i\le a).
\]
Use $\rho$ for the partition of deficits and $\delta$ for the partition of excesses, as in [Reserve.md](Reserve.md). Let $S,T$ be the source and target there. We may omit the rectangle, which was already treated there.

**Theorem E.** If $b$ is odd and $a>20$ then $S=0$. If $b$ is even then $S=0$ unless
\[
                  \rho=\delta=(3^u,2^v,1^z),\qquad u\ge z.
\]
In that case put $s=u+v+z$ and $c=3u+2v+z$. Then
\[
           S\le \lfloor(u-z)/2\rfloor+1,                          \tag{29}
\]
with equality if $a\ge c$. The ordinary inequality holds for even $b$ under either of the following conditions.

* For $d=1$ it suffices that $b\ge c+\rho_1$.
* For $d\ge2$ put $D=2\lceil d/2\rceil$, $p=2D\lceil s/D\rceil$. It suffices that
\[
                b\ge3s+2d,\qquad b\ge p+E_d(3),
          \quad E_d(3)=2\lceil\max(d,3)/2\rceil .                 \tag{30}
\]
In fact $T\ge\lfloor s/2\rfloor+1$ under (30).

For example $b\ge 3s+3d+3$ suffices at every positive gap in the even case, since $p\le 2s+2D-2$. Thus linearly many exceptional rows are permitted. At $d=2$ and $s\ge2$, (30) follows already from $b\ge3s+4$ with $b$ even. The comparison in the first bullet is the sharper range at the end of [the earlier adjacent result](../../ordinary-1015/adjacent-rectangle-theorem.txt).

## 1. Computing the source bound by transposing both alphabets

Apply the symmetric-function involutions $\omega_X,\omega_Y$ simultaneously **before** specializing to three variables each. For a one-site character $h_j(X)h_j(Y)$, this takes symmetric powers to the same symmetric powers of $e_j(X)e_j(Y)$, and likewise exterior powers to exterior powers. Indeed on applying an outer power sum $p_k$ in one alphabet the sign correction from the involution is $(-1)^{(k-1)j}$. The two signs cancel. The extracted labels are now $\rho',\delta'$, of length at most three.

For odd $b$ use the exterior algebra on the full one-site alphabet in the mixed model. In three letters on each side the transformed alphabet has dimension $\sum_{j=0}^3\binom3j^2=20$. Its $a$-th exterior power is zero when $a>20$. The same argument at any width bound $h$ gives zero source when $a>\binom{2h}h$.

For even $b$ drop the length cutoff in (4) of Reserve. The resulting alphabet after the involutions and specialization is
\[
                  \wedge^2 X\otimes\wedge^2 Y
                       \ \oplus\ \det X\otimes\det Y .
\]
Here $X,Y$ now have dimension three. Cauchy and $\wedge^2 X=\det X\otimes X^*$ show that the summands of the symmetric algebra are indexed by a partition $\nu$ of length at most three and an integer $j\ge0$. The corresponding labels are equal on the two sides, with common triple
\[
               (L-\nu_3,L-\nu_2,L-\nu_1),\qquad L=|\nu|+j .
\]
The term has $|\nu|$ sites of degree two and $j$ sites of degree three. Thus $\rho=\delta$ is necessary. For $\rho'=(s,u+v,u)$ the choices are exactly
\[
        s\le L\le\lfloor c/2\rfloor,\quad
        \nu=(L-u,L-u-v,L-s),\quad j=c-2L .
\]
In particular $u-z=c-2s\ge0$. This proves (29), and also proves that the term with exactly $s$ occupied sites contributes one copy. That term has $u-z$ threes and $v+3z$ twos.

For the equality claim, the source model at $a\ge c$ gives the full symmetric algebra with degrees zero and one removed. One way to see this directly is to use the mixed-coordinate quotient before highest extraction. In bidegree $(c,c)$, products of the sums over sites of nonconstant one-site monomials of equal positive and negative degree form a basis for permutation invariants of site weight zero. Indeed expanding these products by coincidences gives the orbit sums with distinct labels plus lower-length sums, with nonzero diagonal coefficients. All monomials in the abstract generators use at most $c$ factors. The incidence entries are exactly the degree-one sums. In taking the invariant part of the ideal one can take invariant coefficients, by projecting to weight zero and averaging, since every entry is invariant. Thus the quotient removes just the degree-one generators. This proves the equality equivariantly.

## 2. Restriction for the smallest possible support

We give a separate lemma. Let $D_0$ be a $t$ by $n$ matrix with all maximal minors nonzero, let $K=\ker D_0$, and let $Y_0$ be an $s$ by $n$ matrix. Consider polynomials of row highest type $\delta$ of length $s$, all of whose site multidegrees have support exactly $s$ and have degree at least two at each occupied site. Then restriction to $D_0Y_0^{\mathsf t}=0$ is injective if
\[
                             n\ge s+2t .                         \tag{31}
\]

Here is the proof with the two column groups separated. In the site representation $V=\mathbb C^n$ of linear forms, Cauchy identifies the row-highest space with $\mathbf S_\delta V$. Let $\gamma=\delta-(1^s)$. Use the natural inclusion
\[
           \mathbf S_\delta V\ \hookrightarrow\
                       \bigwedge^s V\otimes\mathbf S_\gamma V .
\]
This is the Cartan summand, of multiplicity one by Pieri. The inclusion commutes with linear maps, in particular the restriction $V\to K^*$. For example first realize the Schur module as the top summand in the tensor of its column exterior powers, then project all but the first column onto their top summand. These maps are given by tensor permutations and symmetrizations and the highest tensor goes to a nonzero tensor. One can further embed the second factor into a tensor power.

At any fixed support $I$ of size $s$ the first factor must be $e_I$, the exterior product of the coordinate forms in $I$. The second factor still uses every site of $I$ and no others, by the degree assumption. Suppose the restriction is zero. Choose disjoint sets $P,Q$ of size $t$ outside $I$. Test the first exterior factor on the $s$ coordinate vectors at $I$ corrected into $K$ with pivots $P$. Test the remaining positions on arbitrary coordinate vectors in $I$ corrected using $Q$. A contributing support must lie in both $I\cup P$ and $I\cup Q$, hence equals $I$. On this support the first evaluation is a unit up to sign and the other evaluations are arbitrary coordinate tests. This forces the entire component on $I$ to be zero. Varying $I$ proves (31).

This criterion is independent of the width of $\delta$. In particular it applies to the single profile of length $s$ from Section 1.

## 3. Independent rectangular polynomials with two sets of sites

Assume $d\ge2$ and let $U$ have dimension $d$. Put $F=\operatorname{Sym}^d U$. We need at least $\lfloor s/2\rfloor+1$ copies of $\det^p$ in
\[
                 \operatorname{Sym}^s F\otimes
                          \operatorname{Sym}^{p-s}F.             \tag{32}
\]
By Section 1 of [Slices.md](../dual-count/Slices.md), take a nonzero $f\in\operatorname{Sym}^D F$ of character $\det^D$. For $A,B\in F^*$ write
\[
                        f(xA+yB)=\sum_{i=0}^D x^i y^{D-i}f_i(A,B).
\]
The $D+1$ coefficients $f_i$ are algebraically independent. To check this, polarize $f$ to a symmetric multilinear function of $D$ arguments. On inputs $v_j^d$ with $v_j\in U^*$ this is a nonzero polynomial by spanning. Its row character is $\det^D$, so it is a linear combination of products of $D$ maximal minors, by the Cauchy argument of Reserve. When two arguments coincide the polynomial vanishes, since the two identical columns need $2d>D$ occurrences in those determinants. More explicitly one retains only products with degree $d$ at each column, and each nonzero determinant can use at most one of the two columns. Choose a tuple of $D$ pure powers on which the polarization is nonzero. On their linear combinations $f(\sum_j z_j v_j^d)$ must therefore equal a nonzero multiple of $\prod_j z_j$. Taking $A,B$ to be two such combinations realizes every binary form of degree $D$ up to the fixed scalar, by factorization over $\mathbb C$. This proves independence.

Write $p=2hD$ with $h=\lceil s/D\rceil$. The monomials in the $f_i$ with $2h$ factors and sum of indices $s$ have the required character and bidegree. Their number is the number of partitions of $s$ in a $2h$ by $D$ rectangle. It is at least $\lfloor s/2\rfloor+1$. Indeed write $s$ as the sum of $h$ integers $u_i\in[0,D]$ with all but at most one even, by using full blocks of $D$ and one remainder. For each $0\le j\le\lfloor s/2\rfloor$ choose $j_i\le\lfloor u_i/2\rfloor$ with $j_i\ge0$ and sum $j$. The pairs $(u_i-j_i,j_i)$ give the required partitions, provided that the resulting multisets distinguish $j$. To ensure this, choose the $j_i$ by filling full blocks first and the remainder last. The contribution of each pair to the sum of the squares of all indices is strictly decreasing at each unit increase of $j_i$ up to its bound. Thus the partitions for successive $j$ are distinct. This proves (32).

## 4. Combining the bounds

Use the fixed profile of length $s$ in Section 1 and take a nonzero highest polynomial $f_0(X_0,Y_0)$ of that profile on a specified set $I$ of $s$ sites. Here $X_0,Y_0$ have $s$ rows each. It is invariant under permutations preserving the assigned degrees and has equal positive and negative degrees at each site. Take $p$ sites containing $I$. From (32) take linearly independent polynomials $P$ in the $U$ columns at these sites of degree $d$ at each, symmetric separately on $I$ and on the other $p-s$ sites, of row character $\det^p$. Choose a fixed nonzero rectangular polynomial $Q$ on the remaining $b-p$ sites. It exists since $b-p$ is even and at least $d$.

Apply the replacement (7) of Reserve to $P Q f_0$ using the reserve $Q$, which has at least three determinant occurrences. Then symmetrize as in (8). Recover the assigned $Y$ multidegree and set the unmarked $X$ columns to zero. The recovered coefficient is a common nonzero multiple of $f_0$ times the average of $P Q$ over permutations of the $b-s$ unmarked sites. The marked permutations of the stabilizer fix $P$. The unmarked average is injective on the span of the $P$, since with the marked variables retained as coefficients this is multiplication by $Q$ in the polynomial algebra on $F$. Thus the copies are independent before restriction.

At every generic choice of the positive matrix with $t=d+s$ rows, apply (31) with $n=b$. This is allowed precisely by the first inequality of (30). The construction leaves all $Y$ degrees unchanged through symmetrization up to site permutations. Hence all the copies survive in the mixed quotient, proving the claimed lower bound.

For $d=1$ the cited adjacent calculation is included in the archive. In that calculation $b\ge c+\rho_1$ permits every profile in the stable target formula, which contains the full diagonal source algebra. This completes the proof of Theorem E.

## Boundary

For $d\ge2$ the proof needs disjoint pivot sets in (31). When $2s+d\le b<3s+2d$ the label can fit in the allowed number of rows while these sets do not fit. Also (32) was used at a multiple of $2D$, which may consume more sites than necessary. The argument does not establish the ordinary comparison throughout this remaining range. A different construction in [Full-height.md](Full-height.md) covers the boundary $a=2s$, $d=2$, $u=s$.
