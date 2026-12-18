# A shape-dependent correction to the limiting multiplicity

Local research draft. Use the ordinary comparison and tail notation $a,b,\lambda=(L,\rho),r=b-1,D,T,S,\xi,G=a-\xi,x,F,w,H=\log b,p$ of [Relative-window](Relative-window.md). Let
\[
     l_i=\rho_i-\xi+(r+1-2i)/2,\qquad
     C_3=\frac{2\sum_i l_i^3}{r(r+1)(r+2)},\qquad
     V=x(1-1/r).
\]
Here $C_3$ and $V$ are the third centered moment and variance of a diagonal weight coordinate $X$. Let $\Phi$ be the standard normal distribution function.

**Theorem.** Suppose $w/H^2\to\infty$ and $G/\sqrt x$ is between two fixed positive multiples of $\sqrt H$. Then with $z=G/\sqrt x$,
\[
       p=(1+o(1))(1-\Phi(z))
                         \exp\left(\frac{C_3 z^3}{6 x^{3/2}}\right). \tag{1}
\]
In particular suppose $w\ge c H^3$ for a fixed $c>0$ and
\[
 \frac G{\sqrt x}=\sqrt{2H}
             +\frac{y-\frac12\log(4\pi H)}{\sqrt{2H}}
             +o(H^{-1/2})\qquad(y\in\mathbb R\ \text{fixed}).
\]
Then with $\gamma_b=C_3(2H)^{3/2}/(6 x^{3/2})$,
\[
       \boxed{\displaystyle
       \frac{b!\,T}{D}=\exp\{-\exp(-y+\gamma_b)\}+o(1).}             \tag{2}
\]
Here $\gamma_b$ is bounded and need not converge. We also have $T>0$ and $T\ge b^{100(b-a)}S$ eventually. In particular $w/H^3\to\infty$ gives the uncorrected limit in [Poisson](Poisson.md). The families in [Cubic](Cubic.md) show that the extra term can be nonzero with either sign.

More generally, under the hypothesis of (1) define $L_b=b(1-\Phi(z))\exp(C_3 z^3/(6x^{3/2}))$. Then $b!T/D=e^{-L_b}+o(1)$ in absolute error by [Logarithmic-window](Logarithmic-window.md). Indeed the functions $e^{-u}$ and $e^{-(1+o(1))u}$ differ uniformly by $o(1)$ for $u\ge0$. For diverging $L_b$ this substitution alone gives no relative claim.

## 1. A lattice saddle estimate

We first record a more general formula retaining the exact exponential tilt, valid even when $w$ is only a sufficiently large multiple of $H$. Write $K$ for the analytic log moment of [Contour](Contour.md) only within this note. Let $g=a+1-\xi$ be the first allowed centered lattice value. Fix $D_0>0$ and suppose
\[
              g\le D_0\sqrt{xH},\qquad g/\sqrt x\longrightarrow\infty,
                                \qquad w\ge A_{D_0}H .
\]
For a sufficiently large constant $A_{D_0}$ there is a unique small positive real $t$ such that $K'(t)=g$. Then
\[
 p=\frac{\exp(K(t)-t g)}{(1-e^{-t})\sqrt{2\pi K''(t)}}
          \left(1+O\left(w^{-1/2}+(t^2x)^{-1}\right)\right).        \tag{3}
\]

Indeed choose a small fixed $\delta$ in (5) of Contour, small enough for the estimates below. On a sufficiently small real interval about zero of radius $c/F$, $K''$ lies between $x/2$ and $2x$ by (1)–(2) of Contour. Since $Fg/x\le D_0\sqrt{H/w}$, choose $A_{D_0}$ large enough to get the asserted root with $t\asymp g/x$ and $tF$ within the small constant of (5) there. Put $V_t=K''(t)$. Under the tilted probability obtained by multiplying by $e^{t(X-\xi)-K(t)}$, the log characteristic function centered at $g$ on $|\theta|\le\delta/F$ equals
\[
              K(t+i\theta)-K(t)-i\theta g
                  =-V_t\theta^2/2+O(xF|\theta|^3).
\]
This uses the derivative bounds of Contour. By reducing $\delta$ the real part is at most $-c x\theta^2$ throughout. The difference of the characteristic function from the corresponding Gaussian integrates on this interval to at most $C xF\int|\theta|^3 e^{-c x\theta^2}d\theta\le C F/x$. The rest of $[-\pi,\pi]$ costs $O(e^{-c_\delta w})$ by (5) there and the missing Gaussian tail is exponentially small in $w$. Since $x\le C b^2$, increasing $A_{D_0}$ makes all these errors $O(F/x)$.

By lattice Fourier inversion we obtain, uniformly over all integers $j$,
\[
   \Pr_t(X-\xi=g+j)=
             (2\pi V_t)^{-1/2}\left(e^{-j^2/(2V_t)}+O(w^{-1/2})\right).
\]
Undo the tilt and sum over $j\ge0$. Replacing the Gaussian factor by one in the geometric sum costs relative $O(1/(t^2 x))$, by $1-e^{-v}\le v$ and the second moment of the geometric distribution. This proves (3), with the strict lattice cutoff included.

## 2. Extracting the cubic term

Now $w/H^2\to\infty$. We have $t=g/V+O(Fg^2/x^2)$ from the expansion of $K'$ and $|C_3|\le C xF$. In the quadratic part $Vt^2/2-tg$ the linear error at $g/V$ cancels. Thus
\[
           K(t)-tg=-\frac{g^2}{2V}+\frac{C_3 g^3}{6 V^3}
                                    +O(F^2 g^4/x^3).
\]
The last error is $O(H^2/w)=o(1)$. Replacing $g$ by $G$ changes the quadratic term by $O(\sqrt{H/x})$ and the cubic term by $O(F H/x)$, both $o(1)$. Replacing $V$ by $x$ costs $O((H+H^{3/2}/\sqrt w)/r)=o(1)$. Also $t=o(1)$, $t\sqrt{K''(t)}\sim z$ and $t^2 x\to\infty$. Hence (3) and the normal tail formula give (1).

Under the fine centering of (2), $b(1-\Phi(z))\to e^{-y}$. Since $|C_3|/x^{3/2}\le C/\sqrt w$, replacement of $z^3$ by $(2H)^{3/2}$ in the correction costs $O(\sqrt H\log H/\sqrt w)=o(1)$ and $|\gamma_b|=O(1)$. Apply Relative-window with $bp=(1+o(1))\exp(-y+\gamma_b)$ to obtain (2) and the comparison.

For a check inside the examples of Cubic, in a rectangle $(s^h,0^{r-h})$ direct summation gives
\[
                C_3=\frac{h(r-h)(r-2h)s(r+s)(r+2s)}
                                   {r^3(r+1)(r+2)} .
\]
For $s\sim r$, $h=k$ or $r-k$, $k=o(r)$, this is asymptotic to $+6k$ or $-6k$, respectively. At $H\sim c^2 k^{1/3}/4$ and $x\sim2k$, (2) therefore gives $\gamma_b\to\pm c^3/8$ in agreement with the direct tail calculation.

