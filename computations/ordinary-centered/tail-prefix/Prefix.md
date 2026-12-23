# A linear allowance beyond the first columns in ordinary Foulkes multiplicities

Research note of 23 December 2026. This is a deduction from earlier proof drafts in this project, all awaiting independent mathematical review. The thresholds in the smaller degree are unspecified. Work in characteristic zero.

## 1. A column allowance with an explicit coefficient

For $b\ge a$, $\lambda=(A,B,\nu)\vdash ab$, write
$$
 \begin{gathered}
       S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
       L=\ell(\lambda),\quad q=\lambda_3,\quad p=|\nu|,\qquad
       t_d=\sum_i(\nu_i-d)_+ .
 \end{gathered}
$$
Pad by zeros. Thus $t_d$ counts the boxes remaining after deleting the first two rows and the first $d$ columns.

**Theorem 1.** Fix $0<\epsilon<2$. For all sufficiently large $a$, uniformly over $b\ge a$ and **all integers** $d\ge1$, we have
$$
        \boxed{\quad d\max\{t_d,\sqrt{2B}\}\le(2-\epsilon)a
                                  \quad\Longrightarrow\quad T\ge S .\quad}   \tag{1}
$$
For each **fixed** $d\ge1$, the same conclusion holds for all sufficiently large $a$ depending on $d,\epsilon$ under the single condition
$$
                          \boxed{\quad t_d\le\frac{2-\epsilon}{d}a .\quad}     \tag{2}
$$
In particular the coefficient in (2) can approach two for the first column and one for the first two columns. There is no further height, gap or second-row restriction in (2). The [previous extra-column estimate](../extra-columns/Extra.md#1-the-comparison) gave $\epsilon_d\max(\sqrt B,a/\log a)$ for fixed $d$ with an unspecified positive coefficient. On any hypothetical sequence of failures $B=o(a^2)$, so that scale would be sublinear. Formula (2) gives no explicit starting degree, and does not include equality at $2a/d$.

**Corollary 2.** On any sequence with $S>T$ and $a\to\infty$ one would have, for each fixed $d\ge2$,
$$
          t_d\ \ge\ q+(2a-dq)_+-o(a),\qquad
          t_2\ \ge\ a+|a-q|-o(a) .                                           \tag{3}
$$
If $t_d/a\to2/d$ for fixed $d\ge2$ on such a sequence, then
$$
            \frac{q}{a},\frac L a\longrightarrow\frac2d,\qquad
            \sum_{i=2}^{L-2}|\nu_i-d|=o(a).                                  \tag{4}
$$
Thus at the limiting allowance all but the first row of the tail would have to differ by only $o(a)$ boxes in total from a rectangle of width $d$ on the same rows. This is a necessary condition, with no assertion that such failures exist.

## 2. Two previous estimates and a short initial sum

Write
$$
        H=\max\{q,\lceil\sqrt{2B}\rceil\},\qquad
        p_l=\sum_{i>l}\nu_i,\qquad U_l=\sum_{i=l+1}^{l+H}\nu_i .
$$
A failure means $S>T$. Then $b>a$ and $L\le a$ by the diagonal equality and Pieri. We use the following consequences of the earlier drafts.

* On a sequence of failures with $a\to\infty$, [the second-row theorem](../quadratic-second/Second.md#1-result-and-outline) gives $B=o(a^2)$. On any such sequence satisfying $q\le(1-\delta)a$ for fixed $\delta>0$, [the product bound, Corollary 2](../binary-distance/Distance.md#6-consequences-for-a-possible-sequence-of-failures) gives
$$
             L\le\max\{\sqrt{2B},q+B/(a-q)\}+o(B/a).
$$
* For any fixed $C'\ge2$ and integer $l\ge0$, [the two-box estimate, Theorem 7](../slot-complex/Slots.md#10-setting-aside-a-fixed-number-of-rows) says that on a sequence of failures with $p\le C'a$ one must have $\liminf p_l/a\ge2$.

**Lemma 3.** On an arbitrary sequence of failures with $a\to\infty$,
$$
                              \limsup L/H\le1 .                               \tag{5}
$$

**Proof.** The [fixed-column result](../fixed-columns/Fixed.md#1-results) allows us to assume $q>0$. If $L\ge(1+\eta)H$ along a subsequence with fixed $\eta>0$, then $q\le a/(1+\eta)$ there. The product estimate applies and yields
$$
                    L\le H+O_\eta(B/a)=H+o(H)
$$
since $\sqrt B/a\to0$. This contradicts the subsequence. $\square$

**Proposition 4.** Fix $C\ge2$, $0<\epsilon<2$ and a nonnegative integer $l$. For all sufficiently large $a$ and all $b\ge a$,
$$
        \boxed{\quad q\le Ca,\qquad U_l\le(2-\epsilon)a
                              \quad\Longrightarrow\quad T\ge S .\quad}        \tag{6}
$$
At $l=0$ the bound on $q$ is redundant.

**Proof.** If the implication failed for unbounded $a$, then (5) and monotonicity of the parts would give
$$
        p_l\le\max\{1,L/H\}U_l\le(2-\epsilon/2)a
$$
eventually. Indeed the mean of the first $H$ parts after row $l$ of $\nu$ bounds the mean of any longer initial segment there. Hence $p\le(2+lC)a$ and the two-box estimate gives a contradiction. For $l=0$ and a nonempty tail, $U_0\ge q$. $\square$

For any integer $d\ge1$ the useful elementary bound is
$$
        U_1\le dH+t_d-(q-d)_+ .                                               \tag{7}
$$
The first $H$ rows after the initial part of $\nu$ use at most $dH$ boxes in the first $d$ columns. Only the excess below that initial part can contribute additional boxes.

## 3. Fixed and moving cutoffs

**Fixed $d$.** On any sequence of failures on which $t_d/a$ is bounded we have $q\le d+t_d=O(a)$. Proposition 4 implies $U_1\ge2a-o(a)$. As $H=q+o(a)$ by $B=o(a^2)$, (7) gives
$$
              2a-o(a)\le (d-1)q+t_d+d+o(a)\le d\,t_d+O_d(1)+o(a) .           \tag{8}
$$
This proves (2) by contradiction on a putative sequence violating it. For $d\ge2$ it also gives (3), by combining the first inequality of (8) with $t_d\ge q-d$. The assumption of bounded $t_d/a$ loses nothing in (3). A violation by a fixed positive multiple of $a$ would force $q<2a/d$, since otherwise $q-d$ suffices, and then $t_d/a$ would be bounded.

If $t_d/a\to2/d$ for $d\ge2$, (8) and $q\le d+t_d$ force $q/a\to2/d$. Consequently the excess after the first part of $\nu$ is $t_d-(q-d)_+=o(a)$. The two-box estimate applies since $p\le dL+t_d=O(a)$. Thus
$$
                   2a-o(a)\le p_1\le d(L-3)+o(a).
$$
Together with (5) and $H/a\to2/d$ this gives $L/a\to2/d$ and $p_1/a\to2$. The total deficit below $d$ on those $L-3$ rows is $d(L-3)-p_1+t_d-(q-d)_+=o(a)$. This proves (4).

**Moving $d$.** If (1) failed on a sequence with $a\to\infty$, we could take $d\to\infty$, since a bounded subsequence is excluded by (2). Now $t_d=O(a/d)=o(a)$ and
$$
    q\le \min\{d+t_d,B\}\le \min\{d,2a^2/d^2\}+t_d=O(a^{2/3})+o(a)=o(a).
$$
The [distributed shear estimate](../distributed-shear/Comparison.md#1-the-result) forces
$$
                    q+64\lceil80\sqrt B\log a\rceil+1>a
$$
on failures eventually. Hence $\sqrt B\ge a/(10^4\log a)$ eventually, so the numerical hypothesis of (1) gives $d=O(\log a)$. In particular $d^2=o(a)$. We obtain
$$
        dq\le d^2+dt_d\le(2-\epsilon)a+o(a),\qquad
        d\lceil\sqrt{2B}\rceil\le(2-\epsilon)a+o(a).
$$
Thus $U_0\le dH+t_d\le(2-\epsilon/2)a$ eventually, contradicting (6). This proves (1) with the asserted uniform quantifier. $\square$

## 4. A growing example and scope

Let $n\ge2$, $a=8n^3$, $b>a$, $d=2n$, $q=4n^2$, $B=q+an$ and $\nu=(q,d^{a-3})$. Take $A=ab-B-|\nu|$. Then $t_d=q-d$ and
$$
       \frac{d\sqrt{2B}}a=\sqrt{1+\frac1{2n^2}},\qquad
       \frac{dt_d}a=1-\frac1{2n} .
$$
Thus (1) applies with $\epsilon=1/2$ for all sufficiently large $n$. For any fixed column cutoff $D$ the excess $t_D/a$ instead tends to infinity.

The source is positive for every $n\ge2$. Use the squared leading minor sums $H_j$ and matching sum $F$ of [the product bound, Section 7](../binary-distance/Distance.md#7-an-unbounded-separation-with-positive-source) on $a$ sites. Then
$$
                 H_a^n H_3^{(q-d)/2}F^n\left(\prod_i X_i\right)^{b-q-2n}
$$
is nonzero by evaluation on real Vandermonde columns. It is a symmetric highest vector of degree $b$ per site with the required shape. This family is also covered eventually by the [earlier height comparison](../binary-profile/Profile.md#1-a-finite-criterion), since $L-q\sim a$. The point of the deduction is the uniform column formulation of earlier results. No claim is made that this is the best possible coefficient or that it settles the full conjecture.
