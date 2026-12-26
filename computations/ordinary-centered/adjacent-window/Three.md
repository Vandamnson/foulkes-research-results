# Three active deficit columns

Consider $j=3$ in [the main comparison](Proof.md#2-reduction-to-a-linear-form-and-higher-forms). At the odd width $b+3=a+4$ the total absolute cost is $a+o(a)$ by (3) there. There are precisely three deficit columns with positive limiting lengths, namely $1-\tau_3,1-\tau_2,1-\tau_1$ in the limit after division by $a$. The remaining deficit size is $o(a)$. The $h=k-3$ positive excess column limits are $\tau_4,\ldots,\tau_k$, and $h=0$ is allowed.

We apply [the two-matrix argument at target shift four](../fixed-window/Two.md) with the following changes, keeping its local notation. The source shift is three and the core dimensions are $t=f-1$, $f\ge3$. The initial deficit block $Z$ now has dimension three. The excess block $U$ has dimension $h$. At $h=0$ omit it and the second matrix everywhere. In particular
$$
     G_f=\binom{f+1}2,\quad P_f=\binom{f+2}3,\quad
     A_f=\binom{f+3}4,\quad Q_f=\binom{f+4}5,
$$
with old counterparts $t,\binom f2,\binom{f+1}3,\binom{f+2}4$, respectively. As in the cited proof, $3\le P_t$, $h\le Q_t$ and the two matrices have the regular moments required for interpolation, using [padding from quadrics](../fixed-window/Quadratic.md#1-the-padding-lemma-for-old-degree-two). With just one matrix its row block still has dimension three.

Use $N$ for the largest free residual dimension there, recording just the exterior empty count $p_0$ separately and retaining the old pure pairs within the residual. Its defect is $I+D-a+p_0$, its cost $o(a)$. Counting the two polynomial matrices directly gives $S\le C N a^{3P_t+hQ_t}$. In the [fixed equations](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart) take the first two cubics as in [the cyclic derivative calculation](../fixed-window/Two.md#2-keeping-the-pure-deficit-pairs-separate) and complete to three independent forms. Their derivative matrix on the three $ZZ$ pairs has rank $3f$. Indeed the first pair forces its two directions zero by independence modulo pure squares, and the pair with the first and third row now forces the last direction zero. This works at $f=3$ since the three cyclic edges remain distinct. The counts required by [the residual embedding](../odd-dual/Fixed.md#2-embedding-the-residual-space) hold:
$$
 \nabla P\ge3,\qquad \nabla Q\ge h,\qquad
       3\nabla G\ge3f+1,\qquad 3\nabla A\ge f,\qquad
       3\nabla P\ge3 .
$$
Indeed $\nabla G=\binom{f+1}2-(f-1)\ge f+1$ and the other estimates follow by substitution. Use one free commuting $ZZZ$ triple to fill the even part of $A_f-1-p_0$ and the extra exterior $ZZ$ pair for the odd part. The triple has core degree one. Pull back and clear as there, restoring the full empty list. The defect is exactly $I+D-b$.

The scalar formula and torsion-free module proof in [the two-column interpolation](../fixed-window/Two.md#3-completing-the-exact-labels) apply, since the core degrees of the matrices are still three and five. With one matrix only, the scalar relation uses just degree three. The cubic three-plane suffices for the finite-order avoidance, even at $f=3$. Indeed the fixed locus has codimension at least $3(B_3-2)$ by [the dimension count](../fixed-window/Quadratic.md#4-finite-symmetries), $B_3=\binom{f-1}2+f$. This exceeds $f^2-f$ for $f\ge4$. At $f=3$ equality would require three different eigenspaces of dimension $P_f-B_3=6$ in dimension ten, which is impossible.

Consequently the target has at least
$$
                   c N a^{3P_f+hQ_f-2-f^2-9-h^2}
$$
copies, allowing the loss of two sector degrees also at $h=0$. Since $h\le Q_t\le\nabla Q$, it suffices that
$$
               3\left(\binom{f+2}3-\binom f2-3\right)>f^2+2 ,
$$
which holds starting at $f=3$, with $12>11$. This proves the comparison at this equality. $\square$
