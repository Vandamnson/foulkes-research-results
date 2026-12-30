# Review of marked transfers

The integrated proof uses two separate checks of the filtration and the leading coefficients by Codex agents. It has not had independent human review or formal verification. The earlier reduction and primitive in [AT](../adjacent-tail-a/Proof.md) are inputs.

## Why the filtration matters

A primitive containing $Y$ cannot simply be multiplied by $Y$ again. A proposed alternative via projective fibers also lost a weight shift in its connecting maps. That argument is not used here. Taking orthogonal complements for unrestricted unmarked sites would pose another problem, since the adjoint of a contraction can move a small factor outside the equations involving the marked site.

The solution is to preserve the count of small sites at the first step. Equations at the marked site then live entirely in the small factor. Taking the orthogonal complement on the large factor is legitimate there. Subtracting an actual incoming contraction differs from subtracting the fixed-count part only in higher counts. This gives the upper bound needed from the quotient, with no claim of a canonical decomposition of that quotient.

In recovering the uncontracted equations the leading coefficient has to be taken on the **full** output. The $Y$ derivative is used later on the incoming boundary. The two extra large sites contribute sizes $d$ and $d-r$, and the determinant contraction costs $d$. At threshold $s+1$ the resulting surplus is $B+p-r-1$, so nonnegative surplus suffices for completed degree $-1$. In the truncated adjoint recursion the two exterior reordering signs differ by $(-1)^{r-1}$ for every position. The rank argument needs joint injectivity, then adds the individual leading ranks by separating sizes.

In the support lemma the disjoint omitted sets are chosen at a monomial minimizing the number of contained occurrences. Every inserted factor is new. This avoids any sign or repeated-odd-symbol issue. Once $t=m$, the fixed large monomial forces the last letter into the marker in every possible contributing term. It is this last use of the replacement equations that excludes equality.

## An explicit example at the numerical boundary

Use $\lambda=(22,12,3,3,1,1)$, $a=s=6$, $d=11$, $B=5$, $m=3$, with the letters of $H$ numbered 0 through 10. In [the witness calculation](witness.py) the marked factor is the determinant on two size-six sites, with exactly one occurrence of $u$. It has 462 terms. On three larger sites take
$$
       X_{10}\left(X_8 Z_{9,10}+X_9 Z_{10,8}+X_{10}Z_{8,9}\right),
$$
where the ordered indices give the signs of the contractions. Their product with the marked determinant has weight $\xi=(4^8,3,3,2)$ on $H$. The program checks highestness, the marked replacements, and the truncated adjoint equations.

The unmarked small site fixes the old marker uniquely. After fixing the leading marked site as well, just one tag subset contributes. The program extracts individual coefficients of the large factors by enumerating assignments of final site masks to initial sites. In each assignment the donor of each contracted letter is forced or the assignment is impossible. With the indicated ordering, the four coefficients are $12$ for the quotient input and $-4,8,-4$ for the three leading tests, before the common marked-site signs and factorials. These are coefficients in auxiliary tensors. The ordinary source and target multiplicities are separately computed as $12,48$ in [the direct comparison](ordinary.txt).

This supplies a test in the exceptional upper bound. The filtration of the source gives an upper bound, so this does not assert that every such input lifts from an actual source vector.
