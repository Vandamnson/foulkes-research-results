# Internal review

This draft was developed and checked with OpenAI Codex. Independent mathematical review and formal verification are pending. The unrestricted ordinary conjecture remains open.

## Scope and dependencies

[Theorem 1](Proof.md) uses the increment identity and degree filtrations of [GE](../growing-excess/Proof.md), including its projected insertion, lifting and reassignment results. The new comparison begins with choices of degrees and the two weight lemmas. Theorem 2 uses in addition the long-first-row result of [FT](../fixed-tail-increase/Proof.md). The corollary in §6 uses the same additional results as GE §7. The checks of earlier results were selective.

## Points examined

* A separate review of the interpolation checked the endpoint cuts and all eight equality permutations. At rank five a vertex of the opposite pair can still enter the fourth place in a cross ratio. The leading coefficient is unchanged there. The projective substitution uses the same number of brackets and the same degree at each position for every polynomial. The correction weight need not be invariant.
* Two further reviews of the argument checked the reverse use of interpolation on the old group. Applying its translates to a relation lets us cancel the common character scalar. The rank of the restricted matrix therefore gives an injection from a direct sum. The rectangle is inserted at one index chosen **before** counting the enlarged patterns. The count at that index can still use all the original intervals.
* The old group acts on just the positions adjoined at the chosen degrees. Its full character is retained in the input bound even after dropping the projection on the distinguished pair. The added positions can be put before the chosen small entries. In the case with many available rows, the proof forgets the old group at the expense of forty pairs of rows.
* The staggered proof uses the lower pair's **previous** reduction to bound the upper pair's new reduction at a downward step. All changes to the old decrements are multiples of one more than the bound on a single old step. This recovers the old pattern, with the interval record used for the other part.
* The count of assignments in §4 requires exclusions for both final entries. On reversal it uses a lower bound for the maximum common to the entire range at fixed parameters. The product bound on $sg$ controls the number of retained markers, while the excess above the degree floor controls the old profiles. No independence of the different assignments is used.
* At the stated lower endpoint $2^{25}\log(2a)\le a^{.001}$ and the ratio $a^{.001}/\log(2a)$ is increasing. This verifies the overlap with FT. The first legal order need not be diagonal, so the monotonicity assertion alone would not give the corollary.

## Finite evidence

Run the [reproduction commands](README.md). The tests verify the following parts of the constructions.

* [Graph](ordered_graph.py) tests all permutations for ranks 5 through 8 and full matrices of the minor substitutions modulo $1000003$ in ranks 5 and 6.
* [Interlacing](blocks.py) checks 4,860 patterns in 972 sets of parameters, including 2,413 with a nonempty interval record. The [forty-pair calculation](forty.py) checks the diagonal inequalities and the final reduction at three full schedule lengths, with and without unused steps.
* [Nonuniform corrections](nonuniform.py) uses exact trace calculations for 34 examples and 388 comparisons. [Input recovery](recovery.py) tests 27 additional examples, with both input and output signs and 108 pairs of characters.
* [Choices](choices.py) tests 288 instances with repeated values and 480 distinct assignments on scaled examples, along with the exponent budgets, margins and overlap constants at their endpoints.

These checks do not test the whole plethysm inequality at the very large onset.
