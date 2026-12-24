# An absolute error in the odd-width capacity test

Research draft, 24 December 2026. This note strengthens the reduction in [the growing-rank draft](../durfee-interval/Interval.md), abbreviated D. It depends on the regular comparison there and awaits independent review. All comparisons are ordinary and in characteristic zero.

## 1. The reduction

Take the data of [D Section 1.1](../durfee-interval/Interval.md#11-a-test-by-distinct-monomials) at $k=K$. Thus $\lambda\vdash ab$, $b\ge a$, $B=\lambda_2$, $q=\lambda_3$, $\Lambda=\log a$, $C=10^{13}$, and
$$
 \begin{aligned}
 D_K(r,d)&=\sum_{i=K+1}^a ((r-\lambda_i)_++(\lambda_i-r-d)_+),\\
 R_{j,K}&=a-\sum_{i=K+1}^a|\lambda_i-j|,\qquad
 \mathcal C_K=\min_{p_i>0}\left(\sum_{i=2}^K p_i\lambda_i+
              \sum_{u\in\mathbb Z_{\ge0}^{K-1}}(1-p\cdot u)_+\right).
 \end{aligned}
$$
Here rows are padded with zeros and $j$ ranges over the positive odd integers. Assume $D_K(r,d)\le a^{9/10}$ with nonnegative integral $r,d$ and either
$$
 \begin{array}{ll}
      3\le K\le a^{1/(4\cdot10^{19})},& r=0,\quad d\le a^{1/(10 C)},\\
      3\le K\le a^{1/(10^{34})},& d\le a^{1/(30 C^2)} .
 \end{array}                                                                  \tag{1}
$$

**Proposition 1.** On any sequence of failures $[s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a]$ with $a\to\infty$ under these hypotheses, write $g=b-a$, $R=a^2/B$. Then
$$
 \begin{gathered}
 g=o(a),\quad \lambda_1\sim a^2,\quad R\to\infty,\quad R\lesssim\Lambda^2,\quad
 a/(1+\log R)\lesssim q\lesssim aR^2,\quad r\lesssim a^{4/5}\Lambda^5,\\
  \text{there is an odd }j\ge1,\quad j=O(a^{81/100}),\qquad
             \boxed{\mathcal C_K-R_{j,K}\le a/\Lambda^{99/100}}.             \tag{2}
 \end{gathered}
$$
Constants implicit in $\lesssim$ are fixed. Only the last inequality requires a change to D. The estimate will be used [after removing small coordinates](Proof.md#2-removing-a-tail-of-small-squares), when the mass remaining can be substantially smaller than $a$.

## 2. Where the margin is used

The first line of (2) and $gr\lesssim a(1+\Lambda^8)$ follow from [D (6)](../durfee-interval/Interval.md#12-inputs-and-deductions), using $\sigma=1/10,\rho=1/4$ for the size tests. In the second case of (1) extend a positive starting length $r\le a^{1/(20 C)}$ down to zero, using $[0,r+d]$. Otherwise for larger $r$ take $\sigma=1/(30C)$, since $g\le a^{1-\sigma}$ eventually. In all cases we now have the size hypotheses of D (4) with fixed $\rho=1/4$, and $K\le N^{1/10^5}$ with $N=a^{\sigma/C}$ in this note only. A positive $R_{j,K}$ forces $j\le r+d+(a+a^{9/10})/(a-K)=O(a^{81/100})$ from the original interval.

Suppose $\mathcal C_K-R_{j,K}>a\Lambda^{-99/100}$ at every odd $j$. Use the decreasing step and simultaneous cutoff of [D Section 2](../durfee-interval/Interval.md#2-a-simultaneous-cutoff), including the notation $n,f,e,t,c,m,h_i,U_*,D$ there. Those choices use the size and distance bounds alone. At an exterior maximizing subset of size $l$ use the column distances $b_i$ of D, so $j=c+l$ is odd. D (12) and the initial segment estimate in D (14) now give
$$
     n-\sum b_i\le R_{j,K}+D\le \mathcal C_t-\tfrac12 a\Lambda^{-99/100},       \tag{3}
$$
since $D+2KU_*\le U_*(N^2+2K)$, with $U_*=a^{1-\sigma/10^4}$. Here $R_{j,K}$ uses row $a$ as its last index regardless of the step.

The coercivity argument of [D Section 3](../durfee-interval/Interval.md#3-real-radii-without-a-factor-per-leading-row) still works. All supporting weights for $\mathcal C_t$ fit the cap by the proper-prefix argument there. In the adjusted budgets $M'_i$ the relative error is at most $O((c+t)/U_*)$, which decays as a fixed power of $a$. If $\mathcal C_t\le 3a$, shrinking the weights by this relative error costs $o(a\Lambda^{-99/100})$. Otherwise half the original capacity already exceeds $n\sim a$. Thus the required coercivity is strict. The other interior and ordering arguments in D are unchanged.

The remaining use of the margin in D is to bound the maximum log fugacity $W$ in Lemma 3. We give the new argument next. Once that bound is obtained, D Sections 3.2–6 only need the size estimates (9)–(11), the finite character formula and Lemma 3 there. In particular the angular and sign estimates impose no further margin on $R_{j,K}$.

## 3. Capping a price at one

Use the notation from D for the real stationary point. Thus the scalar prices in log coordinates are $\beta_i\ge\beta_2=\alpha>0$, $X=1/\alpha$, $U=(1+W)X$, and $W$ is the nonnegative part of the largest log fugacity. Suppose $W\ge3\log N$. The maximizing subset $I_0$ is exterior. Every symmetric subset has fugacity less than one, and flipping any one bit of $I_0$ decreases log fugacity by at least $W$. At $I_0$ write $n_*$ for the total occupation and
$$
      f_u=W-\beta\cdot u,\qquad a_u=(1+e^{-f_u})^{-1}.
$$
The one-axis and two-axis estimates preceding and including [D (15)](../durfee-interval/Interval.md#31-a-positive-maximum) still give $a/R\lesssim U\lesssim\sqrt B=o(a)$ and $n_*\gtrsim U$.

Use the trial prices
$$
                         p_i=\min(1,\beta_i/W).
$$
Call an axis active if $\beta_i<W$. Axis two is active. No positive slack $(1-p\cdot u)_+$ can involve an inactive axis, and all positive slacks fit the maximizing cap by $W/\alpha=o(a)$.

Set $\nu=\Lambda^{-199/200}$. We first show
$$
 \begin{aligned}
  \prod_{\substack{i\ge3\\\beta_i<W}}(1-e^{-\eta\beta_i})^{-1}
       &\lesssim R &&(\nu/1000\le\eta\le1),\\
  \prod_{i\ge3}(1-e^{-\eta\beta_i})^{-1}
       &\lesssim R &&(1/2\le\eta\le1).
 \end{aligned}                                                               \tag{4}
$$
Indeed the number of active axes after axis two is $O((1+W)R)$. On each such axis use one unit and $0\le u_2\le X$ with no other units. Each site has occupancy at least $1/(1+e)$, writing $e$ here for the base of the natural logarithm. These disjoint lines use at most $n$ sites in expectation. Thus active axes of cost above $W/4$ contribute $1+o(1)$ to the first product as $(1+W)R e^{-\nu W/4000}=o(1)$ uniformly for $W\ge3\log N$. Inactive axes cost at least $W$ and $K e^{-W/2}=o(1)$ for the second product.

On the axes of cost at most $W/4$ the proof of D (16) applies. The number $J$ of later tuples of energy at most $W/2$ is $O(R)$ since each admits $\gtrsim U$ scalar choices with occupancy at least $1/2$. Cut an ordered tuple of units into pieces as soon as the energy reaches $W/4$. Completed pieces have energy at most $W/2$, and the remainder has energy below $W/4$. The product is at most $J/(1-J e^{-\eta W/4})$. This proves (4).

### 3.1. The maximizing subset

On the active axes alone,
$$
   \sum_{u\ {\rm active}}\big((1-p\cdot u)_++(p\cdot u-1)a_u\big)
      =\frac1W\sum_{u\ {\rm active}}\frac{|f_u|}{1+e^{|f_u|}}
      =O(\nu a),                                                              \tag{5}
$$
where the sums are within the cap. For $|f_u|\le\nu W/20$ bound the summand by $\nu a_u/20$. For $f_u>\nu W/20$ the occupation is at least $1/2$ and the exponential loss gives $o(\nu a)$ in total. For $f_u<-\nu W/20$ the summand is $O(\exp(-(\nu/1000)(W+\beta\cdot u)))$. Sum by (4) and the first-axis bound $O(1+X/\nu)$. This costs $o(\nu a)$ since $W\gtrsim \Lambda$ and $X\lesssim a$.

Fix a nonempty tuple on the inactive axes, writing $h$ for its number of units. The remaining log fugacity is nonpositive. The conditional mean price of all active exponents is $O((1+\log R)/W)$. In fact on each axis the exponent mean is at most $2/(e^{\beta_i}-1)$ by geometric comparison, also for a truncated line. Sum after multiplying by $\beta_i/W$, using $\alpha/(e^\alpha-1)\le1$ and
$$
       \sum_{i\ge3}\frac{\beta_i}{e^{\beta_i}-1}
          \lesssim \sum_{i\ge3}-\log(1-e^{-\beta_i/2})
          =O(1+\log R)
$$
from (4). The cap on $p_i$ leaves an extra charge of exactly $h-1$ per site. The total of these extra charges for $h\ge2$ is at most
$$
      O((1+X)R)\sum_{h\ge2}(h-1)K^h e^{-(h-1)W}=o(\nu a).
$$
Here we bounded the occupations by first powers. We have therefore proved (5) for the whole subset, because $(1+\log R)/W=o(\nu)$. The inactive axes could be very numerous. Retaining their full prices would not give this argument.

### 3.2. All other subsets

The same conditional bound for the total price, with all axes included, holds at every other subset. Their fugacities are at most one. For a symmetric subset the ratio of the occupation weights on an axis to its geometric progression decreases, and for exterior choices that ratio varies by at most two. Thus the total price of all those occupations is $o(\nu a)$. The sum of their counts weighted by the distance from $I_0$, restricted to distances $l\ge2$, is
$$
          O((1+X)R)\sum_{l\ge2}l m^l e^{-(l-1)W}=o(\nu a),
$$
since $m\le N$ and $W\ge3\log N$. The distance-one terms disappear from $n-\sum b_i$, giving
$$
               n-\sum b_i=n_*+o(\nu a).
$$
Changing from $M'_i$ to the original budgets costs $O(t(c+t))=o(\nu a)$ at the capped prices. By (5) and the moment constraints we conclude
$$
         \mathcal C_t\le\sum p_i\lambda_i+\mathcal L(p)
                           \le n_*+O(\nu a)=n-\sum b_i+O(\nu a).
$$
This contradicts (3), proving $W<3\log N$. The remaining estimates of D Lemma 3 and the regular comparison apply as in Section 2 above. This proves Proposition 1. $\square$
