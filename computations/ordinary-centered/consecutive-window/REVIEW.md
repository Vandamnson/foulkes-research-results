# Internal review

This is a self-review. The argument uses the [preceding two-sided result](../two-sided-window/REVIEW.md) and its earlier inputs, in particular the signed harmonic model, equivariant lifts, moment padding and interpolation. Independent review and formal verification remain pending.

## The fixed interval

* In a sequence of failures, disjoint transfer gives $\lambda_a\le2$. The short-row condition is what keeps $t\ge2$ at odd $b$ and $t\ge4$ at even $b$. Thus the mean old degree is strictly above one. This forces positive mass in a higher sector, and at a tight set with quadratic deficit forms forces a positive number of quartic rows.
* A single sufficiently large supported subset suffices for the global parity minimum argument. In the absence of a negative allowed subset, the other supported sets have its same minimum value. One cannot delete two positions directly from an arbitrary supported set when the target degree is one.
* The exchange lemma counts roots using sets at least as large as the minimum supported size. The improved pair inequality reduces the cost at the smallest size. This is essential at four extra copies, including degree two in dimension three. At the upper endpoint $h=k$ the old degree-zero block excludes odd $k$ by the kernel of an alternating form. Generic symmetry avoidance in core dimension five uses the actual cubic eigenspace bound.
* At the upper endpoints the optional omitted exterior entry has size $d$, away from the two translation matrices and the earlier quotient pivots. At $k=4,h=3$ the linear wedge matrix alone has a one-dimensional kernel. The cubic coefficient removes it. The rank checks choose nonzero pure-power coefficients, since dropping one direction from the top cubic can reduce derivative rank. The proof needs existence of a simultaneous choice.
* The tight quadratic calculation uses a mixed pair for the odd defect and an unused triple for the even defect. The translations are solved simultaneously only on pairs modulo empties. Other coordinates use the ordered substitutions. At all shifted widths the site count remains $b$.

## The three-row obstruction and its resolution on two row lengths

The infinitesimal orthogonal symmetry proves a failure of the full regularity test at a scalar row moment for four core letters. A nonzero complex infinitesimal stabilizer alone would be insufficient. The scalar row moment ensures its adjoint kills the vector as well. Both the smaller and the larger example have the same central limiting row data. The larger core allows five independent bivectors.

For the separate invariant argument, the source has just one commuting bivector, in addition to the commuting determinant sector and a bounded exterior part. A determinant covariant on one bivector is determined by its value on the open orbit of nonsingular alternating forms. The source upper bound counts multiplicities directly. In the target the Gram entries use two sites and the cubic entries one. One must account for the full exterior product and all core contractions before choosing these counts. The shifts are checked by enumerating the weights of every exterior entry and operator.

Only algebraic independence of the Gram entries is used. The argument stops at six core letters for those entries. The smaller group used for interpolation has a finite scalar kernel, and the quadratic degree fixes the second scalar. The norm and trace relation differs from the signed model. The separate comparison applies to the stated two row lengths with no later letters, and cannot by itself supply the missing cases of the general interval.

The exponent bounds are eventual lower bounds. The small character and linear algebra tests supply neither the onset nor an independent certification of the large-degree argument.
