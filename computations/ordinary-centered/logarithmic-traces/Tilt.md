# The logarithmic size of a capped weight space

Local draft for review. This estimate refines the survival bound of [Separated](Separated.md). It supplies a probability cost when the cap is only a constant number of standard deviations above the mean. The power 50 in the hypothesis is used for margins in the uniform estimates.

Use a global parameter $b$, $H=\log b$, number of sites $n\le b$, degree $a\le b$, and a full label $(L,\rho)$ of size $an$ and length at most $n$. In tail rank $r=n-1$ let $\xi=|\rho|/r$, $x=v_r(\rho)$, $\sigma=\sqrt x$, $F\ge B_r(\rho)$, $w=x/F^2$. Write $D=D_r(\rho)$, $K$ for the full balanced weight multiplicity, and $z=(a-\xi)/\sigma$. Let $\varphi,\Phi$ denote the standard normal density and distribution function.

**Proposition.** Uniformly when $w\ge H^{50}$ and $z\ge2$,
\[
              \log(K/D)=r f(z)+O(r/H^4),\qquad
 f(z)=\min_{\beta\in\mathbb R}\log\left(e^{\beta^2/2}\Phi(z-\beta)\right).
                                                                    \tag{1}
\]
We will also use the upper bound with the linear extension of $f$ below one for all $z\ge0$. The result is about the ordered multiplicity.

## 1. The one-variable minimization

Let $M(u,t)=\int_{-\infty}^u e^{t y}\varphi(y)\,dy=e^{t^2/2}\Phi(u-t)$. For $u\ge1$ write $\beta(u)$ for the minimizing $t$ in (1). The logarithm is strictly convex in $t$ since its second derivative is the variance under the tilted truncated density. The mean is negative at $t=0$ and tends to $u$ as $t\to+\infty$, giving a unique positive minimizer. Integration by parts gives
\[
         \beta(u)=\frac{e^{\beta(u)u}\varphi(u)}{M(u,\beta(u))}
                 = f'(u),\quad
         \operatorname{Var}_{u,\beta(u)}(Y)=1-u\beta(u),\quad
              \beta'(u)=-u\beta(u)/(1-u\beta(u)).
\]
The last identity follows by differentiating the zero first moment at the minimum. In particular $u\beta(u)<1$ and $f$ is increasing and concave. The minimum $M$ is bounded away from zero uniformly on $[1,\infty)$ by integrating over $[-1,0]$. Thus $\beta(u)=O(\varphi(u))$ and the second derivative of $f$ is bounded there. Also $f(u)\to0$ at infinity.

Extend $f$ by its tangent at 1 to $[0,1]$, and put $\beta=f'$ throughout. Hence $-C\le f\le0$ and $f'$ is Lipschitz. We have
\[
                         \log M(u,\beta(u))\le f(u)\quad(u\ge0).    \tag{2}
\]
Below one this follows by concavity of $\log\Phi$ and the tangent at one for fixed tilt $\beta(1)$. Indeed $(\log\Phi)'(t)=\varphi(t)/\Phi(t)$ has negative derivative since $t\Phi(t)+\varphi(t)=\int_{-\infty}^t(t-y)\varphi(y)\,dy>0$.

## 2. A uniform local estimate for tail rows

Run ordinary dimension restriction from rank $r$ to $j_0=\lceil r/H^5\rceil$. At current rank $j$ write $x_j,\xi_j$ for the row parameters. For every row in this interval the width is at most $C H^5 F$ by interlacing and $j\ge c H^{45}$. By the stopped martingale argument of [Upper, Section 1](Upper.md),
\[
  \Pr(\exists j\ge j_0:\ |x_j-x|>x H^{-7})
                   \le 2b\exp(-c r w/H^{29}).                     \tag{3}
\]
For clarity, at a step of rank $j$ a unit change of a removal coordinate changes the child variance by at most $C rF/j^2$. Up to first exit the conditional logarithmic moment of the variance increment is bounded by $C t^2 x r^2F^2/j^4$ by (5) of [Chain](../balanced-flags/Chain.md), valid when $|t|\le c r/(F^2 H^{15})$. The sum of the quadratic coefficients is at most $C x F^2 H^{15}/r$. Use $|t|=c_0r/(F^2H^{22})$ and both signs. This proves (3).

On a row inside this window put $Y=(d-\xi_j)/\sigma$, where $d$ is the next removed coordinate, and $u=(a-\xi_j)/\sigma$. For $u\ge0$,
\[
 \begin{split}
 Z_j &:=\mathbb E[\mathbf1_{Y\le u}e^{\beta(u)Y}]
                          =M(u,\beta(u))+O(H^{-6}),\\
 \mathbb E[\mathbf1_{Y\le u}Y e^{\beta(u)Y}]&=O(H^{-6})\quad(u\ge1).
 \end{split}                                                       \tag{4}
\]
The same estimates hold when sampling $d$ from **any one interlacing child of the current row**, while retaining $\xi_j,\sigma,u$ in the test. Indeed the change of mean is at most $C H^5 F$ and the change of variance is at most $C H^{10}F^2$ by the deterministic estimate of [Window, Section 2](Window.md) applied at the current rank. After standardization these errors are $O(H^{-20})$ or smaller.

Here are quantitative details to justify (4) independently of any unspecified rate in [Levels](Levels.md). For a test row of rank $s$ (current or child) write $v_*$ for its variance, $B_*$ for its true width. We have $v_*/B_*^2\ge c H^{40}$, $s\ge c H^{45}$, $\sqrt{v_*}\le C b^2$ since all original parts are at most $b^2$. At lattice deviations $|t|\le 2H\sqrt{v_*}$ from its own mean, the recurrence (2) of Levels applies. Its normalized cross-term masses satisfy
\[
          p_t=\beta_t f_t+O(e^{-H^6}),\qquad \beta_t=1+O(H^{-15}).
\]
In fact (3) of [Transfer](Transfer.md) makes the unconditional exception to $|s(v_*'-v_*)/v_*|\le H^{-15}$ at most $2e^{-c H^{10}}$, and $t^2/((s-1)v_*)=O(H^2/s)$. The cross term divided by $2s v_*$ is at most $s$ everywhere. In the notation of Levels, $f_t$ and $\beta_t$ here are unrelated to the continuous functions of Section 1.

Iterating the recurrence outward from the central lattice point gives the Gaussian factor $\exp(-t^2/(2v_*))$ with multiplicative error $1+O(H^{-12})$, since the logarithmic error summed to $2H\sqrt{v_*}$ is $O(H^{-15}(1+H^2)+H^3/\sqrt{v_*})$. The additive errors stay $O(b^3 e^{-H^6})$. Outside this range the probability is at most $C e^{-c H^2}$ by the exponential moment of Chain. Normalizing the lattice sum gives the Gaussian atom approximation with relative error $O(H^{-12})$ on the stated interval, using $\sqrt{v_*}\ge c H^{20}$ and the mesh error $O(1/\sqrt{v_*})$. For the test functions in (4), $e^{\beta(u)y}\le e$ on $y\le u$ and the negative tail is controlled by the same exponential moment. Riemann sums against the Gaussian have error $O(1/\sqrt{v_*})$ because the products with the Gaussian density have uniformly bounded total variation, including the cutoff jump. Changing center and scale to $\xi_j,\sigma$ costs $O(H^{-7})$ in the normal integrals by the mean and variance estimates, for instance by integrating derivatives of the shifted and scaled densities against $1+|y|$. This proves (4). Under the tilted probability normalized by $Z_j$ the second moment of $Y$ is bounded uniformly and its exponential moments at parameters of absolute value at most one are bounded uniformly, by Chain and the lower bound on $Z_j$.

## 3. A potential for the whole path

Keep the initial $\sigma$ fixed in every $u_j=(a-\xi_j)/\sigma$. For a deletion of degree $d$ at rank $j$,
\[
                  u_{j-1}=u_j+\frac{Y}{j-1}.
\]
Under the condition $d\le a$, the new $u_{j-1}$ need not be nonnegative. For the following upper bound retain only steps admitting the full interlacing condition (1) of Separated. They necessarily have $u_{j-1}\ge0$ because the new full label has first row at least its mean $a$. By concavity,
\[
       (j-1) f(u_{j-1})-j f(u_j)
                             \le -f(u_j)+\beta(u_j)Y.              \tag{5}
\]
Give an ordinary dimension step the multiplier equal to the exponential of the left side when retained, zero otherwise. The outgoing row sum is at most $1+C H^{-6}$ on rows within the variance window by (2) and (4). Restricting to nonexiting paths and telescoping the multipliers, survival to $j_0$ has dimension probability at most $\exp(r f(z)+C r H^{-6}+C j_0)$. Adding the unconditional bound (3) costs a negligible amount since $w\ge H^{50}$ and $f\ge -C$. This proves the upper bound even for $0\le z<2$.

For the lower bound at $z\ge2$, use the probability transition proportional to $\mathbf1_{d\le a} e^{\beta(u_j)Y}$ times the ordinary dimension law until exit from the variance window or $u_j<3/2$. Before stopping, the transition density is at most a constant by (4). Thus the probability of a first variance exit before or at the stop is at most $C^r$ times (3). Under this probability transition the conditional drift of $Y$ is $O(H^{-6})$ by (4). The sum of the absolute conditional drifts of the increments of $u_j$ is $O(H^{-6}\log H)$ and the sum of their conditional variances is $O(1/j_0)$. The stopped martingale maximal inequality shows that the probability of ever reaching $u_j<3/2$ is $o(1)$. Also $\mathbb E\sum Y^2/(j-1)=O(\log H)$ before stopping. With probability at least $1/2$ there is no exit and this sum is at most $H$.

Every step of these paths satisfies both full-label conditions. Indeed $L'=a+(j-1)\sigma u_{j-1}$, whereas the current top tail part is at most $\xi_j+2rF\le a+2rF$. Since $j-1\ge j_0$ and $\sigma/F\ge H^{25}$ the first quantity dominates the second. By Lipschitz continuity of $f'$ the left side of (5) differs from the right side by at most $C Y^2/(j-1)$. By (4) the logarithm of the Radon–Nikodym derivative of the tilted path law with respect to ordinary dimension on these paths is consequently at most
\[
                     j_0 f(u_{j_0})-r f(z)+C r H^{-6}+C H .
\]
The ordinary probability of the indicated paths is at least $\tfrac12\exp(r f(z)-C r H^{-6}-C H)$. From each such terminal label, the probability of full survival is at least $\exp(-C j_0 H)$. Indeed the full balanced weight is maximal, the full dimension dominates the terminal tail dimension by interlacing, and at most $(1+b^2)^{j_0+1}$ weights can occur. Apply (2) of Separated. The cost is $O(r/H^4)$, proving (1).

