# All two-column tails separated from the corner

Research draft, 13 December 2026. Independent mathematical review pending. Use [Proportional.md](Proportional.md), abbreviated P, for the notation, coefficient formulas and analytic estimates. In particular $\lambda=(A,B,2^n,1^{m-n})\vdash ab$ has $m$ rows after the first two and $n$ twos there.

**Theorem.** For any fixed $c>0$ and $C<\infty$, for all sufficiently large $a$, the ordinary Foulkes comparison holds for all $a\le b\le Ca$ and all $\lambda$ with
\[
         \lambda_3\le2,\qquad b-m\ge ca .
\]
Here missing parts are zero. The comparison is automatic if $m>a-2$. In particular this treats all such shapes at ratios $1+c\le b/a\le C$, and every gap up to order $a$ if $m\le(1-c)a$. There is no numerical onset.

We argue by sequences of failures with $a\to\infty$. The diagonal is equality. The case $n=0$ is the column cancellation of [Growing-tails.md](Growing-tails.md). We keep the notation $I=i/a$, $K=k/a$, $\alpha=m/a$, $\beta=n/a$, $\delta=d/a$, $d=b-a$, $w=m+n$, $s=A-B$, $N=a+b$ of P. Pass to limits of all the parameters in bounded intervals.

## 1. Two reductions

As in P, by [Shifted.md](../super-characters/Shifted.md), (3), we may assume
\[
     s+1<ab-(m+1)(N-w)+(n-1)(d-w)_+ .                             \tag{1}
\]
If $m=o(a)$, then $2B>2a(m+1)-(m+2)w$ by (1). In particular $B>3a/2$ eventually and $w=o(\min(a,\sqrt B))$. The comparison follows from [Connected.md](Connected.md). If $n/a$ has positive limit then P applies. By [Height.md](Height.md) it therefore remains only to consider
\[
          \alpha\to\alpha_0>0,\qquad n=o(a),\qquad n\ge c_1\sqrt a
                                                                    \tag{2}
\]
for some constant $c_1>0$. We separate $\alpha_0<1$ and $\alpha_0=1$.

## 2. Interior height, small second column

Assume $0<\alpha_0<1$. As in P Section 4, the bound (1) separates $B/a^2$ from the minimum of the energy $E$ uniformly, since $2\alpha(1-\alpha)$ stays positive. We give the changes needed to justify the saddle estimates when $\beta\to0$. Work uniformly along sequences with $0\le t\le T$ fixed in a compact interval, passing to limits of $t$.

### 2.1. The two scales

Put $v=k/n=K/\beta$. In (4) of P, at $\beta=K=0$ the maximization in $I$ takes place on $[\alpha,1]$. Its unique maximum is in the interior. Indeed the first three rectangles give strict concavity and infinite inward derivatives at the two ends. The last two rectangles have one zero side there, so contribute zero. By continuity all actual maximizers stay uniformly inside $\alpha<I<1$, and mass outside a fixed neighborhood of the limiting maximum in $I$ has an exponential loss in $a$. For this last assertion the polynomial-error upper bound in P Section 3 remains valid. A lower bound at an interior $I$ with $k$ nearest $n/2$ loses at most polynomial factors in addition to the exponential prescribed by the rate function, as verified below.

In this interior range the first three rectangles have both lengths bounded below after scaling. In the last two the respective small sides are $\beta(1-v)$ and $\beta v$, the other sides staying bounded below. Hence
\[
 \Phi_t(I,\beta v)=\Phi_t^0(I)-\beta\log\beta+
        \beta\big(-v\log v-(1-v)\log(1-v)+L_t(I,v)\big)
                     +O(\beta^2),                                 \tag{2a}
\]
where $\Phi_t^0$ uses the current $\alpha,\delta$ and $\beta=0$, and $L_t$ is affine in $v$, smooth with bounded derivatives in $I,t$. In fact after removing the two singular terms $-u\log u$ in the small sides, all remaining functions are smooth at zero since $f_t(u)-u\log u$ is smooth there. The remainder after this removal is uniform with bounded derivatives of any fixed order after division by $\beta^2$.

The maximizer $v_t$ in this coordinate is therefore bounded away from $0,1$, since the binary entropy plus a bounded linear function has its maximum uniformly in the interior. There is an exponential loss in $n$ outside a fixed interior neighborhood in $v$ for $I$ near its maximum, by comparison with the best $v$ at the same $I$. This absorbs polynomial losses by (2). For clarity write $(I_t,v_t)$ for the actual optimizer in these coordinates. In the variables
\[
                  \sqrt a(I-I_t),\qquad\sqrt n(v-v_t)
\]
the negative Hessian of $a\Phi_t(I,\beta v)$ converges to a diagonal matrix with entries $-\partial_I^2\Phi^0_t$ at the limiting optimum and $1/(v_t(1-v_t))$ at its limit. The cross derivative is $O(\sqrt{\beta})$ on this scale. The Taylor error on bounded sets tends to zero by (2a). The same estimates bound the relative exponential by a Gaussian on a fixed small neighborhood in the unscaled coordinates.

### 2.2. Amplitudes on the two scales

For the two thin rectangles the Stirling expansion of P Section 3 is valid uniformly when $v$ stays in compact subintervals of $(0,1)$. The relative error in the factorial approximation is $O(1/n)$ since the smaller length is comparable to $n$. Their prefactors, after removing $n^{-1/2}$ for each rectangle, have positive continuous limits by $b_t(u)/u\to1$ as $u\to0$. The bounded offsets in these two rectangles change only the large sides, so introduce no extra unbounded factor. The remaining three prefactors are as in P. The quotient involving $[i-1]_q$ also has the same uniform behavior.

When $\delta$ has positive limit, Section 2 of P gives a positive limiting endpoint factor since $k\to\infty$ and $(Q_0-P_0)/a$ has positive limit. Suppose instead $d=o(a)$. Here $P_0/a,Q_0/a\to1$, and throughout the sum $l\le\min(k,d)=o(a)$. Write $\gamma=-g'(1)>0$ for the limiting derivative parameter of P at the limiting $I,t$, and put $u_l=l(\Delta+l)/a$, $\Delta=|k-d|$. The successive log ratios in P are $(\gamma+o(1))(u_{l+1}-u_l)$ uniformly there, by the mean value theorem. The largest mesh tends to zero and $u_{\min(k,d)}=kd/a$. Consequently
\[
          H_{ik}\sim \frac{\gamma}{\gamma+t}
                         \big(1-e^{-(\gamma+t)kd/a}\big).           \tag{3}
\]
For endpoints bounded away from zero this follows by the same telescoping and tail estimates as in P. If $kd/a\to0$ all exponential weights tend uniformly to one, and the telescoping sum is $1-\exp(-(\gamma+o(1))kd/a)$, giving the same relative estimate. In all cases the factor divided by $\min(1,nd/a)$ has a positive continuous limit locally after passing to a limit for $nd/a$. This proves also the promised polynomial lower bound. Uniformly near the two-coordinate optimum, $l(\Delta+1+l)=O(a)$ in probability after normalizing, since this is automatic when $kd/a$ is bounded and otherwise follows from the tail bound in P.

It follows by Riemann summation as in P Section 3 that the scaled pair converges to the normal distribution with the indicated diagonal precision matrix, including all fixed moments. The normalization by common powers of $a,n$ and by the possible factor $\min(1,nd/a)$ does not affect this conclusion.

### 2.3. Coefficient estimate

Use the actual maximizer and $M(t)$ of P at each positive $\beta$. Its identity $\mu(0)=(1+\delta)/2$ holds at each such parameter triple since it is a pointwise identity throughout the region there. The variance $\sigma^2(t)=M''(t)$ from P (6) stays bounded above and below. Indeed on the two scales the vector of mixed derivatives entering its quadratic form is
\[
          \left(\partial_I\partial_t\Phi_t,\quad
                 \beta^{-1/2}\partial_v\partial_t\Phi_t\right)
\]
where the derivatives are in $(I,v)$. Its second entry is $O(\sqrt\beta)$ by (2a). The rescaled Hessian is uniformly invertible and the first rectangle alone gives a positive lower bound on $\partial_t^2\Phi_t$. Thus the saddle still lies in a compact temperature interval by the secant argument in P Section 4.

The proof of P (7) now holds with this two-scale normal law. In particular the fluctuation of $v$ contributes $o(1)$ to the phase on the scale $a^{-3/2}$. Differentiated estimates for the two thin Gaussian means and variances still have errors $O(a)$ and $O(a^2)$ respectively, since their singular $u\log u$ terms are independent of $t$ and the remainders in the integral approximation have bounded $t$ derivatives down to zero length. The Taylor estimates of Growing-tails require only upper bounds on these rectangles. The endpoint comparison of the first two rectangles uses that $I$ stays away from $1$ and now uses (3) when the endpoint limits tie.

For angular domination, near the optimizer the third Gaussian, with sides $m-k+1,i-m+k-2$, has both sides comparable to $a$. On the arc $|\theta|\le c_2/a$ use it in the positive two-column factor of (1) of P, writing that factor as the two Gaussians times $[m-n+1]/[i-1]$. The normalized string ratio is bounded there by reducing $c_2$. All other genuine factors have normalized modulus at most one. For larger angles use the last Gaussian in P (1), with sides $i-2,k$ comparable to $a,n$, respectively. Its normalized modulus is at most $(C_2 a)\exp(-c_3 n)$ by Growing-tails (15). The omitted index sets have exponentially small mass in $n$, which absorbs every fixed polynomial in $a$. Thus the two integrals of P Section 6 give the desired comparison.


## 3. Height approaching $a$

Suppose $\alpha\to1$. Now $d\ge c_4a$ eventually, and (1) implies $s=o(a^2)$. Put $R=a-m+n=o(a)$. Write $u=a-i$. The entire index set for the endpoint sum in P (2) consists of
\[
                1\le k\le n,\qquad 0\le u\le a-m+k-2.             \tag{4}
\]
Indeed $d>k$, $j_0=k-1$ and $P_0=a$. Work at $q=e^{-t/a}$ with $0\le t\le1$.

### 3.1. A discrete variance bound

We claim that under the normalized masses in P (2),
\[
                       \operatorname{Var}u+\operatorname{Var}k=O(R).
                                                                    \tag{5}
\]
The endpoint factor is between two positive constants uniformly on (4), since the first term alone is $1-V_1/V_0$ and
\[
                V_1/V_0=\frac{[a-i][b-k+1]}{[a][b-k+1-i]}
                            =O(R/a).
\]
In fact all subsequent ratios have the same upper bound as long as defined. The conditional second moment of $l$ is bounded.

The masses on (4) are comparable, with common constants, to $\exp f(u,k)$ for a smooth function satisfying
\[
                   (c_5/R)\operatorname{Id}\le -f''
                                                \le C_5\operatorname{Id}.
                                                                    \tag{6}
\]
Here and below double primes on a function of two variables denote its Hessian. To construct $f$, use the five ordinary binomials in P Section 3. For the log factorial of an integer $z\ge0$ in ordinary $q$ integers use the extension
\[
  J(z)=(z+1/2)\log(z+1)-z+
         a\int_0^{z/a}\log\left(\frac{1-e^{-tv}}{tv}\right)dv
                    -z\log\left(\frac{1-e^{-t/a}}{t/a}\right).
\]
It differs from the true log factorial by $O(1)$ uniformly, by Stirling and the bounded first derivative in the Riemann sum for the smooth part, with limits taken at zero. Its second derivative is $1/(z+1)+1/(2(z+1)^2)+O(1/a)$. Use the corresponding log binomial differences in $f$ and include the exact quadratic energy times $-t/a$. The remaining ordinary string ratio $[m-n+1]_q/[i-1]_q$ is comparable to one. All factorial arguments are comparable to $a$ except the four denominator arguments
\[
                        u,\quad a-m+k-u-2,\quad n-k,\quad k.
\]
They are at most $R$, and $u,k$ alone control both directions. The remaining Hessian errors are $O(1/a)$, proving (6).

For clarity, a lattice argument turning (6) into (5) follows. For any two integer points $X,Y$ in (4), let $U=(3X+Y)/4$, $V=(X+3Y)/4$ and
\[
                      D=f(U)+f(V)-f(X)-f(Y).
\]
With $h=Y-X$, $A(v)=-f''(X+vh)$, integration along the segment gives
\[
 D=\int_0^1\min(v,1/4,1-v)\,h^TA(v)h\,dv\ \ge\ c_6|h|^2/R.
\]
Also $|\nabla f(U)-\nabla f(V)|\le C_6\sqrt D$ by integration on $[1/4,3/4]$, using $|A(v)h|^2\le C_5 h^TA(v)h$ and Cauchy–Schwarz. Round $U$ down and $V$ up in both coordinates. The two rounded points $U',V'$ remain in (4) since the constants in its difference constraint are integers. They sum to $X+Y$. Taylor expansion with opposite rounding errors gives
\[
             f(U')+f(V')\ge f(X)+f(Y)+D/2-O(1).
\]
The map of pairs $(X,Y)\mapsto(U',V')$ has bounded multiplicity, because its unrounded linear map is invertible with bounded inverse. Summing the corresponding exponential inequality shows that for independent draws from the normalized masses, $\mathbb E\exp(c_7|X-Y|^2/R)$ is bounded. This proves (5) without a loss of $\log a$.

### 3.2. Conditioning on the narrow range

Consider the exponent distribution of $P$ at $\rho=e^{-t/a}$. Conditional on $i,k,j$, the ordinary Gaussian with parameters $i,r-1-i$ has both sides comparable to $a$. Indeed $i/a\to1$ and $(r-1-i)/a\to\lim d/a>0$ uniformly over (4) and $l\le k-1$. The other four Gaussians have smaller side $O(R)$. The two extra string quotients in the conditional formula in P Section 5 have log derivatives with respect to $-\log\rho$ of orders one and two bounded by $O(a)$ and $O(a^2)$, respectively, by their interpretation as differences of means and variances of single geometric sums. In particular along any converging sequence of $t$ the conditional variance divided by $a^3$ has a strictly positive limit independent of the indices, and on the angle scale $a^{-3/2}$ the characteristic functions centered at the conditional means converge to the corresponding Gaussian. This follows from Growing-tails (14) and the small-angle bound on the strings.

The conditional means differ between two triples of indices by at most
\[
                C_7a\,(1+|u-u'|+|k-k'|+|l-l'|).
\]
The shifts and degrees have this property by the quadratic formulas. Changing an index of a Gaussian factorial quotient by one changes its mean by at most $O(a)$ since a factorial increment is one geometric sum. The two remaining string ratios cost $O(a)$ altogether. Thus the variance of the conditional means is $O(a^2R)=o(a^3)$ by (5) and the second moment estimate for $l$. By total variance the full standard deviation $S_t$ satisfies $S_t\asymp a^{3/2}$ uniformly for $0\le t\le1$. The characteristic function centered at the true mean and scaled by $S_t$ tends to the standard Gaussian characteristic function, since the additional phase from the conditional means tends to zero in mean absolute value.

For the bound (8) of P one can expand the two-row determinant as $V_l-V_{l+1}$. The ratio $V_{l+1}/V_l$ at the real radius is $O(R/a)$ throughout, so bounding both products separately costs a bounded factor relative to their difference. Each nonzero product has the large rectangle just used, possibly with its long side increased by one. The remaining two-column character times $\binom{i+k-2}k_z$ is genuine. Applying Growing-tails (14)–(15) yields (8) of P, without a denominator on the unit circle.

### 3.3. Extraction

The true mean $\mu_t$ equals $(ab-w)/2$ at zero and has derivative $-S_t^2/a$ with respect to $t$. When $X=s/2\le S_0$ use the exactly centered integral of P Section 6 at zero with the standard deviation just obtained. When $X>S_0$ choose the radius by $\mu_t=B$. This is possible for $0<t\le1$ since $X=o(a^2)$ and the derivative has magnitude comparable to $a^2$. Moreover $t\gtrsim a^{-1/2}$, so $(1-\rho)S_t$ is bounded below. The other integral of P Section 6 applies. Both give strict positivity in the remaining region (1), finishing the proof.

This leaves two degenerations for the asymptotic two-column question, namely $b/a$ unbounded and $(b-m)/a\to0$. The latter is partly covered by [Dense.md](Dense.md) and [Height.md](Height.md). The current theorem does not treat tails having a part greater than two.

