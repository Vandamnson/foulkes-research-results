# Internal review

Two Codex reviewers checked the assembled [comparison](Proof.md) and [rank argument](Rank.md). A further review of the construction examined the successive filtrations and the recovery of mixed exterior degrees. Some of the reviewers helped develop the method. These reviews found no remaining gap in the proposed proof. Independent mathematical review and formal verification are pending.

## Points checked

* The divided powers give an integral matrix before reduction modulo two. The distance argument allows proper nonempty subsets of the coordinate groups. The second choice of columns needs rank at least $d+i+j$ after excluding the prescribed private letters. The homogeneous cone argument and the Hilbert function comparison pass the codimension estimate to characteristic zero.
* The filtered generator calculation uses the entire set of levels and marker sizes at once. The reserved count becomes a grading at the first step. A bounded Koszul complex in that count gives the depth argument over the full polynomial coefficient ring before restricting the site count. The length argument uses the original equivariant blocks.
* The first matching of the split family is completed before choosing new sections. The second matching identifies the primary core. The parameter counts nominal secondary omissions while the polynomial degree counts actual omissions. Equality of the two increments forces every cap, even with old coefficients of different degrees.
* The symmetric polarization factors cancel the multipliers in Section 5. The complement signs are consistent across even secondary sizes. The anchor test must precede the use of the least number of letters of $F_1$ off the padding position. The exterior rank test then keeps all degrees, including the empty secondary list.
* The constants were checked for both applications, including the estimates imported from the odd adjacent proof. The first version of the illustrative family started at $a=200000$. At that point $m=1$, $C=5$ and $q=200002<48000C$. The revised example starts at $a=240000$. This correction does not affect the theorem.

## Reproduction

The [four tests](README.md) include exact elimination on 13,781 columns, 40,700 single-marker sign checks, 105,520 parameter settings, 18,296 primary profiles and 14,688 ordered secondary terms. These checks test specific calculations in the argument. They do not establish the general theorem.
