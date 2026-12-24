# A multiplicity transition with tall columns

We use [the real estimates](Radii.md), [the two character calculations](Marks.md) and [the sign proof](Sign.md) with size hypotheses imposed directly. This is a research draft awaiting independent review. The ordinary comparison is strict in the range below, including some cases where the ratio tends to one.

## 1. Setup and limit laws

Use $S,T$ from [the main proof](Proof.md). Let $a\to\infty$, $b=a+g$ with $1\le g=o(a)$. For fixed $t\ge3$, $m\ge1$ assume
$$
 \begin{aligned}
      B=\lambda_2,\qquad R&=a^2/B\to\infty,\qquad R\lesssim(\log a)^2,\\
      \lambda_i/a&\to c_i>0\quad(3\le i\le t),\qquad
      h_j/a=(\lambda'_j-t)/a\to\chi_j\in(0,1)\quad(1\le j\le m).
 \end{aligned}                                                               \tag{1}
$$
Write $\gamma=((\lambda_i-m)_+)_{i>t}$ with zeros removed, $D=|\gamma|$. Suppose
$$
     \max(\gamma_1,\ell(\gamma))\le a^{1-\epsilon},\qquad
                 \frac{D}{a\log R}\longrightarrow\delta\in(0,\infty)          \tag{2}
$$
for fixed $\epsilon>0$. For $I\subseteq[m]$ set
$$
  \pi_I=\prod_{j\in I}\chi_j\prod_{j\notin I}(1-\chi_j),\quad
  P_e=\max_{|I|\ {\rm even}}\pi_I,\qquad
  Y_s=\prod_{i=3}^t(1+c_i/s).
$$
Write $d_I(x)=\sum_{j\in I}(1-x_j)+\sum_{j\notin I}x_j$ for the distance from $x\in[0,1]^m$ to the indicated vertex in the sum norm. Define
$$
           r=\max_{|I|\ {\rm odd}}(1-d_I(\chi))_+,\qquad 0\le r<1.
$$
If $r>0$ the maximizing odd vertex $J$ is unique since two distinct odd vertices are at distance at least two. This distance also enters [the earlier column profile](../column-profile/Profile.md) at a different area scale.

**Theorem 5.** Under (1)–(2) we have $0<S<T$ eventually. The following formulas use natural logarithms.

**A. If $\delta\ge1$**, then
$$
   \frac{\log(T/S)}g=\frac1g\sum_{n=a+1}^b
      \log\frac{\max\{P_e,\ (B/n^2)e^{D/n}Y_1\}}{\pi_\varnothing}+o(1).        \tag{3}
$$
In particular if $g$ is fixed and $D/a-\log R\to\tau\in\mathbb R$, then
$$
            \boxed{\displaystyle\lim T/S=
               \left(\frac{\max\{P_e,e^\tau Y_1\}}{\pi_\varnothing}\right)^g.} \tag{4}
$$
For $m=1$ the denominator is $1-\chi_1=P_e$. For $m=2$ the competing even weight $\chi_1\chi_2$ exceeds $\pi_\varnothing$ exactly when $\chi_1+\chi_2>1$.

**B. If $r<\delta<1$**, let $v$ minimize the strictly convex function
$$
     \delta\sum_{j=1}^m\log(1+e^{v_j})
       +(1-\delta)\max_{|I|\ {\rm even}}\sum_{j\in I}v_j
       -\sum_{j=1}^m\chi_j v_j .                                               \tag{5}
$$
A minimum exists and
$$
        \frac{\log(T/S)}g=\max_{|I|\ {\rm even}}\sum_{j\in I}v_j+o(1).          \tag{6}
$$

**C. If $0<\delta\le r$**, put $r_n=1-d_J(h/n)$ and let $w_n$ be the unique real solution of
$$
     w_n-\frac{mD}{n r_n(1+e^{w_n})}
                   =\log\frac{(n r_n)^2}{B Y_r}-\frac{D}{n r_n}.               \tag{7}
$$
Here $r_n>0$ eventually. Then $w_n\to+\infty$ uniformly and
$$
         \frac{\log(T/S)}g=\frac{|J|-1}g\sum_{n=a+1}^b w_n+o(1).               \tag{8}
$$
For $\delta<r$, $w_n$ equals the right side of (7) plus $o(1)$, so in particular $\log(T/S)/(g\log R)\to(|J|-1)(1-\delta/r)$. At $\delta=r$ one must retain the fraction in (7) in general. With one element in $J$, (8) still gives $\log(T/S)/g\to0$.

## 2. Reduction to a single radius

The total after the first two rows is $O(a\log R)$ and $\lambda_1\sim a^2$. Use base $c=0$ and the fixed $t,m$ throughout. Thus there is one large positive diagram with $p=p_+$, and no negative diagram. The bounds (5)–(7) of [the separation argument](Proof.md#3-finding-the-separation-at-the-new-degree) hold by taking any sufficiently small fixed $\sigma$ and $d=\sigma/10^6$. The exterior margin (8) there is automatic since $D/n\to\infty$. The capped bound (9) there uses only the sizes of the leading targets. These observations permit the direct use of the stationary point and integral estimates without assuming a failure or using the earlier asymptotic comparisons of shapes.

First take grouped steps as in [Section 2 of the main proof](Proof.md#2-sizes-and-a-step), fixing all rows after the first. The sign argument gives a strict increase at each such step. The pure outer increases at the end are weak increases. Thus $S<T$.

For the ratio use all **unit** steps $(n-1,f+1)\to(n,f)$ with $n+f=a+b$ from $n=a+1$ through $b$. At each step use the real minimum $P_0$ for the new coefficient and let $z_n$ be its count radius. Uniformly we have
$$
       \frac{\text{old multiplicity}}{\text{new multiplicity}}
                  =z_n(1+o(1)),\qquad
               \frac{\log(T/S)}g=\frac1g\sum_{n=a+1}^b-\log z_n+o(1).         \tag{9}
$$
Both multiplicities are positive eventually.

Indeed use the same [character lists](Sign.md#3-lists-of-characters) on both sides, including the same row size on the empty subset. At $l=n$ assign zero to the old term because its count degree is negative. Such a list cannot be close by (3) in the sign argument. For a close list the multiplier for the new integral is one. For the old integral **divided by $z_n$** it is
$$
                       (z/z_n) Z_{f+1}/Z_f=1+o(1)
$$
throughout the complex neighborhoods of (7) there. The count log differs from its original real value by $o(1)$ and the absolute cap error in (1) there is $o(1)$. In particular this uses no division by $x^{r_0}$, so $n-a=o(a/R)$ is unnecessary. The same real comparison is bounded on the displacements for the crossing replacement and the nonclose lists. Thus even for small $z_n$ those errors hold on the normalized scale. The alternating integral (8) there gives the same positive equivalent for each close contribution after normalization. The rounded list gives the required lower bound on the sum. This proves (9), as in [the case without retained columns](../middle-area/Ratio.md#2-ratio-of-consecutive-multiplicities).

## 3. First weights and the residual count

Work at $P_0$ for each $n$ and write $z=z_n$, $A=\sum_I z_I$, $v_j=\log y_j$, $V_I=\sum_{j\in I}v_j$, $W=\max(0,\max_I\log z_I)$. Use $\alpha,X,x_i,Y$ of [the real estimates](Radii.md#3-sizes-and-comparison-of-the-caps). Put
$$
       \ell=\frac{L_\infty}{n}=\frac{A Y e^p}{n(1-x)},\qquad
           P_I=\frac{z_I}{A},\qquad \mu_i=\frac{x_i}{1-x_i}\quad(i\ge3).
$$
Here $\ell$ refers to a positive real number, and $P_I$ are product probabilities with success parameters $y_j/(1+y_j)$. All estimates will hold along every sequence of unit steps.

First $p\ge D/n-1$. Indeed at each scalar monomial with room for $k\ge1$ marks, the ratio of the first mark moment to the positive marked count is
$$
          \frac{p\sum_{j=0}^{k-1}p^j/j!}{\sum_{j=1}^k p^j/j!}\le 1+p .
$$
Set $E=\exp(-c_0\sqrt R)$ for a sufficiently small constant $c_0>0$. The finite cap removes at most an $O(E)$ fraction of the unrestricted first weights and of each nonzero first moment, separately at every subset. Indeed these weights have independent geometric exponents and Poisson mark count. Tilt total degree by $\alpha/2$. The axis-two factor increases by at most two. The other factors increase by $\exp(O(\alpha(tR^3+p)))=1+o(1)$ by (7) of the real estimates, and each tilted mean is at most a constant times its original value. Use $\alpha(f-m)\gtrsim\sqrt R$. In particular
$$
    D/n=p\ell(1+O(E)),\qquad 1\ge\ell(1-e^{-p}-O(E)),                           \tag{10}
$$
the second inequality using marked sites alone. Thus $\ell\le1+o(1)$.

If $\max z_I<1/2$, we have $\ell\ge1/2$ by comparison to the first weights, hence $p=O(\log R)$. Otherwise $A\ge e^W/2$ and $X\gtrsim a/((1+W)R)$ imply
$$
                 p+W-\log(1+W)\le\log R+O(1).
$$
Consequently $W=O(\log R)$, $p=O(\log R)$ in both cases, and $\ell\gtrsim1$ by (10).

Positive marked sites alone account for a fraction $1-O(e^{-p}+E)$ of the unrestricted scalar first moments. The unmarked count may be large on symmetric subsets. Its **scalar moments** are small. On the second axis each unmarked line has moment bounded by $C X$ times its unrestricted first weight sum, by the geometric bound in the real calculation for symmetric sites, and by the first weight itself per site for exterior occupations. For the later axes the marked lower bound first gives $\mu_i=O(1)$ since $M'_i=O(n)$. At a positive exponent on axis $i$, the unmarked symmetric weight is at most $x_i$, bounded away from one. Hence the unmarked moment there is at most a constant times the unmarked first-weight moment. It follows that
$$
 \begin{aligned}
   X&\sim B/(n\ell),\qquad
      \mu_i=c_i/\ell+o(1),\\
   A&=(1+o(1))\frac{(n\ell)^2}{B Y_\ell}\exp(-p),\qquad
                        \log A=\log R-p+O(1).                               \tag{11}
 \end{aligned}
$$

Let $q_I$ denote the unmarked count at subset $I$, divided by $n$. Put $\Delta=e^{-p}+E$. The marked count there divided by $n$ is $\ell P_I(1+O(\Delta))$. At an exterior subset $q_I\le\ell P_I e^{-p}$ and at a symmetric subset
$$
                      q_I\le\ell P_I e^{-p}/(1-z_I).                          \tag{12}
$$
Thus only an even subset with $z_I\to1$ can carry positive limiting $q_I$. Along any subsequence with limits, writing bars for those limits, the count and bit equations become
$$
           1=\bar\ell+\sum_I\bar q_I,\qquad
    \chi=\bar\ell\sum_I\bar P_I\mathbf1_I+\sum_I\bar q_I\mathbf1_I.            \tag{13}
$$
Here $\mathbf1_I$ denotes the corresponding zero-one vector. We also have $p=(D/n)/\ell+o(1)$ and $\Delta\log R\to0$.

## 4. The bounded and unbounded maxima

Pass to subsequences as needed. All conclusions below are unique for the quantities claimed, giving uniform estimates in (9).

### 4.1. Bounded maximum

If $W$ stays bounded, every $v_j$ stays bounded. Otherwise all weights on one side of a bit have $z_I\to0$ and their sum of probabilities tends to zero by the product law. Equations (12)–(13) would give $\chi_j=0$ or $1$. After extraction take limits of $v$, of $\ell$ and of the unmarked proportions. Then $\bar P_I$ are all positive. The upper bound on $A$ and (11) give $p\ge\log R-O(1)$ and $\bar\ell\le\delta$ by (10).

If $\bar\ell<1$, at least one even subset has $z_I\to1$ by (13). Hence $A$ is bounded below, $p=\log R+O(1)$ and $\bar\ell=\delta<1$. In particular for $\delta\ge1$ necessarily $\ell\to1$. For $\delta<1$ we have $\bar\ell=\delta$, and for each odd subset $J$,
$$
      d_J(\chi)=\delta\sum_I\bar P_I |J\triangle I|
                       +\sum_I\bar q_I|J\triangle I|>1-\delta .               \tag{14}
$$
Indeed the second sum is at least $1-\delta$ by parity and the first is strictly positive. Thus $r<\delta$.

In this last case $\bar q_I$ is supported on maximizers of $V_I$ among even subsets, since $\log z+V_I<0$ at all even subsets. The second equation in (13) is the zero subgradient equation for (5), with the convex combination of maximizers weighted by $\bar q_I/(1-\delta)$. The Hessian of the first term in (5) is strictly positive definite for finite $v$, so this gives the unique minimizer. Also $-\log z=\max_{|I|\ {\rm even}} V_I+o(1)$, since a maximizer tends to the pole. This proves the proposed expression (6) whenever the maximum stays bounded and $\delta<1$.

For $\delta\ge1$, (13) gives $P_I\to\pi_I$. Write $C_n=(B/n^2)e^{D/n}Y_1$. By (10), $p\ge D/n-o(1)$ because $(D/n)\Delta=o(1)$. Thus $A C_n\le 1+o(1)$ by (11), and $A P_e\le1+o(1)$ by the even constraints. In fact
$$
                         A\max(P_e,C_n)=1+o(1).
$$
If the largest even weight tends to one this follows from $A P_e\to1$. Otherwise pass to a subsequence with all even weights bounded away from one. Then (12) gives $\ell=1+O(\Delta)$, so $p=D/n+o(1)$ and $A C_n\to1$. Since $z=A P_\varnothing$, this gives the summand of (3) with additive $o(1)$ even for unbounded $C_n$.

### 4.2. Unbounded maximum

Suppose now $W\to\infty$. The maximizing subset $J$ is odd, fixed on a subsequence, and $|v_j|>W$ by the symmetric constraints after toggling a bit. Consequently $P_J\to1$. Only immediate neighbors of $J$ can have nonzero limiting $q_I$. Equation (13) gives
$$
                d_J(\chi)=1-\bar\ell,\qquad
          \bar q_{J\triangle\{j\}}=|\chi_j-(\mathbf1_J)_j|>0 .
$$
In particular $r=\bar\ell>0$. By (11) and $A\ge e^W$, we have $\delta/r\le1$. This rules out an unbounded maximum in A and B. Conversely (14) rules out a bounded subsequence in C, which proves $W\to\infty$ there. The vertex $J$ is the unique one specified in C.

To control the boundary at additive precision, use (12) on each of the neighbors. It gives $z_{J\triangle\{j\}}=1-O(e^{-p})$. Therefore the odds of toggling bit $j$ in the product law relative to the maximizing vertex are
$$
          \exp(-|v_j|)=e^{-W}(1+O(e^{-p})).
$$
The function $1-d_J$ is affine on the cube and takes the value one at $J$. Apply it to the **finite** count distribution with barycenter $h/n$. The immediate neighbors contribute exactly zero. Every other unmarked proportion is $O(e^{-p})$ by (12), since all sites at distance at least two have weight at most $e^{-W}$ and $J$ is exterior. Hence
$$
           r_n=\ell\left(1-\frac{m}{1+e^W}\right)+O(\Delta),\qquad
           p=\frac{D}{n r_n}\left(1-\frac{m}{1+e^W}\right)+o(1).               \tag{15}
$$
The error remains small after multiplication by $D/n$ because $\Delta\log R\to0$. Now $\log A=W+o(1)$ and $\ell\to r$. Inserting (15) into (11) gives (7) with $W$ in place of $w_n$ up to additive $o(1)$. The left hand side of (7) has derivative at least one and tends to opposite infinities at the two ends. Thus $W=w_n+o(1)$. For $j\in J$ we have $W-v_j=\log z_{J\triangle\{j\}}=o(1)$, so $-\log z=(|J|-1)w_n+o(1)$. For $\delta<r$ the right side of (7) is asymptotic to $(1-\delta/r)\log R$, giving $D e^{-w_n}/n=o(1)$ and the simplification asserted there. This proves C and completes the proof of Theorem 5 by (9). $\square$

## 5. Examples

Take $g=1$, $B=\lfloor a^2/\log a\rfloor$, $t=3$, $\lambda_3=a$ and two columns of equal height $\lfloor\chi a\rfloor$ **below** the first three rows. To the right of those columns place $D=\lfloor a(\log\log a+\tau)\rfloor$ boxes in rows of length $\lceil\sqrt D\rceil$ followed by a possible shorter row. Fill the first row to make size $ab$. Formula (4) gives
$$
                  \lim T/S=\frac{\max\{(1-\chi)^2,\chi^2,2e^\tau\}}
                                       {(1-\chi)^2}.
$$
With $\tau=-3$ the limits are $1$ for $\chi=2/5$ and $9/4$ for $\chi=3/5$. The latter value comes from the pair of columns. The empty subset alone would predict one in both examples.

For an example at the odd boundary take three columns each with $\lfloor4a/5\rfloor$ boxes below row three, and use $D=\lfloor(2/5)a\log R\rfloor$ in the same construction. Here $J$ is the full triple and $r=2/5=\delta$. The right side of (7) is bounded while the solution tends to infinity. In fact $w_n\sim\log\log R$. For any fixed $0<\zeta<1$, evaluation at $(1\pm\zeta)\log\log R$ gives values tending respectively to opposite infinities since $D/(n r_n)\sim\log R$. Thus $\log(T/S)\sim2\log\log R$ in this example. Using only the right side of (7) in (8) would miss the divergence.
