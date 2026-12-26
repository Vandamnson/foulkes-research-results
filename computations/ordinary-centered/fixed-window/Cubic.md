# The cubic endpoint

Keep the notation of [the main proof](Proof.md). We justify the two changes needed at even $p$ and $s=3$. The first concerns exact moments and the second the finite part of the stabilizer. At this step $f\ge6$.

## 1. Separating the degree zero row sector

In [the argument with exterior row factors](../odd-support/Geometry.md#2-retaining-the-row-supports), and also with just an empty and a pair matrix, first keep the full row support spaces of the different sectors as separate row groups. A nonzero component of row degree $i$ has a core moment $M_i$ and a row density $N_i$ on its support. Write $a_i=\operatorname{tr}N_i>0$. After the $g$ steps the prescribed core contribution of this component is
$$
                            M_i^+=M_i\oplus a_i 1_g .
$$
The contributions sum to the desired core moment. We realize them on their respective images $E_i=\operatorname{im}M_i^+$, retaining the full row densities. The old component lies on its core support because the expected number of letters in every orthogonal direction is zero.

* At $i=0$ the row space has dimension one. In an orthonormal eigenbasis for $M_0^+$ with positive eigenvalues $d_j$ use
$$
                          \sum_j \sqrt{d_j/3}\, x_j^3 .
$$
The pure cubes have unit norm, no two are related by a single replacement, and $\sum_j d_j=3a_0$. The core moment is $M_0^+$ and the row density is $a_0$. If an infinitesimal core change preserves the line of this form, all off-diagonal entries vanish by the distinct terms $x_j^2 x_l$, $j\ne l$. Its diagonal entries are equal.
* For every nonzero sector $i\ge2$, multiply by the first $g-1$ new variables with normalization, then use [padding](../moment-padding/Padding.md#1-statement) on the support. The old degree at the last step is $2+i\ge4$. The old core and row moments are positive definite there. If the row support is a line the same pure-power argument works in degree $3+i$, replacing the denominator $3$ by $3+i$. In all cases we obtain the required moments with only the common scalar infinitesimal stabilizer on this support.

Any joint unitary stabilizer for the enlarged row groups preserves every $E_i$ since it preserves the component moments. Its infinitesimal core action is scalar on each of these spaces. They all contain the new variable space and together span the full core by positive definiteness. Thus the scalars agree and the total infinitesimal stabilizer is exactly the common scalar relation. This proves regularity in the trace hyperplane for these groups by differentiation of the moment map. The same proof with only $i=0$ gives regularity for the single form on forgetting the row factor.

With exterior row factors apply [Sections 2–4 of the geometric lemma](../odd-support/Geometry.md#2-retaining-the-row-supports) from the point where the enlarged row densities have been obtained. The proof there uses only the scalar conclusion above, the support ranks and $P_i-P_{0i}\ge8$, so it gives the required regular moment on the full row group. With the empty and pair matrices, forgetting the empty row scalar removes the single trace relation, as in [the edge interpolation](Edges.md#1-interpolating-on-one-or-two-matrices).

## 2. Avoiding finite symmetries

Let a nonscalar finite-order core transformation in dimension $f$ have eigenvalue multiplicities $n_z$. Its conjugacy class has dimension $D=f^2-\sum_z n_z^2$. The number of ordered eigenbasis pairs with eigenvalue product equal to any fixed $w$ is
$$
                \sum_z n_z n_{w/z}\le\sum_z n_z^2
$$
by Cauchy–Schwarz, extending by zeros. Thus at least $D/2$ quadratic monomials miss any prescribed product.

Fix a desired cubic eigenvalue. For each of the $f$ choices of first letter use the quadratic count for the other two letters. A cubic monomial is counted at most three times. At least one missing monomial with a repeated letter is counted fewer times, since $x_i^3$ and $x_i^2x_j$ have distinct eigenvalues for suitable $i,j$. Hence the codimension of the cubic eigenspace is strictly greater than $fD/6\ge D$. Varying the conjugacy class still leaves a proper exceptional set. Finite-order classes are countable, so in every open ball one can avoid all these symmetries, including projective ones.

For the single form and the two matrices this argument replaces the degree-four bound in [the interpolation step](Edges.md#1-interpolating-on-one-or-two-matrices). For the full even representation the nonscalar core test in [the interior interpolation](../odd-support/Interpolation.md#2-a-point-for-evaluating-polynomials) uses row degree two, with core degree five. Its nonscalar row test uses row degrees two and possibly four, both with core degree at least four. Thus no modification of these counts is needed. $\square$
