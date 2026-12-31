# Internal review, 31 December 2026

This draft has been read within the project by several Codex agents, including fresh readers of the combined argument. No consequential gap was identified in the final reading, conditional on the cited results. The work awaits independent mathematical review and formal verification. The entire chain of earlier project drafts has not been independently reproved.

## What was checked

* The [main argument](Proof.md) uses the size reduction of the [repeated-part draft](../fixed-excess-ties/Proof.md) before its tie hypothesis enters. The target equality that required many ties has been replaced by two lower bounds and a quotient estimate. The original nonzero source condition is retained before using marker insertion.
* In [Lifting](Lifting.md), the filtration first lifts in the full floor-zero complex. The leading terms with a full symbol are independent even modulo the smaller cap. The cohomology calculation includes the exterior letters, and the homogeneous group acts separately on each resolution term. It need not act on the resolution maps.
* The spare-site lemma has a finite range. The total degree, lengths, determinant shift, change in permutation character and first cohomology were checked. A failure at rank two lies outside its hypotheses and is recorded in the paper and tests.
* [Reassignment](Reassignment.md) now applies ordinary Pieri branching to the whole product before separating small sites. This is possible because the loss is smaller than the number of separated sites. The two minor multiplications shift distinct labels to distinct labels. The column substitution acts on matrices with fewer rows than columns and uses dual coefficients on the core.
* A first version of the horizontal-strip step lost a polynomial factor. The interval calculation removes the loss. Reducing the uniform donor bound by one can invalidate the result, as shown in §3 and checked in the [unimodality tests](unimodal.py).
* The sparse count allows a logarithmic number of old full entries. For the dense count, projecting a pair after removing a bounded number of sites leaves enough total degree for the Casimir argument. All sites colliding at a new degree are included. Bounding their number is essential to invoking a fixed-rank weight lemma.
* The two uses of the smaller-cap target are separate numerical inequalities. Both have coefficients tending to zero. No independence across the different uses of that same multiplicity is asserted.

## Scope

The [finite checks](README.md) verify ingredients, including some cases outside the sufficient hypotheses. They do not furnish an onset for the comparison. The conclusion is uniform in all parameters except the fixed upper bound on the second-row excess. No claim of priority or of a solution of the unrestricted conjecture is made.
