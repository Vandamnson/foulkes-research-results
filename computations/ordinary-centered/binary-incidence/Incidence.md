# Imposing a repeated root by one Koszul complex

Research draft of 23 December 2026. Characteristic zero. Independent mathematical review of this proof and its earlier inputs is pending. This removes an extra second-row hypothesis in the [two-correction comparison](../binary-pairs/Pairs.md), denoted by P. The full ordinary conjecture remains open.

## 1. The ordinary comparison

Write $b>a$, $\lambda=(A,B,\nu)\vdash ab$, $4\le L=\ell(\lambda)\le a$, $q=\nu_1\ge3$, $p=|\nu|$, and
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad t_0=ab-p-2B.
$$
We retain the common assumption
$$
                            2B\le L(L-2q).                                      \tag{1}
$$
In particular $L\ge2q+1$.

**Theorem 1.** If every part below row two belongs to $\{q,q-2\}$, then $T\ge S$. The numbers of both types of rows are arbitrary. The same conclusion holds whenever the [list in P, Section 1](../binary-pairs/Pairs.md#1-statement) has at most one entry or consists of two entries $(v,h),(v,h+1)$.

For example, for any $v$ between $1$ and $L-3$ the assertion covers
$$
                (A,B,q^v,(q-2)^{L-2-v})
$$
under (1) without the former condition $v=1$ or $B\le 2a+q-2+\binom v2$. We do not claim priority over other approaches to particular diagrams.

The previous proof filtered the incidence scheme by how many repeated roots go to a divisor. The cohomology of an individual quotient in that filtration can give an extra cost. Imposing divisibility by the entire repeated factor at once places every possible positive even cohomology group outside the weight interval in use. This gives both the extension and a stronger lower bound.

## 2. A vanishing theorem for higher orders of divisibility

Let $U_n=\operatorname{Sym}^n\mathbb C^2$, and let $\mathbf P^n=\mathbf P(U_n)$ parametrize binary forms up to scale. Use $\mathrm{SL}_2$ throughout. Fix
$$
 \begin{gathered}
      m\ge L,\qquad j\ge0,\qquad s=m+j\le a,\qquad
      u=a-s,\quad k=b-s,\quad D=s+u+k,\\
      1\le i\le\min(s,k),\qquad T_i=(u+i)(k-i).
 \end{gathered}
$$
Let $1\le K\le q+1$, $P=p+2d$ with $d$ an integer, $d\ge-(L-2)$, $P\le mq$ and $p+d\le mq$. The threshold $K$ denotes an order of vanishing. Consider the spaces
$$
       N(c)=U_{mc-P-Kj}\otimes\bigwedge^j U_{c-K},\qquad c\ge a.                 \tag{2}
$$
In exterior site coordinates, these arise after dividing by $j$ brackets each raised to the $K$th power. Removing the Vandermonde identifies them with sections on
$\mathbf P^1_X\times\mathbf P^j_W$ of bidegree $(mc-P-Kj,c+1-j-K)$. Coefficients act through the product $X^m W$. Both degrees are nonnegative since $c\ge s=m+j$, $m\ge L>2q$, and $P\le mq$.

Use [the incidence complex (5) of the repeated-root draft](../binary-veronese/Veronese.md#2-the-two-complexes), denoted by V. Its cohomology $H_i^n(N)$ is the cohomology on
$$
 \mathcal Z=\{(X,W,H,Z): H Z=X^m W\},\qquad \deg H=s-i,\quad\deg Z=i,           \tag{3}
$$
of the restriction of $\mathcal O(-P-Kj,1-j-K,D,s-i)$ in the indicated order. Equality is in $\mathbf P^s$. In fact all twists $D-l$ for $0\le l\le i$ are at least $a$, so the section interpretation applies with higher vanishing.

**Theorem 2.** At binary highest weights $w$ with $|w-t_0|\le T_i$ one has
$$
                            H_i^n(N)=0 \qquad(n\ge2).                           \tag{4}
$$
If $m(j+K-1)-P-Kj\ge-1$, the same holds for $n=1$. This last condition is automatic when $K=q+1$.

## 3. Eliminating the free factor

Over the line with point $X$ form the rank-$m$ quotient bundle
$$
       Q=(U_s\mathcal O)/(U_j\mathcal O(-m)),
$$
where the map in the denominator multiplies by $X^m$. Then
$$
                            Q^\vee=U_{m-1}\mathcal O(-j-1).                    \tag{5}
$$
Indeed in the invariant pairing on $U_s$, monomials pair only at complementary exponents and those pairings are nonzero. For $X$ the first coordinate the annihilator of $X^m U_j$ is $X^{j+1} U_{m-1}$. Equivariance and equality on fibers give (5).

In $\mathbf P^1_X\times\mathbf P^{s-i}_H\times\mathbf P^i_Z$, the condition that $HZ$ maps to zero in $Q$ cuts out (3) scheme-theoretically. The projective subbundle for multiples of $X^m$ has the unique free factor $W$ as a projective coordinate. The equations are regular. Before substituting $HZ$, they are $m$ independent linear equations in the product coordinate in $\mathbf P^s$, locally over $X$. They remain regular by flatness of the product map for $H,Z$ as in V, Section 2. Equivalently pull back their exact [Koszul resolution](https://stacks.math.columbia.edu/tag/062D) by this flat map.

On the incidence, $\mathcal O_W(1)=\mathcal O_H(1)\mathcal O_Z(1)\mathcal O_X(-m)$ by the two factorizations. Thus in position $-z$, $0\le z\le m$, our resolution on the three ambient factors is
$$
 \begin{gathered}
     \bigwedge^z U_{m-1}\otimes \mathcal O(e,A_z,B_z),\\
     e=m(j+K-1)-P-Kj-z(j+1),\\
     A_z=D+1-j-K-z,\qquad B_z=m+1-i-K-z .                                    \tag{6}
 \end{gathered}
$$
The $-z(j+1)$ comes from (5), and the two $-z$ shifts come from bilinearity in $H,Z$.

By [cohomology of projective space](https://stacks.math.columbia.edu/tag/01XS), the middle factor gives no positive degree. Indeed $A_z\ge i+1-K\ge -(s-i)$. If the last factor contributes in degree zero, total degree is at most $1-z$. It cannot exceed zero except when $z=0$ and $e\le-2$. This accounts for the qualification about degree one in Theorem 2.

It remains to exclude positive total degrees coming from the last factor in degree $i$. This requires
$$
      B_z\le-i-1,\qquad i\ge z,\qquad y=m-z\in[0,K-2].                         \tag{7}
$$
The middle inequality uses the upper bound one on the contribution from the first factor. In particular $K=1$ has no such terms. For $K=2$ only $z=m$ can occur and even that requires $i\ge m$. This restriction already explains why an estimate at a small divisor index can improve.

## 4. Weight exclusion

Assume (7). Then $A_z\ge0$ because $A_z\ge i+1-K+y\ge m+1-K$. For the first line start with its signed degree $e$. Put
$$
 w_* = z(m-z)+e+(s-i)A_z+i(-B_z-i-1).
$$
The exterior factor has top weight $z(m-z)$ and the last term uses the top cohomology of the last projective space. If $e\ge0$ this is the largest available weight. For $e=-1$ there is no cohomology. For $e\le-2$ replace $w_*$ by $w_*-2(e+1)$.

Direct substitution of (6), $a=s+u$ and $b=s+k$ gives the signed loss
$$
 \begin{aligned}
   ab-p-T_i-w_*&=2d+(s-y)^2+z+j(2K-1)+F,\\
                   F&=i(2u+i-2K+3+2y).                                      \tag{8}
 \end{aligned}
$$
Since $i\ge z=m-y$ and $m\ge2K-1$, we have $F\ge z(m+y-2K+3)\ge0$.

When $e\ge0$, use $s-y\ge L-q+1$. The right hand side of (8) is at least
$$
                 (L-q+1)^2-2(L-2)>L(L-2q).
$$
When $e\le-2$ the true loss is (8) plus $2(e+1)$. As $e=m(K-2)+y(j+1)-P-Kj$, this is
$$
     -2(p+d)+(s-y)^2+z-j+2(j+1)y+2+F+2m(K-2).
$$
Now
$$
 \begin{aligned}
 F+2m(K-2)&\ge z(m+y-2K+3)+2m(K-2)\\
           &=m^2-m+y(2K-3-y)\ge m^2-m.
 \end{aligned}
$$
Also $(s-y)^2+z-j=(z+j)^2+z-j>m$ because $z\ge(m+3)/2$. Thus the true loss is greater than $m(m-2q)\ge L(L-2q)$ using $p+d\le mq$. By (1) in both cases every weight from (7) satisfies $w+T_i<t_0$. The hypercohomology spectral sequence for (6) now gives (4) and the degree-one assertion. $\square$

## 5. Two interacting corrections with no extra cost

**Proof of Theorem 1.** The case of at most one pair follows from [the tableau comparison, Theorem 2](../binary-tableaux/Tableaux.md#2-the-precise-test-and-lower-bound). For the remaining case use [P, Sections 2–4](../binary-pairs/Pairs.md#2-the-rank-in-the-lower-bound) with $r=v+1$, $d=h-v$, $P=p+2d$. The first term in P (7), the kernel $J_{m,r}$ of the restriction to one more repeated root, has precisely (2) with $j=r$, $K=2$. Here $p+d=|\rho_h|\le(L-1)q$ and $d\le q-1$, so $P\le Lq$. The other hypotheses on the parameters follow directly.

At $s=m+r\le a$, the rank bound [P (9)](../binary-pairs/Pairs.md#4-bounding-the-rank-after-incidence) removes the degree-zero incidence cohomology of this kernel from that of the source of the connecting map. By (4) on the relevant weights,
$$
       H_i^0(J_{m,r})=\chi_i(J_{m,r})+H_i^1(J_{m,r})
                   \succeq\chi_i(J_{m,r})
$$
in highest multiplicities. Thus none of the extra terms in P (9) are needed. For $s>a$ the earlier argument already had no incidence. The first difference in P (9) still contributes exactly P (11) after applying the comparison functionals.

In the notation of [P (10)](../binary-pairs/Pairs.md#4-bounding-the-rank-after-incidence) the separate contributions per reserved pair, after removing the common shift by $d$, are $M_{m,r}^{(1)}+x M_{m+1,r}^{(1)}$. The rank bound costs at most $x U_{m+1,r-1}^{(2)}$ at the specified coefficient. Hence in [P (16)](../binary-pairs/Pairs.md#6-restoring-the-paired-contributions) one may use the stronger polynomial
$$
                    \boxed{\quad N_{m,r}=M_{m,r}^{(2)}
                                      +x^2 M_{m+2,r-1}^{(2)}.\quad}             \tag{9}
$$
The equality follows by splitting the chosen exponents according as one is present or absent. Both terms are coefficientwise nonnegative by [the marked-part theorem, Corollary 3](../binary-jets/Jets.md#5-the-alternating-sums-in-the-ordinary-comparison). The same holds for the unreserved terms. This proves the comparison. When the tail has only $q$ and $q-2$, the sole possible internal drop is of size two. The list is therefore one of the cases covered. $\square$

In [the last example of P](../binary-pairs/Pairs.md#7-numerical-checks-and-limits), $s=21$, $i=2$, $m=19$, $r=2$. At $B=47$ the earlier word estimate charged one for a possible degree-two group. Equation (7) excludes that group since $2<19$. The lower bound per reserved pair increases from $850$ to $851$. This conclusion concerns the bound, without claiming equality for the rank.

## 6. Scope

The argument uses the specific description of the connecting map for two consecutive corrections. The general vanishing (4) applies to higher orders of divisibility, including orders where there is no established decomposition of the shear corrections into such kernels. It does not provide that decomposition. In particular the [three-term interaction](../binary-interaction/Interaction.md#3-a-forced-rank-one-differential) still needs control.
