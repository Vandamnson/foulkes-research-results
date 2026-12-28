# Internal review of the hook formula

Independent review and formal verification are pending. The [proof](Proof.md) relies on the earlier free decomposition and adjacent transfer estimates, including their finite computations. This note records checks specific to the new deduction.

## Signs and indices

The two negative twists are $c=-1$ and $c=-2$. The sign change of a site character is a virtual negative before forming identical powers. By the cycle formula this changes the permutation convention on identical sites. The overall sign $(-1)^s$ agrees with the continued Gaussian coefficient at indices below $-s$. At $c=-2$ the additional contribution is $U_s M_{s,s}$, which is included in the tests even on the boundary.

## Polynomial parts

Interaction terms are expanded in the remaining $q-2$ variables first. Their combined total degree after removing the last Vandermonde is $N$, so their dependence on either first variable has degree at most $N$. The single factor between the first two variables and all Vandermonde factors are counted separately. In the second extraction the polynomial part can have degree $q-2+N$. The target $q-2+l$ must exceed it. The case $l=N$ really can contribute and is excluded. In the negative pair evaluation the product (9) cancels also for singletons, whose shear denominator is removed by the Vandermonde.

## Positivity and deductions

For both parities in (7), a positive vector degree supplies the divisor in (10) by Pieri. Terms are grouped by the degrees of the individual factors before dividing, so the choice of divisor counts each product once. There is at least one positive degree since $\sigma$ is nonempty. The factor $U_f$ absorbs the possible loss at $U_0$ precisely by the displayed Clebsch–Gordan calculation for $f\ge1$.

The direct ordinary checks set $K_{n,c}=0$ below $q-1$ only for the tested families. For widths three and four this also follows from the small-twist vanishings in the free decomposition. For the arbitrary-width family the occupied sections vanish in this range, as proved there. Equivalently, one may invert (2) with a zero extension on its right in these degrees. This argument makes no general assertion about continuing the actual shear cohomology at small $c$.
