# Internal review

29 December 2026. The proofs and their project inputs await independent review and formal verification.

## Coefficient calculation

* The twist on a component of degree $d_i+gm_i$ is $\det^{-m_i}$. A scalar on a single marked direction therefore subtracts $m_i$ from its exponent. The norm test for a common line has only nonnegative summands, including all unmarked inputs. Scalar list entries of type $(0,0)$ are discarded.
* At a nonzero closed orbit there is a marked component, since otherwise a scalar contracts every entry. Orthogonality of the common lines uses any such nonzero component. Its residual polynomial after division by the marked power is in the complement by minimality.
* For an even coefficient, exchanges of common lines inside a given marked set act trivially on its entire projected normal space when paired with the correcting sign. Exchanges between sets act trivially on the intersection. Those facts allow inclusion and exclusion with commuting projections. For the odd character and one new direction the prescriptions on intersections vanish by (3). The argument for that character requires the stated restriction.
* Polynomial lifting is by normal coefficients along the closed orbit. High-order remainders are controlled using finite generation of the Rees invariants and the finite extension of quotient rings. The quotient by the image is used as a module only. The restriction statement at the origin is finite codimension, with no effective bound.
* Uniformity uses polarization only at unmarked columns, then unitary changes between list entries with **both** degrees the same. Zeros beyond the reduced length are permissible in the compatibility condition. The Pieri statement is for bounded weights and bounded multiplicities on the selected labels.
* The odd composition is zero at every size. The eventual converse comes from the lifting argument. The finite computation uses an upper bound supplied by a nonzero next extraction and a lower bound from integer minors modulo a prime. For instance the odd example with five labels of degrees $(1,2,2,2,3)$ reaches four dimensions out of five. Separate dimension checks show why even parity alone cannot imply surjectivity at small widths.

## Ordinary application

* The finite-list argument is applied in the ordinary polynomial ring with a fixed number of rows and infinitely many columns. Restricting to the given multidegree eliminates every label outside the original set. Averaging acts only on the multipliers since the generators are already special linear invariants.
* The list bounds the number of edges through any one label of each selected product. Disjointness preserves that bound when assembling the three groups. We keep an even number of copies per group and can drop edges by commutation. The parameters of the coefficient theorem are fixed before increasing $a$.
* For a fixed receiver the determinant signs are the Laplace signs up to a common sign depending only on its multiplicity. The two undisturbed groups would need two copies of the same donor for a different receiver. The three supplementary labels are arbitrary at the desired receiver, giving every required last-donor choice.
* The conclusion using $BF$ concerns the common kernel of the specified minors on fresh labels. No kernel of the averaged transfer is assumed for the derivative itself. In bounding incidence we maximize a disjoint collection within the same multidegree. The replacement can change the edges of a product, so the argument does not identify a fixed vertex cover inside every original hypergraph.
* The [bounded-exception result](../reverse-growth/Theorem.md) supplies the eventual comparison for the even case of Section 7. The proof does not need the proposed third-part threshold or any lower bound on a last row.
