# Internal review of the polarized ground tensor

Self-review of [the draft](Proof.md). The ordinary inequality is conditional on the stated width bounds. Independent mathematical review and formal verification are pending.

## 1. Width and weights

The reference exceeds the source inner degree by one for every gap. This is what allows use of the same one-letter source algebra. The target has $d-1=b-a$ extra zero parts and its positive label begins with $d-1$ copies of $c$, followed by $c-e$. Its core has dimension $d$. With the auxiliary factor present, the raw core degree for $k$ brackets is $d(k+1)$. The required fixed total site degree after all multiplications is $b=c-1$. Both counts would change if the auxiliary degree were simply dropped.

The height estimate for the source uses the number of brackets with at least one $Z$ letter. In particular the $t=1$ brackets each use one of the $g$ boxes outside the first column of $\sigma$. This gives (6) on each contributing list, even if the limit and the finite source differ. If all $A_k$ are zero the comparison is immediate. The statement about the limit uses the original translated powers and the updated weight $a+v-h=c-e$.

## 2. Orbit calculation

The tensor $\Omega$ has coefficients of site degree $-1$, so the parameters (8) have site degree zero. They are computed over the localization where $D$ is invertible. They must be treated as constants while applying the three fixed-parameter exponentials. The order in (9) gives the last shift $-R+2P(S)$. Reversing just the shear and the core contraction changes it to $-R+P(S)$. The [orbit calculation](normalize.py) tests both orders against each other, and checks that using the other correction in the displayed order fails when $P(S)\ne0$. It also tests changes of the unnormalized point by all three actions. The central correction costs two denominators and removes two smaller letters.

One may work in finite-dimensional spaces by retaining all bracket bidegrees with $s\le\max(1,h)$ and $t\le\max(1,v)$. These bounds are preserved by the lowering operators. The orbit argument needs no assertion about a quotient at the zeros of $D$ because the identities extend after clearing denominators in a polynomial ring.

## 3. Polarization, rank and ground multipliers

The factors in the split of $\Omega^{k+1}$ have sizes determined by the ordered list of bidegrees. The symmetric split is equivariant under reordering even when those sizes differ. The [exact calculation](normalize.py) uses multinomial coefficients to implement the normalized symmetric splitting. In coordinate monomials the coefficient is the product of the individual multinomials divided by the combined one. Only rationality is required. For the shear test with a nonzero auxiliary power, the evaluation covector is fixed by the chosen shear.

The [recovery test](recovery.py) sets every ordinary bracket to evaluation at one common covector times a separate numerical value for its bidegree. It verifies the resulting scalar in (11) with one letter in each smaller alphabet. The mathematical independence argument uses formal variables for every smaller monomial, and works at every $G$ with $D(G)\ne0$ by choosing the covector there. A single numerical ground would not suffice to establish independence under multiplication by arbitrary ground invariants.

The lower bound (5) uses $I_0=1$ and zero for negative indices. A positive even index below $m$ need not supply a copy. For (1) the residual is at least $m$ for every relevant list. The uniform factor in (2) uses the two degree-$4d$ invariants only for $d\ge3$. For the coarser moved-mass statement (3) the case $e\ge13q$ relies on the earlier transfer argument and gives only the comparison.

## 4. Finite examples and limitations

The [gap-two examples](finite.txt) use a single deficit direction in the negative alphabet, of weight three. At the source there is one surviving generator of negative degree three and no decomposition into degrees at least two. At the target the script counts the nonconstant brackets and the exterior correction by their small-letter degree. It computes pure cubic ground weights by a separate product and takes the three-variable Weyl difference. Only two core weights need to be stored because the third is determined by total degree. The bound on those two exponents includes the Weyl shifts. Four small targets agree with the mixed recursion, one also with direct ordinary plethysm. The larger four targets use the product calculation.

The [numerical degree tests](degrees.py) check the inequalities on sampled parameters. The source and target ratio for the moving family follow from the exterior-power argument and the independent multipliers. The unrestricted comparison still requires control when the displayed residual ground degree is too small.
