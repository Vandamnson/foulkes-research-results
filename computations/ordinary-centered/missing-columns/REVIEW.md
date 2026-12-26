# Internal review of the moved-box comparison

This [research draft](Proof.md) and the earlier project results it uses await independent review. The calculations here check parts of the proof. They do not certify the unrestricted conjecture or the rank of the canonical Foulkes–Howe map.

## Restricting the target

* The derivative order is minimized first. The missing-column count is then maximized across every pivot choice and every eligible pivot derivative at that order. Otherwise the bound for the second set of free coordinates would have no justification.
* A missing site concerns a monomial in the free negative variables of the restricted derivative. The corresponding entry of the restricted gradient has zero coefficient there because the first differentiations avoided that site and the original polynomial has no singleton. The statement applies to the full column at once, even when there are several negative rows.
* Solving for the normal vector uses only the original pivot inverse. The unused bottom entries are still algebraically independent over the field used for reducing the top block. The degree argument concerns the whole vector, since a degree-zero vector in one column cannot annihilate that variable column identically unless it is zero. The first entries then follow from the reduced top block.
* After scaling, the new pivot matrix is invertible at the origin. Taking the order before evaluating at zero matters. A nonzero coefficient may itself vanish at zero. The substitutions are regular in both directions, so an order bound survives at some new derivative and traces to at least one original monomial. The maximal missing count bounds its free support because the generic coefficient cannot have been identically zero.
* The estimate for $z>l$ retains the loss $2(z-l)$, at most $2(r-1)$. At $l=0$ there is no pivot change. The final argument applies to arbitrary linear combinations with the common row degrees, not just to each fixed profile separately.

The normal-coefficient check uses exact ranks with the top block reduced and signed minors at the first possible degree. The switch check uses Newton relations with $p_1$ set to zero on the active columns. On the incidence space their gradients are products of active linear forms times a cofactor vector. The test checks the Newton gradient at centered numerical points and the coordinate changes and orders symbolically. These are tests of the local algebra with the site difference chosen for those relations. They do not require the global numerical range of Theorem 2.

## Projection and counting

* The small profiles require only two copies when marked. A single pair is placed in the third block. There are at least two full blocks of rich sites excluding the pair, even after the interchange. Demand is counted in whole minors. Using degree in a suffix gives an upper bound even if a taller minor also meets an earlier column.
* The two coefficient tests have identical block totals. A correction in any stacked determinant strictly increases the weighted degree, so terms from different corrections cannot cancel that increase. The individual column degrees of the pair distinguish the surviving summands. The block test puts both marked sites in taller minors, with fewer than two singleton factors at each. The determinant expansion uses the later column first. The imported determinant routine orders by site number, so moving that column back contributes a sign for each displaced column.
* The largest part of an excluded profile may be repeated. Choosing its first occurrence forgets some symmetry and has no multiplicity factor in the edge count. The output has three genuinely new part sizes. At each edge multiplication back in both alphabets is a left inverse to polarization on the input. Incoming edges are counted by the value of the consecutive pair's smaller member and the remaining piece. There is no claim that all these injections have independent images inside one destination.
* The small graph tests use reduced cutoffs to include ambiguous destinations. The large examples use the stated cutoff and include edges between excluded profiles. The estimates test integer rounding, the degree losses and the endpoint constants. Examples of positive source multiplicity use even $t$ so $g/2$ is integral.

## Dependencies

Theorem 2 uses the mixed model, the earlier profile and determinant constructions, the ground invariant lemma and disjoint transfer at large last part. For (2) the odd case uses the finite bound of the staged lift. Equation (3) adds the two order estimates and quadratic stabilization. The large constant reflects these inputs. The asymptotic result allows any fixed positive loss from $6/5$ and does not include the endpoint as a uniform assertion.
