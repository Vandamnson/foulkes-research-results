# Two-column tails with a positive fraction of twos

Research draft, 13 December 2026. Independent review pending. We consider ordinary Foulkes multiplicities in characteristic zero. This argument uses [Shifted.md](../super-characters/Shifted.md) and the Gaussian estimate in [Growing-tails.md](Growing-tails.md), Section 5. It does not require the other asymptotic arguments in this directory.

**Theorem.** Fix $c>0$ and $C<\infty$. For all sufficiently large $a$ the ordinary comparison holds at every partition
\[
              (A,B,2^n,1^{m-n})\vdash ab
\]
satisfying
\[
       a<b\le Ca,\qquad ca\le n\le m\le a-2,\qquad b-m\ge ca .
\]
For instance $b=a+1$ can be replaced by arbitrary gaps up to order $a$ when $m/a$ stays below one by a constant and $n/a$ is bounded below by a positive constant. If $b-a\ge ca$ the statement even reaches $m=a-2$.

## 1. Exact reduction to two free indices and an endpoint factor

Keep $a,b,m,n$ as integers. Write $s=A-B$, $w=m+n$, $N=a+b$, $d=b-a$ and $[v]=(z^v-z^{-v})/(z-z^{-1})$. Denote the centered Gaussian binomial by $\binom{l}{i}_z=[l]!/([i]![l-i]!)$, zero out of range. Its ordinary version at $q=z^{-2}$ is $\binom{l}{i}_q^{\rm ord}=z^{-i(l-i)}\binom{l}{i}_z$. Let $D(z)$ be the binary polynomial of Shifted (4) and define
\[
             P(q)=z^{-(ab-w)}D(z).
\]
The desired difference is $[q^B](1-q)P(q)$. The coefficients of $P$ are nonnegative by that expansion, and $P$ is symmetric about $(ab-w)/2$. These two facts do not yet imply the desired sign.

Use $1\le k\le n$, $0\le j<\min(k,d)$ and set
\[
         p=a-k+j+1,\quad r=b-j,\quad m-k+2\le i\le p .
\]
Define
\[
 \begin{split}
 Z_j&=\binom pi_z\binom{r-1}i_z,\\
 Y&=\frac{[m-n+1]}{[i-1]}
          \binom{i-1}{m-k+1}_z\binom{i-1}{n-k}_z
          \binom{i+k-2}k_z .
 \end{split}
\]
In $Z_{j-1}$ decrease $p$ and increase $r$ by one, also when $j=0$. Directly from the two Jacobi–Trudi determinants of Shifted, the summand of $D$ at $i,k,j$ is
\[
                   z^{2pr-ab-i(N-w)}(Z_j-Z_{j-1})Y.              \tag{1}
\]
Indeed $Z_j-Z_{j-1}$ is the two-row specialization there, by $[p][r-i]-[p-i][r]=[i][r-p]$. The two-column determinant gives the first three factors of $Y$, as is seen by expanding its exterior powers into Gaussians. The last factor is $G(i-2,k)$. Both the two-row and two-column factors are genuine binary characters. In particular the last Gaussian can be used for angular decay without dividing by strings at roots of unity.

Let $j_0=\min(k,d)-1$, $P_0=\min(a,b-k)$, $Q_0=\max(a,b-k)$ and $\Delta=Q_0-P_0$. For $j=j_0-l$ we have $p=P_0-l$, $r=Q_0+1+l$. Sum (1) in $j$ at a positive real $z=\exp(t/(2a))$, $0\le t\le T$ for any fixed $T$. Keep all $m-k+2\le i\le P_0$, and set
\[
 V_l=\binom{P_0-l}i_z\binom{Q_0+l}i_z,\qquad
 H_{ik}=\sum_{l=0}^{j_0}
       e^{-t l(\Delta+1+l)/a}\frac{V_l-V_{l+1}}{V_0}.             \tag{2}
\]
Zero terms after $P_0-l<i$ are omitted. Since $V_l$ decreases while nonzero, $0<H_{ik}\le1$. With
$C_0=2P_0(Q_0+1)-ab-i(N-w)$ the $(i,k)$ summand of $D$ becomes $z^{C_0}V_0 Y H_{ik}$. The factor $V_0$ is just $\binom ai_z\binom{b-k}i_z$. There is no switch of its formula at $k=d$.

## 2. The endpoint at and away from a tie

Hereafter use scaled variables
\[
       I=i/a,\quad K=k/a,\quad
       \alpha=m/a,\quad\beta=n/a,\quad\delta=d/a.
\]
We work on sequences where $(\alpha,\beta,\delta)$ converge in the compact range of the theorem and $t$ converges in $[0,T]$. Use the same letters for limiting parameters where this causes no ambiguity. The closed region for the scaled indices is
\[
    0\le K\le\beta,\qquad \alpha-K\le I\le\min(1,1+\delta-K).
                                                                    \tag{3}
\]
On sequences with $(I,K)$ tending to an interior point, $H_{ik}$ tends to a strictly positive limit depending continuously on the point. When $\delta=0$, we first take a subsequence on which $d$ is fixed or tends to infinity. The limit in this case can depend on that choice. Moreover the contribution to (2) from
\[
                       l(\Delta+1+l)>R a
\]
is uniformly small as $R\to\infty$ in compact interior neighborhoods.

Here is the proof. Let $P=P_0/a$, $Q=Q_0/a$ in this section, and set
\[
       g(v)=\log\left(\frac{\sinh(tv/2)}{\sinh(t(v-I)/2)}\right),
                      \qquad v>I,
\]
with limiting ratio $v/(v-I)$ at $t=0$. The function is smooth with strictly negative derivative, bounded away from zero in absolute value for the relevant bounded $v$ and $I$ bounded below. Successive ratios satisfy
\[
         \log(V_l/V_{l+1})=g(P-l/a)-g(Q+(l+1)/a).
\]
Thus $V_l/V_0\le\exp(-c_1 l(\Delta+l)/a)$ until it vanishes. This and telescoping give the tail assertion.

If $Q-P$ has a strictly positive limit $\eta$, each fixed ratio $V_{l+1}/V_l$ tends to $v_0=\exp(g(Q)-g(P))<1$. The limit of (2) is
\[
                (1-v_0)\sum_{0\le l<L_0}
                           (v_0 e^{-t\eta})^l,
\]
where $L_0=\lim\min(k,d)$ is positive and may be infinite. This convergence follows also for diverging lengths by the tail bound.

If $Q-P\to0$, both $d$ and $k$ are proportional to $a$, since $K$ has positive limit. Put $\gamma=-g'(P)>0$ at the limit. For $u_l=l(\Delta+l)/a$ bounded,
\[
              \log(V_l/V_0)=-(\gamma+o(1))u_l
\]
uniformly by summing the ratio formula. The mesh $u_{l+1}-u_l$ tends to zero there and $l/a\to0$. Consequently the sum (2) tends to $\int_0^\infty e^{-t u}\gamma e^{-\gamma u}\,du=\gamma/(\gamma+t)$. To justify this without differentiating an error, the masses $(V_l-V_{l+1})/V_0$ on the mesh have tail probabilities given by $V_l/V_0$, hence converge on every bounded interval by telescoping. The tail bound handles the rest. This is also the limit of the infinite geometric expression as $\eta\downarrow0$. Thus a tie does not cause a discontinuity in the local mass.


## 3. Limiting distribution of the other two indices

Put
\[
 \begin{split}
 E(I,K)&=I^2+IK+K^2-(\alpha+\beta)(I+K)+K
                                  +(\alpha^2+\beta^2)/2,\\
 f_t(v)&=\int_0^v\log\left(\frac{1-e^{-t u}}{t}\right)du,\qquad
 h_t(v,l)= f_t(v+l)-f_t(v)-f_t(l).
 \end{split}
\]
At zero temperature parameter $t=0$ the integrand is $\log u$. Let $\mathcal R(I,K)$ be the following list of pairs of side lengths:
\[
 \begin{array}{cc}
 I&1-I\\
 I&1+\delta-K-I\\
 \alpha-K&I-\alpha+K\\
 \beta-K&I-\beta+K\\
 K&I
 \end{array}
\]
Define
\[
          \Phi_t(I,K)=-tE(I,K)+
                       \sum_{(v,l)\in\mathcal R(I,K)}h_t(v,l).
                                                                    \tag{4}
\]
All shifts are included here. Specifically the lowest exponent after converting $z^{C_0}V_0Y$ to the normalization of $P(q)$ is
\[
                       a^2 E(I,K)+(m+n)/2-k-P_0 .
\]
This follows by subtracting the sum of the five rectangle areas and the degree $m-n+2-i$ of the string quotient from $ab-w-C_0$ and dividing by two. The side lengths of the rectangles are $a$ times those in the list, with bounded fixed offsets in the last three. The Hessian of $E$ has diagonal entries two and off-diagonal entries one.

The function $\Phi_t$ has a unique interior maximizer $v_t=(I_t,K_t)$, with strictly negative definite Hessian there. Indeed $h_t$ is concave on the positive quadrant. Its Hessian applied to $(u_1,u_2)$ gives
\[
 f_t''(v+l)(u_1+u_2)^2-f_t''(v)u_1^2-f_t''(l)u_2^2\le0,
\]
since $1/f_t''(v)=(e^{tv}-1)/t$ is superadditive, using the limit $v$ at $t=0$. For the first rectangle the inequality is strict when $I$ varies. With $I$ fixed the second rectangle is strictly concave in $K$ since $I>0$. The quadratic term preserves this strictness for $t\ge0$.

The region has nonempty interior because $\beta>0$, $\alpha\le1$ and $\alpha<1+\delta$. At any boundary point move toward an interior point. At least one rectangle has just one side zero, giving positive infinite directional derivative from the logarithm at zero. In detail, this holds for the first rectangle when $I=0,1$, for the second when $I=1+\delta-K>0$, for the last when $K=0<I$, and for the third or fourth on $I=\alpha-K>0$ or $K=\beta$ with $I>0$. A rectangle with both sides zero has finite derivative along that segment. No other term has negative infinite derivative. Hence the maximum is interior. Continuity and compactness keep the maximizer a positive distance from the boundary for the indicated compact parameters and $0\le t\le T$. For example any limiting maximizer maximizes on the limiting region by testing every interior point, then continuity. Write $H_t=-\operatorname{Hess}\Phi_t(v_t)>0$, $M(t)=\Phi_t(v_t)$. In these definitions use the actual scaled parameters at each $a$ before passing to limits.

Normalize the positive masses $z^{-(ab-w)+C_0}V_0Y H_{ik}$ at $z=e^{t/(2a)}$ to a probability on $(i,k)$. Then
\[
           \sqrt a\,((i/a,k/a)-v_t)
            \ \Longrightarrow\ \mathcal N(0,H_t^{-1}),            \tag{5}
\]
with the limiting covariance evaluated at the limiting parameters. We give the details to specify the precision needed here. For a Gaussian with sides $a v,a l$ at $q=e^{-t/a}$ integral comparison gives logarithm $a h_t(v,l)+O(\log a)$ even for zero sides. Indeed subtract the singular $\log u$ from the integrand of $f_t$ and apply Stirling to the factorial part, and ordinary Riemann summation to the smooth part. Fixed offsets of the sides change this estimate by $O(\log a)$. On compact interior sets the Gaussian itself equals
\[
     e^{a h_t(v,l)}(2\pi a)^{-1/2}
       \left(\frac{b_t(v+l)}{b_t(v)b_t(l)}\right)^{1/2}
           (1+O(1/a)),\qquad b_t(v)=\frac{1-e^{-tv}}t ,
\]
for exact sides, with $b_0(v)=v$. This follows by including the endpoint correction for the smooth remainder $\log(b_t(u)/u)$ by the trapezoidal rule. Integer offsets multiply by positive continuous factors to relative error $O(1/a)$ by Taylor expansion.

The uncentered quotient $[m-n+1]_q/[i-1]_q$ has a common numerator independent of the indices. After it is factored out, the remaining reciprocal is $a^{-1}$ times a smooth positive factor on interior sets. The correction $(m+n)/2-k-P_0$ to the energy gives a continuous positive amplitude after exponentiation, even where $P_0$ switches. Section 2 supplies the same local continuity for $H_{ik}$. In particular at all points tending to a given interior limit this amplitude has the same positive limit along our chosen subsequence. On the entire region the prefactors cost only polynomial factors in the upper bound. This gives exponentially small mass off any fixed neighborhood of $v_t$. Inside a smaller neighborhood, the negative definite Hessian bounds the relative exponential by $\exp(-c_2 a |(I,K)-v_t|^2)$, with amplitudes bounded above and below. Taylor expansion on bounded scaled sets and Riemann summation on the mesh $1/\sqrt a$ give (5), including convergence of each fixed absolute moment. These estimates also give
\[
                       a^{-1}\log P(e^{-t/a})=M(t)+o(1).
\]

## 4. The mean and the saddle

Put $\mu(t)=-M'(t)$ and $\sigma^2(t)=M''(t)$. On every compact temperature interval the maximum is smooth by the implicit function theorem and
\[
 \mu(t)=-\partial_t\Phi_t(v_t),\qquad
 \sigma^2(t)=\partial_t^2\Phi_t(v_t)+
     (\nabla\partial_t\Phi_t(v_t))^{\!T}H_t^{-1}\nabla\partial_t\Phi_t(v_t).
                                                                    \tag{6}
\]
The first term of the variance is positive, uniformly on compact parameter ranges. For each positive rectangle $\partial_t^2 h_t$ is the limit of the variance of its Gaussian divided by $a^3$ by differentiating the smooth remainder of the preceding integral approximation. This is strictly positive by the variance calculation of Growing-tails, Section 5. The same differentiation gives the conditional mean of a Gaussian to error $O(a)$ after multiplying the limiting scaled mean by $a^2$. Both statements are uniform on compact interior sets, since all fixed-order derivatives in $t$ of the smooth remainder are smooth there and at $u=0$.

At $t=0$ the value is $\mu(0)=(1+\delta)/2$. To see this, the exact mean of $P$ at one is $(ab-w)/2$ by symmetry. Conditional on $i,k,j$, its mean is $(ab-w-2pr+ab+i(N-w))/2$ by the symmetry of the character in (1) before shifting. In the concentrated range of Sections 2–3, replacing $pr$ by $a(b-k)$ costs $o(a^2)$ in probability. Thus after division by $a^2$ the limiting mean is $-\partial_t\Phi_0(v_0)$ by the expression for the five areas and the energy above. The normalized means are bounded, so this also holds in expectation. This proves the identity for every limiting triple, hence as a function on the parameter region by taking integer approximations to any such triple. For $\delta=0$ use positive gaps tending to zero after scaling. In particular it applies to the actual scaled parameters.

The minimum of $E$ on (3) is $(\alpha-\beta)^2/2$ at $I=\alpha,K=0$. Indeed the gradient at $(\alpha,0)$ is $(\alpha-\beta,1-\beta)$ and its pairing with any feasible displacement is at least $(1-\alpha)K\ge0$. Convexity gives the claim. Since $0\le h_t\le h_0$ by the positive Gaussian coefficients, $M(t)+t\min E$ stays bounded uniformly for $t\ge0$. Convexity or the secant bound between $t/2$ and $t$ gives $\mu(t)\le\min E+O(1/t)$ there.

By Shifted (3) we can suppose
\[
          s+1<ab-(m+1)(N-w)+(n-1)\max(0,d-w).
\]
In particular the excess of $2B/a^2$ over $(\alpha-\beta)^2$ is bounded below, up to $O(1/a)$, by
\[
  2\alpha(1-\alpha)+\alpha\delta+\beta(\alpha-\beta)
                               -\beta(\delta-\alpha-\beta)_+ .
\]
This is uniformly positive on our compact range. When $\delta\le\alpha+\beta$ use $\alpha>0$ and $1+\delta-\alpha>0$. Otherwise $\alpha\delta-\beta(\delta-\alpha-\beta)>0$. Hence for a fixed large enough $T$, $\mu(T)<B/a^2<\mu(0)$ for all remaining weights. There is a unique saddle $t\in(0,T)$ with $\mu(t)=B/a^2$.


## 5. Local estimates for the actual polynomial

Fix $0\le t\le T$, $\rho=e^{-t/a}$. We show, uniformly for bounded real $v$ with $\theta=v/a^{3/2}$,
\[
    e^{-i a^2\mu(t)\theta}\frac{P(\rho e^{i\theta})}{P(\rho)}
              =\exp(-\sigma^2(t)v^2/2)+o(1).                     \tag{7}
\]
Moreover the absolute value of the ratio on the left is bounded by
\[
 \begin{cases}
        C_2\exp(-c_3 a^3\theta^2)+C_2 e^{-c_3 a},
                                      &|\theta|\le c_4/a,\\
        C_2 e^{-c_3 a},               &c_4/a\le|\theta|\le\pi
 \end{cases}                                                       \tag{8}
\]
for constants depending only on the compact parameter ranges and on $T$.

Condition first on $i,k,j$ in (1), with probabilities proportional to the corresponding terms in $P(\rho)$. Write $v'=(i/a,k/a)$. By Sections 2–3, up to an arbitrarily small probability, we have both $|\sqrt a(v'-v_t)|\le R$ and $l(\Delta+1+l)\le R a$ by taking $R$ sufficiently large. On this event each of the five rectangles of $V_lY$ has both sides bounded below by a positive constant times $a$. Here $V_lY$ refers to the five binomials, with the string quotient in $Y$ kept separate. For the determinant use the exact factor
\[
                  V_l-V_{l+1}=V_l\,\frac{[i][r-p]}{[p][r-i]}.
\]
It follows by the same identity as (1). Thus in a small arc all the extra factors are ratios of boundedly many geometric sums of lengths $O(a)$ and monomial shifts of degree $O(a)$. Each geometric sum varies from its value at $\rho$ by relative $O(a|\theta|)$, by bounding the mean of its exponents. This holds even when $r-p=1$. Consequently these factors affect the characteristic function by $1+o(1)$ on the displayed scale.

For completeness the change from $V_0$ to $V_l$ does not introduce a phase on that scale. The sum of the two rectangle areas stays constant. For their means, let $F_t(v)$ be the limiting mean divided by $a^2$ for $\binom{av}{aI}^{\rm ord}_{q}$, i.e. $-\partial_t h_t(I,v-I)$. Its second derivative in $v$ is bounded on our compact interior sets. Consequently
\[
 F_t(P_0/a-l/a)+F_t(Q_0/a+l/a)-F_t(P_0/a)-F_t(Q_0/a)
                       =O(l(\Delta+l)/a^2)=O_R(1/a).
\]
Together with the uniform $O(a)$ errors on the means and the $O_R(a)$ change of $pr$, the conditional mean in the ordinary $q$ exponents is therefore $-a^2\partial_t\Phi_t(v')+O_R(a)$. The sum of the five Gaussian variances, divided by $a^3$, is $\partial_t^2\Phi_t(v_t)+o(1)$ by continuity, since $l=O_R(\sqrt a)$.

Use Growing-tails (14) on the five Gaussians. After removing the common phase in (7), the conditional characteristic function is
\[
 \exp\left(-iv\,\nabla\partial_t\Phi_t(v_t)\cdot
                \sqrt a(v'-v_t)-v^2\partial_t^2\Phi_t(v_t)/2\right)+o(1).
\]
All errors are uniform at fixed $R$ on bounded scaled angle sets. On the excluded terms the normalized modulus is at most one because each term in (1) is a shifted genuine character. Now use (5), then let $R$ tend to infinity. The characteristic function of the centered limiting normal in (5) adds precisely the second term of (6) to the variance in (7). This proves (7) by the subsequence argument.

For (8), it suffices to keep $v'$ within a fixed small neighborhood of the maximizer, losing exponentially small probability by Section 3. No condition on $j$ is needed. The independent Gaussian $\binom{i+k-2}k_z$ in (1) has both sides comparable to $a$. Use (14)–(15) of Growing-tails with $1/(-\log\rho)\ge a/T$ and use that the other two determinants in (1) have nonnegative weight coefficients. The polynomial loss in (15) is absorbed by the exponential bound outside the small arc. This proves (8), including the entire unit circle when $t=0$.

## 6. First differences

Put $X=s/2=(ab-w)/2-B$, $S_0=a^{3/2}\sigma(0)$. For $0\le X\le S_0$ use (7) at zero. Its centering $a^2\mu(0)=ab/2$ differs from the exact center by $w/2=O(a)$, hence the phase discrepancy tends to zero on bounded scaled angles. The exactly centered polynomial is real and even on the unit circle. The coefficient integral for the first difference thus uses the factor $2\sin((X+1/2)\theta)\sin(\theta/2)$. Divided by $(X+1/2)/S_0^2$ its modulus is bounded by $(S_0\theta)^2$. Equations (7)–(8) and the differentiated Gaussian Fourier integral, exactly as in Growing-tails (17)–(18), give
\[
 [q^B](1-q)P(q)=
  \frac{P(1)(X+1/2)}{\sqrt{2\pi} S_0^3}
   \left(\exp\left(-\frac{(X+1/2)^2}{2S_0^2}\right)+o(1)\right)>0.
\]

For $X>S_0$ in the remaining range of Section 4 take the indicated saddle $t$ and put $S=a^{3/2}\sigma(t)$. Since $a^2\mu(0)-B\ge S_0$ and $\sigma(t)$ is bounded above and below, $t\gtrsim a^{-1/2}$ and $(1-\rho)S\gtrsim1$. On the scale $u=S\theta$ the factor $(1-\rho e^{i\theta})/(1-\rho)$ is $1-i\rho u/((1-\rho)S)+o(1)$ on compact sets and is everywhere bounded by $1+C_3|u|$. Its odd term integrates to zero in the limiting Gaussian integral with bounded linear coefficient. Equations (7)–(8) give
\[
          [q^B](1-q)P(q)=
             \frac{\rho^{-B}P(\rho)(1-\rho)}{\sqrt{2\pi}S}
                                (1+o(1))>0 .
\]
All remaining weights were covered by the non-strict estimate from Shifted. This proves the theorem.

The argument uses a maximizer separated from the boundary at bounded scaled temperature. Neither property has been proved uniformly when $n/a\to0$, when $(b-m)/a\to0$ or when $b/a\to\infty$. These are distinct regimes for this method.

