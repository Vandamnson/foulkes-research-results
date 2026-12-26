# An overlap criterion for ordinary Foulkes multiplicities

Research draft of 26 December 2026, developed with OpenAI Codex. This proof and its earlier project inputs await independent mathematical review and formal verification. Work over $\mathbb C$, which suffices in characteristic zero.

## 1. A comparison from the penultimate row

Let $b$ be even, $a=b-1$, and $\lambda\vdash ab$ of length at most $a$, padded with zeros. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Subtract $b$ from all $a$ rows. List the positive entries as $\alpha$ and the absolute values of the negative entries as $\beta$, both in decreasing order. Put
$$
    m=|\alpha|=|\beta|,\qquad
    o=|\alpha\cap\beta|=\sum_i\min(\alpha_i,\beta_i).
$$
The intersection uses left-justified diagrams with missing parts zero. Let $k=\lambda_{a-1}$ and $\delta=\lambda_a$. We consider $k<b$ and $\delta=0,1$. Write
$$
        \beta=(b-\delta,\gamma),\qquad s=b-k=\gamma_1,\qquad
        g=|\gamma|,\quad r=\ell(\alpha),\quad p=\ell(\gamma),\quad N=k-r .
$$

**Theorem 1.** Suppose
$$
                 k\ge24,\qquad N\ge\max(5,p+2).
$$
Then
$$
       \boxed{\qquad m+o\le2k+1\qquad\Longrightarrow\qquad S\le T .\qquad}     \tag{1}
$$
Equivalently the numerical test is $g+2s+o\le b+1+\delta$. When $N\ge k/2$ the lower cutoff on $k$ can be replaced by $10$, keeping the other conditions.

The [example in Section 5](#5-unbounded-multiplicities) has $g/b$ tending to one, unbounded largest excess, unbounded largest deficit among the first $a-1$ rows and unbounded source multiplicities. At $\delta=0$ an overlap of size $b$ exceeds the allowance in (1). The unrestricted ordinary conjecture remains open in this work. The [previous comparison](../square-increment/Proof.md#1-a-linear-allowance-below-the-rectangle) for $b\ge21g+4$ allows all overlaps and both parities.

We obtain (1) by proving the following stronger estimate. For alphabets $V,W$ of lengths $r,p+1$ set
$$
 \mathcal E(V,W)=\operatorname{Sym}\left[
                \sum_{l\ge2} h_l(V)h_l(W)\right],\qquad
       \operatorname{Sym}[G]=\sum_{i\ge0} h_i[G].
$$

**Theorem 2.** Under the hypotheses of (1), including the overlap bound,
$$
                   S=[s_\alpha(V)s_\beta(W)]\mathcal E(V,W)
                          \ \le\ T .                                \tag{2}
$$
The strategy is to remove $s$ sites from the intermediate square. The overlap bounds the number of sites needed to keep the entire source. On the resulting subspace each of the $s$ free sites supplies one entry of a determinant. This replaces a projection with many rows by a binary one of degree $k$. A [second version](Partial.md) frees fewer sites and gives the exact first change in the source dimension at the boundary of this test.

## 2. When the number of sites no longer matters

Use the [mixed quotient](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices). For $q\ge r+p+1$ take $q$ sites in the $r$-row array $X$ and the $(p+1)$-row array $B=(Y,Z)$, with $Y$ the first row. Take the quotient by $BX^{\mathsf T}=0$. At each site $i$ require equal degrees in $B_i$ and $X_i$. Take invariants under simultaneous permutations of sites and highest types $\alpha,\beta$ in $X,B$ respectively. Write $E_q$ for this vector space. Site symmetry holds because the determinant twist has exponent $b$ even, independently of $q$.

In particular $S=\dim E_a$. The target has $b$ sites, a new first row $A$ preceding $B$, positive type $(b,\beta)$, and degree in $(A_i,B_i)$ one higher than degree in $X_i$. Its ideal uses all rows, including $A$. The square space $E_b$ maps to this target by
$$
              F\longmapsto\operatorname{pr}_{(b,\beta)}
                                     \left(\prod_{i=1}^b A_i\,F\right).     \tag{3}
$$
Here $\operatorname{pr}$ is orthogonal projection to highest vectors of the indicated weight with the factorial monomial inner product. In those degrees it is the isotypic projection, so commutes with column substitutions by matrix Cauchy. The ideal is stable under the positive row action. Thus (3) is well defined and respects the prescribed site and excess conditions.

For $q>k$ the difference $\dim E_q-\dim E_{q-1}$ is the coefficient of $s_\alpha(V)s_\beta(W)$ in
$$
                 \prod_{v\in V,w\in W}(1-vw)
                  \ h_q\left[\sum_{l\ge1}h_l(V)h_l(W)\right].          \tag{4}
$$
This is the [mixed character identity](../mixed-center/Mixed.md#1-rational-cauchy-identity) with the constant site canceled on subtraction. Each of the $q$ positive sites costs at least one in each alphabet. If $d$ sites have degree at least two, then $d\le m-q$. The remaining ones give $h_{q-d}[VW]$. Cauchy uses the same partition of $q-d$ in both alphabets, which must fit in both labels by Littlewood–Richardson, even after multiplying by the signed polynomial factor. Thus a nonzero term requires
$$
                       o\ \ge\ q-d\ \ge\ 2q-m .
$$
By (1) this is impossible for $q\ge k+1$. For $q\ge m$ the mixed character is unrestricted in the number of occupied sites and its relation factor cancels the linear generators. This proves the equality in (2) and
$$
                         \dim E_k=\dim E_a=\dim E_b .
$$

Restriction $E_b\to E_k$ setting the last $s$ sites to zero is an isomorphism. For surjectivity use the [harmonic realization](../harmonic-products/Algebra.md#2-a-product-inequality). The adjoint between harmonic representatives is averaging over placements with $s$ constant sites, an injection given by multiplication by the $s$th power of the constant-site generator in a polynomial ring. Equivalently pair each restriction with a harmonic vector on $k$ sites and extend the latter by constants in the pairing. Equal dimensions give injectivity.

## 3. The free sites and the binary projection

Suppose a vector maps to zero in (3). Set only the last $s$ columns of $X$ to zero. By site balance the input now uses none of the last $s$ columns of $B$. On the remaining sites it is the restriction in $E_k$. Hold the remaining $r$ by $k$ matrix $X$ general, and put $U=(\ker X)^*$, of dimension $N$. In these coordinates the positive rows have ordinary letters in $U$ and $s$ extra free letters $z_1,\ldots,z_s$. Let $\ell_1,\ldots,\ell_k$ be the coordinate restrictions in $U$ and $D=\prod_i\ell_i$. This tuple is general up to basis, since the matrix of any rank-$N$ quotient with kernel of dimension $r$ can occur. Writing $F(Y,Z)$ for the restricted input on this fiber, we have
$$
       \operatorname{pr}_{(b,b-\delta,\gamma)}
           \left(\prod_{j=1}^s A_{z_j}\ D(A)\,F(Y,Z)\right)=0.           \tag{5}
$$
Indeed the substitution takes every defining relation to zero and commutes with the projection.

Put $h_j=1+\gamma'_j$ for $1\le j\le s$. Choose ordered sets $I_j$ of $h_j$ ordinary coordinates. Apply the differential minors on the initial $h_j$ rows of $Y,Z$ to form
$$
       H_{\mathbf I}(Y)=
          \left(\prod_{j=1}^s \det(\partial_{(Y,Z)_{[h_j],I_j}})\right)
               F(Y,Z)
              \quad\in\operatorname{Sym}^{k-\delta}U .              \tag{6}
$$
All $Z$ entries have been differentiated away. These polynomials determine $F$, since initial-row minors of these heights times $k-\delta$ singleton $Y$ factors span the highest space by matrix Cauchy. Pairing with the products is the same as pairing (6) with the singleton factors.

In (5) test with the $s$ minors on $A,Y,Z$ with columns $(z_j,I_j)$ and initial $h_j+1$ rows. Complete the test by any binary highest polynomial of type $(k,k-\delta)$ in ordinary coordinates of $A,Y$. The product is highest of the exact target type. Only the term using $A_{z_j}$ in each tall minor pairs nontrivially with the input. Consequently
$$
                      \operatorname{pr}_{(k,k-\delta)}
                                 (D(A)H_{\mathbf I}(Y))=0.          \tag{7}
$$

For $N\ge k/2$, use the [even product theorem](../one-deficit/Comparison.md#3-a-projection-for-a-product-of-linear-forms) or the [odd product theorem](../split-quadratic/Projection.md) with $k\ge10$ even or $k\ge11$ odd. For $5\le N<k/2$ use [the three-group lemma](../three-groups/Proof.md#2-a-projection-in-dimension-five-and-higher) with $k\ge24$. At $\delta=1$ the kernel in (7) is zero and hence $F=0$ on the general fiber. At $\delta=0$ we obtain
$$
       H_{\mathbf I}=\sum_{i=1}^k c_{i,\mathbf I}\ell_i^k
                                +e_{\mathbf I}D ,                   \tag{8}
$$
with $e_{\mathbf I}=0$ when $k$ is even.

**Eliminating the odd term.** Regard the arrays $c_i,e$ as elements of $\bigotimes_j\bigwedge^{h_j}U$ using alternation of the minors. Let $\nabla$ be the polarization detaching a single letter of a symmetric power, and write $\wedge_j$ for wedging the detached letter into exterior slot $j$. The tensor of (6) satisfies
$$
                            \wedge_j\nabla H=0
                   \qquad\text{for each } j .                      \tag{9}
$$
In coordinates this is the alternating sum of one extra $Y$ derivative and the minor in slot $j$. It is zero by the repeated $Y$ row of that differential determinant.

The $k$ vectors $\ell_i^{k-1}$ and the $N$ first partial derivatives of $D$ are jointly independent. Indeed restrict a relation to $\ell_i=\ell_l=0$ for any distinct $i,l$. All derivatives vanish and the $k-2$ remaining powers are independent on that subspace, since the restricted forms are nonzero and pairwise nonproportional for a general tuple with $N\ge4$. Independence follows by multiplying linear functionals separating one form from each other and padding the degree. Vary the pair to kill every power coefficient. A directional derivative of $D$ vanishing identically would, on $\ell_i=0$, give zero directional derivative of $\ell_i$ for every $i$. The forms span, so the direction is zero.

It follows from (8) and (9) that $\ell_i\wedge_j c_i=0$ and $v\wedge_j e=0$ for every $v\in U$ and every $j$. Since $s\ge1$ and $h_j\le p+1<N$, the latter forces $e=0$. In each slot $c_i$ is divisible in the exterior algebra by $\ell_i$.

## 4. The remaining powers on symmetric sites

Take $\delta=0$. The map (6) is the adjoint, up to the choice of normalization of alternating tensors, of the map multiplying the $s$ prescribed minors and a degree-$k$ polynomial in $Y$. Their composition on the highest space of type $(b,\gamma)$ is a nonzero scalar by irreducibility and the spanning assertion above. In particular it recovers $F$ after dividing by that scalar. Apply this multiplication separately to the terms $\ell_i^k\otimes c_i$, with the same normalization. We obtain $F=\sum F_i$. In coordinates beginning with $\ell_i$ every minor of $F_i$ contains this letter. Expanding after subtracting a multiple of the first row from each $Z$ row gives
$$
             F_i=\ell_i(Y)^b\,
                \eta_i\left(Z-\frac{Z_{\cdot i}}{\ell_i(Y)}Y\right), \tag{10}
$$
where $Z_{\cdot i}$ lists the evaluations by $\ell_i$. The argument of $\eta_i$ has rows in $\ker X$ with $i$th coordinate zero. Each of the $s$ minors contributes one $\ell_i(Y)$, in addition to the $k$ copies from (8). We can recover $\eta_i$ from this particular $F_i$ by setting $Y_i=1$, $Z_{\cdot i}=0$.

We justify that these coefficients are polynomial in the original arrays. This step is needed to deduce a restriction on the excess type. The argument parallels the [extension on the deleted incidence variety](../square-increment/Kernel.md#1-coefficients-supported-at-a-site) but needs independence of ordinary powers only.

Use the open set where $X$ retains full rank on deleting any two columns. Then the $\ell_i$ are nonzero and pairwise nonproportional, so their $k$th powers are independent everywhere on this set. By (8) with the odd term eliminated, solving on a nonvanishing minor in local frames gives regular $c_i$ there, by density. The construction of each $F_i$ is intrinsic and the choice $Y_i=1$ can be made locally regularly. Hence each $\eta_i$ is regular on that open set of
$$
                  X_{\widehat i}Z_{\widehat i}^{\mathsf T}=0
                 \qquad\text{with }X_i\text{ free},                 \tag{11}
$$
where hats mean deletion. The deleted matrix has $k-1$ columns. Its full-rank locus in (11) is a vector bundle over that matrix locus times the free column. It is dense by varying the matrix with $Z$ fixed. Dropping its rank by $d\ge1$ has codimension $d(N-1+d-p)\ge N-p\ge2$ in (11), counting the $dp$ more free entries of $Z$. On the bundle, failure of the two-column deletion condition has codimension at least $N-1$, by the rank formula on the full matrix including $X_i$. The incidence ring is a reduced complete intersection by the [mixed quotient calculation](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices), hence normal by Serre's criterion since the bundle is smooth. The coefficients extend regularly across the complement, and are thus represented by polynomials.

Scale each $X_l$ by $t_l$ and its positive coordinates by $t_l^{-1}$. The decomposition by the independent powers in (8) with $e=0$ commutes with this action, and $F$ is balanced. Consequently (10) makes $\eta_i$ have degree exactly $b$ in the free column $X_i$ if nonzero. Extraction commutes with the excess row action. The ring in (11) is a tensor product of the free-column ring with a polynomial representation in the other excess variables and $Z$. Thus by Pieri a nonzero extracted vector of type $\alpha$ would have $\alpha_1\ge b$. But $m=b+g$ and $\beta_1=b$, so this would imply $m+o\ge2b+g>2k+1$.

We have shown $F=0$ on the general fiber for both values of $\delta$. These fibers determine the class in $E_k$ by reducedness and density of full rank, since $k-r\ge p+1$. The restriction in Section 2 was an isomorphism, so the original vector in $E_b$ vanishes. Thus (3) is injective in this range. This proves Theorems 1 and 2. $\square$

## 5. Unbounded multiplicities

For an integer $s\ge4$ write $\epsilon=s\bmod 2$, $u=\epsilon(s-1)$, and take
$$
 \begin{aligned}
    b&=s^2+5s+4,\qquad k=b-s=(s+2)^2,\qquad r=s^2+2s+2-u/2,\\
    \alpha&=(s+2,2^{r-1}),\qquad
    \gamma=(s,(s-\epsilon)^{s-1}),\qquad \beta=(b,\gamma).
 \end{aligned}
$$
This gives $\lambda$ by adding the excesses to the first $r$ rows of $(b^{b-1})$ and taking the deficits in reverse order at the bottom. There are $2s+u/2$ untouched rows in between. Here $g=s^2-u$, $o=3s+2$, $N=2s+2+u/2$, and $2k+1-m-o=3+u$. Theorem 2 applies with both parities of $k$ represented. The largest excess and the number of deficit rows tend to infinity while $g/b\to1$.

Let $P_{\ge2}(s)$ count the partitions of $s$ with no part one. We claim
$$
                             T\ge S\ge P_{\ge2}(s) .
$$
For each such partition choose its parts as generator degrees in $\mathcal E$ and add $r$ more generators of degree two. These choices give distinct multidegrees by generator size.

Suppose the partition has $t$ twos. Group **all** $r+t$ quadratics together. Use the higher degrees to obtain a simultaneous one-row type $(s-2t),(s-2t)$ by taking products of highest monomials, including the empty product at degree zero. In the quadratics take the labels
$$
                   (2+2t,2^{r-1}),\qquad
                   (b-s+\epsilon+2t,(s-\epsilon)^s).
$$
Both have size $2(r+t)$ and all parts even. Cauchy for the quadratics includes the tensor product of the two symmetric powers of order $r+t$ on quadratics. Every even partition of this size occurs in such a power, by products of leading principal minors of a symmetric matrix. These highest polynomials are nonzero on the identity matrix. The two labels differ from $\alpha,\beta$ by horizontal strips of size $s-2t$. For odd $s$, one of the deleted boxes on the deficit side lies in the second row, at column $s$, and the others lie in the first row strictly farther right. The generator degrees of the two groups are disjoint. Thus Pieri applies on both sides, giving at least one contribution for each choice of partition. This proves the bound, which tends to infinity already by counting parts two and three. $\square$
