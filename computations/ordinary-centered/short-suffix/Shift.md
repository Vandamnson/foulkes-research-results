# The shifted singleton calculation

Use the setup and scales of [Strip](Strip.md), now with
\[
             3a/2<m\le a^{2-\omega},\qquad
                 2\le k\le\sqrt m\,a^{o(1)} .
\]
Write the rows below the second as $\theta=(\alpha,\nu)$ by splitting at the gap of (2) there. The retained secondary list $\alpha$ can be empty. Write $p=|\nu|$. In particular $|\theta|\le\sqrt m\,a^{o(1)}=o(a)$ and $U=m^{1/4}a^{-\delta/2}$. We prove $S<T$.

## 1. The positive term

Use the exact identities (2)–(4) in [Singleton](../growing-height/Singleton.md) with $\theta$ as its secondary shape. They require only legal first rows and $m-a\ge k$, which hold here. Write $u$ for the long letter, $X$ for the retained secondary letters and $Y$ for the suffix. The count and layer summands are $A_j,B_j$ there and the two replacements are
\[
   u^j Q_\infty^\circ(u^{-1},u,X,Y),\qquad
   u^j Q_\infty(1,u,X,Y)\prod_i(1-X_i/u)^{-1}\prod_l(1-Y_l/u)^{-1}.
\]
Here $Q_f$ includes positive degrees through $f$ and $Q_f^\circ$ omits the mode $u$. The replacements leave a Schur-positive difference $L$ after extraction. Choose a horizontal strip of two boxes in $\theta$, possible since $k\ge2$, and let the remainder be $(\alpha',\nu')$ at the same cut. Then
\[
         L\ge [s_{(m-a,\alpha',\nu')}]P(1),                         \tag{1}
\]
where $P$ has degrees at least two as in Strip. The strict gap at the cut survives the two deletions.

Solve the spatial equations at $z_*=\exp(-a^{-3})$ just for $(m-a,\alpha')$, shifted for the polynomial Vandermonde on these letters. Write $x,y$ for the resulting long and secondary radii, $M=z_*(1-x)^{-1}\prod_i(1-y_i)^{-1}$, $B_0=M-z_*$ and $c=-\log x$. The proof of [Singleton, (5)](../growing-height/Singleton.md) uses only the retained rows and gives
\[
 M=\sqrt m\,a^{o(1)},\quad c=m^{-1/2}a^{o(1)},\quad
        \prod_i(1-y_i)^{-1}=a^{o(1)},\qquad ac\ge a^{\omega/2-o(1)}. \tag{2}
\]
The same proof covers an empty secondary list. The exponents are at least $U-2$. Use the spatial specialization of [Strip, Section 1](Strip.md) for the right side of (1), keeping $z_*$ fixed, omitting the cap and the $W$ factors. In detail [Prices](../growing-height/Prices.md) gives the spatial Hessian, frequency and separation estimates with no count displacement, as in Singleton, Section 2. The centers for [Extraction, (6)](Extraction.md) are $B(x,y)$ at the real point with $B=B_0$. They obey (3) of Dual for the original $\nu$ as well as for $\nu'$ by the gap argument of Strip. The bound $p^2/M\le a^{-\delta+o(1)}$ and the same complex variation follow from (2), using $\tau\le\min(\delta,\omega)/500$. The spatial loss (5) of [Alternation](../growing-height/Alternation.md) is sufficient on the complement. This proves the bound at $z_*$ with factors $D_{\nu'} B_0^{|\nu'|}$ and $x^{a-m}y^{-\alpha'}$. Schur positivity permits the bound at count radius one, with $P(1,x,y)/P(z_*,x,y)=1+o(1)$ as in Singleton.

For a single corner deletion $\kappa\to\kappa^-$, $D_{\kappa^-}\ge D_\kappa$ by inducing the smaller representation and using the one-box rule. The radii are at least inverse polynomial and at most two boxes changed. We conclude
\[
      L\ge \mathcal E\exp(-a^{o(1)}),\qquad
         \mathcal E=D_\nu B_0^p P(1,x,y)x^{a-m}y^{-\alpha}.          \tag{3}
\]

## 2. Errors after suffix extraction

Use (8) of Extraction in the secondary alphabet. The suffix cross factors, including the two fixed letters for this extraction, are those at $(1,u,X)$. The main Weyl factors cost $\exp(a^{o(1)})$ on the torus of radii $(x,y)$. We give details of the error estimates to avoid any dependence on a Vandermonde of order $\ell(\nu)$.

In this paragraph all series in $Y$ are scaled by $Y=L'/B_0$ and estimated in the power-sum norm of [Extraction](Extraction.md) at $p$, except for the principal site product to which (7) there is applied. For either $Q_\infty$ at count log radius $0$ to $c/2$ or $Q_\infty^\circ$ at $c$ to $3c/2$, the coefficient of $p_1(Y)$ in the log is the count radius times $M/z_*$ at positive radii. This exceeds $B_0$ by a relative $O(c+1/M+a^{-3})$, costing $1+o(1)$ after raising the ratio to $p$. For all higher terms (5) of Extraction follows by geometric summation, with the count tilt at most $e^{3cl/2}$ in log power $l$ as a multiplicative factor. The same bounds apply with any omitted top layers. At $Y=0$ the estimates of [Singleton, Section 3](../growing-height/Singleton.md) bound each product by $Q_\infty(1,x,y)\exp(a^{o(1)})$. Thus the unsigned Schur bound after including the cross factors is
\[
             D_\nu B_0^p Q_\infty(1,x,y)\exp(a^{o(1)}).              \tag{4}
\]
We may use this bound on count tails after removing the exponential tilt, by the graded form of (7) of Extraction. All marked layer estimates below also use absolute majorants before signed extraction.

At the initial count radii, the norm of the log of the product of the layers above $a$ is at most $\exp(-ac/3)$. Indeed the sum of the first powers is at most
\[
        e^{c-ac/2}(1-xe^{c/2})^{-1}
             \prod_i(1-y_i e^{c/2})^{-1}
             \sum_{j\ge0}(pe^{c/2}/B_0)^j .
\]
This increases every spatial log radius by $c/2$, using $\|h_j(L')\|_p=p^j$. The prefactor apart from the decay is polynomially bounded by (2). For log powers $l\ge2$ one can bound the sum at power $l$ by the $l$th power of the first bound, by nonnegativity after replacing the short alphabet by the single letter $p/B_0$. Thus omission of these layers gives an extra factor $O(\exp(-ac/3))$ in (4).

For $A_j$, keep $x^j$ outside. The omitted counts above $j$ give the extra factor $e^{-jc/2}$ by the tilt starting at $c$, and the cap costs the preceding bound. For $B_j$ write the new layer as $H_j$ as in Singleton. At count log radius $0$ or $c/2$ the first-power sum in that layer has norm at most
\[
           e^{c/2}x^j\prod_i(1-y_i/x)^{-1}
                                   (1-p/(xB_0))^{-1}
                           \le x^j a^{o(1)}.
\]
Consequently $H_j-1$ costs at most $x^j a^{o(1)}$ and its nonlinear part at most $x^{2j}a^{o(1)}$, by the same single-letter majorant. The count tail above $a$ costs $e^{-ac/2}$ in addition to the layer factor. At count one replacing the lower product $Q_{j-1}$ by $Q_\infty$ costs $O(\exp(-ac/3))$ besides the layer factor. Extending the linear term to all secondary degrees costs at most
\[
           x^j e^{-jc}\prod_i(1-e^{2c}y_i)^{-1}
                                   (1-p e^{2c}/B_0)^{-1}
                        \le x^j e^{-jc}a^{o(1)} .
\]
Here using absolute values in the power sums is valid since the site and layer logs have nonnegative coefficients at positive radii.

Thus (4) with the extra factor $x^j e^{-ac/4}$ bounds both replacement errors. Summing the geometric series from $j=a+1$, restoring the main inverse monomial and using $Q_\infty(1,x,y)/P(1,x,y)=1/W(x,y)\le\exp(a^{o(1)})$ gives
\[
                 |T-S-L|\le \mathcal E\exp(-ac/5)=o(L).
\]
This proves the assertion including the case with no retained secondary letters.

