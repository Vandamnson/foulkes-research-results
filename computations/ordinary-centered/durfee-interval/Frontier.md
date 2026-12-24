# A single possible row count for prescribed long rows

A consequence of [the growing-rank comparison](Interval.md) combined with a finite operation on monomial weights. This draft concerns characteristic zero and awaits independent review. The unrestricted conjecture remains open.

## 1. Statement

Fix $\delta>0$ and $C>0$. Let $a$ be sufficiently large depending only on these two constants, write $\Lambda=\log a$, and take integers $2\le H\le a$, $1\le M\le H-2$ and
$$
         B\ge r_1\ge \cdots\ge r_M\ge a/\Lambda^{1/10},\qquad r_1\le a .
$$
Assume at least one of
$$
 \begin{gathered}
   H\le(1-\delta)a,\qquad r_1\le(1-\delta)a,\qquad\text{or}\\
   B\ge a^2/\Lambda^C \quad\text{and}\quad
       \left(M\le a-a/\Lambda^C\ \text{or}\ \sum_{i=1}^M(a-r_i)\le B\right).
 \end{gathered}                                                               \tag{1}
$$
For $0\le m\le M$ keep the first $m$ entries, completing to height $H$ with ones. Thus for $b\ge a$ put
$$
    \mu_m=(B,r_1,\ldots,r_m,1^{H-2-m}),\qquad
    \lambda^{(m)}=(ab-|\mu_m|,\mu_m).
$$
Use only legal partitions. Write $S_m,T_m$ for the coefficients at this label of $h_a[h_b],h_b[h_a]$, respectively.

The following test is independent of $b$. Set $d=m+1$ and $w=(B-1,r_1-1,\ldots,r_m-1)$. At index $m$ ask if there are weights on the finite box $\{0,\ldots,H-1\}^d$ satisfying
$$
      0\le x_u\le1,\qquad \sum x_u=H,\qquad
                         \sum x_u u\le w                                      \tag{2}
$$
coordinatewise. Fractional weights are allowed. Once feasible this remains feasible at all later indices by adding zero coordinates. Let $m_0$ be the first feasible index, or $+\infty$ if none is feasible.

**Theorem 1.** The following conclusions hold simultaneously at every $b\ge a$.

* At $m<m_0$ the source coefficient vanishes. So does the target.
* At $m>m_0$ one has $S_m\le T_m$.

In particular **at most one index** can admit a failure, even if we vary the gap. At that index the [finite equality and first difference formulas](Shell.md) apply whenever their price tests hold. Feasibility alone does not guarantee a positive source. For example at $a=3,b=4,H=3,B=3,r_1=2$ we have $m_0=1$ and $S_1=0$, as in [the first difference example](Shell.md#3-the-first-possible-difference). The result leaves open a range of positive excess there.

For example the list can consist of $M$ copies of $\lfloor\gamma a\rfloor$ at any fixed $0<\gamma<1$, at every height through $a$. For repeated parts the test uses only sums over total degrees as explained in [Section 4](#4-equal-rows-and-the-location-of-the-transition).

## 2. Two finite facts

Denote by $\mathcal C(w)$ the price minimum in [equation (2)](Interval.md#11-a-test-by-distinct-monomials) at a nonnegative vector of budgets $w$. It equals the largest possible mass with weights in $[0,1]$ satisfying these budgets. Indeed the price inequality bounds every such mass and [the minimizing-price argument](Interval.md#3-real-radii-without-a-factor-per-leading-row) gives a finite maximizing set of weights, by taking all the monomials below price one and fractions of the ties. This holds in every positive dimension including one.

For a prescribed integral mass $H$, the finite box in (2) is sufficient. Take a maximizing distribution if its mass is at least $H$, and keep the cheapest $H$ units of its mass at the minimizing prices. If a retained coordinate were at least $H$, the $H$ points of degrees zero through $H-1$ on its axis would have strictly smaller price and full weight. This is impossible. Thus (2) is equivalent to $\mathcal C(w)\ge H$.

If either ordinary coefficient is positive, the expansion [Shell (3)](Shell.md#2-proof) has a term of the required weight. At the minimizing prices we can take the prices in nondecreasing order by rearranging against the decreasing budgets. Each Weyl term then has nonnegative cost, as do the multiset and contraction factors. There are at least $H$ distinct exterior choices. Summing the price inequality over them shows $\mathcal C(w)\ge H$. This proves the first assertion of Theorem 1 for every $a$.

### 2.1. Increasing the mass in one additional coordinate

Suppose we have weights of mass $H$ on $d$ coordinates, supported on a finite set, with each weight at most one. Choose $0<p\le1/2$ and put
$$
                       s=(1-p)^{-1/(d+1)} .
$$
There are weights of mass $sH$ on $d+1$ coordinates, respecting all the old budgets and using at most $psH$ in the new one.

**Proof.** Independently retain each of the $u_i$ units on each old coordinate with probability $1/s$. Multiply all resulting masses by $s$, so the old totals are unchanged. Append an independent Bernoulli coordinate of mean $p$. A fixed receiving point on the old coordinates has total incoming weight before multiplication at most $s^d$. Indeed the sum over origins for a fixed destination in one dimension is
$$
      \sum_{u=v}^\infty \binom uv s^{-v}(1-1/s)^{u-v}=s
$$
by the binomial series. The largest final weight is therefore bounded by $s^{d+1}(1-p)=1$. The total and coordinate claims follow by expectation. $\square$

## 3. Excluding all later indices

Suppose there are failures with $a\to\infty$ and $m>m_0$. In particular $m\ge1$. We use $\lesssim$ with constants allowed to depend on (1). The [relative-gap comparison](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [quadratic second-row comparison](../quadratic-second/Second.md#1-result-and-outline) give $b/a\to1$ and $B=o(a^2)$.

We first show $B\gtrsim a^2/\Lambda^{C'}$ for fixed $C'=\max(C,2)$. If the last test in (1) fails, then $(H-2)r_1\le(1-\delta)a^2$. The area below row two is at most this much, so the first row has size at least $\delta a^2/2$ eventually. The [first-row theorem](../binary-minors/Minors.md#1-the-first-row) bounds the area below row two by $a^{9/5}\Lambda^5$. [Redistribution](../redistribution/Comparison.md#1-the-proposed-bound) now gives the claim.

This permits the use of [the variation theorem, Theorem 2](../thin-classes/Thin.md#1-the-comparison) at rank two with exponent $1/2$. Its parameter satisfies $Z\lesssim \Lambda^{2C'}$. Each of the $m$ parts $r_i$ differs from every subsequent one or zero through row $b$ by at least $a/(2\Lambda^{1/10})$. In the first two cases of (1) the first-row estimate already gives $m=o(a)$, since the $m$ parts alone use at least $ma/\Lambda^{1/10}$ boxes. Under the last condition, either $b-m\ge a/\Lambda^C$ directly or we can use
$$
                  ab\ge 2B+\sum_{i=1}^m r_i\ge B+ma ,
$$
giving $b-m\ge B/a$. It follows in every case that $b-2-m\gtrsim a/\Lambda^{C'}$. The linear difference term in $Z^2$ now gives
$$
      m(b-2-m)\,\frac{a}{2\Lambda^{1/10}}\lesssim a^2\Lambda^{4C'},
            \qquad m\lesssim\Lambda^{5C'+1/10}.                               \tag{3}
$$

Take $k=m+2$, $r=0$, $d=1$. Then $D_k(0,1)=0$ and $R_k^*=R_{1,k}=H$ because the remaining rows are ones and zeros. In (3)–(4) of [the main theorem](Interval.md#11-a-test-by-distinct-monomials) take $\sigma=1/10$, $\rho=\Lambda^{-1/4}$. All size conditions hold eventually by (3), and there is no gap restriction. Thus on failures
$$
                  H>(1-\rho)\mathcal C_k                                      \tag{4}
$$
for the unshifted budgets $B,r_1,\ldots,r_m$. In particular (7)–(7a) there with $U=2a$ give
$$
              (1+\Lambda^{-1/10})^m\le
                \prod_{i=1}^m(1+r_i/a)<2a^2/B ,
                \qquad m=O(\Lambda^{1/10}\log\Lambda).
$$
The estimate improves (3) before we pay for adding a coordinate.

Now (2) holds at $m-1$. In Section 2.1 use $d=m$ and $p=\Lambda^{-1/10}/2$. The fresh budget $r_m$ covers $psH$ since $s\le2$ and $H\le a$. The old budgets are smaller than the corresponding unshifted ones. Therefore
$$
          \mathcal C_k\ge s H,\qquad
          \log s\ge p/(m+1)\gtrsim\Lambda^{-1/5}/\log\Lambda .
$$
This is impossible in (4), since $-\log(1-\rho)=O(\Lambda^{-1/4})$. This proves Theorem 1. $\square$

The deficit condition on the final line of (1) matters when $M$ is close to $a$. The upper bound $r_i\le a$ by itself would not imply $ab\ge2B+ma$. The argument needs a lower bound on the number of entries outside the prefix to use the variation estimate.

## 4. Equal rows and the location of the transition

Let $m\ge1$ and suppose $r_1=\cdots=r_m=q$. For $j\ge0$ put
$$
                    g_j=\binom{m+j-1}{j}.
$$
Test (2) is exactly the following linear feasibility problem with at most $H(H+1)/2$ variables. It takes the form
$$
 \begin{gathered}
    0\le y_{i,j}\le g_j \quad(i,j\ge0,\ i+j<H),\qquad
           \sum y_{i,j}=H,\\
               \sum i y_{i,j}\le B-1,\qquad \sum j y_{i,j}\le m(q-1).          \tag{5}
 \end{gathered}
$$
Indeed one may first restrict to total degree less than $H$, using the same cheapest selection as in Section 2. A point of degree at least $H$ has a chain of $H$ strictly cheaper proper prefixes, where each step adds one unit. Group by first coordinate $i$ and total remaining degree $j$. Conversely split $y_{i,j}$ equally among the $g_j$ vectors in that group. The $m$ remaining moments agree by symmetry. The case $m=0$ reduces to $B-1\ge H(H-1)/2$.

There is also an explicit asymptotic location for the only possible failure. Use
$$
  \mathcal H(x)=(1+x)\log(1+x)-x\log x,\qquad
  D_m(\theta)=\left(\min_P\sum_{v\in\mathbb Z_{\ge0}^m} P(v)^2\right)^{-1},
$$
where $P$ is a probability distribution with each mean at most $\theta>0$. All logarithms are natural. The following estimates are uniform on compact subintervals of $0<\theta<\infty$.

**Proposition 2.** Fix $0<h\le1$ and $0<\gamma\le1$, take $H=\lfloor ha\rfloor$, $q=\lfloor\gamma a\rfloor$ and retain (1). On any failures in this family with $a\to\infty$, one has $R=a^2/B\to\infty$ and
$$
 \begin{aligned}
    D_m(q/H)&=\frac{H^2}{2B}\left(1+O(m\Lambda^{-1/4})\right),                  \tag{6}\\
    m&=\frac{\log R+\tfrac12\log\log R}{\mathcal H(\gamma/h)}+O(1).
                                                                                \tag{7}
 \end{aligned}
$$
For example if $B=\lfloor a^2/\Lambda^2\rfloor$, the numerator of (7) becomes $2\log\log a+\tfrac12\log\log\log a+O(1)$. The first feasible index is specified exactly by (5), independently of the error term in (7). These are necessary conditions on a failure. Neither feasibility nor the asymptotic location certifies a negative difference.

### 4.1. The minimizing distribution

Put $J=m\theta$. For $z>1$ define $A_i(z)=\sum_{j\ge0}g_j(z-j)_+^i$ for $i=1,2$. There is a unique $z$ for which
$$
                P_z(v)=\frac{(z-|v|)_+}{A_1(z)},\qquad
                \mathbb E_z |v|=z-A_2(z)/A_1(z)=J.                            \tag{8}
$$
The mean starts at zero at $z=1$, is continuous and strictly increasing on each subsequent interval between integers. Indeed its derivative is
$$
                     A_2(z)\sum_{j<z}g_j/A_1(z)^2-1>0
$$
by strict Cauchy–Schwarz on the support. For fixed $m$ it tends to infinity as $z\to\infty$, since the mass of each fixed initial segment tends to zero. The distribution has the required coordinate means by symmetry. For every feasible $P$,
$$
       \sum_v P(v)P_z(v)\ge (z-J)/A_1(z)=\sum_v P_z(v)^2.
$$
Cauchy–Schwarz proves that $P_z$ is minimizing and $D_m(\theta)=A_1(z)^2/A_2(z)$.

The cutoff can be evaluated without searching. Take $l=\lceil(m+2)\theta\rceil$. At $z=l+1$ the mean is $ml/(m+2)$, since the weights $l+1-|v|$ count the completions of $v$ to a weak composition of $l$ in $m+2$ coordinates. At $z=l$ the mean is $m(l-1)/(m+2)$. Hence $l<z\le l+1$ at the solution. Write $S_i=\sum_{j=0}^l j^i g_j$ for $i=0,1,2$, with $0^0=1$. Then
$$
       z=\frac{S_2-JS_1}{S_1-JS_0},\qquad
       D_m(\theta)=\frac{zS_0-S_1}{z-J}.
$$
The denominator $S_1-JS_0$ is positive since weighting by $z-j$ strictly reduces the uniform mean on these vectors. The three sums are $\binom{m+l}{l}$, $m\binom{m+l}{l-1}$ and $S_1+m(m+1)\binom{m+l}{l-2}$ by summing the binomial coefficients. Negative lower indices give zero.

For $m\to\infty$,
$$
          \log D_m(\theta)=m\mathcal H(\theta)-\tfrac12\log m+O(1).
                                                                                \tag{9}
$$
For a lower bound on $D_m$ take the uniform law on $|v|\le\lfloor J\rfloor$. Its means are at most $\theta$. For an upper bound, $\sum_v P(v)(J+1-|v|)_+\ge1$ for every feasible law, so $D_m(\theta)\le A_2(J+1)$. This last sum is $O(g_{\lfloor J\rfloor+1})$, since $g_{j-1}/g_j=j/(m+j-1)$ stays uniformly below one up to $\lfloor J\rfloor+1$ for large $m$, and the quadratic weight grows only polynomially in the distance from this last index. Stirling applied to the two binomial bounds proves (9).

We also need a relative estimate much finer than (9). For $0<\rho\le1/2$, independently retain each unit of $v$ with probability $1-\rho$. The distribution changes by a nonnegative matrix with column sums one and row sums $(1-\rho)^{-m}$ as in Section 2.1. Its squared norm increases by a factor at most $(1-\rho)^{-m}$, by weighted Cauchy–Schwarz in each output row followed by summation over outputs. Thus
$$
  (1-\rho)^m D_m(\theta)\le D_m((1-\rho)\theta)\le D_m(\theta).                \tag{10}
$$

### 4.2. Proof of Proposition 2

A bounded $m$ is excluded by [the fixed leading rank result](../power-interval/Interval.md#1-result) with lower lengths at most one. The part of Section 3 through (4) applies to failures without using $m>m_0$. We have $R\to\infty$, $R=O(\Lambda^{C'})$ and $m=O(\log R)$ by the product there since $q/a\to\gamma>0$. In particular $m\rho\to0$ for $\rho=\Lambda^{-1/4}$.

At a failure the source is positive and (2) holds. Project its weights to the last $m$ axes and divide by $H$, obtaining a probability law $P$ feasible for $\theta=q/H$. On each fiber of mass $s=HP(v)$ the least expenditure on the first axis is obtained by filling the initial segment. This costs
$$
       \frac{s^2-s+\{s\}(1-\{s\})}{2}\ge(s^2-s)/2 ,
$$
where $\{s\}$ denotes fractional part. Thus $H^2\sum P(v)^2\le2(B-1)+H$ and
$$
                       D_m(q/H)\ge H^2/(2B+H).
$$
For the reverse bound put $U=H/(1-\rho)$. By (4) we have $\mathcal C_k<U$. The contrapositive of [the squared probability estimate (7)](Interval.md#13-deducing-the-height-bounds) gives $D_m(q/U)<U^2/(2B)$. Apply (10) to obtain
$$
                 D_m(q/H)<(1-\rho)^{-m-2}H^2/(2B).
$$
This proves (6) since $H/B=O(\Lambda^{C'}/a)$. Taking logs and using (9) gives
$$
            m\mathcal H(\gamma/h)-\tfrac12\log m=\log R+O(1),
$$
as the rounding costs $O(m/a)$. First this gives $m\sim\log R/\mathcal H(\gamma/h)$ and then (7). $\square$

## 5. A logarithmic density conclusion

Fix $0<h,\gamma\le1$, take $H=\lfloor ha\rfloor$, $q=\lfloor\gamma a\rfloor$, $B=\lfloor a^2/(\log a)^2\rfloor$. Allow all $m$ from zero to $H-2$. Let $E$ consist of the integers $a\ge3$ for which some $m$ and some $b\ge a$ give a legal partition with $S_m>T_m$. Then
$$
                  \sum_{\substack{a\le X\\a\in E}}\frac1a
                       = O_{h,\gamma}((\log X)^{3/4}\log\log X).                \tag{11}
$$
In particular the comparison holds simultaneously at all these row counts and gaps on a set of logarithmic density one. This conclusion concerns the specified family only.

**Proof.** For $\gamma<1$ use the second condition of (1) with $\delta=(1-\gamma)/2$. For $\gamma=1$ use the third with $C=3$. Write $\Lambda=\log a$ and $x_m=\sqrt{2D_m(\gamma/h)}/h$. The comparison (10) removes the rounding in $q/H$ at relative cost $O(m/a)$, using the larger argument first. Thus (6) gives
$$
                  |\Lambda-x_m|\lesssim x_m^{3/4}\log x_m
$$
at all sufficiently large failures, since $m=O(\log\Lambda)$ by (7). The constants here depend on $h,\gamma$ only. The numbers $x_m$ grow at least geometrically. Indeed multiplying a minimizing distribution by an independent geometric variable of mean $\gamma/h$ shows
$$
                 D_{m+1}(\gamma/h)\ge(1+2\gamma/h)D_m(\gamma/h).
$$
An interval of length $w$ in $\log a$ contributes at most $w+1$ to the sum of $1/a$. The only relevant large centers are at most $2\log X$. Summing their interval lengths plus one by a geometric bound gives (11). $\square$

The conclusion is stated in logarithmic density. The possible exceptional intervals in the original integer variable can be very long.
