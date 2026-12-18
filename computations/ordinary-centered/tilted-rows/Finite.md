# Using the finite character for the tilt

Under the hypotheses of [Saddle](Saddle.md), put $m=|\alpha|$ and define
\[
 K_n(h)=\frac1n\log\!\left(\frac{R(e^{h/d})}{D^n J/n!}\right),
                \qquad B_n(h)=K_n''(h)|_E .
\]
Use the local real branch. There is a solution $h_n\in E$ near the limiting tilt of
$\nabla K_n(h_n)=(\alpha+\rho)/(nd)$.
The following alternative form has relative error $O(1/n)$:
\[
 [s_\alpha]R=
   R(e^{h_n/d})e^{-\langle\alpha+\rho,h_n\rangle/d}
      \frac{\sqrt r\,\Delta_d(h_n)}
       {(2\pi n)^{(r-1)/2}d^{r-1+r(r-1)/2}\sqrt{\det B_n(h_n)}}
                              (1+O(1/n)).                          \tag{1}
\]
This alternative is useful because the dimension and variance of the individual symmetric power approach their continuum limits slowly for small $d$.

## Proof

Take a real ball containing a fixed enlargement of the compact set of limiting tilts in Saddle. On a smaller complex neighborhood in [Factor](Factor.md), $H_n$ stays bounded away from zero and has positive real part by its real lower bound and uniform complex derivative bounds. Therefore $K_n=K+n^{-1}\log H_n$ has derivatives of every fixed order differing from those of $K$ by $O(1/n)$ on a still smaller complex neighborhood. In particular $B_n$ is uniformly positive definite on the real ball for large $n$. The gradient target differs from the limiting one by $O(1/n)$ because $m-nd=|\beta|=O(n)$.

Minimize $K_n(u)-\langle(\alpha+\rho)/(nd),u\rangle$ on a fixed small closed ball in $E$ about the limiting tilt. The gradient there at its center has size $O(1/n)$ and the Hessian is bounded below, so the minimizer is interior and $h_n-h=O(1/n)$. By homogeneity the full gradient sums to $m/(nd)$, giving the full equation. The transposition argument in Saddle now gives $\Delta(h_n)\ge c m^{-r(r-1)/2}$. Also $\Delta_d(h_n)/\Delta(h_n)$ is uniformly bounded above and below by positive constants by the real mean value theorem on each factor.

Repeat the coefficient integral in Saddle with $K_n$ and the full gradient as the centering vector, keeping $\Delta_d$ in the analytic amplitude. The extra phase involving $|\beta|$ is absorbed by the exact gradient equation. The outer bound is unchanged up to a fixed constant since $H_n(h_n)$ is bounded below. For the inner integral, extend to a complex neighborhood as in Saddle, writing $w$ for the varying tilt. The integrand to first order after extracting the real Gaussian (or its analytic continuation) is
\[
  \Delta_d(w)+\frac{i}{\sqrt n}
   \left(D\Delta_d(w)[u]-\tfrac16\Delta_d(w)D^3K_n(w)[u,u,u]\right).
\]
The term in parentheses is odd in $u$, so its integral on the symmetric ball is zero. The remaining error is bounded after including the Gaussian by
$C n^{-1}(1+\|u\|^8)e^{-c\|u\|^2}$ for $\|u\|\le n^{1/16}$, by Taylor expansion with uniformly bounded derivatives and $\|u\|^3/\sqrt n=o(1)$. This gives $O(1/n)$ absolute error uniformly on the complex neighborhood. It is alternating and hence division by $\Delta$ preserves that order on the real ball by [Saddle, Section 3](Saddle.md). This proves (1).

The numerical diagnostics [tilts](tilts.txt) and [finite](finite.txt) use the same exact rank-three coefficients and compare the two choices of tilt. The finite tilt improves the examples at $n=d=12,18,24$. At $n=d=6$ neither formula is uniformly reliable. The asymptotic constants in these statements are not effective.

