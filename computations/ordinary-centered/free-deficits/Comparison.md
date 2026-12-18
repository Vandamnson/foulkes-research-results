# Ordinary comparison with a dominant first row and a small common row

Local research draft, 15 December 2026. Fix $r\ge1,l\ge0,q\ge1$ and put $b=a+q$. Let
\[
   \lambda=(c+\alpha_1,\ldots,c+\alpha_r,c^{a-r-l},
                                  c-\beta_l,\ldots,c-\beta_1)
                                        \vdash ab ,
\]
with $0\le c=o(a)$, $\alpha,\beta$ weakly decreasing nonnegative lists, $\beta_1\le c$ when present. Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$, $\mu=(\alpha_2,\ldots,\alpha_r)$, $\gamma=(c^q,\beta)$. Empty lists have first part zero. Put
\[
       B=\prod_i(1+\mu_i/a),\qquad
       N=\prod_{p_i\in(\mu,\gamma)}(1+p_i/N),\qquad
       R_*=\max_{p_i\in(\mu,\gamma)} (1+p_i/N).                      \tag{1}
\]
Products are over indexed parts, including repetitions. The implicit equation for $N$ has a unique solution in $[1,\infty)$.

**Comparison.** Suppose $B=o(a)$ and $R_*\log(2N)=o(a)$. Then $S\le T$ eventually. A simpler sufficient pair of conditions is
\[
                B=o(a),\qquad \mu_1=o(a^2/\log^2 a).
\]
At odd $c$ only $B=o(a)$ is needed and $S=0$ eventually. At even $c\ge2$ and $N\to\infty$ under the two hypotheses, $T>0$ eventually and $S/T\to0$. There is no explicit onset. The coefficient calculations use the ordinary multiplicities and do not require injectivity of an auxiliary map.

Indeed $N=o(a)$ is equivalent to $B=o(a)$. Evaluate the decreasing product at $a$, where it equals $(1+o(1))B$. If $N\ge\delta a$ then $N\le\max(1,\delta^{-1})^{r-1+q+l}(1+o(1))B$. If $N=o(a)$, the product at $a$ is at most $N$ eventually. Also $N^2\ge\max p_i$ and $R_*\le1+\sqrt{\max p_i}$, proving sufficiency of the simpler conditions.

For comparison, [Peng, Sections 5–7](https://hexagonmath.org/pdf/2612.01518v1) treats vector partitions with ordinary positive letters in the fixed-height problem. Here one group of letters has the opposite sign in the degree bound, and the contraction factors must be retained at extraction.

## 1. A relative bound for the two cutoffs

Use [the slice formula](Slice.md) with $f\sim a$, $n\sim a$, and label lists $(\mu,\eta)$ of fixed lengths. Use $N,R_i,R_*$ from [Free](Free.md) for those two lists, allowing $\prod R_i\sim N$. If $N\to\infty$, $N=o(a)$ and $R_*\log(2N)=o(a)$, then for every fixed $K>0$
\[
       M_n((nf+|\eta|-|\mu|,\mu),\eta;f)
                =R(\mu,\eta)\big(1+o(N^{-K})\big) .               \tag{2}
\]
Here the first list is assumed to be a partition.

To see this, work along convergent subsequences as in Free. Take the radii $V_0$ there. Under the product probability law a mode $m\ne0$ has independent geometric occupancy $K_m$ with ratio $t_m=V_0^m$. For some fixed $\kappa>0$,
\[
                t_m\le e^{-\kappa v_m},\qquad v_m=\sum_i m_i/R_i .
\]
The extra radii tend to zero. The ratio of the omitted raw sum to the full raw product at the radii is bounded by the probability of either an occupied mode violating $|u|-|v|\le f$ or a total count $\sum K_m>n$.

An offending mode has $v_m\ge f/R_*$. Summing $t_m$ over those modes costs at most $C N e^{-\kappa f/(2R_*)}$ by geometric summation. For the count bound, insert $e^h$ in every mode, $0\le h\le\kappa/(2R_*)$. The derivative of the log product in $h$ is at most
\[
      \sum_{m\ne0} (e^{\kappa v_m/2}-1)^{-1}
                              \le C (N+ R_*\log(2R_*)).
\]
For $v_m\ge1$ this is exponential summation. For $v_m\le t\le1$, partition by the nonempty subset $I$ of positive indices. The count is at most
$\sum_{I\ne\varnothing} t^{|I|}\prod_{i\in I}R_i
\le C(tR_*+t^2 N)$. Sum over dyadic shells down to $1/R_*$. The derivative is therefore $o(a)$ uniformly. Exponential Markov at $h=\kappa/(2R_*)$ bounds the second loss by $\exp(-\kappa n/(4R_*))$ eventually. Both losses are smaller than every inverse power of $N$.

Finally the omitted raw series has nonnegative coefficients. The full multiplier $D$ times the normalized Weyl products is bounded by a power of $N$ on the radii, since every radius is between a fixed multiple of $1/N$ and one. The absolute error after extraction is bounded by this polynomial times the two losses times $\mathcal P(V_0)V_0^{-p}$. The lower bound [Free, (3)](Free.md) absorbs all polynomial factors. This proves (2) by the subsequence criterion.

## 2. Comparing the two labels

At $c=0$ and thus $\beta=0$, both labels reduce to the same $\mu$ on the slice. A relative estimate will not by itself prove the inequality here. If $\mu_1\le a$, the mode bound in either finite expression is immaterial by Pieri. Change the source degree to $a$ and multiply by the pure first-letter generator $q$ times as in [Algebra](../harmonic-products/Algebra.md). The intermediate leading exponent $a^2-|\mu|$ is large enough at fixed length. For general $\mu$ at $c=0$ we invoke [Xuyang Peng, Theorem 1.1](https://hexagonmath.org/pdf/2612.01518v1#page=1), since the shape then has at most $r$ rows. This is the only use here of that theorem. The positive common row case has growing height.

At odd $c$ the [mixed identity](../mixed-center/Mixed.md) uses exterior powers. A nonzero source gives $a$ distinct modes including possibly the zero pair. Give the coordinates outside the leading positive position prices $1/(1+\mu_i/a)$ for the other positives and one for the deficits. The total is at most $(r+l)a$ for large $a$. At least half the modes have price at most $2(r+l)$, and there are only $O(B)$ choices at such a price. The leading exponent is recovered by the site degree. This is impossible under $B=o(a)$.

At even $c\ge2$ use the source and target of [Slice, Section 3](Slice.md). If $N$ stays bounded, the exponents outside the distinguished letter are bounded. Both finite expressions equal their unrestricted values by [Slice, (2)](Slice.md), and the even-row inequality there gives the result. Now assume $N\to\infty$. Equation (2) applies to the target. We have $S\le R(\mu,\beta)$.

Pass to a subsequence with $c/N$ converging in the extended sense. If $c/N\to0$, then $\prod_i(1+\mu_i/N)\sim N$, and (2) applies also to the source. By [Free, (4)](Free.md),
\[
  \frac{T}{S}=(NA)^{qc}
       \frac{f^\gamma/|\gamma|!}{f^\beta/|\beta|!}\exp(o(1+c)).     \tag{3}
\]
Both coefficients are positive eventually. The number $A>0$ is defined by the positive-only limiting equations in Free. When $c$ stays bounded one may fix it and $\beta$ on a subsequence, and the ratio diverges. For $c\to\infty$ the log hook quotient is $-q\log(c!)+O(\log(1+c))$ by the fixed number of parts, giving $qc(1+\log(NA/c))+o(c)$ in logarithm. This also diverges.

If $\lim c/N>0$, all $q$ new indices are main in Free. Evaluate the source raw product at **the target radii**, omitting the new coordinates. This bounds $S$ after multiplication by inverse powers for the old exponents, since a highest multiplicity is at most its weight multiplicity and the unrestricted raw modes contain all admissible source modes. The log product is smaller than the full one by at least $\delta N$ for some fixed $\delta>0$. Indeed in the integer box of [Free, Section 2](Free.md) require a specified new exponent positive. This leaves order $N$ modes, each of radius bounded below. The inverse powers for the new exponents in the target can only increase its lower bound. Use (2) and [Free, (3)](Free.md) to get $S/T\le e^{-\delta N/2}$ eventually. This completes the comparison at positive $c$.

## 3. Removing the logarithmic hypothesis when the new rows are large

If $c$ is positive even, $B=o(a)$, $N\to\infty$ and $\liminf c/N>0$, we can dispense with $R_*\log(2N)=o(a)$. In this case $\limsup N^{-1}\log(S/T)<0$ with $\log 0=-\infty$. We prove it with a smaller target site count, without an estimate for the probability of overflowing the actual count.

Pass to the limiting scales of [Free](Free.md). For the target consider a fixed fugacity $0<z_0<1$. Use $\Psi_{z_0}$ in place of $\Psi$, replacing $e^{w\cdot t}$ by $z_0 e^{w\cdot t}$ under the logarithm. Write $\zeta_i=1-h_i$ for the main slopes and $w(z_0)$ for the solution of $\nabla_w\Psi_{z_0}=\zeta$. The proof of existence is unchanged. As $z_0\uparrow1$ these solutions converge to $w(1)$ by the nonsingular Hessian and local convergence with spatial derivatives. The latter follows from the same logarithmic bound on the complex neighborhood as in Free.

Include the empty mode and require the mode bound $|u|-|v|\le d=a-c$ in the raw product with site variable $z_0$. At these fixed fugacities the normalized log product converges to $\Psi_{z_0}$ with derivatives including log site derivatives. Indeed $R_*\le N=o(a)$, so omitted modes have scaled length tending to infinity and the normalised tail tends to zero. The empty mode adds $O(1)$ to the unnormalized logarithm. Let
\[
       \tau=\partial_{\log z_0}\Psi_{z_0}(w(z_0)),\qquad
       n_0=\lfloor N\tau\rfloor,\qquad L_0=n_0d+|\gamma|-|\mu|.
\]
Then $0<\tau<\infty$ and $n_0=o(a)$. Since all entries of $(\mu,\gamma)$ are at most $N^2=o(aN)$, $L_0>\mu_1$ eventually. By the harmonic multiplication lemma in [Algebra](../harmonic-products/Algebra.md), multiplication by the pure first-letter generator to power $b-n_0$ is injective into the required target. Thus $T\ge M_{n_0}((L_0,\mu),\gamma;d)$.

Extract exactly $n_0$ sites with the extra log variable $\log z_0$ and all spatial variables as in Free. The extended Hessian is strictly positive since $(1,t)$ spans by affine independence of the support. The exterior box used in Free lies inside the cap and one includes also its zero corner. A phase identically zero modulo $2\pi$ now forces the independent site angle to vanish along with every spatial angle. The geometric sum estimate still applies when any spatial angle is large. At bounded scaled angles use the compactness argument including the site phase. Thus the argument of Free applies with the additional integration dimension and gives
\[
 \liminf N^{-1}\log T\ \ge\
         \Psi_{z_0}(w(z_0))-w(z_0)\cdot\zeta-\tau\log z_0 .
\]
The last term is nonnegative. Let $z_0\uparrow1$. The resulting lower bound is $\Psi(w(1))-w(1)\cdot\zeta$. As in Section 2, the old source alone has a strictly smaller upper bound at the unrestricted target radii by the missing box of new modes. This proves the claim.

## 4. A binary test

At $c=2,q=1,r=2,l=0$ put $\mu=(m)$ and $\alpha_1=a(a-1)-m\ge m$. Here $N\sim\sqrt m$ as $m\to\infty$, and the positive-only pressure at $w<0$ is $\pi^2/(6(-w))$ by the log series. The slope is one, so $A=\sqrt6/\pi$. Formula (3) gives
\[
                   T/S\sim 3m/\pi^2
\]
for $m=o(a^2/\log^2 a)$ tending to infinity.

For an exact check use $P(t)=\prod_{i\ge1}(1-t^i)^{-1}$ and $G_{n,d}(t)$ the Gaussian binomial for an $n$ by $d$ rectangle. The two free series in $t$, for the source and target respectively, are
\[
         (1-t)P(t),\qquad P(t)\left(1+\frac{t^4}{1-t^2}\right).
\]
Indeed the free $Y$-degree two is supplied either by a single mode or two degree-one modes with first exponents at least two. Put $H_j=1+\cdots+t^j$. The exact finite series for extraction at $t^m$ are
\[
 (1-t)G_{a,a-1},\quad
 (1-t)\left(G_{b-2,d}\,\frac{H_{d+1}^2+H_{d+1}(t^2)}2
                  +t G_{b,d}-t G_{b-1,d}H_d\right),\qquad d=a-2.
\]
In fact $n$ binary modes of width $d$ have character $G_{n,d}$ after setting the distinguished letter to one. Extract $Y^2$ using $(1-Y)(1-tY)$ and simplify via $H_{d+2}-(1+t)H_{d+1}=-tH_d$.

The [tests](ratios.txt) use $m=3a$ and $m=\lfloor(2a/\log a)^2\rfloor$. The latter is outside the relative truncation result of Section 1. At $a=384$ both finite coefficients are below one percent of the respective free values. Comparing the two free expressions separately to the finite values at that scale would require a different argument.

