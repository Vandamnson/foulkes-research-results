# Scope of internal review

The results are research drafts. The work and checks were developed with OpenAI Codex. Independent review is pending.

## Algebra

* Polarization is in the argument of degree $d-1$ after fixing the common factor. This allows different residual powers while keeping that factor fixed. The cancellations in the main proof use the earlier theorem at $a=d,d-1,d-2$ separately. An untreated donor may change degree in a cancellation, since it is a spectator for that operation.
* The descent uses the decomposition into joint letter and slot types. A single highest projection in the slot variables would be insufficient. Multiplication of matrix coefficients gives nonvanishing on every common Pieri pair. The deletion coefficients are $b!\,r_i$, including at the marked donor. The only use of a repeated transfer in the cancellation is first, with an empty receiver.
* The two-donor argument was reviewed separately. The evenness of the largest pair parameter is needed in excluding the second three-slot type. The case where that parameter is zero uses all slots, including the first. Isotypic projections for an entire block commute with operations inside the block. The use of a maximum does not project onto a smaller overlapping block and then assume it remains symmetric in all receivers.
* In the endpoint argument the determinants divide simultaneously by unique factorization. A third coordinate is needed to compare the product constants of two possible antecedents. The stronger conclusion for odd rank comes from vanishing of the preceding polynomial itself.

## Computation

* The four-receiver argument is the only computer-assisted part needed for the stated one-factor theorem. Both runs use the same Gelfand–Tsetlin generators, with their indexing and coefficients checked against [Molev, Theorem 2.3](https://arxiv.org/pdf/math/0211289#page=11). The tests of swap symmetry differ, as do the primes and the order of the triple. Each run is sufficient for vanishing. Agreement does not independently verify their shared generator routines.
* The upper bound 40 in the row generator includes the largest possible first part at every depth. The coefficient test checks the size of the enumeration independently. The conclusion uses only zero nullities of the full constrained systems for positive first part.
* In the direct check the residual monomial determines the monomial in the linear factor by subtraction from the input weight. It is therefore safe to key rows by the residual monomial. The test is over the prime field with 1009 elements. It checks the rectangular nullity one in degree two on balanced weight, and zero nullity at the other five weights. It cannot by itself establish the general theorem.

These arguments concern one linear factor. Passage to completely split forms would require controlling further restrictions.
