# Internal review

These arguments and checks were developed with OpenAI Codex. The review is internal, and independent mathematical review remains pending.

## Comparison at four orders

* The argument uses the exact [two-column formula](../two-column-splitting/Proof.md#1-two-results) with a hook and a sum over occupied sites. The centered hook factor differs from that of the one-two calculation by a ratio independent of both orders. The mixed polynomial identity in that calculation includes the zero boundary.
* With $v=ab-p-2B$, legality at the previous three orders changes at $v=a,b,a+b-1$. When $v\ge b$ the only possibly illegal term has positive sign in the mixed difference. The reflection argument needs ordinary positivity for the reflected part treated formally. The proof separates terms with more than $a$ occupied sites and handles their intersections before reflection.
* When $a\le v<b$, only two orders are legal. The remaining calculation tracks the binary weights $a+r,r$ with $r=v-a$. It handles the hook separately and applies the exterior lemma after multiplying by all the required genuine factors.
* At a jump of one at the top exterior index the plain high-weight statement can fail. The proof checks the presence of a nonscalar multiplier or pairs each scalar with $U_4$. The symmetric shift theorem used for both indices large requires a smaller side at least five and a larger side at least nine. These apply to both Gaussians for $j\ge6,n\ge53$.

## Checks

The finite exterior and pair estimates were rerun with the linked Gaussian routines. The pair check includes 692,407 parameter choices. The direct Weyl calculation covers 1,096 legal current labels through $b=7$, of which 653 have more than one two below the second row. It includes all four legality patterns and finds 373 strict mixed differences. These examples test the original coefficients without the binary decomposition. They do not replace the infinite arguments or the finite proof obligations in the cited drafts.
