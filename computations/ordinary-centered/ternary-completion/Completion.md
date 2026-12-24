# Completing marked choices at the exterior boundary in ordinary Foulkes multiplicities

Research draft of 23 December 2026. Work in characteristic zero. This proof and the earlier project estimates used in the deductions await independent mathematical review.

## 1. Results

For positive integers $b>a$, $\lambda=(A,B,q,\ldots)\vdash ab$ and $L=\ell(\lambda)$ write
$$
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Use zero padding. Define
$$
 \begin{aligned}
 m&=\sum_{j\ge4}(\lambda_j-1)_+,&
 D_r&=\sum_{j=4}^b|\lambda_j-r|,\\
 U_0&=\min\{a,\max((Bq)^{1/3},a/(\log a)^{2/3})\}.
 \end{aligned}
$$
We use natural logarithms. The source vanishes by Pieri for $L>a$.

**Theorem 1.** There are absolute constants $\epsilon>0$ and $a_0$ such that for every $b>a\ge a_0$ we have $S\le T$ under any one of the following conditions.
$$
 \begin{array}{ll}
 \text{(i)}&\displaystyle m\le\epsilon\max\{L,U_0\},\\[2pt]
 \text{(ii)}&\displaystyle D_r\le\epsilon a\quad\text{for some positive odd integer }r,\\[2pt]
 \text{(iii)}&\displaystyle D_r\le\epsilon U_0\quad\text{for some positive integer }r .
 \end{array}                                                                  \tag{1}
$$
The first three rows and the gap are unrestricted. Condition (i) charges only extra boxes beyond column one below row three. In (ii) and (iii) missing rows cost $r$ apiece. The length $r$ can vary. Part (iii) combines (ii) with an [earlier even case](../ternary-deviations/Deviation.md#1-a-ratio-with-growing-partitions-on-both-sides-of-a-rectangle).

In particular, $m\le\epsilon a/(\log a)^{2/3}$ suffices at every height, and $m\le\epsilon L$ suffices independently of the number of missing rows. The [previous count argument](../ternary-count/Count.md) gave $a/(\log a)^5$ in the first assertion, and required separation from a critical product for its height bound. The [earlier exterior argument](../ternary-edge/Edge.md) also gave the scale $a/(\log a)^5$ for odd $r$ with the missing rows counted. The [companion note](Steps.md) strengthens (ii) and (iii) by only charging through row $a$. No threshold or constant in (1) has been evaluated. We do not resolve the unrestricted conjecture.

### 1.1. The critical product

For $L\le a$, a positive odd $r\le a$ and $q>r$, set
$$
  N=b-D_r,\quad M=B-r,\quad Q=q-r,\quad X=M/N,\quad Y=Q/N
$$
when $N>0$. At $r=1$ this gives $N=L-m$.

**Theorem 2.** Let $1\le r\le a$ be odd, possibly varying. Suppose $a\to\infty$, $a<b=O(a)$, $L\le a$, $q>r$ and
$$
 \boxed{\qquad N\to\infty,\quad Y\to\infty,\quad Y=o(X),\quad
          \frac{XY}{N}\to\frac29,\qquad a/N=O(Y).\qquad}                       \tag{2}
$$
Then $S\le T$ eventually. On the subsequence where $r\ge3$ we have $S\le o(1)T$, meaning $S\le\delta_a T$ for some nonnegative $\delta_a\to0$. When $r=1$ equality is possible. There is no smallness assumption on $D_r/a$ in this theorem. In [Section 8](Completion.md#8-examples-with-many-exceptional-boxes) this ratio can tend to one.

### 1.2. Deduction of Theorem 1

If (ii) fails for all choices of constants, choose a sequence of failures with $a\to\infty$ and $D_r=o(a)$. By [the odd block calculation, Theorem 1 and Section 5](../ternary-exterior/Exterior.md#5-proof-of-theorem-1-and-the-shape-at-equality),
$$
 b/a\to1,\quad r=o(a),\quad Bq/a^3\to2/9,\quad
             q/a\to\infty,\quad q/a=O((\log a)^2).
$$
Now $N\sim a$, $M\sim B$ and $Q\sim q$, giving (2), a contradiction. The even result cited above then gives (iii).

For (i) suppose $m=o(\max\{L,U_0\})$ on a sequence of failures. Then $m=o(a)$. The initial steps of [the count argument, Section 1.1](../ternary-count/Count.md#11-reduction) use only $m=o(a)$ and $L\le a$. They give
$$
  b/a\to1,\quad a^2/(\log a)^2\lesssim B=o(a^2),\quad
  (2-o(1))a\le q\le a^{9/5}(\log a)^5,\quad
              L-3+m\gtrsim\min\{a,(Bq)^{1/3}\}\gtrsim U_0.
$$
Here $f\lesssim g$ means $f\le Cg$ for a fixed positive constant and $f\asymp g$ means both bounds. Hence $L\gtrsim U_0$ and $m=o(L)$. By [the separated result (3)](../ternary-count/Count.md#1-a-bound-independent-of-the-number-of-missing-rows), $Bq/L^3\to2/9$. With $r=1$, $N\sim L$ and $XY/N\to2/9$. As in that reduction,
$$
       \frac XN\lesssim \frac{B}{a^2}+\left(\frac{B}{q^2}\right)^{1/3}=o(1).
$$
Thus $Y\to\infty$, $Y=o(X)$ since $q=o(B)$, and $a/N=O(Y)$. This again contradicts Theorem 2. Taking the smaller constant and the larger cutoff proves (1). $\square$

### 1.3. Proof idea for Theorem 2

After an odd determinant twist, choices on the first three letters give an exterior power. The other letters mark some of these choices. We keep all the marked choices grouped by their exponents and their degrees in the extra alphabets. Within each such group Schur multiplicities are nonnegative. Three difficulties remain.

* Extracting the highest weight gives signed corrections.
* The larger inner degree gives extra choices at the high end of the allowed degrees.
* Even a nonnegative marked group can leave the unmarked exterior power right at the minimum possible cost. There need not be a Gaussian estimate there.

We complete a correction to an ordinary marked group by adding single labels at unused pairs of small exponents. The unmarked problem for the completed group has a definite cost margin, even if the original correction had none. We use a separate real minimum for each such group. Groups with no margin need only have nonnegative multiplicity. The number of **occupied pairs** among the cheap ones is small, even if the number of labels is large. This controls the overcount in the completion.

## 2. The unmarked comparison

We give the common analytic estimate first. Throughout the rest of the proof assume (2), passing to subsequences as needed. For $\xi\ge1$ let $F_j(\xi)$ be the sum of the $j$ least costs $v+\xi i$ over distinct nonnegative integer pairs, $F_0=0$. Put $c_j=F_j-F_{j-1}$. With
$$
             \xi_0=X/Y,\qquad I=[X/(8Y),8X/Y],
$$
we have
$$
         F_N(\xi_0)=(2+o(1))M,\qquad
         X/4\le c_j(\xi)\le C X\quad (j\sim N,\ \xi\in I).                    \tag{3}
$$
For the first formula rescale the coordinates by $X,Y$. The triangle $v/X+i/Y\le3$ has rescaled area $9/2$ and average scaled cost two. Squeezing the last selected cost between levels $3\pm\delta$ for every fixed $\delta>0$ gives the formula by Riemann sums since $N/(XY)\to9/2$. For the second, the count up to $X/4$ is at most $(1+X/4)(1+2Y)$, while a rectangle with $0\le v\le4X$, $0\le i\le2Y$ has enough pairs.

Use a cap parameter $c$ with $c\asymp a$, $c\gtrsim N$. Define
$$
 \begin{aligned}
 {\cal H}_j&=\{x^v u^i:v,i\ge0,\ v+i\le j\},&
 {\cal H}_j^+&={\cal H}_j\setminus\{1\},\\
 V_c&=\prod_{t\in{\cal H}_{c-1}}(1+zt),&
 H_{c,k}^\pm&=h_k[{\cal H}_c^\pm],\qquad {\cal H}_c^-={\cal H}_c,\\
 \Delta&=(1-x)(1-u)(1-u/x).
 \end{aligned}
$$
Use zero for a negative multiset size. Write
$$
 {\cal A}(n,k,P,R;c)=[z^n x^P u^R]\ \Delta V_c H_{c,k}^+ .                     \tag{4}
$$
Here $P,R$ are residual exponents. We will have
$$
             n\sim N,\quad P\sim M,\quad R\sim Q,\qquad k\ge0,\quad k=O(a).        \tag{5}
$$

**Nonnegativity.** Under (5), the coefficient (4) is nonnegative for all sufficiently large indices. For $k=0$ it is a multiplicity in $\bigwedge^n(\operatorname{Sym}^{c-1}\mathbb C^3)$ by the Weyl formula with first letter set to one. For $k>0$ use $H_{c,k}^+=H_{c,k}^- - H_{c,k-1}^-$. These two terms give multiplicities after tensoring the same exterior power with $\operatorname{Sym}^k(\operatorname{Sym}^c\mathbb C^3)$ and its predecessor in degree $k-1$. At both sizes the weight with last two parts $P,R$ is dominant since $R/P\to0$, and $P+R=o(nc)$ by $X=o(N)$. Multiplication on the symmetric algebra factor by the pure highest vector of degree $c$ is injective and increases the first part by $c$. This proves the claim, including when (4) vanishes.

### 2.1. A local estimate with a cost margin

**Lemma 3.** Assume (5) and, for a fixed $\kappa>0$,
$$
        P+\xi R\ge F_n(\xi)+k+\kappa X\qquad(\xi\in I).                        \tag{6}
$$
There are positive radii $z=e^w$, $x=e^{-\alpha}$, $u=e^{-\beta}$ such that
$$
 \begin{gathered}
 w\to\infty,\quad \alpha X/w\to1/3,\quad \beta Y/w\to1/3,\quad
       \xi=\beta/\alpha\in I,\quad \alpha\to0,\quad K=(R/n)/\alpha,\\
 {\cal A}(n,k,P,R;c)\asymp
       {\cal Z}:=z^{-n}x^{-P}u^{-R}\Delta V_c H_{c,k}^+ K^{-5/2}>0 .
 \end{gathered}                                                               \tag{7}
$$
Use the radii of this particular coefficient in all the following upper bounds. If a factor $F$ is inserted in the extraction from $\Delta V_c$, then
$$
 \left|[z^{n+s}x^{P+j}u^{R+l}]\ \Delta V_c F\right|
         \lesssim {\cal Z}\, z^{-s}x^{-j}u^{-l}
                       \frac{\sup |F'|}{H_{c,k}^+}.                           \tag{8}
$$
Here a prime means evaluation on the three circles, and $F$ may be any Laurent polynomial. For the quotient $V_{c+d}/V_c$ use its polynomial expression.

**Proof.** This is the unmarked part of [the hook argument](../ternary-hooks/Hook.md), denoted H. We spell out the changes needed for a smaller cost margin, arbitrary $k$ in (5) including zero, and a separate minimum for each coefficient. Put $X'=P/n$, $Y'=R/n$ and minimize
$$
       \alpha P+\beta R-nw+\log V_c+\log H_{c,k}^+
$$
with $\alpha=pw/X'$, $\beta=tw/Y'$, $p,t\in[1/5,1/2]$ and
$$
                 1\le w\le w_{\max}=(\sqrt n\,X')^{1/2}.
$$
Then $X'\sim X$, $Y'\sim Y$, $X'/\sqrt n\to\infty$, $1/\alpha\to\infty$, $K\asymp n/w\gtrsim n^{1/4}$ and $c/X'\to\infty$. With $f_{vi}=w-\alpha v-\beta i$ we have
$$
 \log V_c=\sum_{v+i<c}(f_{vi})_++\sum_{v+i<c}\log(1+\exp(-|f_{vi}|)).
$$
By [H, Section 4.2](../ternary-hooks/Hook.md#42-the-boundary-case) the first sum divided by $nw$ is $1/(27pt)+o(1)$ uniformly, by integration on the rescaled quadrant. The second sum is $O(K)$ and is at least a positive multiple of $n$ for bounded $w$. Its derivative along $w$ at fixed $p,t$ costs $O(K/w)$, since $f_{vi}$ is linear in $w$ and the strip $|f_{vi}|\le j$ has $O(K(1+j)^2)$ points.

We have $-\alpha k\le\log H_{c,k}^+\lesssim \alpha^{-1}(1+1/\beta)$ by using $k$ copies of $x$ and summing the full logarithmic series without the unit. Here $k/(nX')=O(Y/X)=o(1)$. Exactly as in H the objective divided by $nw$ is at least $p+t-1+1/(27pt)-o(1)$ plus the second sum divided by $nw$. The displayed function is nonnegative with unique zero at $p=t=1/3$. At that point letting $w$ grow sufficiently slowly gives objective $o(n)$. Thus at a minimum $w\to\infty$ and $p,t\to1/3$.

At the upper face the first sum is homogeneous in $w$ and at least $nw-\alpha F_n(\xi)$ since the $n$ cheapest pairs lie inside the cap by (3). The derivative of $\log H_{c,k}^+$ is $-(\alpha k+O(K))/w$ by [H, Lemma 3](../ternary-hooks/Hook.md#31-conditioning-on-exactly-k-letters), also valid when $k=0$. Consequently the derivative of the objective is at least
$$
         \frac{p}{X'}(P+\xi R-F_n(\xi)-k)-O(n/w_{\max}^2)>0
$$
by (6) and $n/w_{\max}^2=\sqrt n/X'\to0$. This gives an interior stationary point.

For clarity, the phase coordinates from [H, Section 6](../ternary-hooks/Hook.md#6-three-angles-from-the-distinct-letters), in terms of the arguments $\psi,\phi,\theta$ of $z,u,x$, are
$$
        y_3=\theta/\alpha,\qquad y_2=Y'(\phi-\xi\theta),\qquad
                     y_1=\psi+w y_3.
$$
Their Jacobian back to the original angles is $1/K$. H, Lemma 4 bounds $|V_c'|/V_c$ by $\exp(-c_1 K\min(1,|y|^2))$ on a period. Its proof needs $1/\alpha,Y'\to\infty$ and $X'=o(c)$ so the entire strip of bounded $|f_{vi}|$ for $0\le i\le Y'/2$ is present. The negative log Hessian at zero is $K\Sigma$ with eigenvalues of $\Sigma$ bounded above and away from zero, and third log derivatives are $O(K)$ near zero. On $|y|\le K^{-2/5}$ we have $\Delta'/\Delta=1+o(1)$. The global cost of this ratio and the volume in $y$ are polynomial in $n$, absorbed off the ball. Integrating the absolute bound gives (8) without losing any power of $n$.

For the lower bound use the multiset of size $k$ with probability proportional to the product of its letters. If $V,I'$ are its exponent sums, the vector $(0,I'/Y',\alpha V+\beta I')$ has variance trace $O(K)$ by H, Lemma 3. Write $\zeta$ for this vector centered and divided by $\sqrt K$, with $\zeta=0$ if $k=0$. The stationary equations cancel the three linear phases. As in [H (22)](../ternary-hooks/Hook.md#8-a-positive-average-of-gaussian-values), expanding the centered distinct product at $\sqrt K\,y$ bounded and integrating the Gaussian gives
$$
 \frac{{\cal A}}{{\cal Z}}=
    \frac{\mathbb E\exp(-\zeta^{\mathsf T}\Sigma^{-1}\zeta/2)}
         {(2\pi)^{3/2}\sqrt{\det\Sigma}}+o(1).
$$
The remainder in the log expansion on each bounded set is $O(K^{-1/2})$, and the absolute bound above controls the tails. Jensen's inequality bounds the expectation below by a positive constant. This proves (7). $\square$

All uses of (7)–(8) below are uniform over the completed groups satisfying the stated conditions on a given sequence. Indeed if a bound failed to be uniform we could choose a sequence of violating groups and apply the proof just given. The same observation gives uniform divergence of $w$.

### 2.2. Added diagonals

At the radii (7), put $J=V_{c+d}/V_c$ for a positive integer $d$. Then
$$
       |J'|\le\exp(\eta),\qquad |J'-1|\le\exp(\eta)-1,\qquad
                     \eta=C d(1+\beta^{-1}) z x^c .                           \tag{9}
$$
A diagonal of degree $l$ has mass at most $x^l/(1-u/x)\lesssim(1+1/\beta)x^l$. These estimates follow by positivity. If $d=O(Y)$ and $c-k\ge 2N/3$ then $\eta x^{-k}=o(1)$ since $\alpha N\asymp wY$ and $z=e^w$. In that case, for $0\le j\le k$,
$$
 \begin{aligned}
 H_{c,k-j}^+ &\le x^{-j}H_{c,k}^+,\\
 |(H_{c+d,j}^-)'|&\lesssim x^{-k}H_{c,k}^+,\\
 |J'(H_{c+d,j}^-)'-(H_{c,j}^-)'|&\lesssim\eta x^{-k} H_{c,k}^+ .
 \end{aligned}                                                               \tag{10}
$$
For the first estimate add copies of $x$. For the others start at cap $c-1$. Adding units and using $x{\cal H}_{c-1}\subseteq{\cal H}_c^+$ gives $H_{c-1,j}^-\le x^{-k}H_{c,k}^+$. Convolving with all additional diagonal letters through $c+d$ costs at most $\exp(O((d+1)(1+1/\beta)x^c))$ using monotonicity in the size at cap $c-1$ and evaluating the new multiset product at one. Keeping at least one new letter costs at most this bound minus one. Combining with (9) proves (10).

## 3. The marked groups

Use auxiliary alphabets $P_1,P_2$ for the exceptional partitions, always distinct from the residual exponents $P,R$. In a product of characters we write $F\preceq G$ if $G-F$ is Schur positive in these alphabets. Write $p_1$ for the sum of letters. A site is a choice of a monomial in an inner symmetric power. Its exponent pair $(v,i)$ records the $x,u$ powers. We describe the two applications of the same comparison.

### 3.1. One column

Let $r=1$ and $\gamma$ be the positive values of $\lambda_j-1$ below row three. Then $|\gamma|=m$, $N=L-m$. Compare adjacent outer degrees, adjusting the first row and keeping the entire tail fixed. Let $P(n,c)$ denote the multiplicity in $h_n[h_c]$ for this convention. Use a step
$$
 (n_0,c+d)\longrightarrow(n_0+1,c),\qquad
 k_0=n_0+1-L,\qquad
   1\le k_0\le a-2N/3,\quad c\ge a,\quad c\asymp a,\quad 1\le d=O(Y).
$$
We compare
$$
       G=P(n_0+1,c)-P(n_0,c),\qquad
       D=P(n_0,c+d)-P(n_0,c).
$$
Take $n_0\asymp a$. All the first rows are legal eventually since $B+q+L+m=o(a^2)$.

Here is the exact expansion from [the marked character identity (4)–(5)](../ternary-extras/Extras.md#2-exact-marked-character), in occupation notation. Fix a cap parameter $C=c$ or $c+d$. At each marked degree $j\ge1$ and pair $(v,i)$ use the following types. Each type has an independent occupation $l\ge0$. Its factor in the auxiliary alphabet is shown in the last column.

| Type | Allowed pair | Character at occupation $l$ |
|---|---|---|
| Distinct | $v+i\le C-1-j$ | $e_l[h_j(P_1)]$ |
| Multiset | $v+i\le C-j$ | $h_l[h_j(P_1)]$ |

A profile lists these occupations, indexed by type, degree and pair. The product of the characters is denoted $F$. Let $J$ be the total number of labels, counting $jl$ per entry, $s$ the number of distinct-type sites counting occupations, and $f$ the number of multiset sites. Put $\delta=J-s\ge f$. Sum the pairs with their occupations to obtain $(V,I')$. The profile contributes $x^V u^{I'}z^{-\delta}y^f F$.

The signed correction is obtained by expanding
$$
   \prod_{\tau\in\{1,x,u\}}(1+y\tau/z)^{-1}
       \prod_{p\in P_1}\frac{\prod_{\tau\in\{1,x,u\}}(1-p/(z\tau))}{1+yp/z^2}.
                                                                            \tag{11}
$$
Use $l_\tau$ for the degrees from the first three factors, $e_\tau$ for the degrees from the three numerator groups, and $t$ for the degree from the last denominator group. Put
$$
  J_R=\sum e_\tau+t,\quad f_R=\sum l_\tau+t,\quad
                       q_R=J_R+f_R .
$$
The term has $z$ power $-q_R$, $y$ power $f_R$, and monomial $\prod\tau^{l_\tau-e_\tau}$ of cost at least $-\xi J_R$ at every $\xi\ge1$. Up to the sign $(-1)^{\sum l_\tau+\sum e_\tau+t}$ its character is $F_R=h_t(P_1)\prod e_{e_\tau}(P_1)$. In particular $F_R\preceq p_1(P_1)^{J_R}$. There are at most $C_1^{q_R}$ choices at positive $q_R$.

Keep $J+J_R=m$ and take $[s_\gamma(P_1)]F F_R$. After removing the exponent pair of the profile and the correction monomial from $(M,Q)$, the remaining factor for $G$ is
$$
               \Delta V_c H_{c,k_0-f-f_R}^+
                    \quad\text{at }z^{N+\delta+q_R}.
$$
For $D$ use $\Delta V_C H_{C,k_0-1-f-f_R}^-$ at the same $z$ degree, taking the difference at $C=c+d$ and $C=c$, including the change of profiles. This is a finite calculation. Expand the crossings at $y=0$ before extraction. We never move the circles through (11).

The **principal sum** $G_0$ consists of the profiles for $G$ with $q_R=0$. Each term has weight $[s_\gamma]F$ times (4) with $n=N+\delta$, $k=k_0-f$ and $(P,R)=(M-V,Q-I')$.

### 3.2. Larger odd lengths

Suppose $r\ge3$ is odd. Put $g=b-a$, $c=a-r+1$. Let $\gamma$ record positive differences $\lambda_j-r$ below row three through row $a$ and $\mu$ the reverse list of positive deficits $r-\lambda_j$ there. Write $\mu^+=(r^g,\mu)$. We have
$$
       D_r=|\gamma|+|\mu^+|,\qquad
       a-|\gamma|-|\mu|=N+(r-1)g .
$$
Use the [mixed exterior character, formulas (4)–(5)](../ternary-edge/Edge.md#2-exact-coefficients). For $T$ use $C=c$ and extract $[s_\gamma(P_1)s_{\mu^+}(P_2)]$. For $S$ use $C=c+g$ and extract $[s_\gamma(P_1)s_\mu(P_2)]$. All marked sites have distinct type. For $p,h\ge0$, $j=p+h\ge1$, a pair with $v+i\le C-1+h-p$ and occupation $l$ contributes the character
$$
                         e_l[h_p(P_1)h_h(P_2)].
$$
Use the same notation $F,J,s,\delta=J-s,(V,I')$. Here $f=0$. The correction expands
$$
  \prod_{p\in P_1,\,\tau\in\{1,x,u\}}(1-p/\tau)
  \prod_{y\in P_2,\,\tau\in\{1,x,u\}}(1-y\tau)
                       \prod_{p\in P_1,\,y\in P_2}(1-py).                    \tag{12}
$$
The degree $t$ group from the last product contributes $(-1)^t e_t[P_1 P_2]$, using $t$ labels of each color. With $J_R$ the total number of labels from (12), put $q_R=J_R$, $f_R=0$. Again the cost is at least $-\xi J_R$ and the number of choices at positive $q_R$ is at most $C_1^{q_R}$. Ignoring the sign, denote the character by $F_R$.

Use the required total degrees in the two alphabets. After removing the profile and correction exponents the remaining factor for either multiplicity is $\Delta V_C$, at $z$ degree
$$
         N+\delta+q_R+s_0,\qquad
    s_0=0\ \text{for }T,\qquad s_0=(r-1)g\ \text{for }S .                     \tag{13}
$$
Indeed the number of unmarked choices is the outer degree minus $s$. The **principal sum** $T_0$ uses the target profiles with $q_R=0$. Here (4) has $k=0$.

We need only consider indices with $S>0$. Then $s_0=(r-1)g=o(N)$ for the source. To see this, in any contributing term evaluate the cost at $\xi_0$. Each monomial of $\Delta$ has nonnegative cost. Thus
$$
         2M\ge F_{N+s_0+q_R}(\xi_0)-\xi_0 J_R
             \ge F_N(\xi_0)+(X/4)s_0+(X/4-\xi_0)q_R
$$
by (3) and monotonicity of the cost list. This proves the assertion. In particular $g,r=o(N)$, $c\sim a$ and $c\gtrsim N$, since $N\le a$.

### 3.3. Splitting the terms to compare with the principal sums

Use an old profile at cap $c$ and, if necessary, an additional profile consisting entirely of the newly allowed marked pairs at the larger cap. Attach subscript $I$ to the quantities $F_I,J_I,\delta_I,f_I$ of the additional profile, and let $l_I$ count all its sites with occupations. We have
$$
           J_I\le\delta_I+l_I,\quad
           \operatorname{cost}_\xi(I)\ge c l_I-J_I\qquad(\xi\ge1),             \tag{14}
$$
because every additional pair of marked degree $j$ has $v+i\ge c-j$. The four types of terms to estimate are as follows.

| Term | Signed correction | Additional marked sites | Remaining factor |
|---|---|---|---|
| $G-G_0$ or $T-T_0$ | $q_R\ge1$ | none | at cap $c$ |
| $D^{(0)}$ | arbitrary | none | difference of the unmarked factors at the two caps |
| $D^{(1)}$ | arbitrary | $l_I\ge1$ | at cap $c+d$ |
| $S$ for $r\ge3$ | arbitrary | any | at cap $c+g$ |

Here $D=D^{(0)}+D^{(1)}$. Use $s_0=0$ except for the last line. The original unmarked count in each of these terms is
$$
           n+\sigma,\qquad n=N+\delta,\qquad
                    \sigma=q_R+\delta_I+s_0,                                 \tag{15}
$$
with $\delta$ from the old profile. In the one-column case put $k=k_0-f$ for the old profile. The remaining multiset size is $k-f_R$ for the first line, $k-1-f_R-f_I$ for $D$. A term with negative size vanishes.

## 4. Completing a term

A contribution means the scalar obtained **after** taking the remaining coefficient, with the auxiliary character multiplicity included. Only nonzero contributions need to be estimated. Write $V+\xi I'$ for the cost of the old profile in Section 3.3.

### 4.1. The available pairs

Uniformly over all nonzero contributions, including those of $G_0,T_0$,
$$
   V+\xi_0 I'=o(M),\qquad
               \delta+\sigma=o(N),\qquad l_I=o(N).                            \tag{16}
$$
Indeed any monomial of the remaining factor has unmarked distinct cost at least $F_{N+\delta+\sigma}(\xi_0)$. Multiset and $\Delta$ costs are nonnegative. In a difference the same statement holds for each summand. From (3), (14)–(15) we obtain
$$
  2M-F_N(\xi_0)
    \ \ge\ V+\xi_0 I'+(X/4)(\delta+\sigma)
                  -\xi_0 J_R-\delta_I+(c-1)l_I .
$$
Here $J_R\le q_R$, $\xi_0=o(X)$, $c\gtrsim N$ and $M=NX=o(N^2)$. This proves (16). In particular nonzero terms of the principal sums satisfy (5) and are nonnegative by Section 2.

Call a marked entry with $j=1$ and of distinct type a singleton type. With two colors distinguish $(p,h)=(1,0)$ from $(0,1)$. At any one such type the number of different pairs with nonzero occupation in the old profile is $o(N)$. For if at least $\delta_1 N$ pairs were occupied for some fixed $\delta_1>0$, their cost at $\xi_0$ would be $\gtrsim_{\delta_1} NX$ by the same count as in (3). Explicitly, at most $(1+\eta X)(1+\eta Y)$ pairs have cost at most $\eta X$, and one may choose $\eta>0$ small in terms of $\delta_1$. This contradicts (16). The same bound applies to each nonzero principal contribution. The number of labels at an occupied pair may be large.

### 4.2. The completion rule

Starting with the old profile, omit the correction and the additional profile. Restore all their labels as singleton types. For a source term with $r\ge3$ also insert $rg$ labels of the second color. Thus the number inserted is
$$
       b_* = J_R+J_I+l_0,\qquad
       l_0=\begin{cases}rg &\text{in the last line of Section 3.3},\\
                         0 &\text{otherwise}.\end{cases}
       \qquad b_*\le 2\sigma+l_I=o(N),                                       \tag{17}
$$
since $rg\le3s_0/2$ when $r\ge3$. For each inserted label choose a different pair, unoccupied in the old profile at either singleton type, from
$$
        {\cal B}=\{(v,i):0\le v\le X/1000,\quad 0\le i\le Y/1000\}.
$$
This rectangle is inside both old singleton caps eventually, has size comparable with $N$, and every pair costs at most $X/100$ throughout $I$. Use a fixed order for the labels, for example first color before second. Count ordered choices even when some yield the same profile. By (16)–(17) there are at least $(c_2N)^{b_*}$ such choices for a fixed $c_2>0$. For $b_*=0$ use the empty completion.

Every completed profile belongs to the principal sum. Its old $\delta$ and $f$ are unchanged. Its new character is
$$
                   F\,p_1(P_1)^{b_1} p_1(P_2)^{b_2},
$$
where $b_1+b_2=b_*$ are the two numbers inserted. The second factor in auxiliary variables is omitted when there is only one color. Each new occupation of one gives precisely the corresponding $p_1$ because its pair was unused at the singleton types.

**Multiplicity comparison.** The auxiliary Schur multiplicity for each completion dominates that of the original term with its sign removed. Indeed the character $F_I F_R$ is bounded in Schur order by the tensor powers of the corresponding numbers of labels. Symmetric and exterior powers are summands of tensor powers in characteristic zero, also when applied to symmetric powers or tensor products. This includes the exterior powers on $P_1P_2$ in (12). Multiplying by $F$ preserves this order. When changing from $\mu$ to $\mu^+$ in (13), the extra $rg$ copies of $p_1(P_2)$ suffice by the branching rule since $\mu\subseteq\mu^+$ and the size difference is $rg$. Work before specializing the alphabets, so the two lengths can differ.

**Counting back.** Fix the correction indices and the entire additional profile, and fix the completed profile. Each ordered completion leading to it is recovered by listing the pairs removed, in insertion order. The old profile then follows uniquely. For a completed profile with a nonzero principal contribution there are at most $(2N)^{b_*}$ possibilities by (16), counting the two singleton types. We will prove below that every completion used here has a nonzero principal contribution. Thus, averaging over the ordered choices in the forward direction, the counting loss for each fixed set of correction and additional data is at most $C_2^{b_*}$. This argument counts only occupations. It uses the multiplicity comparison once per completion and does not enumerate bases of the representation spaces.

## 5. Cost available after completion

Denote the total added exponent pair by $(V_*,I_*)$, so the residual exponents for (4) are
$$
            P=M-V-V_*,\qquad R=Q-I'-I_* .
$$
By (16)–(17), $(P,R,n,k)$ meet (5). Write $E_*(\xi)=V_*+\xi I_*\le X b_*/100$. We check (6) for every completion of a nonzero contribution from the four lines in Section 3.3, even when $b_*=0$. The estimates are uniform on $I$.

* For $G-G_0$, the original unmarked multiset has size $k-f_R$ and each letter costs at least one. Thus
$$
   P+\xi R\ge F_{n+\sigma}(\xi)+k-f_R-\xi J_R-E_*(\xi)
                      \ge F_n(\xi)+k+X\sigma/8 .
$$
Use $f_R\le\sigma$, $J_R\le\sigma$, $\xi=o(X)$, $b_*\le2\sigma$ and $\sigma\ge1$. For $T-T_0$ use the same bound with $k=f_R=0$.
* For $D^{(0)}$, at least one unmarked letter is new, of cost at least $c$. If it is distinct, use $F_{n+\sigma-1}$ on the rest. If it is in the multiset the same lower bound suffices. Therefore
$$
  P+\xi R\ge F_{n+\sigma-1}(\xi)+c-\xi J_R-E_*(\xi)
        \ge F_n(\xi)-C X+c+X\sigma/8 .
$$
Here $c-k\ge2N/3$ and $X=o(N)$. The occurrence of a new letter follows by expanding the difference of the two unmarked products over the old and additional alphabets.
* For $D^{(1)}$ and for the entire source in (13), the original term has cost at least
$$
  P+\xi R\ge F_{n+\sigma}(\xi)+c l_I-J_I-\xi J_R-E_*(\xi)
         \ge F_n(\xi)+X\sigma/8+(c-1-X/100)l_I .
$$
Use (14), (17), and $\delta_I\le\sigma$. For $D^{(1)}$ we have $l_I\ge1$ and $c-k\ge2N/3$. For the source we have $k=0$, $\sigma\ge(r-1)g\ge1$.

In all cases (6) holds with $\kappa=1/10$ for large indices. Lemma 3 now gives (7) for each such completed profile. Its principal contribution is strictly positive by the multiplicity comparison. This proves the assertion needed for counting back. No such margin has been assumed for other principal terms.

## 6. Summing the corrections at the completed radii

Fix a completed profile with positive contribution $B_*$. Use (7) for that profile, with its own $w,\alpha,\beta,\xi$. Suppose a term maps to this profile, and call the cost of its correction monomial $E_R(\xi)\ge-\xi J_R$. Write $E_I(\xi)$ for the cost of the additional profile. Relative to the inverse monomial in (7), the factor in (8) is exactly
$$
       \exp\{-w\sigma+\alpha E_*(\xi)-\alpha E_R(\xi)-\alpha E_I(\xi)\}.        \tag{18}
$$
Indeed the old profile is common, the correction and additional monomials are present only in the original term, and the cheap pairs only in the completed one. We use (8) after combining the six signed terms of $\Delta$. Taking their absolute values separately before integrating would forfeit the small real factor $\Delta$ in (7).

For a fixed correction and additional profile, divide the absolute contribution of each original term evenly over its ordered completions. Use (8) and the Schur multiplicity comparison to bound the share assigned to $B_*$. Sum over the old profiles that lead to $B_*$ using the counting bound in Section 4.2. This costs at most $C C_2^{b_*}$ times $B_*$ times the maximum of (18) multiplied by the remaining quotient in (8), over the possible inserted pairs. The estimate $E_*\le Xb_*/100$ is uniform in that maximum. All these bounds now use **the same radii** for all incoming terms at this $B_*$. We show the total assigned to it is $o(B_*)$.

### 6.1. Terms with no new marked sites

For $G-G_0$ the remaining quotient in (8) is at most $x^{-f_R}$ by (10), and for $T-T_0$ it is one. Since $\alpha X\le w$, $\beta=o(w)$, $J_R,f_R\le q_R$ and $b_*\le q_R$, the sum relative to $B_*$ is bounded by
$$
                C\sum_{j\ge1}C_3^j \exp(-wj/2)=o(1).                         \tag{19}
$$
We have included the bound on the number of correction indices. For $D^{(0)}$ the quotient is at most $C\eta x^{-k}$ by (10). The sum now starts at $j=0$ and the factor $\eta x^{-k}=o(1)$ gives the conclusion.

### 6.2. Additional marked sites and the larger odd source

For $D^{(1)}$ the remaining quotient is at most $C x^{-k}$ by (9)–(10). For $S$ at $r\ge3$ it is at most $\exp(\eta)$ with $d=g$ in (9). Here $\eta=o(g)$, since $c\gtrsim N$, $\alpha N\asymp wY$, $z=e^w$ and $\beta^{-1}=O(Y)$. This allows $g$ larger than $Y$.

Set $k=0$ for $S$. Each additional marked site of degree $j$ has pair $(v,i)$ and is either distinct or a multiset site. Let $e=1$ or $0$ respectively. It contributes $j-e$ to $\delta_I$. We can bound the factor $x^{-k}$ for $D^{(1)}$ by charging it at every one of the $l_I\ge1$ additional sites. Thus the factor per such site in (18), including $C_2^{b_*}$ and its own share of $\exp(\alpha E_*)$, is bounded by
$$
    C_2^j \exp\{-w(j-e)+wj/100\}\,x^{v-k}u^i .                               \tag{20}
$$
Take $d'=d$ for $D^{(1)}$ and $d'=g$ for $S$. For fixed type and degree the pairs are contained in $d'$ diagonals of degree at least $c-j$. Each diagonal has mass at most $C(1+\beta^{-1})x^{c-j}$. Also $c-k\gtrsim N$ and $\alpha=o(w)$. Hence, at fixed type and degree, (20) is individually $o(1)$ uniformly, and its sum over pairs is at most
$$
    C d'(1+\beta^{-1})\exp(-c_3 wY)\exp(-w(j-1)/2) .                          \tag{21}
$$
To check the individual bound omit the factor $d'(1+\beta^{-1})$ in this estimate and use $v+\xi i\ge c-j$. The estimate holds for $j=1$ as well, since $\alpha(c-k)\gtrsim wY$ absorbs any fixed multiple of $w$.

There are at most $2(j+1)$ types of degree $j$. Sum over occupations at every pair using geometric series with (20) as their ratios. This is an upper bound after the Schur comparison, with one profile per list of occupations. In particular, permutations of a list of new sites are not counted separately. By (21) the product is bounded by
$$
                      \exp\big(C d'(1+\beta^{-1})e^{-c_3 wY}\big).             \tag{22}
$$
For $D^{(1)}$ omit the empty profile. The resulting bound is $o(1)$ since $d=O(Y)$. The other factors from (18) and the counting loss are summed as in (19), including the index zero. This proves the comparison for $D^{(1)}$.

For $S$, (22) is $\exp(o(g))$, including the empty profile. The factor for the $l_0=rg$ labels inserted to reach $\mu^+$, together with the count shift $s_0=(r-1)g$, is at most
$$
                  C_2^{rg}\exp(-w(r-1)g+wrg/100)
                             \le\exp(-w(r-1)g/2)
$$
eventually. This absorbs both $\exp(o(g))$ factors. Again the sum for corrections starting at zero is bounded. This proves the assertion for the larger odd source.

All bounds tend to zero uniformly over the completed profiles by Lemma 3 and the uniform support estimates. Summing the assigned contributions over the principal sums gives
$$
   |G-G_0|+|D|\le o(1)G_0\quad(r=1),\qquad
        |T-T_0|+S\le o(1)T_0\quad(r\ge3,\ S>0).                              \tag{23}
$$
If a principal sum is zero, no nonzero term assigned to it could have existed, by Section 5. The statement for $G-G_0$ alone uses no cap change.

## 7. Finishing the comparison

For odd $r\ge3$, (23) proves Theorem 2 directly. For $r=1$, split $b-a$ into $\min(b-a,\lfloor N/3\rfloor)$ positive parts as evenly as possible. Start at $(a,b)$, increase the outer degree by one per step and decrease the inner degree by the assigned part $d$. Then $d=O(1+a/N)=O(Y)$ and
$$
       1\le k_0=n_0+1-L\le a+N/3-L\le a-2N/3 .
$$
Every selected sequence of steps satisfies the hypotheses of Section 3.1. Thus eventually each step gives $G-D\ge0$, by (23) and $G_0\ge0$. Otherwise choose a violating step on a subsequence. The remaining increases in outer degree at fixed inner degree $a$ are injective on highest vectors by multiplication by a pure highest vector. This proves Theorem 2. $\square$

## 8. Examples with many exceptional boxes

Let $h\to\infty$ be integral, $t=2^h$, and use the triangle
$$
   E=\{(v,i)\in\mathbb Z_{\ge0}^2:v+ti\le th\},
       \qquad n=|E|,\quad M_0=\sum_E v,\quad Q_0=\sum_E i .
$$
The row lengths $1+t(h-i)$ give $n\sim th^2/2$, $M_0\sim t^2h^3/6$ and $Q_0\sim th^3/6$. The [earlier triangle example](../ternary-exterior/Exterior.md#6-exact-equalities-with-the-limiting-product) uses all ones below row three. Here take
$$
     m_0=n\lfloor\sqrt h\rfloor,\qquad g=\lfloor n/\sqrt h\rfloor .
$$

### 8.1. Equality and strictness at base one

Put $L=n+m_0$, $a=2L$, $b=a+g$. For $j=0,2$ use
$$
       \lambda^{(j)}=(A_j,M_0+1+ja,Q_0+1,2^{m_0},1^{n-3}),
                           \qquad |\lambda^{(j)}|=ab .
$$
These are legal eventually. We have $m/L\to1$, $D_1/a=(m_0+L+g)/(2L)\to1$, $N=n$, $a/N=O(\sqrt h)$ and $XY/N\to2/9$. In particular $Bq/L^3\to0$ despite (2).

For $j=0$ both multiplicities are exactly one for large $h$. Indeed in the single-orientation formula of Section 3.1 use the full multiset alphabet and the appropriate count of missing rows. At $\xi=t$ the budget is $F_n(t)$ and the next pair costs more than $th$. Any $\delta>0$ or $q_R>0$ exceeds the budget, since a correction can save at most $tq_R$. Thus all marked sites are singletons of distinct type, the unmarked distinct pairs must be exactly $E$, and all remaining pairs are $(0,0)$. The nonconstant monomials of $\Delta$ have positive cost. The marked character is $e_{m_0}(P_1)=s_{(1^{m_0})}(P_1)$, giving one. All these letters are available at either cap.

For $j=2$, in each step of Section 7 take the principal profile with all $m_0$ labels at the single distinct type $(0,0)$ of degree one. Its unmarked problem has size $n$ and multiset size $k_0$. For every slope $\xi$, $F_n(\xi)\le M_0+\xi Q_0$ by using $E$. Hence $2a-k_0$ gives more than the margin (6) and this principal term is positive by Lemma 3. By (23) the step is strictly positive. Also the gain alone from outer degree $a-1$ to $a$ at fixed inner degree $b$ has $k_0=a-L$ and the same argument gives $S>0$. Thus $T>S>0$ eventually.

### 8.2. An unbounded ratio at larger odd lengths

Let $r\ge3$ be odd with $r=o(\sqrt h)$, including any fixed such $r$. Set $a=n+m_0$, $b=a+g$ and
$$
          \lambda=(A,M_0+r,Q_0+r,(r+1)^{m_0},r^{n-3}),\qquad |\lambda|=ab .
$$
Here $D_r=m_0+rg$, $D_r/a\to1$, $N=n-(r-1)g\sim n$ and (2) holds. For $S$ the unmarked count before any excess or correction is $n$. The preceding exact minimum argument works again with $\gamma=(1^{m_0})$ and no deficit labels. Thus $S=1$ eventually. Theorem 2 gives $T\to\infty$.

These examples use only the product condition and scales in Theorem 2. They do not require a numerical estimate of the small constant in Theorem 1.

## 9. A uniform product interval

**Corollary 4.** There exist absolute $\delta>0$ and $a_1$ such that for all $b>a\ge a_1$, if some positive odd integer $r$ has
$$
           N=b-D_r>0,\qquad
                  \boxed{\quad Bq\le(2/9+\delta)N^3,\quad}                   \tag{24}
$$
then $S\le T$. There is no smallness requirement on $D_r/a$.

**Proof.** Otherwise take failures with $a\to\infty$ and $Bq\le(2/9+o(1))N^3$. Then $L\le a$. The [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [second row](../quadratic-second/Second.md#1-result-and-outline) estimates give $b/a\to1$ and $B=o(a^2)$. Write $g=b-a$. Since $rg\le b-1$, $r\le a$.

We have $q\gtrsim a$. At $r=1$, $m<L\le a$ and the [first column allowance](../tail-prefix/Prefix.md#1-a-column-allowance-with-an-explicit-coefficient) forces $(q-1)_++m\ge(2-o(1))a$. For $r\ge3$, there must be at least three rows since $D_r<b$. Now $r(b-L)\le D_r<b$, so $L>2b/3$. By [the height estimate](../tail-prefix/Prefix.md#2-two-previous-estimates-and-a-short-initial-sum), $L\le(1+o(1))\max\{q,\lceil\sqrt{2B}\rceil\}$. This proves the claim. Also $q\ge r$ eventually. Otherwise each row from four through $a$ would cost at least one, giving $a-3+rg<b$, hence $(r-1)g<3$, incompatible with $r>q\gtrsim a$.

Put $n_s=N+(r-1)g=a-\sum_{j=4}^a|\lambda_j-r|$. We have $N\to\infty$ and $M/n_s^2\to0$. Indeed $M\le B\lesssim N^3/a$ suffices if $N=o(a)$, while $B=o(a^2)$ suffices if $N\gtrsim a$. The [distinct pair estimate](../ternary-exterior/Exterior.md#2-the-discrete-minimum) for the positive source is
$$
                  (M+n_s/2)(Q+n_s/2)\ge2n_s^3/9 .
$$
Thus $Q/n_s\to\infty$, and since $M\ge Q$ the half-unit terms are negligible. We obtain
$$
      (2/9-o(1))n_s^3\le MQ\le Bq\le (2/9+o(1))N^3 .
$$
It follows that $n_s/N\to1$, $r=o(N)$ and $MQ/N^3\to2/9$. In particular $Q\sim q$, $Y\to\infty$ and $a/N=O(Y)$.

The area below row two is at most $q+ar+D_r=o(a^2)$. Thus $A\sim a^2$. The [first row estimate](../binary-minors/Minors.md#1-the-first-row) and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) give $q\le a^{9/5}(\log a)^5$ and $B\gtrsim a^2/(\log a)^2$, so $Y=o(X)$. Theorem 2 now contradicts failure. $\square$
