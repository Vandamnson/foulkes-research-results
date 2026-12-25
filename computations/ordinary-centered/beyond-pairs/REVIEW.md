# Internal review

25 December 2026. This is a self-review of the [draft](Proof.md). There has been no independent mathematical review or formal verification.

## What the obstruction says

The example has positive source in the proposed proof. In the target model the bound on first letters carried by pairs follows by Cauchy after restricting to the other row letters. The decomposition by site counts and by first letters on pairs is taken before imposing the contractions, which can mix components. Highest weight on the other letters does survive that decomposition. The bound therefore applies separately to the indicated components. In the ordinary comparison the target has access to all site degrees. The argument does not exhibit a counterexample.

## Proof checks

* The model uses the [even transposed description](../all-pairs/Proof.md#2-counting-the-residual-sites). In both core dimensions the original positive and negative row counts fit, and the scalar degree equals $tc$. The models do not require a stable range on the dimension of the transposed alphabet.
* The projection onto the joint kernel uses distinct **operators**, allowing the same row index on different sites. Its denominators depend only on empty variables. Clearing works uniformly over all polynomial degrees at fixed $k$. The argument for arbitrary directions uses the linear image of the evaluation map and complete reducibility after taking preimages. There is no equivariance requirement on a selected frame.
* All sites used in the long first row construction are even. Their blocks of other letters have odd size, giving the required alternating sign in the core entries. Using a top exterior power in each source degree makes the source expression a core special linear invariant. The [balanced plane construction](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms) and [Cartan multiplication](../all-pairs/Rows.md#1-the-cone-and-the-step-size) supply a multiple on the target. The Plücker step may be greater than one.
* The affine invariant count uses the [rational coefficient argument](../linear-sites/Proof.md#6-counting-the-independent-copies) and the fact that both special linear groups have no characters. It requires no generic stabilizer claim. All selected invariants are made homogeneous of the same positive degree before counting their independent monomials.
* Multiplication by a fixed nonzero highest polynomial or empty invariant takes place on commuting variables before harmonic lifting. This preserves independence even with overlapping sets of variables. The progression handles the two selected invariant degrees and the requirement of a multiple of eight empty sites.

## Limits

The tests of progression arithmetic use illustrative steps. They do not determine the actual invariant degrees. The proof first obtains a progression. To handle all remainders it uses the [cubic orbit evaluation](../all-pairs/Bottom.md#fixed-dimension-at-least-four). The residual polynomial is available in the commuting target algebra by alternation on distinct core entries. Its core degree stays bounded for the fixed family. The available empty degree grows linearly and has the correct residue. This yields all sufficiently large integers in both positive-source families, with no estimate uniform in the number of columns. The earlier [band argument](../all-pairs/Bottom.md#8-a-consequence-at-either-parity) has a different hypothesis on the number of excess columns.
