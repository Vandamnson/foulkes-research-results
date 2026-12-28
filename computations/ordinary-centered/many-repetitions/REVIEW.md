# Internal review

28 December 2026. Independent mathematical review and formal verification are pending.

## Main points to check

* The first subsequence is chosen under the negation of the uniform bound. One graph surviving infinitely often is enough to retain it. There is no assertion that two arbitrary retained graphs survive on a common member, or that their product survives. Extendibility asks for the entire enlarged pattern at once. Every finite construction is made before varying $a$.
* Fixed-order detection uses the projected component only to establish initial nonvanishing. The later identities concern unprojected derivatives. In particular moving an endpoint uses a cofactor identity in the first $a-2$ letter directions. The two remaining coordinates have bounded total degree because the input is highest. The proof would need revision for arbitrary weight vectors or varying orders on a single input.
* In the bounded-support case the cap after four endpoint moves is imposed only on the selected factors. The other factors still cover every active vertex, including after reserving the three triples with the distinguished receiver. The prior [commutation argument](../singleton-zeros/Proof.md#3-a-graph-on-a-small-support) applies to any such polynomial of the required symmetry. At even width one passes back to the input since all these derivatives include the relevant zero positions.
* The squarefree coefficient theorem is used on a large even set in Sections 3 and 5. It relies on the earlier [finite certificate](../binary-omission-frames/README.md#reproduction). No new rank input is used here.
* In the unbounded-matching case the large paired groups exclude center receivers. Enough large stars and a matching remain intact in possible competitors to apply the extrema on fixed patterns. For zero centers, a choice between two last donors gives a root operator on the four free matching labels. Both one-dimensional permutation characters are absent there, accounting for either sign twist.
* In the bounded-matching case the first extremum counts edges missing the centers. It excludes even one choice of a center. The separate choice about $q$ is needed when unmarked singletons are left. Assignments at step 2 refer only to labels already used at step 1, apart from their new marks or the intended receiver. The unwanted terms involving an extra isolated edge preserve the other three extrema and lie in the prescribed normalized form.
* In the final extraction, the centers of the two-edge graphs must lie outside the shared intersection. There are at most three such centers to discard. The triangle identity uses the determinant of the matrix of squared brackets and its factor of two.

## Computation record

* [Patterns](patterns.py) tests 1,320 bounded-matching constructions. It checks the center and repeated-label exclusions, then enumerates the allowable marked sets after imposing those extrema. It includes positive, zero and negative request balances.
* [Identities](identities.py) tests 500 four-label expansions, 562,666 endpoint assignments for the cap and three identities on 1,000 inputs. The signs come from cyclic Laplace expansion. These evaluations check the symbolic calculations and do not prove the asymptotic parts.
* [Matching](matching.py) checks 13,986 matching and last-donor budgets with either strict or equal final transfer, and 237 bounded-support budgets. The enumeration is a consistency test, not a bound on the order needed in Theorem 1.
