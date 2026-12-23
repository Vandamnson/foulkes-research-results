# Internal review of the sign identity

23 December 2026. Independent mathematical review and formal verification are pending.

## Proof checks

1. The [filtration](Syzygies.md#2-the-input-and-the-finite-comparison) is required on actual cohomology before incidence, for all site counts and all twists in range. A filtration on the initial spectral-sequence entries alone would lose differential ranks. In the [consecutive-drop application](../binary-ties/Ties.md) the layers of variable order may be refined by (6) to $K=q$. The refinement can now take $t>v+1$.
2. The larger orders require a revised twist bound. The [simultaneous incidence proof](../binary-incidence/Incidence.md#4-weight-exclusion) uses $p+2w$ in the section model but $p+w$ in the negative line-degree estimate. Here these quantities are bounded by $Lq+2tK$ and $Lq+tK$ respectively. The nonnegative line-degree estimate uses the stronger lower bound on $F$ retained in Section 2 of this draft. Only degrees at least two have to vanish.
3. In [the affine limit](Syzygies.md#3-passing-to-the-affine-binary-chart), multiplication by the first coordinate at every site is the transition map. It commutes with outer multiplication if the added site is also raised in degree. The second weight is unchanged. Binary equivariance gives the translation operator on the direct limit even though the chosen transition need not preserve the entire binary group.
4. The contraction by a fixed coefficient has square zero. Its exactness on a layer follows from projection onto the powers of degree at least $K$, with inverse given by monic division. Exactness is preserved on finite filtered extensions. In the one-variable cone sequence the equality $z_iD=z_i^2D$ forces $z_iD=0$ by the site grading, without a finite generation assumption. Removing finitely many indices preserves the induced filtration on the kernels. The passage to infinitely many uses the bounded second weights below at each site count.
5. The free model is bounded in cochain degree because the remaining polynomial ring has $K$ variables and the shear complex is bounded. Its free basis need not be finite. Changes of basis terminate by the site grading. A homogeneous section of the quotient by contractible pairs is corrected to a chain map before transporting translation. This avoids assuming an equivariant complement for a unipotent action.
6. Exactness after reduction modulo $z_0$ in strictly negative degrees is enough for (12). Translation on the image $Z$ is surjective because the image is a quotient of a term on which translation is surjective. In particular the argument does not infer surjectivity on a subspace from surjectivity on its ambient space.
7. The sign in (8) is positive at exterior order zero when $d=-1$, negative there when $d=-2$. For $d<0$ the signed product cancels all indices from $K$ onwards. The factor for index zero disappears on subtraction of consecutive site counts. The factor $1-x$ in (12) removes the dimension coming from the cluster coordinate.

## Reproduction checks and limits

The [affine tests](affine.txt) cover 90 monic lifts, 13,842 exterior homotopy identities and 182,916 numerical weight exclusions. Of these weight tests 87,258 have $K>q$ and 46,128 exceed the former bound on $p+2w$. They test the explicit inequalities in the revised argument.

The [relation matrices](relations.txt) use the translated coordinates
$$
          u_i=\sum_{j=0}^i\binom ij(-X)^{i-j}z_j\qquad(i\ge1)
$$
modulo $z_0$. These coordinates are translation invariant by (9) and triangular in the variables. For chosen exponents $e_i$ the powers $u_i^{e_i}$ form a regular sequence in these coordinates. The program uses its Koszul resolution shifted to degree $v$, taking the matrix from degree $-1$ to zero on translation-invariant monomials. In these coordinates translation differentiates in $X$ alone. Exact rational ranks agree with signed Hilbert increments on 270 strands, including 61 with a negative summand. These are test modules for the identity. The draft does not identify arbitrary shear cohomology with one of these complete intersections.

The [ordinary test](ordinary.txt) checks 15,750 single-layer refinements including 1,293 with a negative term. The 12 ordinary examples use the [degree-cap formula](../binary-incidence/Counting.md) at a tail with one internal pair. This tests both signs in a known family. The calculation does not establish the filtration for any new shape.
