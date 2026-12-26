# Equality at an opposite-parity subset

Use [the reduction](Proof.md#2-the-reduction). If the distance to an opposite-parity subset equals one, take the initial segment of the same size $j$ by monotonicity. The [neighbor and matrix rank test](../sliding-window/Proof.md#3-the-model-and-the-tight-inequalities) gives $j\ge l+2$. At the odd width $p+j$ put
$$
             q=j-d-1=j-l\ge2,\quad w=k-j,\qquad f=t+1 .
$$
Here $q$ is the smaller target form degree. The old degree on that matrix is $q-1$. The excess and deficit sizes $I,D$ on the counted rows satisfy $I+D=a+o(a)$. There are $j$ positive limiting deficit columns and $w$ positive limiting excess columns. Use the [two transpositions](../odd-dual/Proof.md#3-two-transpositions), with these blocks denoted by $Z,U$ respectively. The later sizes are $o(a)$.

As in [the earlier tight comparison](../sliding-window/Fixed.md#4-a-tight-set), let $G,P,A,Q$ be target core dimensions in degrees $q-1,q,q+1,q+2$ respectively, and $G_0,P_0,A_0,Q_0$ the old ones in degrees one smaller and dimension $f-1$. Write $\nabla$ for the differences. Single-site containment gives $j\le P_0$ and $w\le Q_0$ and supplies the joint old moment. All row densities on these two matrices are positive definite, omitting the second if $w=0$. The old core moment is positive definite.

Record the bounded exterior empty count $p_0$, keeping pairs within the residual. Use the maximum free dimension $N$ after removing the two commuting matrices at fixed residual degrees and prescribed later types. The same argument gives
$$
                              S\le C N a^{jP_0+wQ_0}.                      \tag{1}
$$

## 1. Degrees at least three

For $q\ge3$ use [the fixed two-matrix proof](../sliding-window/Fixed.md#4-a-tight-set). We detail its dimension assumptions because the gap is now one.

At the last step the old degrees are at least two, so [padding from quadrics](../fixed-window/Quadratic.md#1-the-padding-lemma-for-old-degree-two) applies. At $q=3$ we have $j\ge3$ and $j\le P_0=\binom f2$. The [cubic plane estimates](../fixed-window/Quadratic.md#4-finite-symmetries) cover $f\ge4$ and [the three-plane check](../adjacent-window/Three.md) covers $f=3$, where $j=3$. At $q\ge4$ use the degree-four estimate $B_4>f^2-f$ for $f\ge4$ and the [distinct eigenvalue refinement](../adjacent-window/Joint.md#3-counts-and-conclusion) if $f=3$. The eigenspace loss persists in higher degrees. This gives the required generic avoidance by the fixed-plane bound since $0<j<P$.

The old dimensions are at most one third of the new ones. In particular $\nabla G\ge f+1$, including $f=3,q=3$, and the same copy inequalities hold:
$$
 \nabla P\ge j,\quad \nabla Q\ge w,\quad \binom j2\nabla G\ge jf+1,\quad
 j\nabla G,\ j\nabla A\ge f,\quad \binom j2\nabla P\ge j,\quad j\nabla P\ge1 .
$$
The derivative pivot on the pure deficit pairs uses the [cyclic cubic choice](../fixed-window/Two.md#2-keeping-the-pure-deficit-pairs-separate) at $q=3$, or [the higher-degree choice](../odd-dual/Fixed.md#1-free-coordinates-on-a-chart) above three. Thus the free chart works with a spare deficit pair and a commuting triple of degree $q-2$. Powers of the triple and the pair for the odd remainder add defect $A-1-p_0\ge0$, where defect counts noncore letters minus sites. The empty product then restores defect $I+D-b$.

## 2. Quadratic rows

At $q=2$ we have $j=l+2\ge3$ and $j\le t=f-1$. In particular $f\ge4$. Also $w\ge1$. Otherwise the distance to the full set being one would give $\sum\tau_i=j-1=l+1$, contradicting (1) of [the reduction](Proof.md#2-the-reduction). The [linear-block lemma](../adjacent-window/Linear.md#1-statement) now applies to old degrees one and three. The quartic $w$-plane gives generic avoidance by the degree-four test, since $w<Q$.

Here we use the [simultaneous mixed equations](../adjacent-window/Joint.md#2-solving-two-translations-together) for **all** $j$ quadratic rows. Modulo the pure empties use full initial frames on $Z,U$ and clear the later single positions as there. On mixed pairs the translation is
$$
   (d_i,\ell_s)_{i\le j,s\le w}\longmapsto
                  \big(\partial_{d_i}v_s+\ell_s u_i\big)_{i\le j,s\le w},
$$
with quadrics $u_i$ and quartics $v_s$. It has rank $f(j+w)$. Choose $v_1=\sum X_i^4$ and $u_1=X_1X_2$. The first equation forces $d_1=\ell_1=0$ since pure cubes and multiples of $X_1X_2$ have disjoint monomial support. The first column then forces every $d_i=0$, and the first row gives every $\ell_s=0$. Extend the frames and impose injectivity of joint directional differentiation on the quadrics as an additional nonempty open condition.

The other translations are unchanged with $j$ rows. Use $ZW,ZV$ pairs for the later replacements and contractions. Central contractions use $YZZ$ and $YZW$ triples for $Y=U,V$. The $YZZ$ systems have rank $j$ per letter by independence of the quadrics, since $(a_i u_{i'}-a_{i'}u_i)_{i<i'}$ determines all $a_i$. Normalizing the mixed pairs simultaneously is legitimate since their second changes produce only empties. On larger sites use a fixed order and the current values at the central steps, exactly as in the cited construction.

There is room since
$$
 jw\nabla A\ge f(j+w)+1,\qquad
 \nabla P\ge j,\quad\nabla Q\ge w,\quad j\nabla G,\ j\nabla A\ge f,\quad
             \binom j2\nabla P\ge j+1,\quad j\nabla P\ge1 .
$$
Indeed $\nabla A=f(f^2+5)/6$, $\nabla P=(f^2-f+2)/2$, $\nabla G=f-1$. The first inequality holds already at $j=3,w=1$ and increases in both parameters. A spare commuting $UZZ$ triple and an exterior mixed pair fill defect $A-1-p_0$. The same substitution, clearing and empty product restore defect $I+D-b$ and give independent lifts over the joint field.

## 3. Exact labels and dimensions

In both cases use [the two-matrix interpolation](../fixed-window/Two.md#3-completing-the-exact-labels) in degrees $q,q+2$. The label equation for the core and initial row sizes $e,x,y$ with target labels $\mu'_f,\zeta,\nu$ is
$$
                  |\mu'_f|-e=q(|\zeta|-x)+(q+2)(|\nu|-y).
$$
This follows from the restored defect and area and forces $b$ sites at the desired degrees. The orbit extension uses bounded scalar weights as in [the fixed comparison](../sliding-window/Fixed.md#4-a-tight-set). Omit the second matrix for $w=0$. The bound, allowing the loss of two sector degrees, is
$$
                T\ge c N a^{jP+wQ-2-f^2-j^2-w^2}.
$$
For $q\ge3$, $w(\nabla Q-w)\ge0$ and $j(\nabla P-j)\ge jP/3\ge P\ge\binom{f+2}3>f^2+2$ for $f\ge4$. When $f=3$, $q$ is even by the parity of $b$ in [the theorem](Proof.md#1-result), hence $q\ge4$ and $P\ge15>11$.

For $q=2$, $w(\nabla Q-w)\ge\nabla Q-1$ since $1\le w\le Q_0$ and $\nabla Q\ge2Q_0$. Moreover $\nabla Q-1\ge 2\binom{f+3}4/3-1>f^2+2$ for $f\ge4$ and $\nabla P\ge j$. The gain over (1) is strict in every case. $\square$
