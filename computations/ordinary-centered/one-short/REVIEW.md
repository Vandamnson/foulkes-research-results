# Internal review

The review below was performed within the research project. It does not constitute external refereeing or formal verification.

## Proof obligations

* **Generation.** The incidence hypothesis fails at the smallest site counts. The draft uses the actual height of the third minor separately at each larger site count. In the rectangular case it starts this argument only at $s+2$.
* **Dual model.** The single-row dual calculation includes the two relation terms from the incidence equations. At $s+1$ sites for the rectangle the projection also removes the pure products $[c+1]K_{s,c}$. Dropping this last term would change (9).
* **Projection and freeness.** In the case ending in two, a relation over the binary coefficient ring gives a global polynomial at its resulting degree. The kernel description (7) is applied to that polynomial. Only then are its coefficients tested at generic binary vectors. Three disjoint supports eliminate the possible pure products. At least seven sites must remain outside the first support for the common three limiting points and four auxiliaries. This gives $s\ge9$. For $4\le s\le8$ the direct complementary-minor test replaces this argument. Its five nonzero residues are required for the stated proof.
* **Rectangular invariant.** The earlier unprojected invariant alone does not justify a free summand after projection. The test prescribes $s-4$ cubes and six singletons, occupying all $s+2$ sites and accounting for $3s-6$ transverse degrees. Both orderings of the cross pairing contribute equally. The sign of every surviving term is fixed after the common Vandermonde and determinant signs.
* **Degree offsets.** In (4) the first term cancels the full contribution at the late degree. For $u=2$ the next term has multiplicity $U_1$ and cancels the other negative term of (16). If $n>a$ then the cost $C_u(n)$ is zero. A free module counted on only the target can still contribute a nonzero $D(n,h)$ when $h\le a$.
* **Cohomology.** Only the rows ending in one or two have the single-correction formula used here. Both possible rectangular rows have the same cohomological degree. The proof for that shape stops at $a<2s-2$ and does not assume that the two separate formulas can be added.
* **Sign for short gaps.** For arbitrary gap at $a=s+1$, the initial cost $C_2(s)$ has zero subtracted term. The next module uses generation at $n=a$ and all larger site counts are target only. The exceptional small tail $(3,1)$ at $a=5$ invokes the separate result for a three with ones.

## Reproduction

The [finite ranks](base.txt) test the original projected polynomials. A separate [dual calculation](marked.txt) uses only the polarized functions and checks a second set of minors, with the determinants recomputed by a different elimination in the base test. The [rectangular calculation](rectangle.txt) verifies the untwisted and projected expressions, and the [free identity checks](switches.txt) include 2160 inputs with $n+u>a$. The [ordinary tests](ordinary.txt) include 102 inputs under the principal sign criteria with 3614 possible first-two-row choices, as well as additional inputs for intermediate identities. They reuse binary character arithmetic and the earlier transverse extraction implementation. These finite checks do not establish the asserted ranges on their own.
