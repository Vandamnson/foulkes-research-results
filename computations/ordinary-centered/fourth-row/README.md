# Ordinary Foulkes multiplicities with an unrestricted fourth row

Local research draft, 16 December 2026. Prepared with OpenAI Codex. Byline blank. The proof awaits independent review. No priority or formal verification claim. The full ordinary conjecture remains open in this investigation.

Read [the twelve-page paper](output/pdf/Fourth-row.pdf) or [the editable text](Fourth.md). The new range allows the third and fourth rows to have arbitrary lengths compatible with the partition. The proposed theorem assumes $b\ge a\ge10^{120}$, $\lambda_2\le (1+10^{-7})a$ and $\lambda_5\le0.004a$. The proof in (2) is given in the paper. The two smaller-width reductions in Section 1 invoke the [three-site](../three-sites/Boundary.md) and [distributed shear](../distributed-shear/Comparison.md) drafts, both included. The [earlier block argument](../fixed-block/Block.md) motivates the comparison and supplies a separate theorem for more rows across a large gap.

## Priorities for review

1. The skew columns of $\beta/\rho$ may start below the first row. Check the lattice-word filling and the fact that columns $\rho_2<j\le\rho_1$ contain the second row and omit the first under (6). In (5) independence follows from the leading term on the centered distinguished sites and the free scalar isotypic decomposition.
2. In (9) the third coordinate either has an exact degree or is equal to the other coordinates. In the binary grouping, the low pairs with the same residue may have more than two occurrences of a given first exponent. Only the pairs with $h<2G$ use the two-occurrence estimate. Every additional pair pays its own marginal cost.
3. The Casimir estimate uses all Hermitian generators. In the unequal case the projected weight has last coordinate $nQ$, so the last part of the highest weight is at most $nQ$. Check the sign in the scalar product with $v_0$. Each group of columns needs only one decomposable exterior vector, and the auxiliary product takes place in a polynomial ring.
4. The record retains the low counts and large replacements. In the inverse, remove the full multiple of 51000 before decoding residues. Different high lists survive in distinct label spaces. The small last-coordinate bound on those lists yields a dimension bound inside the full scalar-stable space even though the restricted weights need not themselves form a subrepresentation.
5. The final pure factors are of degrees one and two. The detached sites have distinct odd degrees above the low range. This permits adding copies only after checking the distinct direct summands are scalar stable. Equation (14) uses the retained dimension after all choices.

## Exact checks

Extract the complete archive and run this in ordinary-centered/fourth-row with Python 3.10 or newer and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

Add the option --previous to include the earlier suites. The script checks the manifest and compares the five local records byte for byte. The earlier tests can take several additional minutes. All checks use the standard library. Rebuilding the PDF with reading_copy.py also uses ReportLab and TeX Live. The archive and manifest can be refreshed with package.py.

| Record | What was checked |
|---|---|
| [Costs and decoding](budgets.txt) | Exact forward differences in (7) and (8), 56,654 choices of small frames, 25,464 high-label inversions, and the large parameter inequalities. |
| [Characters](characters.txt) | Tensor alternation for 63,700 skew shapes, including 45,136 outside the complementary range. In 57 tests the moment bound is compared with exact rectangular characters obtained by interlacing and Weyl alternation. |
| [Recovery](recovery_skew.txt) | 96 nonzero recoveries on four distinguished and two free sites. The last scalar part is positive in 48. All use a free first part above the final part of the residual target. Equal pivot orders are grouped using symmetry. |
| [Skew certificates](examples.txt) | Seven finite shapes. The previous column uses the earlier complementary test. The overlap column counts skew contributions with $\rho_1\le\beta_3$ and the beyond column those with $\rho_1>\beta_3$. Their sum minus the cost is the new certificate. |
| [Direct ordinary coefficients](direct.txt) | Eight pairs of multiplicities using full four-variable multiset counts and Weyl alternation. This computation does not assume that the cap estimate is attained. |

The records check identities, implementations and specific cases. The proof of the uniform statement requires the mathematical arguments in the paper.
