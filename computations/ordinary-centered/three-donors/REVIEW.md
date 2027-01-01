# Internal review of the linear-factor draft

Research draft of 1 January 2027, developed with OpenAI Codex. The checks below are internal. External mathematical review and formal verification are pending.

## Logical dependencies

The [paper](LinearFactor.pdf) proves its overlap lemma first. The marked transfer uses this lemma, the elementary shift and a three-slot interlacing argument. The labelled common-factor argument then uses the marked transfer and induction. The linear-factor result uses this labelled assertion on a symmetric subspace. This order avoids relying on the earlier finite classification or on an instance of the desired conclusion.

The review covered the following issues in separate passes, including checks by multiple research agents.

* **Projection order.** Slot projections on the two incomparable intermediate blocks need not commute. The proof projects only onto a full block and a common smaller block when both intermediate restrictions must be retained. Each of those two projections commutes with each intermediate central projection by nesting.
* **The overlap lemma.** A one-row assertion in the positive variables is first used modulo the contractions on an intermediate block. The relation on the full block moves these contractions to the omitted slot. Both resulting polynomials live in the same freely varying coordinates since $j\le c-2$. The hypothesis $M>0$ supplies the common occurrences needed for full symmetry.
* **Labelled transfers.** In the three-slot proof the maximal choice of middle entry excludes cancellation of the new row. The induction for two common letters needs a preserved symmetric pair among the treated slots. This is why the conclusion allows an alternating kernel.
* **Extremal pair.** The two transfers from the third donor are injective successively. They preserve maximality on the chosen pair. The intermediate weight obtained on the two receivers and the third donor is forced by the two-slot tests. A forbidden row in a different ordering produces the second exchange criterion.
* **Exchange formulas.** The appendices use shifted entries in the generator products and unshifted entries in the labels. The missing summands at the lower end of the second exchange are included as zeros before taking the finite difference. In particular the factor $H$ vanishes when $b=1$.
* **The exceptional type.** Symmetry is used after fixing the common prefix type. A nonzero exceptional projection forces a positive middle entry at the three-receiver step. At four receivers the interlacing intervals allow a neighbor, which contradicts the pair Casimir test.
* **Returning to one receiver.** The extra three common transfers from the first extraction are injective on the remaining symmetric donors and commute with the indicated block projections. Moving from the third donor into the retained receiver is then internal to the block. The final contradiction uses the polynomial lower bound on the last twisted entry.

## Reproduction

The [exchange output](swap_check.txt) covers 13,248 coefficients from the first formula and 7,232 from the second, including 21 predicted zeros. The [direct labelled test](marked_check.txt) covers 20 parameter triples and 221 sorted letter weights. Including weight permutations the input dimensions sum to 83,651. These are modular checks of finite matrices. The all-degree statements require the mathematical arguments. Build instructions and checksums are in the [README](README.md).

The statements concern restriction to forms with linear factors. No step establishes a general comparison of the two ordinary plethysm multiplicities.
