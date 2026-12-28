# Internal review

The [proof](Proof.md) is a research draft. The review here is internal. Neither independent mathematical review nor formal verification is claimed.

## The link to ordinary multiplicities

The two products for the correction have identical highest possible weight before subtraction. Their difference has $x$ leading zeros in step-two coordinates, and its remaining highest weight is $D$. Cancelling factorials gives the displayed hook quotient. The first row hooks omit $y-x$. The recurrence from tableau corners in [audit.py](audit.py) obtains the distributions from descents and matches the products for 308 shapes, including both gap parities. A supplementary sample endpoint that originally included one extra entry at odd degree was corrected before these comparisons. The exhaustive sweep uses odd $y-x$, which always gives even $D$.

At the exceptional shape the middle difference is negative. The comparison of the full correction uses $E\ge2$, as required for $[E]U_2$ to contain $[E]$. The small $x$ cases use the earlier shifted identity separately. The new sign argument uses the [all-occupied theorem](../all-occupied/Proof.md#1-ordinary-multiplicities), with its own dependencies and finite checks.

## Coverage and arithmetic

For $N\le400$ the recurrence works modulo a power of two with a separate strict bound on the final coefficients. The driver recounts the indices in another order and compares fifteen polynomial samples from the original products. For the 342 smaller parameter choices above that size, the polynomial certificate tests whole strips. Zero arguments are included. Negative arguments use an absolute bound at the strip entrance, and the final even half-size subsets have a separate bound. The supplementary audit tests the partial fraction bounds at 31,545 arguments and the original products at eight larger shapes.

For $m\ge30$ the mean inequality starts at $\ell>L$, before choosing an integral estimate. The equal-length lists used for the central angles can be shortened by identical cancellations. Only the $m-2$ regular pairs are needed for the variance lower bound. All extra denominators are included for the error estimate. For the absolute phase bound the sign of the single-factor remainder matters, since this lets us bound a difference by the larger bound on its two sides. Both normalizations of the coefficient integral have positive scaling.

The outer angle argument keeps both sides of the strip and uses periodicity of the modulus to handle the edge at $2\pi N-4$. The last angle interval at positive lower $\alpha$ has infinite endpoint, implemented separately using the sine square bound. When $\alpha$ can approach zero there is an explicit argument past $10^4$. All claims using box bounds account for variation within a box. Numerical sampling alone would not establish these steps.

The [additional checks](audit.txt) use higher-order rational series at sample arguments. These are diagnostics. The proof of the rounding direction is by the recurrences and inequalities in the notes. In the integral estimate at $w\ge10$ the bound used is $18e^{-30}$ from integrating $(w^3/10)e^{-0.3w^2}$.

## Limits

The result here requires at least one final one. The tableau theorem has restrictions on the two shorter parameters. The draft does not imply arbitrary fake degree unimodality or the unrestricted Foulkes inequality.
