# Internal review

The argument was developed across several AI workers. A separate reviewer examined both parts, including the use of the earlier penultimate, even-width and polynomial row arguments. This does not constitute external review or formal verification.

## First part

* The two-copy argument uses the induction on rank. An old differential commutes with a shear when its donor lies outside the support. Choosing a copy avoiding the receiver therefore supplies all row constraints in the donor coordinates. The inequality fails at large width because there are at least two donors and boundedly many lower letters.
* For the propagation lemma, contraction excludes the lower indices by total positive degree. A coordinate incident frame excludes the higher indices by dominance. The extra columns allow the incidence equations to be imposed after prescribing the entries on the support.
* The order of the rank comparisons in Section 3 matters. At the same degree-two rank as the exceptional component, a unique quadratic annihilator of higher matrix rank is selected before a square. The auxiliary factors must vanish at the other components in order to use equation (8).

## Second part

* In Section 3 the chart identities hold on generic pairs of a basis change and clean inputs. After clearing, polynomial continuation permits averaging even when a particular translated chart misses the fixed physical split. The special orbit is closed already for the high family and the quadratic probe. The factor depending on the cubic probes is obtained separately.
* Squaring the determinant in (7) requires two polarized copies of each high input. The corrected count gives $2k_N$ labels and order $2k_N$. The extra balancing groups are separate from the probes used for recovery. The high passive factors supply the pivot ideal without increasing the degree cutoff of the principal tests.
* Two further activations are enough for the gluing argument in Section 7. Repeating one newly activated position adds a square on a clean argument, excluded by the next induction step. The old square contributions include a change of the recovered covector on varying the cubic probes.
* In Sections 8–9 an actual hit on a separate high packet is treated by ordinary generator expansion on those positions. Within the principal test a cubic probe hit and an unmarked quadratic probe can occur together at leading order. Omitting that term would give the wrong transfer equations. The unmarked clean parameter can be included in the base of the Taylor expansion, so two Newton steps give all required orders. The factor from removing two marked substitutions is $1/6$. The repeated-probe counts cancel as described in Section 8.4.
* The terminal equations were checked separately by following each receiver permutation. Pairing with the reference vector uses self-adjointness of a sum of transpositions. In Section 10 the expansion into ordinary generators uses the same moving covector across all factors before polarization.

## Reproduction

The [scripts](README.md) use exact arithmetic. The jet solver checks 75 full cubic hits in dimensions one through five of the remaining space, plus 25 full quadratic cases. A separate determinant calculation checks the polarized exchange formulas and another test expands the graph coefficients in 51 odd sizes. The proof also uses the linked project drafts, whose full arguments were not independently reconstructed in this review.
