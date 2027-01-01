# Bounding the first row through the median of the lower rows

Research draft, 1 January 2027. Work in characteristic zero. This proposed proof uses earlier project drafts. Independent mathematical review and formal verification are pending.

For $b=a+g\ge a\ge4$, write $\lambda=(A,B,\nu)\vdash ab$ and set
$$
 S_b=[s_\lambda]h_a[h_b],\qquad T_b=[s_\lambda]h_b[h_a],
   \qquad q=\lambda_3,\quad e=a-q,\quad K=B-a-1,\quad k=K/a .
$$
Call $S_b>T_b$ a failure. For $\ell(\lambda)\le a$, pad $\nu$ to length $a-2$, write $z$ for its lower median and put
$$
         H=a-z,\qquad M=\frac1a\sum_{i=1}^{a-2}|\nu_i-z|.
$$

## 1. Statements

**Proposed theorem.** For failures with $\lambda_3\le a$ as $a\to\infty$,
$$
        \boxed{\qquad
         H=O((1+M)\log a),\qquad
                       A=O(a(1+M)\log a).
                       \qquad}                                      \tag{1}
$$
In particular there are absolute $C,a_0$ such that, for $a\ge a_0$,
$$
        \lambda_3\le a,\quad \lambda_1\ge Ca(\log a)^2
                \quad\Longrightarrow\quad S_b\le T_b.                \tag{2}
$$
There is no extra condition on the height or gap, and the constants are not evaluated.

The [logarithmic window](../logarithmic-window/Proof.md) already requires $g+M+e+k=O(\log a)$ on failures with $q\le a$. The median can be much smaller than $q$ despite this condition. For example, take $a$ odd, $b=a+1$, $B=2a$, and
$$
       \nu=(a-1,(a-1-D)^{a-3}), \qquad A=ab-B-|\nu|,
$$
with $D$ even, $\log a=o(D)$, $D=o(a)$. Then $M=D/a=o(1)$, $H=1+D$, $A\sim aD$, and $e=1$. The bound (1) gives the comparison eventually. All parts and $b$ are even, so the source is positive by [the real-square argument](../short-row-prefix/Proof.md#3-a-finite-example-and-a-family).

The new step uses the actual degrees of a Schur weight on the lower rows. Where one site has too little space left for scalar powers, a marked extra direction can supply it. The [interval construction](Bands.md) makes this reversible even on large sums of weight spaces. A separate [use of unoccupied weight values](Orbits.md#3-few-classes) distinguishes labels that acquire equal scalar exponents.

## 2. Reduction

There is equality when $g=0$ and $S_b=0$ above height $a$. Suppose a sequence of failures with $q\le a$ satisfies
$$
          a\to\infty,\qquad (1+M)\log a=o(H).
$$
By [the previous estimates](../logarithmic-window/Proof.md#3-proof) and the [polynomial-gap corollary](../corner-response/Proof.md#1-statements) we have
$$
          g+M+e+k=O(\log a),\qquad K\ge a/4,\qquad H=o(a).
$$
Choose an integer $T$ with
$$
   \log a=o(T),\qquad T\le(\log a)^2,\qquad (1+M)T=o(H).
$$
For example take the floor of the smaller of $(\log a)^2$ and $\sqrt{H\log a/(1+M)}$.

Use the [centered model](../all-height-excess/Cover.md#1-two-vanishing-conditions). Let $\mathcal U_j$ be the symmetric translation-invariant highest polynomials on $j$ sites of type $(B,\nu)$. Let $\mathcal F_{j,d}$ be the subspace of degree at most $d$ at each site. Put $n=a+1,\ N=a-1,\ x=B-a=K+1$. We have
$$
       S_b\le\dim\mathcal U_a,\qquad T_b\ge\dim\mathcal F_{n,a}.
$$
For the second inequality homogenize and multiply by the pure first-letter generator at fixed inner degree $a$ to pass from $n$ to $b$ sites. Indeed with $p=|\nu|$,
$$
       n(a-1)-2B-p=(a-2)H-2(K+1)-1+O(aM)>0
$$
eventually, using $p=(a-2)(a-H)+O(aM)$. Thus the auxiliary labels are legal at both caps $a-1,a$, and the first-row margin at cap $a$ exceeds $a$.

Let $\mathcal D$ be the dual cokernel of centered restriction $\mathcal F_{n,a-1}\to\mathcal U_a$ by adjoining zero. For the permutation and sum-zero spaces $U_j,V_j$, write
$$
         Z(K)=\dim\left(U_N\otimes\operatorname{Sym}^K U_N
                    \otimes S_\nu V_N\right)^{\mathfrak S_N}.
$$
We use
$$
                          \dim\mathcal D\le (K+2)Z(K).                \tag{3}
$$

### Checking the endpoint of the restriction estimate

For $q\le a-1$ this is [the general $D=K$ estimate](../carrying-exponents/Proof.md#2-reduction-to-a-scalar-estimate). We recall why it also holds at $q=a$. In the [marked cap expansion](../double-power/Cap.md) used at cap $a-1$, the coefficient tests require degree at least $a$ at the marked site. There are $B-q$ singleton columns and $q$ nonsingleton columns. If $q=a$, the former number equals $K+1$. The maximal possible residual singleton degree $t=K+1$ can leave no free singleton for the exchange argument.

At this particular degree take every singleton input in the kernel of the marked coordinate. None of the required $a$ occurrences can come from them. Each of the $q=a$ nonsingleton columns contributes at most one marked occurrence by alternation, so every such column supplies exactly one. The leading coefficient consequently has the marked covector in each of these columns, directly by expansion of the minors. The residual type is $S_\nu$ on the quotient by that covector, exactly as in the cap argument. Equivalently, contracting the first position at the mark in each of these columns leaves the lower Schur tensor on that quotient.

Now use the [alternated row generators](../missing-site/Row.md#1-column-alternation-with-restricted-lower-entries) with one power at the second site for every $t>0$. They span the stated leading coefficients since the ideal of the first powers of the other centered coordinates contains every positive scalar degree. Subtracting the leading terms leaves only smaller residual degrees, where a singleton is free and the usual exchange argument applies. At $t=0$ use the whole first row at the mark. This descent concerns the span of generators before imposing the missing-label condition on their sum. The [paired row tests](../missing-site/Row.md#3-the-paired-row-tests) on the sum then bound each positive degree by $Z(t-1)\le Z(K)$, using the invariant linear form to increase scalar degree. The all-equal row test is available since $B-q=K+1>0$, and also costs at most $Z(K)$. This proves (3).

### What the increment must supply

On $a$ sites write $s_i$ for one scalar letter and $Z_i$ for a transverse vector. Let $Y$ be the dimension of polynomials invariant under site permutations and simultaneous translation of these variables, of scalar degree $x$ and transverse highest type $\nu$, having **combined** degree at most $a-1$ per site. By [the marked-site theorem](../marked-restriction/Proof.md#1-the-restriction-theorem),
$$
          \dim\mathcal F_{n,a}-\dim\mathcal F_{n,a-1}\ge Y .          \tag{4}
$$
The margin exceeds $a=n-1$. Horizontal Pieri bounds the shear degree by $q\le a$; the boundary term vanishes by the combined cap. It suffices to show $Y\ge(K+2)Z(K)$, since $\dim\mathcal U_a\le\dim\mathcal F_{n,a-1}+\dim\mathcal D$.

## 3. The actual degree available at a site

Use $m=a-2$ ordinary labels, an additional label $y$ and a final label $o$, making $a$ in all. Set
$$
          \omega=(q-\nu_m,\ldots,q-\nu_1), \qquad
                     \beta=(q,\omega).
$$
Use the [orbit estimate](Orbits.md#1-the-comparison-to-prove), whose hypotheses follow from Section 2. Its output dimension $\mathcal J$ counts ordinary scalar exponents below $28T$ with total at most $K-2-59T$. At each histogram one takes invariants of its stabilizer in the sign twist by $q$ of $S_\beta$ on the coordinate covectors of the $m+1$ labels other than $o$. The allowed raw weights $w$, counting occurrences of those covectors, satisfy
$$
                e+w_y\ge0.7a,\qquad e+w_i\ge50T
                                      \quad(i\text{ ordinary}).
$$
Extend the histogram by exponent $29T$ at $y$ and $30T$ at $o$. These exponents are unique, so the full permutation stabilizer is exactly the former ordinary stabilizer. Distinct old histograms remain distinct. The total scalar degree is at most $K-2$.

For the transverse part let $V_a=\{v\in\mathbb C^a:\sum v_i=0\}$. The coordinate covectors other than $o$ restrict to a basis of $V_a^*$. First transfer $r=50T$ copies of direction $y$ to $o$ in the complementary space on all $a$ covectors, by $E_{o,y}^r/r!$. Then restrict to $V_a$ and use
$$
       \operatorname{sgn}^q S_\beta V_a^*
                           \simeq S_\nu V_a
$$
as permutation modules. The composition on the indicated weights is injective. Indeed after restriction the covector at $o$ is minus the sum of the others. In the original $y$-weight the coefficient is exactly $(-1)^r\binom{w_y}r$ times the input. All other terms have lower $y$-weight. The leading coefficient is nonzero since $w_y\ge0.7a-e$, and the triangular argument works on the entire sum. The maps commute with the ordinary stabilizer.

The resulting transverse highest polynomials are translation invariant. At site $i$ their degree is at most $q-w_i'$, where $w'$ is the weight immediately after transfer and **before** restriction, with $w'_o=r,\ w'_y=w_y-r$. Indeed use complementary exterior columns against
$$
        \iota_{\mathbf1^*}(e_1\wedge\cdots\wedge e_a)\in\det V_a,
                 \qquad \mathbf1^*=\sum_i e_i^* .
$$
A covector in a dual column excludes that label from the resulting column by alternation. Each label can occur at most once in every other column. The complementary identification follows as in [the binary construction](../transverse-weights/Binary.md#1-binary-columns-and-complementary-weights), here with one fixed row of ones. Thus every site's transverse degree is at most $a-50T$ eventually. Adding the scalar exponents gives combined degree at most $a-1-T$.

Take the sum over the full orbit of each scalar monomial with its invariant coefficient. The coefficient at the chosen monomial recovers the input after the injective map just described. We have therefore proved
$$
                   \mathcal J\le \sum_{j=0}^{K-2}\dim P_j,            \tag{5}
$$
where $P_j$ consists of site-symmetric transverse highest polynomials of type $\nu$, invariant under transverse translation, scalar homogeneous of degree $j$, with combined degree at most $a-1-T$ at each site. At this point scalar translation invariance is not required.

## 4. Centering and conclusion

Let $R_j\subseteq P_j$ be the kernel of $\sum_i\partial/\partial s_i$. This derivative sends $P_j$ to $P_{j-1}$ because the cap is an upper bound on the combined degree. Hence
$$
              \dim P_j\le\sum_{v=0}^j\dim R_v .
$$
In characteristic zero the kernel is precisely the space invariant under scalar translation. This argument needs no binary direct-sum decomposition with varying site caps.

For $0\le v\le K-2$, multiply by a nonzero symmetric translation-invariant scalar polynomial of degree $l=x-v\ge3$ and individual degree at most $T$. To construct it for even $l$, take a loop-free multigraph with $l/2$ edges on the $a$ labels and maximum vertex degree at most $l/a+2$. Full cycles and a partial cycle suffice. Sum the translates of the product of squared differences on its edges. This is positive at pairwise distinct real inputs. For odd $l$ use the even construction at $l-3$ and multiply by $\sum_i(s_i-\bar s)^3$, with $\bar s$ the mean. This cubic is nonzero since $a\ge3$. The per-site bound follows from $2l/a+7=O(1+k)=o(T)$. Thus every $\dim R_v\le Y$ by injectivity of multiplication and the reserved cap.

By (5) and [the orbit estimate](Orbits.md),
$$
              (K+1)^2Y\ge\mathcal J
                             \ge \exp(cT\log a) Z(K)
$$
for some fixed $c>0$ eventually. As $K=O(a\log a)$, this proves $Y\ge(K+2)Z(K)$. Together with (3) and (4) it contradicts a failure. The first assertion in (1) follows by taking a subsequence with unbounded normalized median deficit if needed. Finally
$$
 A=ab-B-p=(a-2)H+ag+2a-B+O(aM)
$$
gives the first-row estimate. Since $M=O(\log a)$ on failures in this range, (2) follows with an enlarged absolute constant. $\square$

These arguments still allow bounded gaps and rows within a small distance of $a$, as well as other shapes with $\lambda_3>a$. The unrestricted ordinary conjecture remains open here.
