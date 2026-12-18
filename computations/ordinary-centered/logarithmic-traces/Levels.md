# A local estimate from adjacent weight levels

Local research draft. This note is independent of the complex deformations. Use a tail $\rho$ of size $m\le r^2$ at rank $r=b-1$. Its mean is $\xi=m/r$, its variance parameter is $x$, and its normalized width and scaled variance are $F$ and $w=x/F^2$ as in [Window](Window.md). Let $X$ be one coordinate of a weight of $\mathbf S_\rho\mathbb C^r$, sampled with weight multiplicity divided by dimension.

**Lemma.** Along any sequence with $w/\log b\to\infty$, let $\delta=\sqrt{\log b/w}$. For each fixed $D$ and uniformly on $t\in\mathbb Z-\xi$, $|t|\le D\sqrt{x\log b}$,
\[
 p_t=\mathbb P(X=\xi+t)
 =\frac{1+o(1)}{\sqrt{2\pi x}}\,
       \exp\left(-\frac{t^2}{2x}
                         +O_D\left(\delta(1+t^2/x)\right)\right).   \tag{1}
\]
In particular consecutive probability ratios tend uniformly to one on these intervals. The latter conclusion will use the recurrence below, since the exponent error in (1) need not tend to zero.

We have $x\ge w$, $w\le Cr$ and $x\le CrF$ by $m\le r^2$, $\rho_1\le2rF$ and $R\le rm$. Thus $x\le Cr^2/w$ and $\sqrt{x\log b}=o(b)$.

## 1. The recurrence

Use the restricted child variance $x'$ with its own mean. The cross term of [Transfer, (5)](Transfer.md) is
\[
                       C_t=(r^2-1)x-r(r-2)x'-r t^2/(r-1)
\]
on a child with removed coordinate $\xi+t$. The identity holds without integrality of the parent mean. Write $f_t$ for the dimension expectation of $\mathbf1_{X=\xi+t}C_t/(2rx)$. Tracing the maps $E_{ri}$ between consecutive levels in both directions, exactly as in Transfer, gives
\[
          f_{t+1}+\frac{t+1}{2x}p_{t+1}=f_t-\frac t{2x}p_t.         \tag{2}
\]
The normalized cross term equals
\[
               1-\frac1{2r}-\frac{r-2}{2x}(x'-x)
                                -\frac{t^2}{2(r-1)x}.
\]
By the unconditioned exponential estimate (3) of Transfer, derived from [Chain](../balanced-flags/Chain.md) and valid with noninteger means, $|r(x'-x)/x|\le C_M\delta$ except for probability at most $b^{-M-2}$, for any fixed $M$. In the stated interval the other errors are $O_D(\log b/r)=O_D(\delta)$. On the exception the normalized cross term lies between zero and $r$ by positivity and the scalar formula. Consequently
\[
               p_t=\beta_t f_t+e_t,\qquad
               |\beta_t-1|\le C_{D,M}\delta,\quad |e_t|\le b^{-M}.
                                                                    \tag{3}
\]
For example clamp $p_t$ to the interval of multiples of $f_t$ given by the two estimates. Only the additive error is then needed outside that interval.

## 2. Propagating the ratios

From (2) and (3),
\[
 \left(1+\frac{(t+1)\beta_{t+1}}{2x}\right) f_{t+1}
         =\left(1-\frac{t\beta_t}{2x}\right)f_t+O(b^{-M}).
\]
Start at the lattice point $t_0$ closest to zero, resolving a tie either way. The coefficients are $1+O_D(\delta)$, since $x\ge w$. For the outward step $t\mapsto t+1$ on the positive side, the logarithm of the homogeneous ratio is
\[
   -\frac{2t+1}{2x}
       +O_{D,M}\left(\delta\frac{1+|t|}{x}
                                 +\frac{1+t^2}{x^2}\right).
\]
For a step to the left use the negative logarithm of the forward ratio at $t-1$. Summing the errors gives $O_{D,M}(\delta(1+t^2/x))$. All outward ratios are at most one except possibly at the first step across zero. Accumulated additive errors are therefore $O(b^{1-M})$.

For fixed $A>0$ the resulting estimate on $|t|\le A\sqrt x$ has multiplicative error $1+o(1)$ relative to $f_{t_0}e^{-t^2/(2x)}$, with additive error $O(b^{1-M})$. The total probability of this interval is between $1-A^{-2}$ and one by the coordinate variance $x(1-1/r)$. Riemann sums followed by $A\to\infty$ give $f_{t_0}\sqrt{2\pi x}\to1$. Choose $M>D^2+12$ at the outset. The additive errors are then negligible even relative to the smallest predicted values throughout the original interval since $\sqrt x=O(b)$ and $\delta\to0$. This proves (1). The individual homogeneous ratios are $1+O_{D,M}(\delta)$, so (3) and the negligible additive errors also prove the consecutive ratio assertion.

## 3. A tail consequence

For any fixed $c>0$,
\[
                 \mathbb P(X>\xi+c\sqrt{x\log b})
                                    = b^{-c^2/2+o(1)}.             \tag{4}
\]
For the lower bound sum (1) over an interval of length $\sqrt{x/\log b}$ immediately above the threshold. This length tends to infinity. For the upper bound sum to $D\sqrt{x\log b}$ with $D>c$ fixed, using at most $O_D(\sqrt{x\log b})$ terms. Beyond it the exponential moment estimate (2) of Chain gives at most $\exp(-c_0 D^2\log b)$ for sufficiently large $b$ at fixed $D$, because $w/\log b\to\infty$. Choose $D$ large in terms of $c$. This proves (4) with the stated leading constant.

