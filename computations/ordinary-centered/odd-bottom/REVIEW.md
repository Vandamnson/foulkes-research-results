# Internal review of the odd-width comparison

25 December 2026. This is a self-review of [the proof](Proof.md) and its companions. Independent mathematical review and formal verification remain pending.

## Coverage and weights

1. The lower reference width is odd. The extra assumption in Theorem 1 controls the shortfall of the total bottom below $a$. Positive source then forces $J=a+o(a)$ on the failure sequence, since empty variables are exterior. Under the alternative condition (2), exteriority of the pairs on just two initial letters is also needed. Neither argument bounds $J$ this way on arbitrary partitions.
2. The higher result with parameter $r-1$ applies at the same numerical width for $r\ge3$ when the first bottom row approaches $a$. At $r=2$ this reduction instead uses the total deficit from the rectangle. The bound on the last row by disjoint transfers is used to leave only $O_r(d)$ weight at bottom difference $r$.
3. The cost per unit of each of the first $r-1$ bottom differences is bounded by its index. The strict saving for every index at least two is essential. Such indices carry a positive linear total since $\Delta-\delta_1$ is linear. Distributing by $h m_h/|\gamma|$ leaves a positive fraction of each row difference and in particular a linear last part of $\chi$. All rounding errors together have size polynomial in $d$ along the chosen sequence.
4. Restoring the auxiliary uses an invariant formed by pairing with the complement in the core. Its rectangle width may exceed $\delta^0_1$ because the last parts of the core multipliers can be positive. This is why the proof uses the exact congruence (8). The final label follows from actual total degrees and special linear invariance.

## The layer argument

1. [The half count](Planes.md#4-assembling-a-highest-weight) includes the last allowed layer $j=t-1$. The number of selected monomials is at most $D_{d-1}$, strictly less than half. Positive weight on layer zero makes the average strictly below $t-1$ for $t\ge2$. In the target representation every earlier layer is full before the partial layer, so an off-block raising operator kills the exterior tensor.
2. In degree one on the last letters one needs a trace condition on the entire subspace. It suffices that the sum of the compressed expectations vanish. For $m=2$ the complement construction includes the monomial of short period when it exists. The [numerical test](balance.py) uses all mixed monomials and one Fourier vector in this case. For $m\ge3$ full mixed orbits are reserved separately from the Fourier vectors. Dualizing the balanced planes leaves the trace condition unchanged.
3. The invariant in the tensor power must survive multiplication in the Schur space. Evaluation on a decomposable dual exterior vector from the specified layers ensures this. The argument proves existence at some positive power. The [integer checks](distribution.py) use the weight ratios and do not certify nonvanishing at a minimal power.

## Interpolation and lifts

1. In [fixed degree](Interpolation.md#1-fixed-dimension) the affine stabilizer on the Plücker vector is generally a proper subgroup of the center. Its order is $\gcd(d,k)$. The interpolation congruence therefore uses the actual maximal-minor degree. Widths for the independent last multipliers and the smaller-height invariants can all be taken divisible by $d$.
2. The [growing interpolation](Interpolation.md#2-growing-dimensions) allows every fixed difference of form degree and dimension. The ordering tests and the switching argument use the degree $s$ for the number of slots, the dimension $f$ for determinant sizes and the same integral exponent $M$ before and after the perturbation.
3. The formulas for the two earlier lifts change the degree on each site by one. The core rank and number of contractions still use $d$. The fixed proof uses a full exterior product of empty sites, while the growing proof uses a polynomial number and takes a leading component. The argument for multiplication on this component precedes equivariant lifting. In both cases the defect fixes the final count once the row type is restored.
4. The [example](Proof.md#7-a-positive-adjacent-family) uses the character at width four in two rows of quaternary cubics. The width-two character is zero, as confirmed by the direct calculation. Choosing even $q$ makes the width-four power integral. The top wedge is needed to kill the derivatives of the commuting singles.
