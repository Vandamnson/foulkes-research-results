# Choosing the strip and the count

Use the notation of [Theorem](Theorem.md) and [Prices](Prices.md). We work on sequences in the strict range with $t=a^{o(1)}$. The spatial variables will always be at the saddle for the shifted exponents
\[
                  \ell_i(u)=\rho_i(u)+t-i .
\]
All are positive for $u>0$, since $D+u>0$ and $\mu_t\ge1$. The shift corresponds to using the polynomial Vandermonde instead of the Weyl product. These exponents are strictly decreasing even across ties of the unshifted parts.

## 1. A continuous crossing

For $a^{1/5}\le u\le n$ put
\[
       \xi_0(u)=\frac{a^\tau}{\sqrt u+\rho_1(u)/u},\qquad
              z_0(u)=e^{-\xi_0(u)} .
\]
We have $a^{-4}\le\xi_0(u)=o(1)$. Solve $E_i=\ell_i(u)$ at $z_0(u)$, and compare $g$ with $u$. Both are continuous. Since $\rho_1\ge k\ge a^{1/2+\delta}$, the first two lines of (1) of Prices and $1+Y\le M/z$ show that $M\gtrsim\sqrt k$ on this path. In particular $g>u$ at the left endpoint.

If $g\le n$ at the right endpoint choose any crossing $g=u$ on the path. Call this Case I. Otherwise take $u=n$ and decrease $z$ at these prescribed slopes until $g=n$, calling this Case II. Such a solution exists. In fact $g$ at fixed slopes has positive log derivative in $z$ by the Schur complement of the joint Hessian, which is positive definite by the exponent vectors. As $z\downarrow0$ it tends to zero at fixed finite input. Otherwise (1) of Prices bounds $M$ below by a positive constant, and $\ell_i\ge(M-z)y_i$ bounds all $y_i$, contradicting $M=z\prod_i(1+y_i)$.

At the chosen real $u,z$, (1) of Prices gives
\[
          u/(C\log a)\le M\le u+1+t,\quad
        E_i\asymp M y_i,\qquad
        Y\asymp \rho_1(u)/M .                                      \tag{1}
\]
In Case I, $z\to1$ and $M\ge c(1+y_1)(1+y_2)$. In particular $u\gtrsim\sqrt{\rho_1(u)}$, and
\[
 u^3\gtrsim \rho_1(u)\rho_2(u)\ge k(D+u).
\]
The last inequality uses $\rho_1(u)=\max(k,D+u)$ and $\rho_2(u)\ge\min(k,D+u)$. Thus in Case I
\[
      \frac{u^2}{D+u}\gtrsim
                 \left(\frac{k^2}{D+u}\right)^{1/3}
                         \ge a^{2\delta/3}.
\]
In Case II $u=n$ and $u^2/(D+u)\ge a^\delta$. In either case $u\gtrsim\sqrt{\rho_1(u)}$. If $m>3a$ then $\rho_1(u)\gtrsim m$, giving $u\gtrsim\sqrt m$. Otherwise $\rho_1(u)\le 3a$ and $u\gtrsim \sqrt k$. Consequently
\[
   u\ge a^{1/5},\qquad (u-1-t)a\ge |\mu|+m,\qquad
                  1+Y\le a^{1-20\tau}                              \tag{2}
\]
eventually. For the last bound one can use $Y\lesssim \sqrt m\log a$ in both cases since $\rho_1(u)\le m$.

We have $\xi\ge\xi_0(u)$. The count has the useful lower bound
\[
                      V\min(1,\xi)\ge a^{\tau/2-o(1)}.              \tag{3}
\]
Indeed $V\ge\sqrt g$. This suffices if $\rho_1(u)/u\le\sqrt u$ or $\xi$ is bounded below. In the remaining case $\xi Y\gtrsim a^\tau$. On the first axis the modes with exponent $2\le j\le \xi Y$ have $z x_1^j\ge e^{-2\xi}$, so each contributes $\gtrsim1/\xi^2$ to $V^2$ for $\xi\le1$. This proves (3).

## 2. Integer choice

Keep $z$ fixed and round $u$ up to $v=\lceil u\rceil$, retuning the spatial radii to $\ell_i(v)$. Only Case I requires retuning. The crossing and its ceiling lie in a closed unit interval with integral endpoints. As all $\mu_i$ and $D$ are integral, just one slope increases, by at most one. Denote its index by $j$. Throughout the change this slope is at least $u$.

The bounds (1)–(3) persist up to constants during retuning. Here are details to avoid assuming that the count stays close. Continue while $u/2\le g\le2u$. By Prices, $M$ stays between $c u/\log a$ and $C u$, $Y\lesssim \rho_1(u)\log a/u$, and $Y\gtrsim\rho_1(u)/u$. Thus (3) still holds. In Case I the bound $V^2\lesssim M\log a+z S_1/\xi$ gives $V\le u a^{o(1)}$ since $\rho_1(u)\lesssim u^2$. By (4) of Prices and Cauchy–Schwarz for the inverse spatial Hessian,
\[
         |d g/d\ell_j|
             \le V\sqrt{(H_{\rm spatial}^{-1})_{jj}}
             \lesssim V/\sigma_j\lesssim V/\sqrt u .
\]
The total change is $o(u)$, proving continuation. Moreover $V$ is comparable to its final value throughout this path. One way to see this is that the log radii move by $O(1/\sqrt u)$ in the scaled Euclidean norm using the current $\sigma_i$. This follows from the spatial lower bound in Prices and the same inverse estimate. Each $|\mathrm d\log x_i|$ is $O(1/(\sqrt u\,\sigma_i))$ per unit slope. Since $\ell_i\ge1$ and $\sigma_i^2\asymp\ell_i(1+y_i)$, we have $(1+y_i)/\sigma_i=O(1)$ for all $i$ by $M\gg1$. Hence the $y_i$ change by a relative $o(1)$, as does $M$ after summing over $t$ indices. In the series for $V^2$ truncate to the frequency box in [Prices, Section 2](Prices.md). Each weight there changes by a relative $o(1)$ and the omitted contributions are negligible at both endpoints by the same reserved exponential estimate. We conclude
\[
           E_i=\ell_i(v),\qquad |g-v|\lesssim V/\sqrt u+1 .         \tag{4}
\]
In Case II there is no rounding and $g=v$.

For $\rho_i(v)\le D+v$, $-\log x_i=\log(1+1/y_i)\ge1/(1+y_i)$ and $y_i\lesssim(D+v+t)\log a/v$. This proves (5) in Theorem, since $2\delta/3>20\tau$. In Case II the factors for degrees zero and one cost at most $(1+t)\log(1/(1-z))=a^{o(1)}$ in log by the bound on $\xi$.

## 3. Returning to count radius one in Case I

Write $L(s)=\log P(e^{-s},x)$ at the final spatial radii. Then
\[
       L(0)-L(\xi)-v\xi
          =\int_0^\xi s L''(s)\,ds+\xi(g-v).
\]
For $0<s\le\xi$ use $A_l-1\le S_1/l+(A-1-S_1)/l^2$ before summing the variance. This gives
\[
                  L''(s)\lesssim S_1/s + A(1+\log(1/s)).
\]
Here $A\lesssim u$, $S_1\lesssim t\rho_1(u)\log a/u$. Thus the integral and $\xi^2 V^2$ are at most $a^{2\tau+o(1)}$. By (4) this gives the bound $a^{3\tau}$ in Theorem. The estimate uses a cutoff adapted to the remaining longest row. A cutoff chosen from the original longest row alone can spoil (3).

