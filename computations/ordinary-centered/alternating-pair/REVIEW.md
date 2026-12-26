# Internal review

Self-review of [the comparison](Proof.md), [the class count](Roots.md) and [the invariant subspaces](Planes.md). Independent mathematical review and formal verification remain pending. The proof uses earlier project drafts for the signed model, preceding reductions, moment correspondence, transverse criterion, rank construction and interpolation.

## Points checked in the root argument

One must assign detected roots to higher sizes first when possible. If a pair is used for detection and splits a two-member class, the two crossing orientations imply identical high membership of both classes. This is what excludes simultaneous detection on the low outputs used for class counts.

The size of the available space is the sum of $i-1$ per negative set of size $i$. In particular the equality argument in the high-set case needs the extra room above four. A separate count handles the situation where every high support uses the same four-plane, possibly with a top term in dimension six. In the nested configuration of a low pair and an omitting high set whose union also occurs, their sums must separately vanish. A deletion from the union gives the required high set even when the omitting set is larger than four.

When splitting off the missing directions, one counts the kernel acting there first. Roots with nonzero projection elsewhere are counted only once, even if they have additional components on the missing directions. The symmetric matrix estimate uses the moving part of that kernel. For a selected unequal pair, exchanges used to pay for a root within the four-plane cannot be counted again. Section 3 of the plane argument explicitly includes the possible extra unit in its bound.

## Five columns

The rank-one perturbation of the normalized skew moment fixes the first and third eigenvalues. A doubled eigenvalue preserved on a plane can give a middle tie as well as one of the two outside ties. The separate realization for the middle tie uses positive weights on all four high omission lines. Its two pure-power superpositions have distinct squared norms and are separated from both other norms, including when the latter two coincide. This forces the scalar core. We checked the formulas on 5,200 rational choices, including 600 with zero fourth entry of $2\tau-\mathbf1$.

The two outer equalities preclude regularity of the required moment in this target. The trace test uses a two-plane orthogonal in exterior degree two to both low coefficients and works for arbitrary target vectors at the prescribed traces. This is a limitation of the approach. It leaves the comparison of the actual multiplicities on these boundaries unresolved.

At dimension five the coarse source bound by all monomials loses too much. The highest weights in the skew factor have equal adjacent parts in pairs, so dual Pieri has only three free integer parameters at fixed counts. The determinant from the high factor is included after the dual calculation. The bounded exterior factors and the two residual degrees are retained in the estimate. The boundary source construction separately checks the exterior product, determinant subtraction, number of sites and final core degree.

## Checks

The stabilizer script uses integer directions, equal coefficients within each supported exterior power and no pairs of supports related by a single swap. It exhausts subsets of the corresponding levels at the stated small ranges after skipping directions already strict by the entire row root count. At larger dimensions it samples greedy supports. This gives examples with diagonal moments and permits rational ranks of the joint equations for the matrix and its adjoint. The computation covers only these test vectors. The rank, dimension and character checks exercise separate steps of the proof. No effective constants are inferred.
