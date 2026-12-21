# A subquadratic degree bound for ordinary Foulkes multiplicities

Research note of 21 December 2026. A deduction from earlier proof drafts, subject to independent review of those drafts. No formal verification or priority claim is intended.

## 1. A bound with no condition on the partition

Over $\mathbb C$ let $1\le a<b$, $\lambda\vdash ab$, and put
$$
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
   q=b-a,\qquad p_r=\sum_{i>r}\lambda_i .
$$
A counterexample is a triple with $S>T$. It has height at most $a$ by Pieri.

**Proposed corollary.** There are absolute constants $C$ and $a_0$ such that
$$
    \boxed{\qquad a\ge a_0,\quad b\ge C a^{3/2}
                         \quad\Longrightarrow\quad S\le T
                         \quad\text{for every }\lambda\vdash ab .\qquad}
$$
The threshold concerns the ordinary comparison in characteristic zero. It gives no assertion of injectivity for the canonical map throughout this range.

**Proof.** Two inputs suffice.

* [Xuyang Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3) gives the comparison when $b\ge a+p_2$. In that lemma the marked degree is the number of boxes after the first two rows. This finite criterion has no fixed bound on the number of rows.
* [Absolute bounds, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) gives $p_2\le C_3 a^{3/2}$ in every sufficiently large counterexample with $b\ge2a$. Here the index in that corollary is $3$ and the common length is zero. The [large ratio proof](../absolute-rows/Absolute.md#8-rectangles-and-the-area-of-the-first-columns) is essential for uniformity in $b$.

In a counterexample with $b\ge2a$ these give
$$
                  b-a<p_2\le C_3 a^{3/2} .
$$
Take $C=\max(2,C_3+1)$. Then $b\ge C a^{3/2}$ puts us in the range $b\ge2a$ and gives $b-a\ge C_3 a^{3/2}$, a contradiction.

This deduction is independent of the [new height argument](Cycles.md#1-the-comparison). Its substantive input from this project is the earlier bound on the entire area below the second row. The constants there are ineffective. A shape bound of order $b a^{1/2}$ would give no such conclusion.

**Which part of the earlier bound is needed?** For the corollary it suffices to exclude a sequence with $a\to\infty$ and $b/a^{3/2}\to\infty$. At $b\ge a^2$ one can already use [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). For $b<a^2$ the large ratio argument of Absolute bounds suffices on its own. Its [equations (20) and (25)](../absolute-rows/Absolute.md#9-a-bounded-number-of-exceptional-rows-at-the-smaller-degree) with exponent $1/8$ bound the area after a fixed initial block by $O(a^{9/8}\log a+a\log^2 a)$. Indeed only $O(\log a)$ rows exceed $a\log a$ and only a bounded number reach $a^{9/8}$. Thus $p_2>b-a$ would give $\lambda_3/a^{3/2}\to\infty$. But then $\lambda_2\lambda_3/a^3\to\infty$, excluded by [Section 11 there](../absolute-rows/Absolute.md#11-finishing-the-product-criterion) with $r=3$. This identifies a shorter list of estimates to review for the degree statement alone.

## 2. What could happen at this scale

**Further deduction.** Fix $c>0$. In any sufficiently large counterexample with $b\ge c a^{3/2}$, one must have
$$
 \begin{aligned}
    b-O_c(a)&\le\lambda_3\le\lambda_2\le B_c a^{3/2},\\
             p_3&=O_c(a),\qquad
             p_r\ge c_{r,c}a\quad\text{for each fixed } r\ge3
 \end{aligned}
$$
with $B_c,c_{r,c}>0$ and onset allowed to depend on $r,c$. In particular the degree bound forces $b=O(a^{3/2})$ on any such sequence. A linear number of boxes must remain below every fixed initial block even though the first row occupies a fraction tending to one.

**Proof.** For large $a$ we have $b\ge2a$. The same [absolute bounds](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) at index four give $p_3=O(a^{4/3})$. Consequently
$$
           \lambda_3=p_2-p_3>b-a-O(a^{4/3})\ge(c/2)a^{3/2}
$$
eventually. Use Theorem 1 there at index three with $\eta=1/4$. A counterexample must have $\lambda_2\lambda_3<M a^3$, giving the claimed upper bound on $\lambda_2$.

For the sharper estimate on $p_3$, the product $(\lambda_2/a)(\lambda_3/a)$ is at least $(c^2/4)a$. The [linear deviation bound, Theorem 1](../thin-classes/Thin.md#1-the-comparison), with $r=3$, gives $p_3=O_c(a)$ since $b\ge2a$. Its common length is again zero. Substitute in $\lambda_3> b-a-p_3$.

For the lower bound on $p_r$ we use the [scale refinement for any fixed number of leading rows](../arbitrary-leading-rows/Scale.md#1-statement). Here are the details of the substitution. Remove its strip of length $a+1$ from $(\lambda_2,\ldots,\lambda_r)$ and call the resulting parts $\theta_i$, starting at index two. Each of $\theta_2,\theta_3$ is at least $(c/4)a^{3/2}$ for all large $a$. The positive root
$$
                     L=\prod_{i=2}^r\max(1,\theta_i/L)
$$
therefore satisfies $L^3\ge\theta_2\theta_3\ge(c^2/16)a^3$. The refinement gives the comparison for $p_r\le\delta_r\min(a,\max(\sqrt{\lambda_2},L))$. Thus a counterexample requires $p_r>\delta_r\min(1,(c^2/16)^{1/3})a$, as claimed.

**Dependence of the conclusions.** The linear upper and lower estimates on $p_r$ use additional drafts. Neither enters the degree bound in Section 1. The bounds allow infinitely many limiting positive row lengths on the scale $a$ or positive mass in rows individually of length $o(a)$. They do not rule out this scale altogether.
