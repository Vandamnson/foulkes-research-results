# Internal review

This is a self-review of [the proposed theorem](Proof.md). The proof uses the earlier signed model, disjoint transfer, regular moment interpolation and the interval comparisons. Those arguments also require independent mathematical review. No formal verification is claimed.

## Reductions

Increasing $L$ to an even number weakens the condition and costs nothing in the contradiction argument. At each reference the number of counted columns between $p$ and $b+2$ is fixed, even if some column lengths vanish. Moving the reference by two is justified by containment in the actual source after dropping equations. The paired limits are needed at even width. At odd width there can be only one commuting size, and its core has to be one-dimensional by the area identity. A positive proportion of later letters would invalidate this argument.

In the even calculation the constants of the interpolation step are allowed to depend on the subsequential limits. Failure of a uniform eventual implication produces a sequence with cost divided by $a$ tending to zero. The contradiction rules this out but provides no numerical constants.

## Independence and the equations

* The Pfaffian powers $j$ are removed before polarization. Distinct remaining partitions have distinct special linear types. Independence over the coefficient algebra is tested on a whole special linear orbit. At a single tuple, evaluating only one point of that orbit would in general lose information.
* At large $z$ one needs all directions of the linear factor. The binary calculation uses coefficients of **one common basis change** for nested minors. Positivity in the real Vandermonde test prevents cancellation. In four positions the perpendicular complement of a nondegenerate core plane must be nonzero for the isotropic extension argument. The proof uses only $f\le4$ there.
* The core frame is built from pure commuting variables. All its columns have equal bidegrees and character. Clearing a minor on this frame counts the core letters in the minor itself. The [degree check](sites.py) includes these additional frame substitutions. At $f=n=3$ the character congruence for a single column would fail. When $\tau$ is scalar there, sublinear $z$ allows the fixed-basis argument.
* On the target the reserved exterior list includes all size-$(k-3)$ entries and just the squares at size $k-1$ in the invariant calculation. This leaves the mixed entries for the old exterior factors. Differentiation of any frame coefficient in a last contraction cannot contribute at the extracted order. A derivative hitting an old mixed entry would leave a reserved square. The zero-pivot test therefore recovers the mixed factors as well as the free coordinates with later letters.
* When summing the frame construction across residuals, the old exterior count is fixed by taking a maximum over boundedly many choices. The $s,y$ labels are read from the recovered free monomials. For the same $s,y$ the clearing polynomial is common, and the invariant independence argument separates the remaining summands. The site and row determinant equations have determinant one. Horizontal-strip removal is needed for the core label even when its first parts coincide.

## Large row groups

The compact stabilizer embeds in a symplectic group. In the borderline six-position case with a nonscalar row moment, using the full symplectic dimension without the moment commutator would lose strictness. The finite-order count also has an equality at two row eigenspaces of dimension three. At a regular dual point a unitary symmetry supported on the cross pairs there would supply an infinitesimal stabilizer. Only unitary stabilizers have to be excluded in this equality case by the closed-orbit argument.

## Scope of the examples

The order-zero source calculation agrees with the [earlier first-row argument](../paired-columns/Comparison.md#1-a-bound-on-the-first-row-alone). The exponent in the target comparison is a lower bound. The outlier variant retains positivity by even row lengths, and we have made no multiplicity-one assertion for its source. The proof uses fixed $n$ throughout.
