# Internal review

Self-review of [the proposed theorem](Proof.md). Independent review and formal verification are pending for this argument and the earlier inputs, including the signed model, disjoint transfer, moment interpolation and prior interval comparisons. The calculations here check selected identities and inequalities.

## Reduction

A failure sequence at sublinear cost can be reduced to a single genuinely short row only after invoking the earlier odd consecutive comparison. The reference stops at a column missing a positive fraction of counted positions. At that reference the area forces the smallest source size in the limit. Higher sizes on the source still contribute to the upper bound. A unit vector in the single exterior power comes from containment in actual polynomial constituents and passage to a limit. A convex combination of incidence vectors alone would not ensure this.

The proof allows repeated limiting parts and arbitrarily slow convergence to the limit. All bounds on interpolation are applied on subsequences with positive limiting proportions as specified. The contradiction gives existence of one uniform allowance and onset without a numerical estimate.

## Stabilizers

* The $XY$ line has a diagonal connected stabilizer on the core. Forgetting its relative rotation would omit an entire family of directions. For nonzero rotation one negative line over $v$ itself belongs to the core orbit. This explains the subtraction of one in the dimension bound.
* Detection of roots uses full torus characters, even when several values on a single Hermitian direction are equal. Only a root operator with no acting elementary entry needs the identical-membership charge. The off-diagonal entry in the observation on two positions is a single product because no supporting set containing that class uses either extra position.
* In the rotation argument, classes of two can give exactly the same negative subset. The affine dimension bound includes each distinct output once. In equality all support differences would be spanned by disjoint pair vectors, so variation would put every position in those pairs. A further negative direction splitting two pairs is then forced. The [incidence test](incidence.py) includes collisions and exact rank computations in the simultaneous kernels for a matrix and its adjoint.
* The two-form calculation uses the full symplectic root bound. At scalar core direction and rank six an equality can occur in the middle size alone. A neighboring size is needed. The two possible signs of the trace shift give the minima in [Section 5](Geometry.md#5-alternating-two-forms). The finite-order avoidance count is a separate check.

## Four positions

The pure cubic exterior list uses only the two pure powers. All preliminary pivots use whole initial exterior powers so the row action is retained. A last derivative hitting an old exterior factor leaves one reserved factor on the projected component. A derivative on a commuting coefficient cannot contribute to that component. These statements apply at fixed total pure exterior order, including the size-one coordinates.

The row polarization here has a three-dimensional auxiliary space, the binary quadratics. Its Gram entries have a quartic summand and a determinant line. For the large polarized power we keep a discriminant power and at most one quadratic. The common determinant can be removed only on the module generated from this restricted span. The span after removal has sublinear degree even for a linearly growing row representation. The projection lifts before twisting, so we restore the determinant for the actual solutions.

In [the family](Proof.md#4-a-family-of-multiplicity-four), contracting the top exterior product gives an additional two row determinants in the source lower bound. The direct calculation using this shift was restricted to $v\ge5$. The independent signed strip calculation covers all $v$, including $a=2,v=1$. The [weight enumeration](family.py) and [strip enumeration](strips.py) use the same mixed character identity with different coefficient extractions. The [ordinary test](comparison.py) also counts multisets of degree-$b$ and degree-$a$ monomials directly for small examples.
