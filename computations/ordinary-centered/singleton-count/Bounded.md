# One long direction with bounded $N/R$

Assume [the theorem hypotheses](Theorem.md) with bounded $B$. Then $N\asymp R$, $a/R=H\to\infty$, $a=O(NR)$ and $R_i\asymp1$ for $i>1$. We use the two distinct constants of [Peng, Section 7.3](https://hexagonmath.org/pdf/2612.01518v1#page=19). The small Schur label here has unrestricted length and size $o(N)$. We keep its exact log throughout. For a count near the transition we use the removed singleton to compare the two increments with relative control even at gap one.

Use $Q=Q_{1,a}$, and take as reference the **shifted** spatial solution at count radius one for $\rho=\mu-a\mathbf e_1$, with averaged spatial radii $(x,Y)$ as in [Pole](Pole.md). The slope $\rho_1\asymp\mu_1$ by $\liminf\mu_1/a>1$. Write $x=e^{-u/R}$ and pass to limits $u\to u_\infty>0$, $Y\to Y_\infty\in(0,1)^{d-1}$. Put
\[
 C_+=\prod_{\gamma\in\mathbb N^{d-1}\setminus\{0\}}
           (1-Y_\infty^\gamma)^{-1},\qquad
 C_0=\prod_i(1-(Y_\infty)_i)^{-1},\qquad
 D_q=\sum_{m=a+1}^{b} x^m,\qquad \tau=R x^a .
\]
We have $C_+>C_0$ since $d\ge2$, and $D_q\asymp\min(q,R)x^a$. For a mode using a positive exponent on some axis other than the first, call the vector of those exponents its secondary index.

## 1. Bounded $\tau$

In the notation of Pole the count at $Q(1,x,Y)$ satisfies
\[
       g=(R/u)\log R+O(R),\qquad
                   g^\circ=g+O(R).
\]
The first-axis sum gives the logarithmic term by direct summation up to $R$ and exponential tails. All other modes give $O(R)$ by the positive lower bound on secondary costs and the marked log costs $o(R)$. In particular $g-a\le O(R)$ since $\tau$ is bounded. The proofs of (2) and (3) of Pole apply unchanged. They need the long-axis separation, $N\asymp R$ here, the scaled estimates of Integral and the order bounds just proved. We do not use the last inequality of (1) there.

We sharpen the two multiplicative factors. With $\zeta=1/x$,
\[
                  \frac{Q^\circ(\zeta,x,Y)}{Q(1,x,Y)}=C_++o(1).   \tag{1}
\]
The marked change is $\exp(O(p/R))=1+o(1)$. For the pure part, removing the first singleton and replacing $z$ by $\zeta$ lowers the first exponent by one. The modes of positive first degree become all nonempty modes through degree $a-1$. The missing layer in the ratio costs $O(x^a)$ in log. The remaining modes, originally of first degree zero, give exactly $\prod_{0<|\gamma|\le a}(1-Y^\gamma/x)^{-1}\to C_+$.

The count distribution function from the local formula in Pole, at an integer cutoff $n\ge a$, is
\[
                    F(n)=\exp(-C_+ R x^n/u)+o(1),                 \tag{2}
\]
uniformly for both $Q$ and $Q^\circ$ using their own means. Here is a verification of the centering constant. In either pure product the first-axis modes have geometric ratios $x^i$, $1\le i\le L$ with $L=a$ or $a-1$. The probability that their count is at most $h\ge0$ is exactly
\[
                          \prod_{i=1}^L (1-x^{h+i}).
\]
This is the rectangular partition formula, also obtained by the recurrence splitting according to the presence of a part $L$ and then dividing by the unrestricted product. The secondary count has variance $O(R)$ and mean $(R/u)(\log C_++o(1))$. Indeed at each secondary index $\gamma\ne0$ integrate the geometric mean in the scaled first coordinate from zero to infinity, getting $-u_\infty^{-1}\log(1-Y_\infty^\gamma)$ in the limit after division by $R$. The tails in $\gamma$ are exponentially summable. The same calculation applies at $\zeta$. The marked derivative is $o(R)$.

Thus in the rectangular formula $h=n-(R/u)\log C_++o(R)$ suffices, in probability. The chance that this is negative tends to zero. The sum of $x^{h+i}$ is $(C_++o(1))R x^n/u$ and the sum of the squares tends to zero, uniformly for bounded $\tau$. This proves (2) for the independent pure counts. Their centered scaled distributions have the same continuous limit as in Pole, since the marked change of center divided by $R$ tends to zero. Uniform convergence of distribution functions to the continuous limit transfers (2) to the integrated local formula.

Write $\mathcal E$ as in (4) of Pole with the present radii. Summing the removed-singleton formula there gives
\[
 \frac{T-M_{a,a}}{\mathcal E}
     =\sum_{n=a+1}^b x^n
                  \big(C_+ \exp(-C_+ R x^n/u)+o(1)\big)
     = e^{-C_+ R x^a/u}\big(e^{C_+D_q}-1\big)+o(D_q).             \tag{3}
\]
For the first equality use (1) and (2). Uniform compact control for $n-a=O(R)$ suffices, since the estimate (2) of Pole bounds the rest by a constant times the remaining geometric tail. If $q/R$ diverges, cut at a large fixed multiple of $R$ before taking that cutoff to infinity. For the second equality put $d_n=\sum_{m=a+1}^n x^m$. Then $d_n=(R/u)(x^a-x^n)(1+O(1/R))$ and this is a Riemann sum with increments $x^n=o(1)$ on a bounded interval. Its error is $o(D_q)$ even when $D_q\to0$.

For the source, the result is
\[
       \frac{S-M_{a,a}}{\mathcal E}
         = e^{-C_+ R x^a/u}\big(e^{C_0D_q}-1\big)+o(D_q).         \tag{4}
\]
Use the sum through count $a$ of the difference at the two caps, as in Section 3 of Pole. On every compact scaled set of count and spatial phases the pure extra layers have log
\[
                e^{\mathrm i a\psi_1}\big(C_0D_q+o(D_q)\big).
\]
Indeed the terms of degree at least two in the log series cost $O(x^a D_q)$. At fixed layer $m$, factor out the first letter to the power $m$ and sum over secondary indices with radii $Y_i/x$. The sums tend uniformly to $C_0$ since $m\ge a$. Replacing $\exp(\mathrm i m\psi_1)$ by $\exp(\mathrm i a\psi_1)$ has total error $O(D_q/\sqrt N)$ on compact sets by the geometric first moment of $m-a$. The extra count phase tends to one. The marked log change is $O((p/N)D_q)=o(D_q)$ by Integral. Consequently the ratio of products minus one equals
\[
              e^{\mathrm i a\psi_1}\big(e^{C_0D_q}-1\big)+o(D_q).
\]
If $D_q\to0$ this follows by the linear term. Otherwise $R x^a$ is bounded below along a further subsequence, so $H=O(\log R)$ and $a\psi_1=o(1)$ on compact scaled sets.

The phase displayed here is essential when $H$ is large. It changes the effective slope from $\mu$ to $\rho$, at which the spatial Gaussian was computed. After division by $D_q$ the near-chart multiplier is bounded and the off-chart absolute difference estimate at the end of Pole applies because $D_q=O(1)$. Thus the integral and count sum give (4) by (2), with an $o(D_q)$ error. Equations (3) and (4) prove strict comparison, since $e^{-C_+ R x^a/u}$ is bounded below and $e^{C_+D_q}-e^{C_0D_q}\ge(C_+-C_0)D_q$.


## 2. Diverging $\tau$

Here $H=O(\log R)$ and the difference between the shifted spatial solution and the one at slope $\mu$ and count radius one is $O(H/N)$ before averaging. Fix any constant $L>0$ and use integers $a\le n\le a+L R$. With spatial slope $\mu$ and cap $a$, solve the count equation $g(\xi_n)=n$. Write $z_n=e^{-\xi_n}$ and $x_n=e^{-u_n/R}$ for the first spatial radius there. We claim, uniformly on this interval,
\[
         \xi_n R\to\infty,\qquad
         \xi_n=(C_++o(1))x^n,\qquad |u_n-u|H\to0.                 \tag{5}
\]
Indeed the mean at count radius one is $(R/u)\log R+O(R)$, also at the unshifted solution by the mixed derivative bound in Integral. Its excess over $n$ divided by $R$ tends to infinity since $\log\tau\to\infty$. Existence and $\xi_n R\to\infty$ follow as in [Count, Section 2](Count.md), using only the upper variance bound. Also $\xi_n\to0$, since every fixed positive $\xi$ gives mean $O(R)$ whereas $n/R\to\infty$.

At this solution the first-axis mean is
\[
             \frac R{u_n}\log(1/\xi_n)+o(R)
\]
by integral comparison, with discretization error $O(1/\xi_n)=o(R)$ and upper endpoint correction $O(R e^{-u_nH})$. The secondary mean is $(R/u_n)(\log C_++o(1))$ by the same summation as in Section 1. The scaled spatial solutions at $\xi_n$ and at zero have the same limits by Integral. The marked derivative adds $o(R)$. Thus $\xi_n=(C_++o(1))x_n^n\le C e^{-cH}$.

For the accuracy needed in the exponent, a mixed count-spatial derivative at $0<v\le\xi_n$ is bounded by $C R(1+\log(1/v))$. Indeed for the axis sum $j/R$ times the variance and split at $j=Rv$ and $j=R$. Off the axis the uniform positive secondary costs give $O(R)$ by geometric summation. Use the spatial inverse Hessian bound $O(1/R)$ and integrate from zero. This gives
\[
      |u_n-u|\le C(H/N+\xi_n(1+\log(1/\xi_n))).
\]
The first spatial index was never averaged. The right side times $H$ tends to zero, proving (5).

For $a\le n<a+L R$ compare $K_{n+1}$ with $M_{n,a}$ on the same contour. In [Integral, (5)](Integral.md) at count $n$, the former has an extra factor $Z_0^{-1}$ and the latter $(1-Z_0)^{-1}$ where $Z_0=z_n e^{\mathrm i\phi}$. Each divided by its real value is bounded and tends to one on compact scaled sets by $D\xi_n\to\infty$. Hence
\[
     \log\frac{M_{n+1,a}}{M_{n,a}}=(1+o(1))\xi_n
                                =(C_++o(1))x^{n+1}.                \tag{6}
\]
Here $M_{n,a}>0$ eventually. The equivalent for the increment is needed even when it is small relative to the coefficient. Uniformity follows by applying the argument along arbitrary sequences of $n$ in the interval.

We next show at the count and spatial solution for $M_{a,a}$ that
\[
                    \frac{M_{a,b}}{M_{a,a}}
                           \le\exp((C_0+o(1))D_q).                 \tag{7}
\]
Use the full quotient on the near chart, with the common normalized empty-mode factor. The pure cap multiplier is bounded in modulus by its real value. Its real log is $(C_0+o(1))D_q$ by the layer sum of Section 1, now using $x_a$. In fact
\[
       \sum_{m=a+1}^b x_a^m \sim D_q
\]
uniformly in $q$, by (5) on each interval $m\le a+L'R$ with fixed $L'$ and the geometric tail bound as $L'\to\infty$. The secondary radii have the same limits, $z_a\to1$, and the extra marked log costs $O(p D_q/N)=o(D_q)$ by Integral. If $D_q\to\infty$, the absolute symmetrized integral bound in Integral therefore gives (7), absorbing a constant in $\exp(o(D_q))$. Outside the chart use the full-torus bound and $D_q=O(R x^a)=o(N)$ against box decay.

If $D_q$ is bounded, compare the difference from $M_{a,a}$. On compact scaled sets the extra multiplier minus one is
\[
                     \exp(C_0D_q)-1+o(D_q)
\]
by the same phase calculation as in Section 1, since $a\psi_1=o(1)$ and $\phi=o(1)$. After division by $D_q$ the near-chart difference is bounded. The off-chart error is negligible even after division since $D_q\ge x^{a+1}\gtrsim 1/R$ here. Gaussian extraction with the normalized empty-mode factor proves (7) also on these subsequences.

Choose $L$ large enough that $C_+(1-e^{-u_\infty L})>C_0$. Sum (6) through $n+1=a+\min(q,\lfloor L R\rfloor)$. The sum of $x^{n+1}$ there is at least $(1-e^{-u_\infty L}+o(1))D_q$. By monotonicity in the site number, the resulting lower bound for $T/M_{a,a}$ strictly exceeds (7) eventually. This completes the bounded case for arbitrary gaps.

