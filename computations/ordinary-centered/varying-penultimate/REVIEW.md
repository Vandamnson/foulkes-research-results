# Internal review of the varying-gap argument

This is a record of mathematical checks during drafting. The reviews were performed with Codex in the same research project. One reviewer checked the low-rank identities separately and a further reviewer read the complete quadratic argument, including the rank-four correction and both ways of supplying determinant columns. The latter review led to a corrected cross-reference in Section 5.1 and clarifications about the extra list in Section 2.3 and the probe count in Section 3. Neither review found a remaining mathematical error. External peer review and formal verification are pending.

## What is being claimed

The proposed map is the average of a product of first-order transfers. The result concerns the ordinary comparison for $g=b-a\ge3$ under a lower bound on the penultimate row. It says nothing about injectivity of the canonical Foulkes–Howe map. The bound grows with the gap, and the proof gives no coverage of general short diagrams.

## Points checked

* **Mark coefficients.** The row-order convention can give a common sign. It cannot change the relative signs at fixed order and fixed receiver set. The direct contraction check compared the products of falling factorials as well as the signs. Old labels of profile degree zero may still carry marks.
* **Displaced receivers.** The counts concern disjoint sets of probe labels even when two factors share a vector argument. One full input in rank three and a full input together with a missing mark in rank four require extra care. A separate review of the low-rank identities checked the Hessian derivative, the derivative of the iterated covariant and the shear argument. The direct rank-four computation found 12 nonzero mixed variations without the correction and zero with it.
* **Support.** In the first test the total number of copies of $x$ bounds the cost of exceptional probes. In the second test it is the pair count that bounds their number. Interchanging these two budgets would leave a gap. Singletons can be removed without decreasing the pair count and the extra cofactor positions fit outside the occupied list.
* **Single large entry.** After the common transfers cancel, the determinant cofactor relation is applied inside the complete product at the selected order. Discarding terms of smaller order on the basis of maximum support would be invalid. Computing on entire columns accounts for the signs and repeated occurrences. Strictness of the final transfers uses the bound on the last row.
* **Distributed columns.** A column used in the common linear combination has an additional occurrence outside it. When the exceptional-probe count is tight this occurrence excludes a full hit at that column. If all full hits occur in one block, one unused mark of each color can remain. Multiplication by the block factor still kills the square of the corresponding coefficient. This is why all terms use a common vector before coefficient extraction.

## Reproduction

The four checks are described in the [reproduction instructions](README.md). They use exact arithmetic on the displayed ranges. None of the checks substitutes for the deduction from a nonzero kernel vector in arbitrary dimension.
