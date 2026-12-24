# Real radii with many column subsets

Supporting argument for [the growing interval draft](Interval.md#3-the-products-and-the-real-point). Use its notation and hypotheses (3)–(7), throughout an arbitrary sequence of selected steps. This proof awaits independent review.

## 1. A real minimum

Use $\phi_{I'}=w+\sum_{j\in I'}v_j$, $P_0=\max\phi_{I'}$, $W=\max(P_0,0)$ and $I_0=\{j:v_j>0\}$. Thus $P_0=\phi_{I_0}$. When $P_0>0$ the maximizing subset is exterior and every $|v_j|\ge P_0$, since flipping one bit gives a symmetric subset. Write
$$
         \xi_j=\begin{cases}n-h_j,&j\in I_0,\\ h_j,&j\notin I_0.\end{cases}
$$
The log of the objective [in (9)](Interval.md#31-coordinates) is
$$
  \mathcal F=\sum_{i=2}^t M_i'\beta_i - nP_0+\sum_{j=1}^m \xi_j |v_j|+\log P_F .
                                                                            \tag{1}
$$
Minimize for $\beta_i\ge0$ with $\phi_{I'}<0$ at all symmetric subsets. We first prove coercivity.

For $P_0\le0$ every term is nonnegative and the linear terms control the coordinates. For a maximizing exterior subset put $l=|I_0|$, $j=c+l$ odd. The initial segment of size $l$ minimizes the sum of the $\xi$ at this cardinality. Counting the columns in this segment gives
$$
 n-\sum\xi_i\ \le\ R_j(n)+D-tl\ \le\ (1-\eta)\mathcal C_t+D .                \tag{2}
$$
Indeed an initial column costs $n-t-h_i$ in the distance and contributes $n-h_i$ here, and a later one costs $h_i$ in both. The small diagrams supply the rest of the distance. The minimum $\mathcal C_t$ is at least $\sqrt{2B}$, by integrating the positive part on axis two, so $D=o(\mathcal C_t)$ by (3),(6).

For any positive prices $\pi_i$, if the sites with $1-\pi\cdot v>0$ all lie in the maximizing cap, then
$$
  \sum_i M_i'\pi_i+\sum_{|v|\le F-l}(1-\pi\cdot v)_+
                              \ge(1-o(1))\mathcal C_t                         \tag{3}
$$
by $M_i'\sim\lambda_i$ uniformly. If some such site is outside, then some $\pi_i<1/(F-l)$. A truncation argument proves the same bound. Replace each smaller price by $1/(F-l)$. The cost of the change in the linear term is at most
$$
       \sum M_i'/(F-l)\lesssim B/a=o(\sqrt B).
$$
The original sum on the cap dominates the full sum at the modified prices. Thus (3) holds also in this case, including zero prices by the same argument. For $P_0>0$ take $\pi_i=\beta_i/P_0$. The log of the maximizing product is at least the sum of the positive parts of $P_0-\sum\beta_i v_i$. Use a fraction $1-\eta/4$ of the scalar terms and this log in (3), retaining a fraction $\eta/4$ of the linear scalar terms. Together with (2) this bounds (1) below by
$$
            (\eta/4)\sum M_i'\beta_i+(\eta/4)P_0\mathcal C_t+
                                \sum \xi_i(|v_i|-P_0) .
$$
This gives coercivity also for $P_0>0$. The log diverges at the symmetric poles since all caps contain zero. Hence there is a minimizer.

The log Hessian is strictly positive definite by the site vectors for the empty set, singleton sets and the first unit on each scalar axis. The product is symmetric in the scalar letters and in the column variables separately, so we can order $\beta_i$ increasingly and $v_j$ decreasingly by the target orders. To exclude a zero scalar price use the $w$ equation, which gives total expected occupancy $n$. Each scalar sum of exponents in expectation is at most $M_i'$ by the one-sided derivative. If $\beta_i=0$, conditional on the exponents in the other letters and on the subset, all choices of that exponent have equal mean occupancy. Summing the mean exponents gives at least $(n(F-m)-\sum_{j\ne i}M_j')/2\sim a^2/2$, impossible. Thus all scalar equations hold with equality.

## 2. Occupation and scale bounds

The mean at a site of log weight $f$ is $e^f/(1-\epsilon_{I'} e^f)$. Use $n_{I'}$ for the sum over this subset. We have total scalar budgets $M_i'$, total count $n$ and column sums $h_j$. In particular
$$
            n-\sum \xi_j=\sum_{I'}(1-|I'\triangle I_0|) n_{I'}.                \tag{4}
$$

We record two elementary bounds for a single axis conditional on the remaining exponents and the subset. Regard the occupancies at the successive exponents as masses. For a symmetric site with successive monomial weights of ratio $e^{-\beta}$, the conditional mean exponent is at most $1/(e^\beta-1)$, since the factor multiplying these weights is decreasing. For an exterior site the same bound up to a factor two holds if its log weight at exponent zero is nonpositive. Otherwise its masses up to the last nonnegative log weight have exponent at most $W/\beta$. In the remaining interval compare to geometric weights starting with its first entry, within a factor two. In either case the mean is at most $C(1+W)/\beta$, using also the bound $C e^{W-\beta}$ if $\beta\ge W+1$. For the latter bound, when the initial log weight is positive, divide the exponentially bounded tail moment by the mass at zero, at least $1/2$. These bounds hold with the cap. They also give a mean of at most $C(1+(1+W)/\beta)$ after conditioning on a positive exponent, by translating by one.

Consequently
$$
       \alpha\lesssim (1+W)R/a,\qquad
       e^{\beta_i}\lesssim e^W a/h_* \quad(i\ge3),\qquad
                U=(1+W)/\alpha\gtrsim a/R.                                   \tag{5}
$$

### 2.1. A positive maximum

Suppose $P_0>0$. For the maximizing exterior subset, the scalar axis two by itself supplies at least a constant times $\min(U,a)^2$ to $B$ for large $a$. Use exponents up to a small constant times $\min(U,a)$, with log weight at least $-1$. Hence $U\lesssim\sqrt B=o(a)$. Put $V_i=(1+W)/\beta_i$ for $i\ge3$. We have $V_i\le U$ and therefore
$$
 n_{I_0}\gtrsim U\prod_{i\ge3}(1+V_i),\qquad \max_{i\ge3} V_i\lesssim R.       \tag{6}
$$
Indeed a box of small fixed fractions of these lengths fits the cap, with the same lower bound on log weight. The upper bound follows from $n\sim a$ and (5).

We claim $W=O(1+\sqrt m)$. Otherwise take a subsequence with $W/(1+\sqrt m)\to\infty$. Write $n_*=n_{I_0}$ and take prices $\pi_i=\beta_i/W$. All positive parts lie inside the maximizing cap. With $f=W-\sum_i\beta_i v_i$ at its sites and $a_v=e^f/(1+e^f)$, the difference
$$
      \pi\cdot\sum_v v a_v +\sum_v(1-\pi\cdot v)_+-n_*
            =\frac1W\sum_v\frac{|f|}{1+e^{|f|}}=o(n_*)                        \tag{7}
$$
follows by summing strips. In $|f|\le l+1$ the first axis has at most $C(l+1)/\alpha$ choices for fixed other coordinates, when $\alpha\le1$. To include every $\alpha$ we use $C(1+(l+1)/\alpha)$. Each other axis has $O((l+1)(1+V_i))$ choices. Thus the general error in (7) is $O(n_*(1/W^2+1/(UW)))=o(n_*)$, sufficient below.

For every other subset the fugacity is at most $e^{-(s'-1)W}$ at distance $s'$ from $I_0$. The sum of these fugacities is at most $m+o(1)$, and the sum at distance at least two, even weighted by $s'$, is $o(1)$ by the binomial expansion. Their contribution to the price of the scalar totals is $o(n_*)$. We detail the estimate allowing large $\alpha$. For a subset of fugacity $u\le1$, the total cost of its occupied sites in units of $\pi$ is at most
$$
            \frac{C u}{W}\,(1+1/\alpha)\prod_{i\ge3}(1+1/\beta_i).           \tag{8}
$$
For the symmetric case expand the mean over powers $l\ge1$. On a differentiated axis use $\sum_{v\ge1}\beta v e^{-l\beta v}\lesssim 1/(l^2\beta)$ and on every other axis use $1+1/(l\beta_i)$. This proves (8), and the exterior mean is smaller. Relative to (6) the resulting cost is $O((m+1)(1/W^2+1/(UW)))=o(1)$. At distance at least two even the undifferentiated count has the geometric product bound times $2u$, since $u\le e^{-W}$. Thus (4) is $n_*(1+o(1))$.

Finally the change from $M_i'$ to $\lambda_i$ in the price is $o(n_*)$, since (5) gives $\beta_i=O(W+H)$, $c\le r+d$ and $n_*\gtrsim a/R$. Evaluating the objective defining $\mathcal C_t$ at $\pi$ now gives $\mathcal C_t\le(1+o(1))n_*$. This contradicts (2). Hence $W=O(1+\sqrt m)$ and in particular $\alpha=o(1)$.

### 2.2. A nonpositive maximum

Suppose $P_0\le0$. Let $X_0=\min(a,1/\alpha)$, $Y_i^0=\min(a,(1-e^{-\beta_i})^{-1})$ for $i\ge3$ and $K_0=A X_0\prod_{i\ge3}Y_i^0$ with $A=\sum z_{I'}$. We have $n\gtrsim K_0$ and $B\gtrsim K_0 X_0$ by the first power of each monomial weight, with a factor $1/2$ for the exterior terms. Use a box with each exponent at most $a/(3k)$ and the finite geometric sums there. When $e^{P_0}<1/2$ we also have $n\lesssim K_0$, since the mean never exceeds twice the monomial weight and the sums on each axis are bounded above by constant multiples of the indicated lengths. Thus $X_0\lesssim B/a$ in this case. Otherwise $A\ge1/2$ and $X_0\lesssim\sqrt B$. In either case $X_0=1/\alpha=o(a)$ and $Y_i^0=Y_i=(1-e^{-\beta_i})^{-1}$ since $\beta_i\ge\alpha$.

With $X=1/\alpha$, $K=A X\prod_{i\ge3}Y_i$ we get
$$
                  B\asymp K X,\qquad q\asymp K(Y_3-1).
$$
The lower bounds follow from the first powers as above, including exponent one on axis three when $Y_3$ is bounded. For the upper bounds use the geometric expansion from (8), now for each raw moment. For axis three at $\beta_3\ge1$ the differentiated sum without the price is $O(e^{-l\beta_3})$ at power $l$. At $\beta_3<1$ it is $O(Y_3(Y_3-1)/l^2)$. Consequently
$$
              K\gtrsim\min(a,(Bq)^{1/3}),\qquad Y_3\lesssim R^C .
$$
Indeed when $A\ge1/2$, $K\gtrsim XY_3$ and hence $K^3\gtrsim Bq$. For the other case use $K\asymp n$. The upper bound on $Y_3$ follows from (3) in the main paper.

### 2.3. Uniform consequences

Throughout put $X=1/\alpha$ and $Y_i=(1-e^{-\beta_i})^{-1}$ for $i\ge3$. In both cases we have
$$
     R^{-C}\lesssim A\lesssim e^W(1+W)R,\qquad
     Y_i\lesssim R^C,\qquad
     e^{|v_j|}\le (a/h_*)\exp(W+o(H)).                                       \tag{9}
$$
For the first upper bound sum the means at exponents zero except on axis two. Each mean dominates its first weight times $1/(1+e^W)$. Use $n\sim a$, (5) and $X=o(a)$. The lower bound for $A$ follows from the small-fugacity count argument when $e^{P_0}<1/2$. The bound on $Y_i$ follows in the positive case from (6). For the column estimate, when $|v_j|>W+1$ each subset on the side opposite to the maximizing choice has fugacity at most $e^{-1}$. These subsets have total fugacity $A/(1+e^{|v_j|})$. Thus
$$
             h_*/2\le \xi_j\lesssim A e^{-|v_j|} X\prod_{i\ge3}Y_i.
$$
This proves (9), using $\log(1+W)+\log R=O(\log\Lambda)=o(H)$. Notice that $\beta_3\gtrsim R^{-C}$ and $\alpha=o(\beta_3)$. Also $A\ge R^{-C}e^W$ up to a constant since the maximum occurs if $W>0$. The sum of all fugacities at most one is $O(a/X)=O((1+W)R)$ by counting on axis two.

### 2.4. The third price

In fact $\beta_3=O(\log\Lambda)$, even if $W$ is larger. Suppose to the contrary that $\beta_3/\log\Lambda\to\infty$ along a subsequence. By the conditional bound before (5), $q\gtrsim a/M$ forces $\beta_3\le W+\log(CM)$, so also $W/\log\Lambda\to\infty$. Use the maximizing exterior subset, again writing $n_*=n_{I_0}$. Formula (7) still has error $o(n_*)$, since its estimate only needs $W\to\infty$. The subsets at distance at least two have negligible count even with the distance multiplier, by the same binomial bound as before since $m\le\Lambda$. Thus $n-\sum\xi_j=n_*+o(n_*)$.

For all subsets other than the maximizer the conditional mean on each axis is at most $C/\beta_i$ because their fugacities are at most one. Their total price at $\pi=\beta/W$ is therefore $O(a/W)$. The change of budgets from $M'$ to the actual parts is $o(n_*)$ as after (8). This proves
$$
                  \mathcal C_t\le (1+o(1))n_*+O(a/W).
$$
Together with (2) and $D=o(n_*)$ this forces $n_*\lesssim a/W$. The third scalar budget from this subset is then at most $C n_*(1+W)/\beta_3$, and from the others at most $C a/\beta_3$. Thus $q\lesssim a/\beta_3$, contradicting $q\gtrsim a/M$ since $M=O(\log\Lambda)$. This proves the price bound.

## 3. Leaving out the one-variable symmetric factors

Keep the mean count $N_T$ from [Section 3.1](Interval.md#31-coordinates). Every site using the third letter is included. If $P_0\le0$, the first-power lower bound on these sites gives
$$
             N_T\gtrsim K(1-1/Y_3)\asymp\min(K,q).
$$
Together with $K\gtrsim\min(a,(Bq)^{1/3})$ and (3) of the main paper this implies $N_T\gtrsim a/(RM)^{1/3}$. Since $\alpha\asymp K/B$, we get $\alpha N_T\gtrsim R^{1/3}/M^{2/3}$.

For $P_0>0$, the whole maximizing subset is retained. Thus (6) gives $N_T\gtrsim U(1+V_3)\gtrsim a/R$. If $V_3\ge R^{1/10}$ this gives $\alpha N_T\gtrsim(1+W)R^{1/10}$. Otherwise the positive-exponent conditional mean bound on axis three gives $q\lesssim (1+V_3) N_T$. Hence
$$
               \alpha N_T\gtrsim (1+W)\,\frac{\sqrt R}{M(1+R^{1/10})}
                          \gtrsim (1+W) R^{1/10}.
$$
This proves all of [the estimates (10)](Interval.md#31-coordinates). The nonpositive case includes $P_0=0$ whenever the maximum is exterior. $\square$
