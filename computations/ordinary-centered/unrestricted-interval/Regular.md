# Reducing a failure to a fine odd-width margin

Proof of [Proposition 2](Proof.md#2-reduction). Research draft pending independent review. Use D for [the growing-rank comparison](../durfee-interval/Interval.md), P for [the power-width comparison](../power-interval/Interval.md) and Q for [its quantitative supplement](../power-interval/Quantitative.md). We use individual estimates and proofs from them. Their stated comparison theorems alone do not give the precision here.

## 1. Scales and coercivity

Suppose (4) in [the main proof](Proof.md) fails at every positive odd $j$ on a sequence with $S>T$. Thus
$$
              R_{j,K}<\mathcal C_K-E_*,\qquad E_*=a\Lambda^{-60}.
                                                                                \tag{1}
$$
Use (3) there, $\Lambda=\log a$, $C=10^{13}$. Fix $\sigma=1/10$ or the fixed parameter of Section 2.1 there. In the first range of (2) there, take $\sigma_0=\sigma$. In the second range if $r\le a^{\sigma/(2C)}$ enlarge to $[0,r+d]$ and use $\sigma_0=\sigma$. Otherwise (3) gives $g\le a^{1-\sigma/(3C)}$ eventually and we take $\sigma_0=\sigma/(3C)$. Thus after this possible change we have
$$
 \begin{gathered}
    D_K(r,d)\le a^{1-\sigma_0},\qquad r=0\ \text{or}\ g\le a^{1-\sigma_0},
    \qquad K,d\le N=a^{\sigma_0/C},\\
       \delta=\sigma_0/10^4,\qquad U_*=a^{1-\delta},\qquad
                   a^\delta=N^{10^9},\qquad \Lambda=N^{o(1)}.
 \end{gathered}                                                               \tag{2}
$$
The integer $K$ and the inequalities (1) are unaffected.

Take a strictly decreasing step $(n-1,f+e)\to(n,f)$ and the simultaneous cutoff as in [D Section 2](../durfee-interval/Interval.md#2-a-simultaneous-cutoff), with $k=K$. We record the data and check the dependence on the two changes of parameters. Use $\lceil g/((r+1)R^2)\rceil$ inner decreases, as evenly as possible, with unit outer increases and only the first row changed. As usual a remaining outer increase is injective. Thus
$$
          n,f\sim a,\quad n>a,\quad f\ge a,\quad
                 e\lesssim(r+1)R^2,\quad n-a=o(a/R),\quad
                         (n-a)r\lesssim a^{1-\sigma_0}.                       \tag{3}
$$
For the last assertion use $(n-a)r\le r+g/R^2$ and, when $r>0$, $g\le a^{1-\sigma_0}$. The bound on $r$ in (3) of the main proof uses the original interval and still holds after enlargement.

Choose $h_*\in[U_*,2U_*]$ avoiding $\lambda_3,\ldots,\lambda_K$ and the smaller of each column height and its missing count among the $d$ columns below row $K$ through $n$, as in D. The distance can be at least $U_*/(4(K+d+1))$ by interval lengths. With $\tau=1/(100(K+d+1))\ge N^{-2}$ eventually, retaining the rows to the last $t\le K$ with $\lambda_t\ge h_*$ and recounting columns changes heights by at most $K=o(\tau U_*)$. Absorb the almost full columns into the base $c$ and discard the short ones. This gives $m\le d$ retained heights $h_1\ge\cdots\ge h_m$ with
$$
 \begin{gathered}
       3\le t\le K,\quad r\le c\le r+d\le a^{4/5}\Lambda^{O(1)},\qquad
       \lambda_t,\ \min(h_j,n-h_j)\ge(1+4\tau)h_* ,\\
 D=|\gamma|+|\xi|\le U_* N^2,\qquad
      \max(\gamma_1,\xi_1,\ell(\gamma),\ell(\xi))\le(1-\tau)h_* .             \tag{4}
 \end{gathered}
$$
Here $\gamma$ is the list of positive excesses over $c+m$ below row $t$ and $\xi$ the reversed deficits from $c$ through row $n$. The area estimate uses $O(a^{1-\sigma_0}+(K+d)U_*)$ as in D, and the length bounds use the first discarded and last absorbed columns or the exceptional area. The old endpoint removes the first row of length $c$ from $\xi$ when $c>0$.

Use the exact [coefficient P (10)](../power-interval/Interval.md#31-products), with $F=f-c$, scalar letters $1,x=x_2,x_3,\ldots,x_t$, count variable $z$ and column variables $y_j$. The formula uses the product
$$
     P_F=\prod_{I\subseteq[m]}\prod_{|u|\le F-|I|}
                 (1-\varepsilon_I z_I x^u)^{-\varepsilon_I},
       \qquad \varepsilon_I=(-1)^{c+|I|},\quad z_I=z\prod_{j\in I}y_j .
$$
The scalar multi-index runs over nonnegative coordinates $2,\ldots,t$. The rest is the small-diagram coefficient $B_F$ in P Section 3.1, the scalar Weyl product, the column Weyl product and $\prod_{j,v}(1+y_j/v)^{-1}$ over scalar letters $v$. Moving the contours uses the same cancellation as D Section 2, since $h_j\gg t+m$. Put $M'_2=B-c$, $M'_i=\lambda_i-c+t-i$ for $i\ge3$. This is the scalar staircase shift. At the real minimum of
$$
                      x^{-M'}z^{-n} y^{-h} P_F
$$
in logarithmic coordinates use $\beta_i=-\log x_i$, $\alpha=\beta_2$, $s=a\alpha$, $w=\log z$, $v_j=\log y_j$, and
$$
 \begin{gathered}
  I_0=\{j:v_j>0\},\quad W=(\log z_{I_0})_+,\quad X=1/\alpha,\quad U=(1+W)X,
      \quad A=\sum_I z_I,\quad Y=\prod_{i=3}^t(1-e^{-\beta_i})^{-1},\\
          b_j=\begin{cases} n-h_j & j\in I_0,\\ h_j&j\notin I_0 .\end{cases}
 \end{gathered}
$$

To justify the minimum, the estimate we need in place of D (14) for any exterior maximizing subset of size $l$ is
$$
       n-\sum b_j\le R_{c+l,K}+D
                   \le\mathcal C_t-E_*/2 .                                  \tag{5}
$$
Indeed an initial segment minimizes the sum of the distances at that cardinality, $c+l$ is positive odd, and $R_{c+l,t}(n)\le R_{c+l,K}$ by counting the extra zero rows. Use $\mathcal C_K\le\mathcal C_t+2KU_*$ by pricing the dropped axes at one. By (2), $D+2KU_*=o(E_*)$. All occupations supporting $\mathcal C_t$ fit the cap by [D Section 3](../durfee-interval/Interval.md#3-real-radii-without-a-factor-per-leading-row), since their proper prefixes below price one give a quadratic bound on the degree from $B+tq=o(a^2)$. To respect $M'$ shrink these occupations by a relative $O((c+t)/U_*)$, a fixed power saving by (2)–(4). This costs $o(E_*)$ if $\mathcal C_t\le3a$, and otherwise half that capacity exceeds $n$. This gives the strict coercivity margin in D. Its interior, uniqueness and ordering arguments apply. In particular the occupations sum to $n$, and their scalar and column moments are $M'$ and $h$.

The initial estimates of D Section 3 need only the moment and size bounds. When $W>0$,
$$
 \begin{gathered}
  a/R\lesssim U\lesssim\sqrt B=o(a),\quad
  n_* \gtrsim U(1+(1+W)/\beta_3),\quad \beta_3\gtrsim (1+W)/R,\\
         \beta_i\le W+\delta\Lambda+O(1)\quad(i\ge3),\qquad
                           \beta_3\le W+O(\log(2+\log R)).
 \end{gathered}                                                               \tag{6}
$$
Here $n_*$ is the count at $I_0$. These follow from the conditional means and the occupied box on axes two and three, as in D (15). All constants can depend on the fixed $\sigma$.

## 2. Two ranges of log fugacity

If $W\le3\log N$, the regular comparison in [D Sections 3.2–6](../durfee-interval/Interval.md#32-a-nonpositive-maximum) applies directly after (5). To clarify this use of an earlier proof, its stricter bound $K\le N^{\rho/10^5}$ serves in bounding the product in D (16) for large $W$. Here the conclusion on $W$ is already assumed in this branch. The small and large price tests after that step use $t,m\le N$, $\tau\ge N^{-2}$, the fixed-power separation $a^\delta=N^{10^9}$ and the estimates just obtained. In particular the nonpositive maximum estimate uses $tq+t^2=o(a^2)$, the small diagrams use at most $2N$ centers per list and $D\le U_*N^2$, and the averaging test uses $tR^3=o(N^2)$ and $(t+m)e^{-\delta\Lambda/4}=o(1)$. The cap comparison uses (3) and the count outside the symmetric scalar lines exactly as in D (21). The remaining Hessian bounds and alternating integral there permit $t+m\le 2N$. No relative margin or rank exponent involving $\rho$ is then used. This excludes the strictly decreasing step.

It remains to consider $W>3\log N$. The maximum is exterior. Every one-bit change is symmetric, so $|v_j|>W$ for each bit. A subset at distance $l\ge1$ from $I_0$ has fugacity at most $e^{-(l-1)W}$.

**Claim.** Under (1) we have $W<\Lambda^{65}$ eventually.

Suppose $W\ge\Lambda^{65}$ and put $\nu=\Lambda^{-61}$. For $\nu/1000\le\eta\le1$ we have
$$
                        \prod_{i\ge3}(1-e^{-\eta\beta_i})^{-1}\lesssim R .      \tag{7}
$$
Indeed $K e^{-\nu W/4000}=o(1)$ controls axes of price above $W/4$. On the other axes the number of tuples of energy at most $W/2$ is $O(R)$ since each admits $\gtrsim U$ scalar choices of occupation at least $1/2$ in $I_0$. They fit the cap as $\beta_i\ge\alpha$ and $U=o(a)$. Cut the units of a tuple in order into successive pieces as soon as the energy reaches $W/4$. Each finished piece costs at most $W/2$ and the remainder below $W/4$ has the same count bound. The sum of weights of such lists of pieces is $O(R)/(1-O(R)e^{-\eta W/4})$. This proves (7) as in D (16).

Use the trial prices $\pi_i=\beta_i/W$ without capping them. By (6) they are at most two. All positive parts fit the cap. For $f_u=W-\beta\cdot u$ the error at $I_0$ in evaluating capacity at these prices is
$$
                    \frac1W\sum_{|u|\le F-|I_0|}
                          \frac{|f_u|}{1+e^{|f_u|}}=O(\nu a).
$$
For $|f_u|\le\nu W/20$ the summand including the prefactor is at most $\nu/20$ times the occupation. At larger positive $f_u$ there are at most $2n$ sites and exponential decay applies. At $f_u<-\nu W/20$ the summand is $O(\exp(-(\nu/1000)(W+\beta\cdot u)))$. Use (7) and the scalar factor $O(1+X/\nu)$, with $\nu W\ge\Lambda^4$. On every other subset the mean price per site is $O((1+\log R)/W)=o(\nu)$. Indeed conditional on the other exponents the mean on an axis is at most $2/(e^{\beta_i}-1)$ by truncated geometric comparison, and $\sum_{i\ge3}\beta_i/(e^{\beta_i}-1)\lesssim\log\prod_{i\ge3}(1-e^{-\beta_i/2})^{-1}$ by the elementary one-variable bound. Also
$$
             n-\sum b_j=n_*+O(m^2e^{-W}(1+X)R)=n_*+o(\nu a)
$$
by summing first powers at distances at least two, since distance one cancels in this identity. Changing $M'$ back to $\lambda$ costs $O(t(c+t))=o(\nu a)$. Hence $\mathcal C_t\le n_*+O(\nu a)$, contradicting (5). This proves the claim.

## 3. Remaining case

The [large log fugacity argument](Thermal.md) below shows that the step cannot decrease when
$$
                         3\log N<W<\Lambda^{65}.                              \tag{8}
$$
It uses (2)–(6) here, together with the real moment equations. In particular the comparison in that argument is made for the same step as in this proof. This excludes the last case of (1) and proves Proposition 2. $\square$
