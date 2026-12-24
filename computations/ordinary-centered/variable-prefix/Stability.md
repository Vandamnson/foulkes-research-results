# Stable prices after the cut

Companion to [the comparison](Proof.md). Research draft pending independent review. Throughout use (4)–(14) and the scales in [Section 3 of the comparison](Proof.md#3-counting-monomials-near-a-cut). Write $p$ also for its restriction to $A=\{2,\ldots,t\}$, $\mathcal L(p)=\sum_{v\ge0}(1-p\cdot v)_+$ on these axes, and $Y=1/p_2$. We have
$$
  m\le\Lambda^{.010},\quad \theta=\Lambda^{-.045},\quad e_0=\Lambda^{-.068},
  \quad \eta=\Lambda^{-.080},\quad \zeta=\Lambda^{-.232},\quad \Lambda=\log a.
$$
Group consecutive later axes $3,\ldots,t$ when the next price divided by the preceding one is at most $1+\eta$. The relative diameter in any group is $O(m\eta)=o(e_0)$. Axis two is separate. We need quantitative stability at real centers and ordering across these groups even before a signed coefficient is known to be nonnegative.

## 1. A bound on lost mass and moments

Put $\bar L_i=\sum_{p\cdot v<1} v_i$ using just the retained axes. Then
$$
       V_A(1)\sim N,\qquad
       \bar L_i\sim\lambda_i,\qquad
                 p_i\lambda_i\gtrsim (\theta/m)N                              \tag{1}
$$
uniformly on $A$. The original price estimate [L (2)](../long-prefix/Saddle.md#1-data-and-conclusion) follows in this setting directly from the telescoping identity there on the positive axes. It gives $p_i\lambda_i\gtrsim\min(N,\lambda_i)/m$ since the total slack is at least $N/m$. Deleting $D$ loses at most $\sum_{l\in D} V(1-p_l)=O(m\theta N)$ sites within cost one. This proves the mass assertion by [the level estimate (9)](Proof.md#32-level-counts-at-a-minimizing-price) and bounds the lost second moment multiplied by $p_2$ by $O(m\theta N)+a^{o(1)}$, negligible since $B\gg N$ and $p_2 B\gtrsim N/m$. For $i\ge3$ the cost on that coordinate lost by removing all sites with a deleted unit is bounded by
$$
          \sum_{l\in D} V(1-p_i-p_l)\lesssim m^2\theta V(1-p_i)
                                         \lesssim m^2\theta\min(\lambda_i,N)
$$
by (11) of the comparison, with an additional $a^{o(1)}$ allowing for all ties. This proves (1) since $m^3\theta=o(1)$.

Take any finite occupations $0\le a_v\le1$ of mass $h$ and totals $P_i$. Their loss is
$$
  \mathcal E_p(a):=p\cdot P+\mathcal L(p)-h
   =\sum_{p\cdot v<1}(1-p\cdot v)(1-a_v)+
                          \sum_{p\cdot v>1}(p\cdot v-1)a_v .                  \tag{2}
$$
If $\mathcal E_p(a)=O(\zeta N)$, then
$$
    |h-N|=o(N),\qquad
          p_i|P_i-\bar L_i|\lesssim m\sqrt\zeta\,N,\qquad P_i\sim\lambda_i.    \tag{3}
$$
Indeed the band $|p\cdot v-1|\le\sqrt\zeta$ has size $O(m\sqrt\zeta N)$ by (9)–(10) of the comparison on $A$ and $m\sqrt\zeta=o(1)$. Off the band the total absolute discrepancy from the indicator of strict cost below one is $O(\sqrt\zeta N)$, and each coordinate cost is bounded by $1+|1-p\cdot v|$. Apply (1) and $m^2\sqrt\zeta=o(\theta)$.

## 2. Stability of a price vector

**Lemma 1.** Suppose $\mathcal E_p(a)=O(\zeta N)$, and for another positive vector $s$ the occupations are at least $1/2$ for $s\cdot v<1$ and at most $1/2$ for $s\cdot v>1$. Then
$$
               \max_{i\in A}|s_i/p_i-1|
                    \lesssim m\sqrt{\zeta/\theta}=o(\eta).                   \tag{4}
$$

**Proof.** Use later tuples $u=(v_3,\ldots,v_t)$ and lengths in units of $Y$,
$$
   b_u=(1-p_{\ge3}\cdot u)_+,\qquad
   c_u=(p_2/s_2)(1-s_{\ge3}\cdot u)_+.
$$
On each line the disagreement between the two initial segments incurs at least half the distance in $p$-cost to the end of the first segment at each interior integer point. Consequently
$$
     \sum_{u:b_u>0}(c_u-b_u)^2\lesssim\zeta N/Y .                              \tag{5}
$$
Indeed the contribution per line is at least a constant times $Y(|c_u-b_u|-3/Y)_+^2$, by summing an arithmetic progression between the endpoints. When $c_u=0$ this bound uses the distance to the positive first endpoint. The sum of rounding losses is negligible since at most $a^{o(1)}$ tuples have $b_u>0$ and $Y\gtrsim a/\Lambda^2$.

Set $d_0=p_2/s_2-1$, $d_i=p_2s_i/s_2-p_i$ for $i\ge3$. On any line with $b_u,c_u>0$ we have $c_u-b_u=d_0-\sum d_i u_i$. We exhibit enough pairs of lines to recover each slope. Put
$$
                l_i=\max(1,\lfloor1/(2mp_i)\rfloor),\qquad x_i=1-l_i p_i .
$$
Then $l_i p_i\ge1/(4m)$, and $x_i\ge\delta\gtrsim\theta$ if $l_i=1$. If $l_i>1$, $x_i\ge1-1/(2m)$. By (9)–(10) and (13) of the comparison this gives $V_A(x_i)\gtrsim\theta N$ in either case. Shrinking $x_i$ by the factor $1-1/(2m)$ still gives this lower bound. Therefore at least $c\theta N/Y$ tuples $u$, with absolute $c>0$, satisfy
$$
                 p_{\ge3}\cdot u\le (1-1/(2m))x_i .
$$
Each such $u$ and $u+l_i e_i$ has $b$ at least $x_i/(2m)\gtrsim\theta/m$. Here $e_i$ denotes a unit vector. The line-count bound follows since each tuple contributes at most $1+Y$ sites. By (5) at least one such pair has both errors $O(\sqrt{\zeta/\theta})=o(\theta/m)$. Both $c$ values are then positive. Subtraction gives $l_i|d_i|\lesssim\sqrt{\zeta/\theta}$, hence $|d_i|/p_i\lesssim m\sqrt{\zeta/\theta}$. On any selected line the sum $\sum|d_i|u_i$ is bounded by the same order because $p_{\ge3}\cdot u\le1$. This bounds $d_0$ as well and gives (4), since $.010-(.232-.045)/2=-.0835<-.080$. $\square$

### 2.1. Residual order before signs are used

For $F\sim a$ put
$$
 V=\prod_{|v|\le F}(1+z x^v),\qquad
 \Delta=\prod_{1\le i<l\le t}(1-x_l/x_i),\quad x_1=1,\qquad
                A(h,P)=[z^h x^P]\Delta V .
$$
Assume $P$ dominant within each group on the later axes but initially allow signed integral entries. If $A(h,P)\ne0$ and
$$
                 p\cdot P+\mathcal L(p)-h\le O(\zeta N),                      \tag{6}
$$
then $h\sim N$, $P_i\sim\lambda_i$ and
$$
       P_i-P_l>a^{9/10}\qquad
            (3\le i<l\le t,\ i,l\text{ in different groups}).                \tag{7}
$$
Indeed some term gives distinct vectors with totals $P-z_0$ where $z_0$ is a root shift of coordinate sizes at most $m$. Such a shift costs $O(m^2)$, so (3) applies to those vectors. If (7) failed, transpose $p_i,p_l$ to obtain $\tilde p$. The loss for the same occupations under $\tilde p$ is still at most $O(\zeta N)$ since it increases by at most $a^{9/10}+2m=o(\zeta N)$.

Minimize the discrete capacity at the positive budgets $P-z_0$ and call the minimizing prices $s$. Occupations achieving that capacity have the same moments and at least the original mass. Their losses at both $p$ and $\tilde p$ therefore satisfy the bound of Lemma 1. The proof of the lemma applies equally at the permuted reference price, since all the line-count hypotheses are invariant under permuting the later axes. Applying (4) at both prices contradicts a relative gap greater than $\eta$. This proves (7). Now $P_2\sim B\gg q$ and the implicit first entry $hF-\sum P_i>P_2$ since $B=o(aN)$. The whole label is legal and Weyl extraction gives $A(h,P)>0$. In particular no positivity of a signed residual was assumed in obtaining its order.

## 3. A comparison at two neighboring budgets

Let $d(P)$ be the product of Weyl dimensions on the groups on $3,\ldots,t$. The coordinate 2 contributes dimension one. Use the box
$$
                     \mathcal B=\{s:|s_i/p_i-1|\le\eta/10\}.
$$

**Lemma 2.** Assume $A(h',P')>0$ with $P'$ dominant in the groups and (6) at $h',P'$. Let $P$ be integral and dominant in the groups, with $h$ integral. Suppose
$$
     |h'-h|+\sum_{i=2}^t p_i|P_i-P'_i|=O(\zeta N).
                                                                                \tag{8}
$$
Suppose also, for some $D_0\ge e_0$ and fixed $c,C_0>0$,
$$
 \begin{aligned}
   h'-h+s\cdot(P-P')&\ge cD_0 \qquad(s\in\mathcal B),\\
   |h'-h|+|P_2-P'_2|/a+\sum_{i=3}^t|P_i-P'_i|
                        &\le\Lambda^{C_0}(1+D_0).
 \end{aligned}                                                                 \tag{9}
$$
Then $A(h,P)>0$ and for some fixed $c'>0$
$$
          \frac{A(h',P')}{d(P')}\le e^{-c'\Lambda^{.110}D_0}
                                           \frac{A(h,P)}{d(P)} .               \tag{10}
$$

### 3.1. Moving the discrete optimizer

Section 2.1 gives $h'\sim N$ and $P'_i\sim\lambda_i$. By (8) and (1), $h\sim N$, $P_i\sim\lambda_i$ as well. We establish that every discrete minimizing price for $P$ lies in $\mathcal B$, even before knowing that $h$ is feasible. Use $\mathcal C(Q)=\min_s(s\cdot Q+\mathcal L(s))$ on $A$, and let
$$
                    L(Q)=p\cdot Q+\mathcal L(p)-\mathcal C(Q).
$$
This function is nonnegative and continuous on the segment from $P'$ to $P$ by finiteness and concavity of $\mathcal C$ on positive budgets. Since the primed exterior coefficient is positive on a legal full label, distinct choices with totals $P'$ exist and $\mathcal C(P')\ge h'$. Thus $L(P')=O(\zeta N)$.

Choose a constant $C_5$ bounding both $L(P')$ and the left side of (8) in units of $\zeta N$. At any first point $Q$ along the segment with $L(Q)=3C_5\zeta N$, take an optimizing price $s$ there. Its optimal occupations have loss $L(Q)$ at $p$. By Lemma 1, $s\in\mathcal B$. Hence
$$
                 L(Q)\le L(P')+(p-s)\cdot(Q-P')<2C_5\zeta N .
$$
The inequality uses $\mathcal C(P')\le s\cdot P'+\mathcal L(s)$. This contradiction proves $L(P)=O(\zeta N)$, so Lemma 1 at the endpoint proves the assertion. In particular distinct price groups stay separated in order. For positive budgets a strict inversion of the order of $P$ would strictly lower the objective upon transposition of the inverted prices. Therefore $P$ is globally dominant.

For a minimizing $s$ at $P$ use $\mathcal C(P')\ge h'$ and (9) to obtain
$$
       c e_0\le cD_0\le\mathcal C(P)-h\le p\cdot P+\mathcal L(p)-h=O(\zeta N). \tag{11}
$$
The upper bound follows from (6) at the primed input and (8).

### 3.2. The exterior estimate with these parameters

We spell out how to use [the previous coefficient estimate](../long-prefix/Saddle.md), denoted E. It is necessary to change both the price box and the allowed margin. Use the same objective, log odds $f_v=w-\beta\cdot v$, and $K_0=1/\beta_2$ in place of its $K$. All asymptotic constants below can be taken uniform when the preceding bounds and limits are uniform.

* **Existence and size.** The supporting occupations at a discrete optimizer for $P$ fit the cap since $s\in\mathcal B$ and $Y=O(\sqrt B)=o(a)$. Hence the argument of [E Section 2.2](../long-prefix/Saddle.md#22-a-stationary-point) applies with margin (11). The global minimum over $w$ real and $\beta_i\ge0$ is coercive by the positive homogeneous lower bound, with positive definite Hessian by the unit vectors. A vanishing $\beta_i$ would give $Fh\le2\sum P_i=o(aN)$ by averaging on its lines. The logistic occupations at the minimum have mass $h$, totals $P$ and loss $O(\zeta N)$ at the original price $p$.
* **Lower bound for $w$.** Use the intervals on either side of the boundary in E Section 2.2 at $p$ itself. On lines of length $Y b_u$ the sum of squared lengths is $\asymp B$ by (1) and scalar summation. Lines of length at most $a^{1/2}$ have squared sum $o(B)$ by the tuple count. If $w\le\Lambda$, the two intervals at distances from $Y b_u/(16w_+)$ to $Y b_u/(8w_+)$, with $w_+=1+\max(0,w)$, give loss at least a constant times $p_2 (Y b_u)^2/w_+^2$ on every remaining line. Indeed when $\beta_2 Y b_u>4w_+$ the left interval has vacancy at least $1/2$, and otherwise the log odds vary by at most one between the two intervals. As $p_2B\gtrsim N/m$ we have $w\gtrsim(m\zeta)^{-1/2}\gtrsim\Lambda^{.111}$. This lower bound is immediate if $w>\Lambda$.
* **Real prices.** Put $\pi=\beta/w$. The scalar axis gives $1/\pi_2\lesssim\sqrt B$, since occupancy is at least $1/2$ through the lesser of $1/\pi_2$ and $F$. Since $P$ is ordered, $\pi_i\ge\pi_2$ by symmetry. Thus all sites below price one fit. Lemma 1 applies directly to the logistic occupations, giving $\max|\pi_i/p_i-1|=o(\eta)$. In particular $\pi\in\mathcal B$, $1-\pi_i\gtrsim\theta$ for later axes, and $\pi_i\gtrsim1/R$ there.
* **Upper bound and local integral.** The strip estimate [E (8)](../long-prefix/Saddle.md#24-number-of-sites-near-the-transition) now holds with $U=\exp(m\log\Lambda)$ and $K_0$ above. It counts at most $1+2K_0(l+1)$ scalar choices and at most $(O(R)(l+2))^{m}$ later tuples in each strip $|f_v|\le l+1$. Evaluating (11) at $\pi$ gives $ce_0 w\le(1+K_0)U^{O(1)}$, so $w\le a^{1/2+o(1)}$ and $a^{2/5}\le K_0\le a$ since $1/\pi_2\asymp Y\gtrsim a/\Lambda^2$. Thus the one-unit lines in [E Section 3](../long-prefix/Saddle.md#3-alternation-at-the-stationary-point) reach the transition uniformly because $w\theta\to\infty$. The estimates there only require these bounds, the strip estimate, $U^{O(m^2)}=a^{o(1)}$, and the separation $\beta_i\gg\beta_2$ for $i\ge3$. We get the relative formula E (14) and positivity for $A(h,P)$. Its small groups at gaps $\Lambda^{-5}$ in $\beta$ lie within our price groups. Indeed between our groups the relative gap in $\pi$ is at least $\eta/2$, and $w\pi_i\gtrsim w/R$ on the later axes.
* **Ratio.** Evaluate the primed objective at that unprimed center. Its change is at most $-cwD_0$ by (9) at $\pi$. For $wD_0>\Lambda^4$, absolute estimation there suffices because the losses in E (14) and all dimensions have logarithm $O(m^2\Lambda)$. Otherwise $w$ and $D_0$ are bounded by fixed powers of $\Lambda$ since $D_0\ge e_0$. By (9) the linear perturbation in [E (10)](../long-prefix/Saddle.md#31-real-and-angular-coordinates) is $U^{O(1)}$, using $a\beta_2=O(w\Lambda^2)$. The ball argument of [E Section 4](../long-prefix/Saddle.md#4-comparing-two-targets) gives the primed center within $U^{O(1)}/K_0$ in those coordinates. The same small groups can be used. The normalized prefactors have ratio $1+o(1)$ by that section. Indeed all divisions by the smallest differences are within our price groups, and omitting the dimension factors between our groups just omits factors with relative change $1+O(U^{O(1)}/K_0)$ each. Since $wD_0\gtrsim\Lambda^{.111}e_0\to\infty$, this proves (10). $\square$
