# Keeping the tail variance when the standardized first-row gap is small

Local research draft. We give a version of [Tilt](Tilt.md) and the one-split estimate of [Constant-gap](Constant-gap.md) with a standardized gap tending to zero. This note uses their proofs, with the quantitative changes given below. It does not use the terminal character argument of Constant-gap.

Write $H=\log b$, with $b$ a global size parameter. At $n\le b$ sites of degree $a\le b$, the partition is $(L,\rho)\vdash an$ with tail rank $r=n-1$. Use $\xi=|\rho|/r$, $x=v_r(\rho)$, $\sigma=\sqrt x$, $F\ge B_r(\rho)$, $w=x/F^2$, $z=(a-\xi)/\sigma$. Let $K$ be the balanced weight multiplicity of the full partition, $D$ the tail dimension in rank $r$.

## 1. Extending the potential

Use the function
\[
 f(u)=\min_t\log M(u,t),\quad
 M(u,t)=\int_{-\infty}^u e^{t y}\varphi(y)\,dy,\quad u\ge h=H^{-4}
\]
with the standard normal density $\varphi$. Below $h$ extend $f$ by the tangent at $h$. Put $\beta=f'$. For all $u\ge0$ we have
\[
 \begin{gathered}
 -C\log H\le f\le0,\quad 0\le \beta\le H^4,\quad
       u\beta(u)\le1,\quad \operatorname{Lip}(\beta)\le C H^8,\\
        c H^{-4}\le M(u,\beta(u))\le e^{f(u)},
 \end{gathered}                                                    \tag{1}
\]
with equality on the right for $u\ge h$. For $u\ge h$ the calculation in Section 1 of Tilt uses only $u>0$. In particular $u\beta(u)<1$ and the variance in the tilted Gaussian truncated at $u$ is $1-u\beta(u)$. This variance is at least $c u^2$ on $[h,1]$. Indeed if $u\beta\le1/2$ this is immediate. Otherwise $M(u,\beta)\le C/\beta\le C'u$ by bounding the Gaussian density by a constant. The normalized density on $[-u,0]$ is then at least $c/u$, giving the variance bound by integration against the squared distance from the mean. The identity $\beta'=-u\beta/(1-u\beta)$ proves the Lipschitz estimate there. The lower moment bound follows by integrating over $[-h,0]$. Concavity of $\log M(\cdot,\beta(h))$ proves the tangent upper bound below $h$.

## 2. Uniform survival estimate

For $w\ge H^{150}$,
\[
 \begin{array}{ll}
              \log(K/D)\le r f(z)+C r/H^{12} & (z\ge0),\\
              \log(K/D)\ge r f(z)-C r/H^{12} & (z\ge2H^{-4}).
 \end{array}                                                       \tag{2}
\]

We include the error accounting in detail. In the proof of Tilt, use $j_0=\lceil r/H^{14}\rceil$ and variance tolerance $x H^{-25}$. At ranks $j\ge j_0$ the width is at most $C H^{14}F$. The stopped moment coefficient is at most $C x F^2 H^{42}/r$ for $|t|\le c r/(F^2 H^{42})$, by summing $C x r^2 F^2/j^4$. Use $|t|=c_0 r/(F^2 H^{67})$. The ordinary probability of any variance exit is at most
\[
                            2b\exp(-c r w/H^{92}).                  \tag{3}
\]
The local test rows (current or a single interlacing child as in (4) of Tilt) have $v_*/B_*^2\ge c H^{122}$, rank at least $c H^{136}$ and $\sqrt{v_*}\le C b^2$. Changing to a child shifts the mean in $\sigma$ units by at most $C H^{-61}$ and the variance in $x$ units by at most $C H^{-122}$. In the recurrence of Levels on $|t|\le 2H\sqrt{v_*}$, use the exceptional threshold $H^{-40}$ for the normalized variance increment. By (3) of [Transfer](Transfer.md) the exception has probability at most $2e^{-c H^{42}}$. The accumulated logarithmic error of the Gaussian factors is then $O(H^{-40}(1+H^2)+H^3/\sqrt{v_*})=O(H^{-38})$, and the additive errors are smaller than $e^{-H^{10}}$. Normalization as in Tilt gives relative error $O(H^{-36})$ on this interval. The exponential tail of Chain still applies outside it.

For $Y=(d-\xi_j)/\sigma$ and $u=(a-\xi_j)/\sigma$ the two tests of (4) of Tilt now give
\[
 \begin{split}
 \mathbb E[\mathbf1_{Y\le u}e^{\beta(u)Y}]&=M(u,\beta(u))+O(H^{-23})
                                                         &&(u\ge0),\\
 \mathbb E[\mathbf1_{Y\le u}Y e^{\beta(u)Y}]&=O(H^{-23})   &&(u\ge h).
 \end{split}                                                       \tag{4}
\]
The same estimates hold with $d$ from any single interlacing child, keeping $\xi_j,\sigma,u$ fixed. Indeed $e^{\beta(u)Y}\le e$ on the cutoff. The bounded-variation error against the Gaussian density for the two functions is at worst $O((1+H^4)/\sqrt{v_*})$ by integrating the derivative and including the endpoint jump. The common change of scale and center costs $O(H^{-25})$ in the Gaussian integrals. By (1), the relative error in the first line is $O(H^{-19})$. Under the normalized tilted transition the absolute mean of $Y$ is $O(H^{-19})$ for $u\ge h$, and $\mathbb E e^{|Y|}\le C H^4$ by Chain. These assertions about the mean refer to $|\mathbb E Y|$.

Use the fixed initial $\sigma$ in every path variable $u_j$. The exact increment is $Y/(j-1)$ at a step from tail rank $j$. As in Tilt,
\[
 (j-1)f(u_{j-1})-j f(u_j)\le -f(u_j)+\beta(u_j)Y.                 \tag{5}
\]
On retained steps with $u_{j-1}\ge0$ this bounds the outgoing mass of the potential-weighted dimension kernel by $1+C H^{-19}$. After telescoping, the endpoint cost is at most $C j_0\log H$. The probability (3) is negligible even relative to $e^{-Cr\log H}$. This proves the upper bound of (2).

For the lower bound start with $z\ge2h$. Under the tilted transitions stop at variance exit or $u_j<3h/2$. The one-step density is at most $C H^4$ so (3) still gives negligible probability for a variance exit before or at the stop. The total absolute drift before stopping is $O(H^{-19}\log H)$, and the sum of conditional variance bounds for the $u_j$ increments is $O(H^4/j_0)$. These control deviations of size $h/2$ by the stopped martingale inequality. The expectation of $\sum Y^2/(j-1)$ is at most $C H^4\log H$. With tilted probability at least $1/2$ there is no exit and this sum is at most $H^8$. Every such step satisfies the full interlacing condition in [Separated](Separated.md), since the new first row $a+(j-1)\sigma u_{j-1}$ dominates the current top tail part, at most $a+2rF$, by $j-1\ge j_0$ and $\sigma/F\ge H^{75}$. The total absolute Taylor remainder in (5) is $O(H^8 H^8)=O(H^{16})$ by (1). The normalization errors add to $O(r/H^{19})$. As in Tilt the final balanced weight probability costs at most $C j_0 H$ in logarithms. All losses are $O(r/H^{12})$, proving the second bound.

## 3. One balanced restriction

Assume $w\ge40 H^{150}$ and $z\ge H^{-3}$. Restrict to $m=\lfloor n/2\rfloor$ sites in the balanced law of Separated, with new tail rank $l=m-1$. For $H^{-1}\le\eta\le1/4$ and $n\eta^3\ge C_0 w$ for a sufficiently large absolute $C_0$, except with balanced probability at most $\exp(-c n/H^{11})$,
\[
       |x_l-x|\le H^{-25}x,\qquad |\xi_l-\xi|\le H^{-7/2}\sigma,
                   \qquad B_l\le (1+\eta)F.                       \tag{6}
\]

For transparency, use the comparison measure of Section 1 of [Constant-gap](Constant-gap.md) on each prefix ending at $j$, multiplying ordinary dimension mass by $\exp(j f(u_j)-r f(z))$ on retained paths within the variance window. The true balanced density relative to this measure is at most $e^{C n/H^{12}}$ by (2). The child width is at most $3F$ at ranks of this block. Its true standardized gap changes $f(u_j)$ by at most $C H^{-25}$ by $|u f'(u)|\le1$. The variance exit itself costs at most $\exp(-c n w/H^{50}+C n\log H)$ by the unconditioned estimate of Upper with the inverse survival probability. This is negligible.

For any real $\tau$, testing one extra coordinate by $e^{\tau(X-\xi)}$ under the comparison measure costs at most $e^{C n/H^{19}}$ times the initial moment, by exchanging the next two coordinates as in (5) of Constant-gap. The bound for every child in (4), together with (1), justifies the exchange estimate even for $0\le u_j<h$. Thus the probability of an extreme width within the required mean window is at most
\[
              C\exp(-c n\eta^2+Cw/\eta+C n/H^{12})
\]
by the same argument as (6) of Constant-gap. This is at most $e^{-c'n\eta^2}$ after choosing $C_0$ large.

Up to first mean exit the tilted law has $|\mathbb E Y|\le C H^{-19}$ and $\mathbb E e^{|Y|}\le C H^4$, since $u_j\ge H^{-3}-H^{-7/2}>h$. Its accumulated mean drift in $u$ is $O(H^{-19})$. The log moment bound of the stopped centered sum is $C H^4 t^2/n$ for $|t|\le c n$ by the exponential remainder. Taking $|t|=c_0 n H^{-15/2}$ gives exit probability $\le 2 e^{-c n/H^{11}}$ for deviations of size $H^{-7/2}$. The comparison measure up to those first exits is dominated by the tilted law times $e^{C n/H^{19}}$ by (4)–(5). Including the cost $e^{C n/H^{12}}$ above proves (6).

