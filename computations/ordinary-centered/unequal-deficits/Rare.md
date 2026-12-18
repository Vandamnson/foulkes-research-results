# Schur extraction in deficit coordinates of sublinear size

Local research draft, 15 December 2026. We give a common supplement to the two local integral calculations of [Harmonic products](../harmonic-products/README.md). The point of this supplement is that a positive deficit may grow arbitrarily slowly, and some deficits can stay bounded. A uniform power loss in the main size cannot be paid for by an estimate on the smallest angular scale.

## 1. Setup

Let $N\to\infty$ be the main size. In both applications it is bounded above and below by fixed positive powers of the original size, up to constant factors. There are finitely many real tilt coordinates $\theta$ for the main integral. The positive variables and the main deficit variables have real radii bounded above and away from zero. Append a fixed number of deficit variables $Z$ with prescribed partition $\nu$ and $\nu_i=o(N)$. The normalized logarithm of the product **before** alternants and contractions is denoted by $F_N(\theta,Z)$. We use logarithmic coordinates for $\theta$ with the scales specified by the application, and ordinary coordinates at $Z=0$.

We need the following properties, verified in [Finite](Finite.md) and [Variable scales](Scales.md).

* On a fixed complex neighborhood of $(\theta_*,0)$ the functions $F_N$ converge analytically, locally uniformly with derivatives. They are symmetric in the extra variables. Write $F$ for the limit, with $\nabla_\theta F(\theta_*,0)$ the limiting main slope, strictly positive definite main Hessian, and $A=\partial_{Z_1}F(\theta_*,0)>0$ if there are extra variables. The finite main linear terms, including the within-block centered Weyl shifts, divided by $N$ converge to the main slope. The total degree identity includes the extra deficits.
* The main angular coordinates near zero are imaginary displacements of $\theta$. There the extra angles can be taken as independent unscaled arguments of $Z$. Off a fixed small main neighborhood the ratio of the modulus of the product to its real value is at most $e^{-cN}$ for some $c>0$, uniformly in all extra angles. This estimate holds using only modes with zero extra exponents. Angle volumes and normalization factors outside the product cost at most powers of $N$.
* The rescaled main amplitude consists of alternating factors in groups of interchangeable coordinates times analytic factors. It is uniformly bounded locally with derivatives. At the limiting point it is nonzero after division by the differences within groups of coinciding limits. For each such group, the shifted slopes in its finite critical equations have positive successive differences bounded below by an inverse power of $N$. The product, centered equations as functions of their tilt point, and main local integration ball respect these permutations. All claims on the amplitude here exclude the factors involving the extra variables.

**Claim.** Under these hypotheses the same leading logarithmic rate at scale $N$ as at the main critical point holds, evaluated with the limiting main slopes. This includes positivity of the extracted multiplicity for large indices. Keep the actual site number for any prefactor such as $s_a^n$. There is no need for a separate valid partition obtained by deleting $\nu$.

## 2. Groups and finite equations

Take subsequences so each extra part stays fixed or tends to infinity, and all ratios between growing parts converge in the extended sense. Group the growing parts by comparable size, writing $B_g$ for the largest in group $g$, and $b_i=\lim\nu_i/B_g>0$ within that group. The group sizes in this sense decrease by ratios tending to zero. Use
\[
                   Z_i=(B_g/N)e^{t_i},\qquad i\in g.
\]
Keep a final fixed partition $\omega$ of bounded parts, with variables $W/N$. Zero parts may be dropped. An empty growing list or empty fixed list is allowed.

In the normalized Weyl factor $\prod_{i<j}(1-Y_j/Y_i)$ use centered alternants and centered weight shifts inside each group, and keep exactly $1-Y_j/Y_i$ across groups. Here $Y$ includes the main deficits, the growing groups and the final fixed group in that order. This factorization follows directly from the product over pairs. Cross factors involving different orders of magnitude converge to one in the indicated neighborhoods. The same is true for every contraction factor involving an extra letter. For the fixed group keep its normalized Weyl factor in $W$.

Set $W=0$ in the logarithm to define the finite critical equations in $(\theta,t)$. Write $G=N F_N(\theta,Z,0)$ for this log product, with the last argument indicating the fixed group. In the main coordinates use the given shifted slope, that is $\nabla_\theta G$ equal to the full main linear term. Use
\[
               B_g^{-1}\partial_{t_i}G
                    =(\nu_i+\rho^{(|g|)}_i)/B_g,\qquad i\in g
\]
with indices restarted at one within the group and $\rho^{(k)}_i=(k+1-2i)/2$. The left sides converge locally with derivatives to $A(\theta)e^{t_i}$ where $A(\theta)=\partial_{Z_1} F(\theta,0)$. The main equations after division by $N$ converge independently of $t$. Their joint limiting Jacobian is block triangular with invertible diagonal blocks. Hence a real solution exists converging to $(\theta_*,(\log(b_i/A))_i)$, by the implicit function argument with locally convergent derivatives. The real within-group coordinate differences have the sign of the shifted slope differences and are comparable to them on the normalized scale for coinciding limits. This follows by integrating the Hessian between transposed points, in that group with the other parameters fixed. The same applies to the main groups. The finite amplitude without the fixed group therefore has strictly positive sign with the Weyl ordering and is bounded below by a constant times the product of its small pair differences. In the growing groups these differences are at least a constant times $1/B_g$.

## 3. The bounded group

At given main and growing parameters near their real values, including small imaginary displacements, take the normalized Schur coefficient for the last block in the $W$ variables. The product remaining after removing $e^G$ tends to
\[
                 \exp\!\left(A(\theta)\sum_i W_i\right)
\]
on bounded $W$, by the analytic expansion. The cross and contraction factors involving $W$ tend to one. This holds with the growing angles arbitrary on their circles since $|Z_i|\asymp B_g/N$, so $W/(NZ_i)=O(1/B_g)$. Extracting on fixed circles gives a uniformly bounded holomorphic factor tending near the saddle to
\[
                         A^{|\omega|} f^\omega/|\omega|!>0
\]
by successive one-box Pieri, where $f^\omega$ counts standard tableaux. The outside factor $N^{|\omega|}$ accounts for the substitution. This operation respects permutations of each earlier group. For the far main estimate one can keep the fixed circles without this expansion. The change in log modulus at the real radii compared to the omitted bounded variables is $O(1)$.

## 4. The integral close to zero

Center the exponent in main and growing variables by subtracting its value and its linear term at the real solution. In local coordinates $z=(\theta,t)$ this gives
\[
                 G(z+i u)-G(z)-i\,\nabla G(z)\cdot u.              \tag{1}
\]
Use a fixed small ball for the main angles and a small ball for each growing group, and rescale the displacements in these blocks by $N^{-1/2}$ and $B_g^{-1/2}$ respectively. The rescaled Hessian tends to the direct sum of the limiting main Hessian and the positive diagonal matrix with entries $b_i$. Main to growing derivatives before rescaling are $O(B_g)$ and off-diagonal growing derivatives are $O(B_g B_h/N)$ for distinct indices in groups $g,h$, including $g=h$. These estimates follow by differentiating the ordinary $Z$ Taylor expansion. Uniformly on a smaller complex neighborhood of the tilt point, the real part of the quadratic form is bounded below by a fixed positive multiple of the squared norm in scaled coordinates. The same lower bound persists along the small imaginary segments used to integrate the second derivative. Thus the exponential in (1) has a Gaussian majorant.

After removing the volume factors, the integral equals the amplitude evaluated at the tilt point times the Gaussian integral of the rescaled Hessian, plus $o(1)$ uniformly on a small complex neighborhood. Indeed on bounded rescaled sets third derivatives after rescaling are $o(1)$ by the preceding differentiation rules. The complement is controlled by the Gaussian bound. Use (1) also at complex tilt points so the errors are holomorphic and alternating in each group with coincident limits. Divide by all corresponding differences as in [Extraction, Section 3](../harmonic-products/Extraction.md), using a fixed small circle in a direction with distinct entries in the tied groups. This gives $o(1)$ for the quotient and hence a relative $o(1)$ at the actual saddle. The resulting local main term is positive.

## 5. Some growing angles outside their balls

We detail this point because $B_g$ may be much smaller than $\log N$. The main exterior is already negligible by the assumed exponential estimate. Inside the main ball, split according to exactly which growing blocks lie outside their balls, using principal angles. Let $J$ be the nonempty set of such blocks. Keep the parameters of these blocks fixed at their real tilt points and continue the other tilt points in a small complex neighborhood. In (1) first take only the near displacements. The same Gaussian bound as in Section 4 holds for those directions. The extra increment from the outside angles $u_i$ has leading term
\[
              \sum_{g\in J}\sum_{i\in g}
                     B_g e^{t_i} A(\theta_*) (e^{iu_i}-1-iu_i).
\]
For precision, for a fixed outside radius $\eta>0$ in each growing block the real part of this expression is at most $-c_\eta\sum_{g\in J} B_g$. Indeed $u_i\in[-\pi,\pi]$, each outside vector has norm at least $\eta$, and the real $e^{t_i}$ are bounded below. The error is bounded by
\[
        \big(O(\|\theta-\theta_*\|+\|u_{\rm main}\|)+o(1)\big)
                                                     \sum_{g\in J}B_g .
\]
This follows by factoring out one changed $Z_i$ in the analytic expansion and using $Z\to0$ uniformly, also for the subtracted linear terms. Choose the growing radii small first for the Gaussian estimate and then the main radius and complex neighborhoods small enough for this error. Shrinking the main radius only changes the constant in the far main estimate.

Consequently the absolute integral after division by the near Gaussian volume is $O(\exp(-c'_\eta\sum_{g\in J} B_g))$. It remains alternating in the near tied groups since the outside parameters are fixed and (1) uses the continued gradients. The same analytic division in the near groups gives this bound **after** removing all their small differences. Relative to the local term we now lose at most a fixed power of each $B_g$ with $g\in J$, from its volume and differences. The displayed exponential pays for all these losses. Thus each such region is negligible even if the slowest block grows arbitrarily slowly.

Finally $\sum_g B_g(1+\log(N/B_g))=o(N)$, so the extra radii give $o(N)$ in the log coefficient. The growing terms in the log product contribute $o(N)$ as well. The remaining powers have logarithms $O(\log N)$. This proves the claim.
