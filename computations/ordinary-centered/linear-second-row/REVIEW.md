# Internal review of the linear second-row bound

30 December 2026. This is a record of internal AI-assisted checks. Independent mathematical review and formal verification are pending.

Two reviews of the assembled [proof](Proof.md) found no gap in the proposed theorem or its corollary. A separate earlier check considered the main construction. The reviews included the following questions.

* Does taking no-linear coefficients lose an element or count a higher occupancy twice? The derivative to a constant gives injectivity on the full low kernel. One first takes the entire subspace through the cutoff. In the quotient only higher occupancies remain. A sentence now makes the enlargement over tied high profiles explicit.
* Do the two filtrations conflict? The larger target grades come from the quotient by the subspace with at most $L$ nonlinear positions. Within this subspace the least nonlinear count is used. The lifts needed here have total support at most $3(J+1)<L$ and enough linear letters for the harmonic determinant and other blocks.
* Is projection at the one-quadratic profile compatible with ordinary placements? Only the projected sum must be harmonic. The quotient may be applied to the labelled summands before summing. This point was made explicit, and the coefficients of the harmonic projector were added. Its two corrections lose at most two powers of the transfer. The smaller power still satisfies the independence test.
* Can distinct inputs appear identical after merging equal factors? The last new position is separated first, at a degree below the cutoff for ordinary placements. With that label fixed the remaining new position is separated by its own common power. Removing the specified degrees recovers the input within a group. Different groups use a dimension count. Independence between groups is unnecessary.
* Are projected profile dimensions additive? Taking one complement of the projected ordinary image at each available profile gives a direct sum meeting the ordinary image trivially. The opposite-step allocation is disjoint from those profiles and the ordinary support. The involution of the path also allows a fixed step.

The corollary combines the small-height branch of the draft with the [earlier height estimate](../singleton-angles/Proof.md). The [finite checks](README.md) treat sample instances of these ingredients and the integer inequalities. They do not verify the infinite assertion. The statement concerns multiplicities, with no assertion of injectivity for the canonical Foulkes–Howe map.
