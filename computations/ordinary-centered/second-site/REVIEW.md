# Internal review of the second large site

[Manuscript](Comparison.md) · [Reproduction](README.md#reproduction)

This is a self-review of the mathematical argument and an account of the computational evidence. There is no external report or Lean certificate.

## Mathematical checks

1. **The sign and range of the mixed comparison.** In (3) only $a<i\le b$, $h\le j\le a$, $i\le m$, $p=m+w-i-j\ge0$ need new work. Thus $p+1\le k$. Under the row test, $h\ge5$ forces $v\ge1$, giving $j\ge6$. The proposition is separately stated with these finite hypotheses. Its output bounds imply $v+p+2t<j$, which excludes three large degrees and excludes two occurrences of $l=j-t$ in the subtracted term of (8). The two equal top degrees at $x=\delta$ are counted as ordered in (7), an upper bound.

2. **Two cap filtrations.** The first estimate (7) uses the entire difference $G$ from the earlier paper. The linear-site transfer is injective after grading by the maximum remaining degree, because the monomial in higher brackets is preserved. In (8) the positive term is constructed by lifting through the quotient with at most one degree $l$. The negative term is bounded by taking the degree-$l$ coefficient. The two bounds are in the directions required for a lower bound. Distinct values of $l$ are separate graded pieces. One cannot simply add bounds which spend the whole of $G$ repeatedly.

3. **Lifting.** At size $d-j$ the first two parts are bounded by $m,w$ by interlacing. The two inequalities in (6) use $i-1$ sites of cap $l-1$ and $i-2$ sites of that same cap. With $w$ fixed and $m=i+j+p-w$ the two margins increase with $i$. Substituting $i=j+1$ gives the lower bounds printed in the paper. The last condition in (6) justifies the earlier two-bound estimate even if $l$ is small.

4. **A cap after the growth of the first row.** In (10) the centered model is used only for two types whose first parts fit their caps. Raising the first part by $x+t$ uses a power sum of degree at least two on at least three sites. In (9) the next increase by $\delta$ uses linear brackets. It preserves the site cap even when the resulting first part exceeds it. The equality of characters with the centered restriction kernel does not identify multiplication in the two algebras. Keeping this distinction matters already for the example of Section 5.1.

5. **Multiplicity accounting.** For each old path $\gamma/\kappa$ the inequality $\kappa_1<j$ gives $\gamma_1\ge i>\kappa_1+\delta$. Its new path satisfies (11). Every path assigned in (12) instead has $\gamma_2-\sigma_1+\delta=q>0$. The last rows of $\sigma,\gamma$ determine $u$ before inverting the pair assignment. Thus the pair assignments need to be injective separately at each $u$. Distinct paths in Pieri's rule count separate copies even at a common final type. Multiplicity bounds for each path suffice.

6. **Uniform counting.** In the first assignment $t\le2p+2$ since $x=\delta$ means $z\le p-1$. When $q_0>1$, $q_0+x\le i+p-m=w-j$ on the first line. For the second assignment $q_0\le t$. The bound $2t+p+1\le(p+2)^2+1$ uses the last value of the consecutive ranges. Failure of the finite count gives no conclusion on the sign.

7. **The first extra box.** For $m+w=a+h+1$, the only potentially uncovered term in (3) has $i=a+1$ and $j=h$. At full height, projection after extracting the degree $i$ is injective because every residual type needs at least $j-2$ rows. In (16) vanishing of first cohomology for $U_0$ and $U_1/U_0$ implies vanishing for $U_1$. The two quotient contributions therefore add. At the determinant exception, twisting by $j-1$ interchanges ordinary and alternating symmetry exactly for even $j$. In testing the two-donor transfer, the initial $t$ linear brackets form one symmetric power. At most $j-2-t$ higher sites remain. Pieri forces $t\le2$ without requiring the derivative kernel to split by this count. The two determinant signs in (17) give $(-1)^{w-t+t}$.

The endpoint hypotheses were checked against the existing [tail bound](../triple-degree/Comparison.md) and the statement and exterior-product argument of [Two missing factors](../second-width/main.tex). The full earlier papers have not all received a new independent review.

## Reproducible evidence

* [routes.txt](routes.txt) records 64,104 paths on 765 generated parameter and shape instances. These include 4,938 with equal top degrees. The program checks interlacings, the strict separation from (11), the inverse and uniqueness. These are paths before weighting by the residual multiplicities.
* [parameters.txt](parameters.txt) records 353,493 assignments across 1,593 parameter tests, including 90 using the second rule. The strict family is tested by exact integer budgets through $a=1200$ at five scales. The last two outputs show a passing and a failing numerical criterion.
* [capacities.txt](capacities.txt) uses the [cycle character routine](../sum-bound/characters.py) to compute $I_r-I_{r-1}$. If the new first part equals the cap plus one and the second part is smaller, it subtracts the cost of the unique forbidden degree. Indeed in the uncapped positive-site space this degree occurs at most once. Its quotient has coefficient $V_l\otimes L_{r-1,l-1}$ by the same lifting argument as (8), under the checked area inequality. Removing a strip of size $\sigma_1=l$ leaves just the lower rows, which fit the cap. Hence the correction is the uncapped difference on those lower rows at site count $r-1$. For $(8,7)$ the program also computes each required capped value independently by full characters. The larger tests use the correction or the automatic cap as applicable. The counts of old paths test disjointness. Only the first grid compares their weights individually.
* [ordinary.txt](ordinary.txt) uses [full monomial characters](../polarized-quotient/mixed.py) at $(a,b)=(7,8)$. For $\lambda=(33,10,5,2,2,2,2)$, the two ordinary multiplicities are 19 and 164. The mixed terms are 4 and 39.
* [equal.txt](equal.txt) checks (17) at 2,808 choices by integer interpolation, including 1,320 odd values of $w$. The separate test at $(i,j,w,t)=(7,5,3,3)$ gives zero outside the height bound. Direct full characters verify 113 instances of the mixed comparison, including both parities at the determinant exception.

These computations check finite inputs. Neither the proposed uniform results nor the unrestricted conjecture follow by extrapolation from the records.
