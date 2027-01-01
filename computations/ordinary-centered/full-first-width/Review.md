# Review guide

The main claim concerns the ordinary coefficients. Nothing in the proof asserts that the canonical Foulkes–Howe map is injective. The proposed argument needs independent review.

## Where to try to break the proof

1. **The two kernels in Section 2.** The same centered polynomial is tested in two different ways. Restriction appends a zero to already centered inputs. The degree test varies one *independent* input before centering. The corresponding projections need not preserve the invariant space. Equation (2) follows from the restriction being onto on unrestricted symmetric invariants. The argument never needs that statement on sign vectors.
2. **The orientation of a diagram.** On the real standard representation a site line is orthogonal to the associated hyperplane. Under the determinant twist and duality, weight zero and weight n interchange and the permutation character changes by sign to the power n. Only the sum property and the symmetric dimension expression are transported. When the extreme heights sum to n−1 and are distinct, complementation interchanges their counts.
3. **The two spanning tests.** Check that each test works simultaneously at every label before the permutation average. A functional killing the two kernels pulls back along a surjection and vanishes on both tests. Proving a spanning statement on the entire product of exterior powers is stronger than what is needed. The converse implication is unnecessary.
4. **Freezing and contraction.** Minimize the common intersection among nonzero tuples first. Freeze enough columns to realize that intersection. Every choice of new inputs in the remaining columns then has common intersection contained in the frozen one. In a single variable the sum of the exterior powers of the coordinate hyperplanes is precisely the kernel of the simultaneous contraction. In (7) and (8) the remaining columns alone cover all original labels, so the frozen factors can be expanded freely. Privacy only refers to the remaining columns.
5. **The two maximizations.** First maximize union size to establish (9). If a specified column has size r, a full union with nonzero value now exists. Then maximize absolute value among full unions. After a replacement the union stays full because the removed label occurred elsewhere. A set losing its sole private label can regain privacy only from the single removed label. The triangle inequality counts each such label at most once. These quantifiers matter for Lemma 4.
6. **Restoring the frozen columns.** The pairwise lower bound applies to *every* nonzero tuple with singleton intersection. This allows it to be reapplied after changing the remaining inputs. In the case with two private labels in the designated column, the omitted core label forces one additional label from that column. The minimum-height frozen column is needed to count enough minimum columns at the end.
7. **The exceptional line.** For the top component in Section 8, the raising condition still holds because the letter action commutes with projection in the site space. On this component one may subtract a multiple of Y to eliminate the line component of X when the line component of Y is nonzero. All n copies of Y must then come from the line by weight, so setting Y equal to the displayed generator detects the component. The kernel dimension calculation is only needed for the refinement about direct restriction. The ordinary inequality uses the single nonzero vector and the upper bound on the top rank.

## Numerical checks

| n | tails | equal | strict | outside earlier criteria |
|---|------:|------:|-------:|------------------------:|
| 3 | 1 | 1 | 0 | 0 |
| 4 | 5 | 5 | 0 | 0 |
| 5 | 21 | 14 | 7 | 0 |
| 6 | 84 | 13 | 71 | 0 |
| 7 | 330 | 29 | 301 | 2 |
| 8 | 1,287 | 54 | 1,233 | 18 |
| 9 | 5,005 | 103 | 4,902 | 107 |
| 10 | 19,448 | 180 | 19,268 | 543 |

There are 26,181 distinct tail labels. These include zero multiplicities. The last column counts 670 labels outside the earlier local sufficient criteria tested in both orientations by the functions named typ and short in dimensions.py. It makes no claim about earlier results in the literature. The logged exceptional count tracks the (n,2) line and its distinct untwisted dual when applicable.

- The direct character calculation agrees coefficient by coefficient with the class average on all 111 small labels through n = 6. The larger grid uses the class average alone. Its checks include complementation with the parity twist.
- The exterior identities are checked on 7,814 contraction coordinates and 4,017 single-site coordinates. The mean and replacement test uses 1,710 evaluations with fixed-seed integer forms. The enumeration counts 8,718 omission patterns in the cases where the single-private-label contradiction is invoked, modulo permutations of the other sets, for 7 ≤ n ≤ 15.
- The exception check evaluates the sums of brackets directly, independently of the expanded formulas. It includes 14 nonvanishing witnesses, 56 top-line tests and 56 general evaluations from n = 7 through 20.

The programs do not check the spanning theorem for arbitrary dimensions. No external review, proof assistant verification or public release is represented by these checks.
