# Internal review

## Scope

The [draft](Proof.md) assumes at least one three and at least one two after the single four. The first assumption removes an extra group at inner degree two. The second removes the other positive shear row. The proof cannot be applied verbatim at either endpoint. It concerns ordinary multiplicities in characteristic zero and uses the earlier [single-four geometry](../single-four/Proof.md) and [comparison for threes and twos](../transvectants/Proof.md).

## Points checked

* At $J=0$ the degree-two line twist is $r+1$ and the first length at the cutoff is one. The next length vanishes. The negative lengths contribute one homological degree earlier. This accounts for both late shifts.
* At $J=1$ the truncated line resolution gives two possible Tor indices per degree. The earlier vanishing lemma applies starting at $g=r+3$. At $g=r+2$ the proof uses the actual generator coefficient. It does not assume that the connecting map has maximal rank.
* The comparison uses both $R_J(w+1)$ and $R_J(w+2)$, with no use of either polynomial at any other site count. The smaller of the two numbers of threes in the earlier results is $r-1\ge1$. The references for odd gaps establish the signs of these individual sums.
* After subtracting three determinant columns, a nonpolynomial summand whose induction was discarded could affect the replacement rule. The argument with the number of singleton slots eliminates its alternating weight space even when the total dual degree is equal to the number of sites.
* The two uses of interpolation are separate. The first one uses $r+1$ values in the variable $z^b$. For the subsequent coefficient calculation, the Laurent degree bound in $z^r$ is eleven. The specialization at 80 only proposes the numerator. Twenty-seven other specializations certify it, with a separate test at three. The two smallest relevant parameters, $w=1$ and $r=2$, are retained.
* The polynomial part in the second transverse variable can affect the answer at one two. Its two terms were checked against ordinary extraction before separating the hook contribution.
* The sign in the remaining relation comparison uses $K=\rho J-2M+1$. Its parity excludes zero exactly in the case where a scalar loss can matter.

An earlier version of Section 5 omitted the endpoint $l=6$ in the support bound for (18). The expression in (18) itself already included this endpoint. Its value is $U_2 G(3,r-5)$, for example $U_2$ at $r=5$. The added argument treats its sign directly and the hook test checks the identity. No comparison statement changes.

The [reproduction commands](README.md#reproduction) test the finite calculations used here. They are independent of the project’s exploratory files. The geometric statements and earlier dependencies still need independent review.
