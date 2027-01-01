# Internal review

1 January 2027. Two separate model reviewers checked the one-alphabet proof, its mixed extension, and the explicit rank estimates. The checks below are internal. Independent human review and formal verification are pending.

## Projection

* The alternating site character comes from twisting by the odd common length. At a fixed size the exterior space has an orthonormal basis indexed by subsets. The upper bound by the sum of binary entropies follows from subadditivity on the uniform law over the legal subsets.
* The determinant expansion keeps identical row and column choices in the inactive positions of each minor. An arbitrary unit tag vector is allowed. The first large wedge in the norm estimate is decomposable, and only the other action needs to be a contraction.
* The matrix-unit argument also uses the first column itself. The coefficient bound there controls the off-diagonal norm of both the first row and the first column. Operator conjugation for the second alphabet uses a paired creation map with the degree factors from normalization.
* The small-block average uses the Schur complement $(C^*)^{-1}$ before taking adjoints, and $C^{-1}$ for the resulting coefficient. The tag and regular patterns differ by at least five in the first new letter. A small letter cannot become an untagged large-only term within the chosen tag space. When all positive-change letters are confined to tags the extra central phase cancels the corresponding weight in the highest coefficient.
* In the logarithm expansion, split a factor of the diagonal occupation matrix between two neighboring infinitesimal operators. The Hilbert–Schmidt bounds on these two factors keep the remainder weighted by the mean row sums even when the ambient monomial basis is large. The mean identity cancels the leading phase up to the small charge on large letters.
* The density trace is bounded below before removing the high-probability outcomes. Their total mass is smaller than that lower bound. The remaining orthonormal family bounds the trace above by the largest remaining probability times the rank of the relevant projection.

## Construction and constants

* The small-excess auxiliary determinant is a sum of cofactors. A contraction inserts a repeated row of commuting derivatives. The initial patterns are separated so that the diagonal term remains nonzero under alternation.
* For large excess the auxiliary sites have full row rank in the first alphabet. Their site degrees are disjoint from the bounded regular degrees. The highest Laurent coefficient isolates the specified placement after alternation.
* The incoming mass bound for the paired deletion kernel is uniform over all degrees. Translation by a common law preserves its bound on individual probabilities. The error in the subsequent transfers uses the mass of sites incident with the given letter. The entropy estimate for the many small proportional moves uses the degree-weighted bound, avoiding any assumption that the rank grows faster than a logarithm.
* Both reviewers checked the rank estimate with $B=100(1+n+\log a)$. The bound $d\ge20$ replaces divergence of $d$ where the construction discards a bounded number of letters. The factor $B^{40}R^4$ in the global estimate and the two local error terms fit within the displayed exponents. The entropy gain of order at least $a/n$ exceeds the recorded losses.
* The final common length deduction uses the previous even, small-length and gap results as inputs. This review does not independently reprove those drafts.

The accompanying tests include 330 wedge determinant comparisons, 68,784 cancelling contraction summands, 66,481 paired thinning transitions and two character calculations for each example. The signed-permutation averages in the finite tests concern exterior powers where that finite group acts irreducibly. The proof itself uses the full unitary groups. The unrestricted conjecture is open in this work.
