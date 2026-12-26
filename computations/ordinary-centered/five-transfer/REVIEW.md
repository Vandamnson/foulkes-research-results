# Internal review

Self-review of the [direct transfer](Proof.md) and [binary projection](Binary.md). Independent mathematical review and formal verification remain pending. The main earlier inputs are the signed model and the ordinary interval reductions used for the asymptotic corollary.

## Counts and equations

The count in the target increases by one via a single size-five exterior site. Its core vector $Y^4$ is independent of the inserted old top site's $X^3Y$. The $X$ contractions pass through insertion and kill the new top site. The product of the five $Y$ contractions is equivariant on the row side after including the determinant of that site. The full joint kernel is invariant under both core letters, which permits the final isotypic projection. Counting the degree of the added letter before and after contraction gives $a+4-5=a-1$.

The signed model uses a five-letter alphabet even if some of the five indicated excess columns have length zero. The test for the original rational type uses the number of positive excess rows before transposition. That number is at most $a-1$.

## Recovery

The component of least exterior order need only be killed by the order-lowering parts of the source derivations. Over the commuting field these are independent and the projection of their common kernel on exterior generators to size three is injective. It follows that a nonzero component with at most six size-three sites and no size-five site exists. This argument uses the top generator's nonzero contraction, even though the size-three part alone supplies full rank.

Four old low sites and the added top site must be hit to produce the selected output. Other source components cannot contribute to those size counts. Moving the four singleton factors into a common order gives the determinant sign in the minor. The [signed expansion](exterior.py) tests all degree-four monomials in the ten skew entries and checks both the factor four and the alternating basis signs against the Pfaffian products.

The lower bound on the second skew exponent uses the number of triples forced to contain a given position, and the first part after dual Pieri. The determinant twist on the four-vectors adds $M$ to the first part. This bound is applied to low isotypic components of a vector already of total row type $\gamma$. The common kernel of the Pfaffian derivatives is excluded before the binary projection.

## Separation

The marked cubic cannot simply be treated as a different species. Its core vector and those of the old size-four factors can mix under core projection. The two tests in the binary lemma distinguish its position after projection. The inner product calculation is performed on tensor powers, so the coefficient in each earlier placement must include the division by $M$. The quadratic multiplication map is used only to construct a test. The final minimum-difference summand has $Y$ as highest letter.

For the short range the projection Gram matrix uses the full word norms. The individual cubic raising coefficients give squared norm ratios four and three after division by the factorials. At exchanged positions the only common raised word has two pure $Y^3$ factors. This gives $3t^2$, with no other contributions. The displayed singular cases fall outside the explicit hypotheses.

## Scope

The injection uses all five row contractions against the new core letter and has no later alphabet. Adding even a sublinear number of boxes outside the interval can change these equations. The result does not assert a neighborhood of the five-column boundary or full ordinary positivity. The character calculations are finite checks separate from the proof.
