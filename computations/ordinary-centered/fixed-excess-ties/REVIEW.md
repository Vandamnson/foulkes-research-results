# Internal review, 31 December 2026

This is a working proof. The internal review used Codex agents, including a fresh reading across the [main draft](Proof.md), the [marker argument](Promotion.md) and the [weight lemma](Lemma.md). No consequential gap was identified in this reading. Independent mathematical review and formal verification are pending. The earlier project results were checked for the hypotheses used here. Their entire chains of dependencies have not been independently reproved.

## Points checked

* The reduction in the gap preserves the second part and the ties. The fixed-distance result is applied for each fixed distance separately. The proof needs no estimate uniform in that distance.
* The target cutoff is used to lift all positive profiles. The source uses just an upper bound. The determinant insertions preserve the kernel on the whole low algebra. Restricting the kernel independently at each count of the degree-$s$ positions would require justification.
* The case without markers occupies target profiles with at least $g$ full symbols. All other reassignments avoid full symbols, including after the shift. Each reverse count includes the order of the new entries.
* The Casimir argument controls the common kernel of pair projections on the contributing types. It uses the original nonzero source summands to bound the total high degree. The main draft now explicitly discards zero inputs before insertion.
* The weight estimate uses a growing gap at an internal index, an invertible Vandermonde system, and a lower bound at a balanced weight. The prefix argument includes both possible endpoints. All coincident old sites are included when imposing the output characters.
* The cited quarter-area bound applies at every fixed excess through three when the remaining area is small. At excess three the area is exactly the tie count.

## Limits

The [reproduction instructions](README.md) cover the included finite checks. Numerical success does not yield a uniform onset. In particular the constants in the weight estimate depend strongly on the rank. The unrestricted conjecture remains open.
