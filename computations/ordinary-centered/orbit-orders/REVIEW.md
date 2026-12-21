# Internal review of Orders of minors

This is a self-review of the [paper](Orders.md). Independent mathematical review and formal verification are outstanding. The finite calculations are diagnostics. None replaces the general proof.

## Proof dependencies and potential failure points

1. **Joint injection.** The common balanced vector in [Lemma 2](Orders.md#2-interpolating-the-order-of-the-slots) is chosen before relabeling. Every ordered input has the same residual slot degrees. Taking all the averages together costs a factor of $b!$. Only the generic matrix is used for recovering a polynomial. A special matrix certifies that its determinant is nonzero.
2. **Restricted matching lists.** In the [first list](Orders.md#4-detecting-changes-of-block), the at-most-three incidence estimate applies to cycle supports and reserves only. The full extra rows have many more entries. The cycle rows retain exactly their original supports. Thus surviving minors give genuine hitting conditions. Omitting a row in the probability estimate requires counting extensions of partial matchings, since their induced distribution can be nonuniform.
3. **Orders of minors.** For a block-preserving permutation, active rows see no reserve and exactly as many selected slots of their color as there are active rows. Every matching uses all these slots on the active rows. A matching of cost zero on the remaining rows persists under the permutation. The strict order comparison in [Section 5](Orders.md#5-reading-many-digits-in-the-same-minor) uses both facts. At the entry level distinct indeterminates prevent cancellation between minimum matchings. At the product matrix level the diagonal is the unique term of least order.
4. **Padding.** The additional tests of [Section 6](Orders.md#6-balancing-and-invertibility) may depend on the desired ordering. They have order zero at that ordering. Since all orders are nonnegative, padding cannot destroy the strict minimum. Complementation subtracts the same order from all entries in a row, preserving the comparison. The two lists of tests precede the choice of reservations for the additional tests.
5. **Dimension.** In [Lemma 4](Orders.md#8-the-cost-of-tall-columns), columns of equal height count separately. Using all ties gives an upper bound on the harmonic sum even if the eligible ranks start late. In simultaneous deletion the parity is that of the original column indices. Taking parity after discarding bad columns would require a separate justification. The preliminary constant in the complete-column corollary was increased to $e^{142}$ so that $e^{284}/13>e^{280}$. The main conditions are independent of that corollary.
6. **Scope.** The second example in [Section 9](Orders.md#9-consequences-and-scope) meets the tall-column criterion while eventually missing the area criterion. It has no complete column. The first meets the area criterion with $W=0$. The examples compare these sufficient conditions, without a claim of priority or exclusion from unrelated methods.

## Exact checks

| Program | Expected output | Evidence |
| --- | --- | --- |
| [Constants](constants.py) | [Log](constants.txt) | Rational inequalities for the sampling estimates, test count, dimension losses and complete-column consequence. Two examples with $b=2^{4096}$ are evaluated without expanding the partitions. |
| [Queries](queries.py) | [Log](queries.txt) | 55,440 configurations of the shifted rows. The four small batches cover 49,968 internal permutations. The four compressed schedules check the sizes, colors, reserves and counts for admissible $b,H$. |
| [Balancing](balance.py) | [Log](balance.txt) | Six-vertex cycle with 720 row permutations, 2,223 avoidance checks and six completions with fixed degree vectors. These reduced matching examples test parts of the construction separately. |
| [Orders](orbit.py) | [Log](orbit.txt) | Signed polynomials for 112 minors. All 5,040 permutations in the seven-slot example are checked, including the centered product. Translating that row gives the full determinant order. |
| [Dimension](dimension.py) | [Log](dimension.txt) | 43,853 shapes with tall columns for $3\le b\le8$, 22,517 distinct nonempty deletion multisets counted across individual shapes through $b=7$ and 84 larger checks. |

The dimension calculation uses rational lower bounds on logarithms from harmonic sums. For each small simultaneous deletion it also checks the exact ratio of two Weyl dimensions against the product of the affected factors. The seven-slot illustration uses its own matrix and balanced products, outside the size hypotheses of Proposition 3. No enormous interpolation matrix or large plethysm coefficient is computed.

See the [reproduction instructions](README.md#reproduce-the-checks).
