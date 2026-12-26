# A distinguished site at consecutive powers

Research draft of 26 December 2026, developed with OpenAI Codex. This argument and the earlier project inputs await independent mathematical review and formal verification. Work in characteristic zero.

## 1. Both parities

For $a\ge2$, $b=a+1$ and $\lambda\vdash ab$, put
$$
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Pad with zeros through row $a$, and set
$$
            r=\#\{i<a:\lambda_i>a\},\qquad N=a-r.
$$

**Theorem.** The ordinary comparison $S\le T$ holds if
$$
   \boxed{\qquad \lambda_{a-1}\ge a,\qquad
         \bigl(N\ge a/2\ \text{ or }\ N\ge256\lceil a/N\rceil\bigr) .\qquad} \tag{1}
$$
In particular, it suffices to have $\lambda_{a-1}\ge a$ and $N\ge\min(a/2,20\sqrt a)$. Indeed if $N<a/2$ and $N\ge20\sqrt a$, then $N^2\ge400a>256(a+N)$. Under the penultimate-row condition, $N$ is one plus the number of rows of length exactly $a$ among the first $a-1$.

There is also a strict comparison for even $a\ge4$,
$$
              \lambda=(2a,2a,a^{a-3})\quad\Longrightarrow\quad S<T .      \tag{2}
$$

The [quadratic splitting argument](../split-quadratic/Proof.md) gives (1) for odd $a\ge11$. For even $a$ the source has a different symmetry. The first map can lose a product of symmetric powers, and a sum with one distinguished site in the target supplies that product and one further summand. Neither argument establishes injectivity of the canonical map. The unrestricted conjecture remains open in this work.

## 2. The even projection

Let $a\ge10$ be even. Suppose $N\le a$ satisfies the second condition of (1), and $U$ has dimension $N$. For a product $D=\prod_{i=1}^a\ell_i$ of general elements of $U$, project $D\otimes f$ for $f\in\operatorname{Sym}^m U$ to the Pieri summand of type $(a,m)$ with $0\le m\le a$. Its kernel is
$$
            0\quad(m<a),\qquad
             \langle \ell_1^a,\ldots,\ell_a^a\rangle\quad(m=a).           \tag{3}
$$
For $N\ge a/2$ this is the [even projection theorem](../one-deficit/Comparison.md#3-a-projection-for-a-product-of-linear-forms). We verify the extension to $N\ge256 M$ where $M=\lceil a/N\rceil$ and $N<a/2$.

Use the [coalesced product](../split-quadratic/Projection.md#1-a-coalesced-product) with exponents $d_i$ differing by at most one. The [large-dimension monomial proof](../split-quadratic/Monomials.md#4-a-subset-with-controlled-excess) for $h\ne d$ only uses equal totals $a$ and the indicated size hypotheses. It gives nonvanishing whenever $d_i+h_i\le a$ for all $i$. For $h=d$, all column pairs are diagonal. Add positions until their total degree first reaches or exceeds $a$. An exact sum gives a scalar by complementary exponents. Otherwise the excess $c$ is even and less than $2M$. The selected group has more than $c$ members since $a\ge128M^2$. Use order two on $c/2$ disjoint pairs there, with nonzero coefficient by [the transvectant formula](../split-quadratic/Monomials.md#1-operations) for positive proportional columns. Both exponent sums drop by $c$. Multiplication within each group and the final complementary pairing give a nonzero invariant.

Thus the kernel at the coalesced product consists just of monomials of excessive concentration. Apply the [first variation and coefficient recurrence](../split-quadratic/Projection.md#2-a-coefficient-at-distance-t-from-the-top). These calculations use only the exponents and never require oddness. The coalesced product itself is absent from the kernel this time. The dimension bound is therefore $\sum_i d_i=a$. The pure powers belong to the kernel by the matching formula and are independent by interpolation. The [lower-degree proof](../split-quadratic/Projection.md#4-lower-degrees) applies directly, since the coefficient of $D$ is absent. This proves (3).

## 3. The symmetric source and the first image

Take $a\ge10$ even and put $\delta=\lambda_a$. Use Pieri if $\ell(\lambda)>a$ and [disjoint transfer](../disjoint-transfer/Surplus.md) if $\delta\ge3$. Otherwise let $\alpha$ be the positive differences $\lambda_i-a$ through row $a-1$, so $|\alpha|=2a-\delta$.

Take the [width-$a$ quotient model](../split-quadratic/Proof.md#2-using-width-a) with the one change that the site character is now symmetric, since the twist is $\operatorname{sgn}^a$. In detail, the row letters form $V=\mathbb C^r$, with numerical columns $z_i\in V^*$ forming the array $Z$.

* The source on $a$ sites has $ZX^{\mathsf T}=0$ and $X$ degree $a-\delta$, with degree in $z_i$ one more than in $X_i$.
* The target on $a+1$ sites has $ZX^{\mathsf T}=ZY^{\mathsf T}=0$ and highest binary type $(a,a-\delta)$, with equal degrees in $z_i$ and $w_i=(Y_i,X_i)$.

Take site invariants in both. Row multiplicity of $\alpha$ gives the two ordinary coefficients.

As in [the restriction argument](../split-quadratic/Proof.md#3-restricting-the-first-map), choose a row-equivariant section for symmetric source polynomials. Sum over the omitted site $j$ the products
$$
                 \prod_{i\ne j} Y_i\ \cdot f(Z_{\widehat j},X_{\widehat j}).
$$
Project to the indicated binary type and take the target class. Denote this map by $A$, and restriction to $z_{a+1}=0$ by $R$. The restricted map $R A$ on general fibers is the projection (3) with $m=a-\delta$ and $\ell_i$ the coordinate forms on $\ker Z$ for the remaining $a$ columns. The positive degree at each old site eliminates all terms except the one omitting the last site. General fibers detect the source quotient as before, so $R A$ is injective for $\delta>0$.

For $\delta=0$, every element of $\ker(R A)$ has on general fibers the unique expression
$$
                           \sum_i c_i(Z)\ell_i(X)^a .
$$
The [polynomial coefficient argument](../split-quadratic/Proof.md#4-the-exact-loss) applies here. On the open set retaining rank after any three columns are deleted the powers are independent. The complement has codimension at least $N-2\ge2$. Each coefficient extends polynomially, and column scaling gives degree $a+1$ in $z_i$ and degree one in each other column. Site symmetry makes $c_1$ symmetric in those other $a-1$ columns and determines the remaining coefficients. Conversely every such polynomial gives a class by summing the corresponding $c_i(Z)X_i^a$, detected on general fibers unless the polynomial is zero. Hence
$$
                 \ker(R A)\simeq
            \operatorname{Sym}^{a+1}V\otimes\operatorname{Sym}^{a-1}V .     \tag{4}
$$

## 4. One distinguished site

Take $\delta=0$. For $P\in\operatorname{Sym}^a V\otimes\operatorname{Sym}^a V$, evaluated as a polynomial in two vector arguments, polarize the second argument symmetrically into $a$ arguments. Write $P(z_i\,;\,(z_j)_{j\ne i})$ for this evaluation, normalized to recover the original polynomial on equal arguments. Define
$$
        B(P)=\sum_{i=1}^{a+1}
             \left(\prod_{j\ne i}[w_i,w_j]\right)
                       P(z_i\,;\,(z_j)_{j\ne i}) .                       \tag{5}
$$
Here brackets are determinants and the class is taken in the target quotient. Each term has degree $a$ in $z_i$ and $w_i$, and degree one in each of $z_j,w_j$ elsewhere. The sum is symmetric on sites, has binary type $\det^a$, and gives $R B=0$. It is row-equivariant.

**Claim.** The map $B$ is injective for even $a\ge6$.

By Pieri the domain has each two-row type $(2a-t,t)$ once for $0\le t\le a$, omitting types with too many rows. Take coordinate functions $x,y$ on $V^*$, using $x$ only when $r=1$. A highest polynomial in two arguments $u,v$ is
$$
              x(u)^{a-t}x(v)^{a-t}
                 (x(u)y(v)-y(u)x(v))^t .
$$
For $t=0$ use just the two powers of $x$.

Take $w_1=(1,1)$ and divide the other sites into two groups of sizes $2,a-2$, taking $w_j=(1,0)$ and $(0,1)$ respectively. Only the term $i=1$ survives because each other site has an equal partner. Set $z_1$ to the first coordinate vector and make the sum of the $z_j$ in each group equal to $-z_1$. These are exactly the two required equations. Apart from the fixed nonzero bracket factor, the evaluation of (5) is
$$
                \binom{a}{t}^{-1}[s^t]\prod_{j\ne1}
                              \bigl(x(z_j)+s\,y(z_j)\bigr).              \tag{6}
$$
Here $\binom{a}{t}^{-1}$ denotes the reciprocal binomial coefficient. Set all further coordinates zero.

* For $t=0$ use nonzero $x$ entries in each group summing to $-1$ and all $y$ zero.
* For $t=1$ use $(1,-2)$ as the two $x$ entries of the first group and $(1,-1)$ as its $y$ entries. The linear coefficient of their product is $-3$. Give the second group nonzero $x$ entries summing to $-1$ and $y$ entries zero.
* For $2\le t\le a-2$ take exactly $t$ nonzero $y$ entries in the second group summing to zero. For $t=a-1,a$ take two nonzero $y$ entries in the first and $t-2$ in the second, summing to zero separately. Such lists exist since every nonempty count is at least two. Use nonzero $x$ entries in each group summing to $-1$. Now (6) reads the leading coefficient of a degree-$t$ product.

Thus each highest polynomial has a nonzero target value, proving the claim by complete reducibility.

Pieri gives the character identity
$$
   \operatorname{Sym}^a V\otimes\operatorname{Sym}^a V
          \simeq
   \bigl(\operatorname{Sym}^{a+1}V\otimes\operatorname{Sym}^{a-1}V\bigr)
                       \oplus \mathbb S_{(a,a)}V
$$
with the last term zero when $r=1$. The image of (5) intersects the image of $A$ on a row-stable complement to (4) trivially, by restriction. Their sum therefore supplies the entire source character plus the last summand. Taking row multiplicity of $\alpha$ proves the comparison and proves strictness at $\alpha=(a,a)$, which is (2). The latter labels have $N=a-2\ge a/2$ in the range in question.

## 5. Small endpoints

For $2\le a\le9$, (1) requires $r\le\lfloor a/2\rfloor$. Again discard $\ell(\lambda)>a$ and use [disjoint transfer](../disjoint-transfer/Surplus.md) for $\lambda_a\ge3$. At each $\delta=0,1,2$ enumerate all $\alpha\vdash 2a-\delta$ with at most $\lfloor a/2\rfloor$ parts. The labels are
$$
    (a+\alpha_1,\ldots,a+\alpha_r,a^{a-1-r},\delta)
$$
with zeros omitted. The [endpoint calculation](endpoints.py) gives the following [counts](endpoints.txt) by direct character recursion. This finite calculation is part of the proof.

| $a$ | Labels | Positive $S$ | $S=T$ | $S>T$ |
| ---: | ---: | ---: | ---: | ---: |
|2|3|2|3|0|
|3|3|1|2|0|
|4|13|12|3|0|
|5|16|6|3|0|
|6|49|47|0|0|
|7|64|34|2|0|
|8|165|158|0|0|
|9|220|135|7|0|

The computation uses the [Schur recursion](../linear-output/REVIEW.md#3-ordinary-character-checks) for both ordinary coefficients. In detail use $n h_n[h_d]=\sum_{j=1}^n p_j[h_d]h_{n-j}[h_d]$. On the Weyl numerator of a smaller label, the factor $p_j[h_d]$ adds $j$ times a nonnegative vector of sum $d$. In each residue class modulo $j$, list the desired strictly decreasing shifted exponents. For each such exponent take a predecessor of the same residue at most that exponent and strictly above the next smaller one, or at least zero for the last. These are exactly the nonzero matching determinants, because the allowed columns of the matching matrix are nested. Sort the predecessors, keeping the sign, and subtract the staircase to get the smaller label. The script also tests strictness in (2) at $a=4,6,8$. This finishes the proof. $\square$
