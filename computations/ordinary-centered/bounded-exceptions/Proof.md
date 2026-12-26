# A constant number of rows at the lower edge for consecutive powers

Research draft of 26 December 2026, developed with OpenAI Codex. The argument and earlier project inputs await independent mathematical review and formal verification. Work in characteristic zero.

## 1. Result

Let $a\ge2$, $b=a+1$, and $\lambda\vdash ab$. Pad with zeros through row $a$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
                 N=a-\#\{i<a:\lambda_i>a\}.
$$

**Theorem.** For both parities,
$$
   \boxed{\qquad \lambda_{a-1}\ge a,\qquad
                 N\ge\min(a/2,192)\quad\Longrightarrow\quad S\le T .\qquad} \tag{1}
$$

In particular it suffices to have at least **191 rows of length exactly $a$** among the first $a-1$, with all those first $a-1$ rows of length at least $a$. The remaining rows above $a$ have no additional size restriction. The constant is a sufficient bound and has not been optimized.

**Consequence.** Among consecutive powers with $\lambda_{a-1}\ge a$, any failure must have $\lambda_a\le2$ and between one and 190 rows of length exactly $a$ among the first $a-1$. Indeed the [one-deficit comparison](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row) covers none, and [disjoint transfer](../disjoint-transfer/Surplus.md) covers $\lambda_a\ge3$. The full ordinary conjecture remains open here.

The [preceding theorem](../distinguished-site/Proof.md) required $N\ge a/2$ or $N\ge256\lceil a/N\rceil$. Its second threshold grew with $a$. Two arguments allow the number of independent forms to remain fixed. First, nonvanishing of one of two adjacent binary projections replaces a long sequence of order-one operations. Second, a first variation in a single coordinate leaves an output weight with just one candidate input. A binary contraction distinguishes it from the old image even when every available coordinate occurs.

## 2. Reduction to a projection

We need only consider
$$
                     192\le N<a/2,\qquad L=\lceil a/N\rceil\ge3.
$$
Write $U=\mathbb C^N$. For a product $D=\prod_{j=1}^a\ell_j$ of general elements of $U$, project $D\otimes f$, $f\in\operatorname{Sym}^m U$, to the Pieri summand of type $(a,m)$ for $0\le m\le a$. Denote this map by $L_{D,m}$.

**Projection theorem.** In this range,
$$
       \ker L_{D,m}=
        \begin{cases}
          0 &m<a,\\
          \langle\ell_1^a,\ldots,\ell_a^a\rangle &m=a,\ a\text{ even},\\
          \langle D,\ell_1^a,\ldots,\ell_a^a\rangle &m=a,\ a\text{ odd}.
        \end{cases}                                                     \tag{2}
$$
Each displayed list is independent.

Here is why this suffices. For $\ell(\lambda)>a$ use Pieri. For last row $\delta\ge3$ use disjoint transfer. Otherwise take the [quotient at width $a$](../split-quadratic/Proof.md#2-using-width-a) with $r=a-N$ row letters and row label the positive excesses over $a$. In the two respective quotients the core labels are $a-\delta$ and $(a,a-\delta)$. The permutation character is $\operatorname{sgn}^a$. On a complement to the kernel of the restricted first map one obtains an injection. The restriction sets the last row-variable column to zero and gives $L_{D,a-\delta}$ on the general fibers, with dimension $N$.

* For odd $a$, apply [Sections 3–5 of the splitting argument](../split-quadratic/Proof.md#3-restricting-the-first-map) with (2). The only possible loss is the exterior power of quadratics at $\delta=0$. Its [second image](../split-quadratic/Split.md) requires $a\ge11$ and $N\ge6$.
* For even $a$, use [Sections 3–4 of the distinguished-site argument](../distinguished-site/Proof.md#3-the-symmetric-source-and-the-first-image) with (2). At $\delta=0$ the restricted kernel is a product of symmetric powers, supplied by the second image for $a\ge6$.

The polynomial extensions of the coefficients in both arguments use $N-2\ge2$. Thus all remaining requirements hold here. This proves (1) subject to (2).

## 3. Moving the repeated factors

Choose a basis $x_1,\ldots,x_N$. Use the first exponents $d_j$ of the [monomial theorem](Monomials.md), with $L=\lceil a/N\rceil$, $M=\max d_j\le L+1$ and $2M/3\le d_j\le M$. For $D_0=x^d$, the [monomial theorem](Monomials.md) identifies the kernel at $m=a$. Distinct input monomials have distinct output weights. The kernel basis consists of
$$
               x_j^{a-t} x^v,\qquad 0\le t<d_j,\quad
                         |v|=t,\quad v_j=0,                              \tag{3}
$$
together with $D_0$ in odd degree only. Here $a\ge128M>4M$.

For each $j$ fix a single $i(j)\ne j$, for example its cyclic successor. Form
$$
       D(\tau)=\prod_{j=1}^N\left(x_j^{d_j}+\tau x_{i(j)}^{d_j}\right).
$$
Every factor splits over $\mathbb C$. Write $L_0,L_1$ for the constant and linear terms of $L_{D(\tau),a}$. By eliminating a maximal invertible block of $L_0$, as in the [first-variation bound](../split-quadratic/Projection.md#1-a-coalesced-product), the generic nullity is at most
$$
                  \dim\{f_0\in\ker L_0:L_1 f_0\in\operatorname{im}L_0\}.
$$

Fix $j$ and $1\le t<d_j$. Put $i=i(j)$, $d=d_j$ in the local calculation, and $c=(d_h)_{h\ne j}$. At weight with $j$th entry $a-t$ and remaining entries $c+v+d\varepsilon_i$, only one term of the variation acting on (3) can contribute. Other variations at the same center leave the $j$th entry above $a$. Terms centered elsewhere or arising from the product itself have $j$th entry at most $3M<a-t$. The single choice $i(j)$ therefore forces the indicated $v$.

At this weight the old image is spanned by the projection of the first tensor below. The single candidate variation projects the second.
$$
 \begin{array}{c|cc}
       &\text{first factor}&\text{second factor}\\ \hline
   \text{old} &x_j^d x^c & x_j^{a-t-d}x^{v+d\varepsilon_i}\\
   \text{variation} &x^{c+d\varepsilon_i}& x_j^{a-t}x^v
 \end{array}                                                            \tag{4}
$$
We show these projections are independent unless $v=t\varepsilon_i$.

## 4. A pure outside column

Use binary exponent columns as in [the monomial theorem](Monomials.md#1-columns-and-projections). On the two inputs in (4) the total degree at each position is the same. The binary scalar projection on that tensor product detects the Pieri projection. In the variation the second exponents outside $j$ sum to $t$. Split the outside positions into two groups of at least two each, multiply within each and contract to order $t$ between the groups. Both first exponents are at least $4M/3>t$, so exactly one term survives, using all second letters. Pair the resulting pure first power of degree $a-t$ with the pure second power at $j$. This proves nonvanishing of the variation.

Suppose $v_i<t$. We construct a test nonzero on the old input and zero on the variation.

Choose $h\ne i,j$ with $v_h>0$. Group all positions outside $i,j,h$ into two groups with at least two positions each, and multiply within each. On both inputs these two columns agree, and each has first exponent at least $4M/3>t$. Contract them to order $u=t-v_i-v_h$, using all their second letters. The result is a nonzero pure first column of degree at least $t-u$. This includes order zero.

Now contract that pure first column with position $i$ to order $t-u$. In the variation the second exponent there is only $v_i<t-u$ and this gives zero. For the old input it is $v_i+d\ge t$, so the operation is nonzero. On the old input multiply the resulting outside columns together. The two exponents are $a-d-t,d$, complementary to the $j$th column $d,a-t-d$. Full contraction gives a nonzero scalar. Thus the projections in (4) are independent as asserted.

Each coefficient with $v_i<t$ in (3) must vanish in a vector counted by the variation bound. This leaves at most one dimension per $j,t$, including $t=0$. The total bound is $a$ plus one for odd degree. For a general product the rank is at least the generic rank in this family. The pure powers are in the kernel by the determinant matching formula, and the product itself is killed in odd degree. Independence follows by restriction to a single hyperplane and interpolation as [before](../split-quadratic/Proof.md#4-the-exact-loss). This proves (2) in degree $a$. The [lower-degree argument](../split-quadratic/Projection.md#4-lower-degrees) uses only the kernel description and $N-1>2$, completing (2). $\square$

## 5. A positive source with 191 rows at the lower edge

For every odd $a\ge385$, put $r=a-192$ and
$$
              \alpha=(r+1,\ 194,\ 2^{191},\ 1^{r-193}),\qquad
              \lambda=(a+\alpha_1,\ldots,a+\alpha_r,a^{191},0).
$$
Then $|\alpha|=2a$, $N=192$ and the [shifted diagram construction](../split-quadratic/Split.md#3-which-wedges-suffice) with strict parts $(r,192)$ gives precisely $\alpha$. The product of this alternating polynomial in quadratics with $\prod_i X_i$ gives a nonzero source class by evaluation on general fibers, as in [the kernel calculation](../split-quadratic/Proof.md#4-the-exact-loss). Thus $T\ge S>0$.

This family is outside the sufficient bound of the [preceding theorem](../distinguished-site/Proof.md) since $N<a/2$ and $N<256\lceil a/N\rceil$. For the [linear coefficient test](../linear-output/Proof.md#1-result) one needs $m\ge1$. The first two rows alone give $H\ge r-K+193-K=a+1-2K$, so $C+H+K(T_0-1)>a\ge b-m$ for every $K\ge1$.
