# A replacement at the odd boundary

Use the transvectant convention of the [two-row shift draft](../centered-raising/Proof.md). Take odd $n=2r+1\ge9$, $m=n-1$. Write $S_j$ for binary forms of order $j$. At generic $H\in S_n$ the square map
$$
 D_H:S_{n-1}\longrightarrow S_{2n-5}/H S_{n-5},
 \qquad P\longmapsto(P,H)_2\bmod H
$$
has rank $n-1$. Although the map has a kernel, there is an explicit covariant $U(H)$ of degree $n$ and order $2n-5$ **outside its generic image**.

In either graded algebra of the two-row shift draft, denote the first-row generator by $Q_0$ and write $J_{b,n}(B,\nu)$ for the dimension of the image of the highest space at $(A,B,\nu)$ modulo $Q_0$, with $A=bn-B-|\nu|$. Then
$$
 J_{b+1,n}(B+2,\nu)\ge J_{b,n}(B,\nu)
             \qquad(A-B=n-1,\ n\text{ odd},\ n\ge9).
$$
The same boundary inequality holds at even $n\ge6$ by the generic injectivity there. This is a comparison in each algebra separately.

## 1. The extra covariant and the obstruction

Take
$$
 Q=(H,H)_{n-1},\qquad B_6=(H,H)_{n-3},\qquad
 G=Q^{r-3}((B_6,Q)_2,Q)_1,\qquad U=(G,H)_1 .
$$
The two quadratic covariants have orders $2,6$. The degree and order of $G$ are $n-1,n-3$, respectively.

Specialize in the chart $X=1$ to
$$
 h(t)=(t-c)g(t)^2,\qquad
 g(t)=\prod_{i=1}^r(t-z_i)
$$
with distinct real numbers $c,z_1,\ldots,z_r$. Lowercase letters denote dehomogenizations, except that $G(t)$ abbreviates $G(1,t)$. Modulo $h$ one has
$$
 (P,H)_2\equiv m(m-1)(p h''-2p'h'),
 \qquad U\equiv(n-3)G h'.
$$
If $D_H P=U\bmod H$, evaluation at the double roots gives $p=gv$, $\deg v\le r$. After differentiating at the double roots and evaluating at $c$ we obtain
$$
 g'(z_i)v(z_i)=-\eta G(z_i),\qquad
 2(g'v-gv')(c)=\eta G(c),\qquad \eta=\frac{n-3}{m(m-1)}.
$$
Indeed $h''(z_i)\ne0$, while $h'(c)=g(c)^2$ and $h''(c)=4g(c)g'(c)$. The partial fractions of $v/g$ consist of a constant and simple poles with residues $v(z_i)/g'(z_i)$. Differentiating at $c$ forces
$$
 \frac{G(c)}{g(c)^2}
 +2\sum_i\frac{G(z_i)}{g'(z_i)^2(c-z_i)^2}=0 .                 \tag{1}
$$
The homogeneous equations with $U=0$ give $p$ proportional to $g^2$, which indeed solves them. The rank here is $n-1$. As the generic rank is $n-1$ by the [skew matrix calculation](Proof.md#5-the-odd-boundary-at-order-two), a single failure of (1) yields augmented rank $n$, also generically.

## 2. An explicit nonvanishing calculation

First take
$$
 H_*(X,Y)=X^rY^{r-1}(X+Y)^2.
$$
At this form $G(1,0)\ne0$. Here are details. Divide $Q$ and $B_6$ by the respective nonzero constants
$$
 (-1)^r\binom{2r}r((r+1)!\,r!)^2,\qquad
 (-1)^{r-1}\binom{2r-2}{r-1}
     \left(\frac{(r+2)!\,(r-1)!}{3!}\right)^2.
$$
In increasing $Y$-degree the coefficients become
$$
 q=\left(\frac{2r}{r+1},\frac4{r+1},1\right),\qquad
 s=\left(1,\frac{12}{r+2},\frac{6(r^2+5)}{(r+1)(r+2)},
        \frac{24r}{(r+1)(r+2)},\frac{3r}{r+2},0,0\right).
$$
For example, put $M_i=X^{n-i}Y^i$. The contribution of $(M_i,M_j)_k$ to position $i+j-k$ is
$$
 \sum_a(-1)^a\binom ka[n-i]_{k-a}[i]_a[j]_{k-a}[n-j]_a,
$$
using falling factorials. With $i,j\in\{r-1,r,r+1\}$, the upper and lower summation limits are $\min(k,i,n-j)$ and $\max(0,k-j,k+i-n)$. Substituting $H_*=M_{r-1}+2M_r+M_{r+1}$ gives the displayed coefficients.

For the rescaled forms the first two coefficients of $(B_6,Q)_2$ are
$$
 k_0=60s_0q_2-10s_1q_1+4s_2q_0,\qquad
 k_1=40s_1q_2-16s_2q_1+12s_3q_0 .
$$
Thus the constant term of $((B_6,Q)_2,Q)_1$ in the chart is
$$
 4k_0q_1-2k_1q_0=
 -\frac{960(r-2)(r-1)(r+3)}{(r+1)^3(r+2)}\ne0 .
$$
Since $q_0\ne0$, this proves nonvanishing.

Apply a real invertible binary substitution fixing $[1:0]$ and moving the other two roots to finite distinct positions, then rescale to a monic form in the chart. This preserves nonvanishing of $G(1,0)$ by covariance. For example substitute $X\mapsto X+Y$. The resulting form has root multiplicities $r-1,r,2$ at $0,-1,-1/2$ respectively. Exactly one multiplicity is odd. Write each multiplicity as a collection of pairs, with the unique single root $c$ at the odd one. Perturb all centers away from zero to nearby distinct real values, keeping the centers at zero together for now. We may keep $G(1,0)\ne0$ by continuity.

Finally separate the centers at zero by small distinct real displacements. There are at least two such centers since $r-1\ge3$, counting $c$ when it is there. Each of their terms in (1) diverges in absolute value with the same sign because its denominator tends to zero and the numerator tends to the same nonzero value up to a positive factor. All other terms stay bounded. Thus (1) fails. This proves the generic nonimage claim.

The [checks](replacement.py) evaluate the displayed coefficients and test augmented ranks on paired roots. See [the main argument](Proof.md) for the passage to first differences.
