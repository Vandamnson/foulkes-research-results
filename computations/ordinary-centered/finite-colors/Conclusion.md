# Comparing the extracted coefficients

This completes the [transition claim](Scales.md). Work along the chosen subsequences. The possible final parts of logarithmic order zero may grow. The estimates below keep their inverse powers.

If $c$ stays bounded, all deficits are in the final group. The active positive variables and their required exponents agree in both calculations. Use the joint comparison or the conditioned comparison of [Inversion](Inversion.md). The two active leading factors cancel along with the final positive factors. The source multiplier is $z_*^q>0$ and the common final deficit scale satisfies $\sigma_Y/N\to C_*$, proving
\[
       T/S\sim z_*^{-q}(N C_*)^{qc}
          \frac{f^{(c^q,\beta)}/(qc+|\beta|)!}{f^\beta/|\beta|!}.
\]
In particular both coefficients are eventually positive and $T/S\to\infty$ since $c\ge2$. The same computation works with $\sigma_Y$ in place of $N C_*$ for growing $c$ of logarithmic order zero.

For arbitrary $c\to\infty$ with $c=o(N)$ we only need the lower bound from Inversion. Use all target radii, including the final ones, for the matching source indices. The new $q$ variables all have exponents $c$ and radii comparable to $c/N$. This follows from the real equations of [Scales](Scales.md) for active small indices or from the final radii of Inversion. The source is bounded by its ordinary raw weight multiplicity, before either highest weight or contraction restrictions.

In the joint case the raw source site coefficient, evaluated at these spatial radii, is at most
\[
       e^{-a\xi}\mathcal G_{d+q}(e^\xi,V_{\rm old})
             \le e^{E+\sigma\cdot W_0+o(1)}.
\]
Indeed allowing the new variables only increases the positive product, the extra width contributes $o(1)$ in logarithm, and $e^{q\xi}\le1$. In the conditioned case use [Sites, Section 2](Sites.md). The Gaussian exponents obey $L^S(j)-j\xi\le L(s)-s\xi+o(1)$ on the whole source range. The colored log product is at most the full target one plus $o(1)$ at $e^\xi$ by the same shell estimate and positivity. Equation (3) of Inversion supplies $\sigma\cdot W_0$ as before.

After multiplying by the corresponding inverse spatial powers and comparing to the target lower bound, we obtain for a fixed $C$ on each subsequence
\[
                  \frac{S}{T}\ \le\ a^C\left(\frac{C c}{N}\right)^{qc}.
\]
Here $N=a^{1+o(1)}$. Since $c\to\infty$ and $c=o(N)$, $c\log(N/c)/\log a\to\infty$. To see this split at $\sqrt N$. This proves $S/T\to0$ and completes the claim.

## Example with a tail of twos

Take $q=1,c=2,l=0,r=2$, $\mu=(m)$ and $m\to\infty$ with $m=o(a^2)$. Here $B=o(a)$ and $N\sim\sqrt m$. If $H/\log a$ diverges use [the free comparison, Section 4](../free-deficits/Comparison.md). Otherwise take a subsequence satisfying the logarithmic hypothesis of Scales. Its pressure at $z_*=1$ is the same one-dimensional integral and $C_*=\sqrt6/\pi$. In both regimes we get
\[
                          \frac{T}{S}\sim\frac{3m}{\pi^2}.
\]
The second set of [earlier exact checks](../free-deficits/ratios.txt) uses $m=\lfloor(2a/\log a)^2\rfloor$. It illustrates the need for a relative comparison at finite site and degree bounds. In the tied regime $m=a(a-1)/2$ the hypothesis $m=o(a^2)$ fails and the [earlier ratio](../small-base-rate/Comparison.md) gives the different equivalent $a^2/8$.

