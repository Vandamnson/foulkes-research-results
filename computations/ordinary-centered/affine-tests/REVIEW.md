# Internal review of the affine argument

29 December 2026. Three agent readings found no blocking issue in the containment proof. The reviews also checked the reduction to homogeneous tests, the sublist bound and the one-row interpretation. Independent mathematical review and formal verification remain pending, including for the earlier intersection theorem.

## Checks on the reasoning

* When homogenizing an identity for one placement, it may use external labels outside the initial support and center labels not used by the polynomial. Extra ordinary columns can be moved onto the external dummy labels. At an unused center of nonzero height the height is a unit modulo the power of the center ideal. The proof now explicitly handles the possibility of discarding all homogeneous tests.
* Each ordinary tensor input ranges over the full dual of a degree-bounded quotient. Pure evaluations alone lose nilpotent information.
* The generating bound comes from the fixed Hilbert function. Surjectivity of the finite projective projections permits compatible lifts and their annihilators give a homogeneous ideal. The limiting ideal may fail to be saturated. Only the ideal on the target side and the kernels of evaluations at finite points need saturation to use the last degree alone.
* In the separating argument one point of the parameter locus must account for all ordinary inputs and all proposed center matches at once. A power is taken before polarization so the ordinary quotient relations hold even in the presence of nilpotent elements. In the repeated polynomial the only shared inputs are centers of the target witness. Its remaining factors form a tensor product on separate labels.
* With minimal lists, containment in both directions forces equal Hilbert functions and full center matchings. Irreducibility and dimension establish equality even if the two containments used different permutations.
* The bound on the number of centers to be tested uses disjoint bases chosen from the evaluation vectors, retaining indices even when values agree. The equations in Section 8 determine a permutation radical. No generation of the full ideal by those equations is claimed.

## Reproduction scope

The first finite comparison used every center in every placement. This incorrectly excluded a test with no assigned centers. The corrected comparison includes every partial placement and passes the 324 ordered comparisons in the recorded output. The checks do not infer equality on an infinite ring from equality on three columns. No priority claim is made.
