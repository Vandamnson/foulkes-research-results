# Subquadratic second rows after retaining the full site coefficient

Use [the proposed theorem](Theorem.md) along a sequence with $r=a^{o(1)}$, $0<\delta\le1/10$, $a<b<a^2$ and $m\le a^{2-\omega}$ for some fixed $0<\omega\le1/10$. We prove $S\le T$. Use the finite strip inequalities (2)–(3) in [the growing-height comparison](../growing-height/Theorem.md). They follow from [Peng, Section 2](https://hexagonmath.org/pdf/2612.01518v1#page=5).

Reduce as in the beginning of [the short-suffix proof](../short-suffix/Strip.md). Indeed the total height is still $o(a)$. If $m\le a$ there is no increase in the inner degree on the source path. At $a<m\le 3a/2$ use [finite cancellation](../binary-asymptotics/Growing-tails.md) when the total below row two is at most $a/4$. Otherwise $k\ge a^{1-o(1)}$, since the suffix after $r$ has size $o(a)$. For $m>3a/2$ we may take $k\ge2$ by column cancellation there.

Now $A=\sqrt m$, and we set
\[
       U=A a^{-\delta/2},\qquad \epsilon=\delta/6 .
\]
Split $\mu=(m,k,\ldots)=(\alpha,\nu)$ in a gap of length at least $U/(r+1)$ in $[U,2U]$. Such a gap exists by the assumed bound $A a^{-\delta}$ on the rows after $r$. Write $d=\ell(\alpha)$, $s=\ell(\nu)$, $p=|\nu|$. Then
\[
 d=a^{o(1)},\quad s\le U a^{-2\epsilon},\quad
 p\le U a^{o(1)},\quad \alpha_d\ge U,\quad
                      \alpha_d-\nu_1\ge U a^{-o(1)}.                \tag{1}
\]
Take $k\ge a^\sigma A$ for now, with $0<\sigma\le\min(\omega,\delta)/100$, and $\tau=\sigma/50$. Both $m,k$ are retained.

## 1. Finding the new saddle

For the strip product use $P=P_\infty$ and $Q=P K_\nu$ as in [Sites](Sites.md). All derivatives use log coordinates. Denote the count and spatial slopes of $\log Q$ by $g,E_i$. Use $V^2$ for the count variance of $\log P$ and $\sigma_i=\sqrt{M y_i(1+y_i)}$ as in [Prices](../growing-height/Prices.md). We construct the choice of [the earlier strip argument](../growing-height/Choice.md) with $\log Q$ replacing $\log P$.

Put $n=a+1,D=m-n$. For $A a^{-\epsilon}\le u\le n$ let
\[
 \rho_i(u)=\max(\alpha_{i+1},\min(\alpha_i,D+u)),\quad
 \ell_i(u)=\rho_i(u)+d-i,\qquad
 \xi_0(u)=\frac{a^\tau}{\sqrt u+\rho_1(u)/u},\quad z_0(u)=e^{-\xi_0(u)}
\]
with $\alpha_{d+1}=0$. Thus $D+u\gg U$ by a power and the greedy strip uses no suffix boxes. Also $\rho_1(u)\ge m a^{-o(1)}$ by $D\gtrsim m$ when $m>3a/2$, or by $k\ge a^{1-o(1)}$ in the remaining case when $m\le3a/2$.

At $z=z_0(u)$ solve $E_i=\ell_i(u)$. To justify existence start with $\log P$ and increase the multiplier of $\log K_\nu$ from zero to one. The pure solution exists by Prices and has $M\ge A a^{-o(1)}$ by its first slope, the bounds (1) of Prices and $1+y_1\le M/z$. More explicitly the upper bound for the slope first gives $\rho_1\lesssim(M+\log a)M$ since $z\to1$. Throughout continuation while $M\ge A a^{-\epsilon}$, [Sites, (4)](Sites.md) applies since $p/M\le a^{-2\epsilon+o(1)}$. The spatial slopes of the interpolated log satisfy
\[
               E_i\asymp M y_i,\qquad
  E_i=(M-z)x_i+O(M x_i^2+p a^{o(1)} x_i)\quad (x_i\le1/2).          \tag{2}
\]
Here and in the continuation use $E_i$ for the current slopes. Positivity of the coefficients of $K_\nu$ implies a positive semidefinite log Hessian, since it is a covariance matrix. The pure Hessian is positive definite. Ordering follows by symmetry and strict convexity. No point can reach $M=A a^{-\epsilon}$ by the same first slope bound. We have $M$ polynomially bounded since the sum of the pure slopes is at least twice the pure count, which is at least $M-z(1+d)$ by Prices. This upper bound also follows before invoking Sites. By (2) all $y_i$ remain bounded above and below by fixed powers of $a$. Thus continuation is compact for each input. Strict convexity gives uniqueness and continuity, including through piecewise linear changes of the slopes.

The count satisfies
\[
          M-z(1+d)\le g\lesssim M\log a+p .
\]
At the left endpoint $g>u$ eventually. If $g\le n$ at the right endpoint use a crossing $g=u$ (Case I). Otherwise keep the slopes at $u=n$ and decrease $z$ until $g=n$ (Case II). During the latter continuation $g\ge n$ forces $M\gtrsim n/\log a$ by the pure count bound and $\deg_Z K_\nu\le p$. This guarantees (2) and compact spatial radii for each fixed input. It also bounds $z=M/\prod(1+y_i)$ away from zero for that input. The count decreases strictly by the joint Schur complement, so the solution exists. All prices here have $-\log z\ge a^{-4}$.

At the chosen solution
\[
     u/(C\log a)\le M\lesssim u,\qquad
       M\ge A a^{-o(1)},\quad
                  Y_{\max}\asymp \rho_1/M.
\]
In Case I use $M\gtrsim(1+y_1)(1+y_2)$ and (2) to obtain $u^3\gtrsim k(D+u)$, since $\rho_1\rho_2\ge k(D+u)$. Thus $u^2/(D+u)\gtrsim a^{2\sigma/3}$, and in Case II $u^2/(D+u)\ge a^\omega$. In particular
\[
   1+Y_{\max}\le a^{1-20\tau},\qquad
            V\min(1,-\log z)\ge a^{\tau/2-o(1)} .                  \tag{3}
\]
For the first statement use $Y_{\max}\lesssim A a^{o(1)}$. For the second $V^2$ is at least the pure count $g-O(p)\sim u$. The pure axis argument in Section 1 of Choice applies when $\rho_1/u>\sqrt u$ and $\xi=-\log z$ is small, since $\xi Y_{\max}\gtrsim a^\tau$.

## 2. Rounding and the comparison

Round $u$ up to $v$ and retune $\ell_i(v)$ at fixed $z$. Only Case I requires this. The spatial Hessian lower bound in Prices persists by positivity and the joint upper bound persists by (4) of Sites. In particular the count variance for $Q$ is $(1+o(1))V^2$. During the unit retuning the only varied slope has size at least $u$, so the inverse spatial Hessian bound gives $|d g/d\ell_j|\lesssim V/\sqrt u$. The proof of [Choice, Section 2](../growing-height/Choice.md) now gives
\[
         |g-v|\lesssim V/\sqrt u+1,\qquad
  v(-\log x_i)\ge a^{20\tau}\quad\text{if }\rho_i(v)\le D+v .
\]
Indeed the pure variance remains comparable along the retuning by that proof, using (2), (3) and the same pure frequency cutoff. In Case I with $L(s)=\log Q(e^{-s},x)$,
\[
             L(0)-L(\xi)-v\xi\le a^{3\tau}.                         \tag{4}
\]
Use the integral of $sL''(s)$ and the count residual as in Section 3 of Choice. The additional integral is bounded by $p a^{o(1)}\xi^2\le a^{2\tau+o(1)}$ by Sites applied along $[0,\xi]$, since $p=o(u)$ and $\xi\le a^\tau/\sqrt u$. Keeping the **full** count residual here is essential.

The finite rank condition $(v-1-d-s)a\ge|\mu|+m$ follows from $v\ge A a^{-o(1)}$, (1) and $A/a\le a^{-\omega/2}$. Hence
\[
 M_{a+1,a}-M_{a,a}\ge [Z^v s_{(\rho(v),\nu)}]W P_a
       \ge e^{-a^{o(1)}}\,Q(z,x) z^{-v} x^{-\rho(v)} .              \tag{5}
\]
Here $M_{n,f}$ holds the lower rows $\mu$ fixed and $W$ is the first-letter Weyl product. For the analytic inequality, use the split Weyl identity [Extraction, (8)](../short-suffix/Extraction.md). The real centers $B(1,x)$ have the required separation from $\nu_1$. For $x_i\le a^{-\epsilon}$ use (2) with $\rho_d(v)\ge\min(\alpha_d,D+v)$ and (1). For $x_i>a^{-\epsilon}$ use $B x_i\gg U$ by a power. All retained slopes are at least $U$, so the centers change relatively by $O(a^{-3\tau/8+o(1)})$ on the chart of Prices, by summing the geometric first moments there. Capping costs an exponentially small relative error in the pure and site factors by [Stability, Section 2](Stability.md), also in the linear term $B$. The capped product has the same upper bounds on the coefficients of its suffix log. Thus [Sites, (5)](Sites.md) leaves the symmetric amplitude
\[
             (1+o(1))W(x)\,r_\nu(B(1,x))
\]
after dividing by $Q$. Here $B(1,x)$ in the argument of $r_\nu$ means the scalar $B=B(z,x)$ times the list $(1,x)$.

Apply [Alternation](../growing-height/Alternation.md) to $\log Q$ on the retained list. The Hessian and scaled third derivative estimates are those of Prices with the bounds of Sites, Section 2. The residual just proved supplies its linear error. Hence the same moving-gradient integral, division by the retained Vandermonde, Gaussian evaluation and maximum principle apply. The amplitude is positive at the center with absolute log at most $a^{o(1)}$. On the complement use the pure loss of Section 3 of Alternation and (6) of Sites at the real radii. All other logarithmic costs are subpower after factoring out the full $K_\nu(z,x)$. This proves (5).

For the degree increments follow [the horizontal suffix summation](../short-suffix/Strip.md), Section 2. Its price saving $\exp(-a^{20\tau})$ is unchanged. The inverse factor in that sum is allowed in (6) of Sites at $C_*=B x_d$, also when $B$ increases on taking $z$ to one or restoring singleton sites. In Case I the upper product including the suffix is therefore at most $Q(1,x)\exp(a^{o(1)})$, with (4) controlling its ratio. In Case II adding suffix singleton sites costs $O(p a^{o(1)}/M)=o(1)$ in log by Stability, and the main empty and singleton factors cost $\exp(a^{o(1)})$. The upper product including the suffix is then at most $Q(z,x)\exp(a^{o(1)})$ before the count power. As $v=n$ in that case the remaining count ratio is $z^2\le1$. Thus the sum of degree increments divided by the left side of (5) is at most
\[
             \exp(-a^{20\tau}+a^{3\tau}+a^{o(1)})=o(1).
\]
This proves strict comparison under $k\ge a^\sigma A$. The remaining range is handled in [the shifted argument](Shift.md).

