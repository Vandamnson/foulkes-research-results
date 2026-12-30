# Internal review

Reviewed on 30 December 2026 with separate Codex passes on the two-row count, the zero-surplus tests and the combined proof. No unresolved objection emerged in those passes. This review assumes the complement, derivative and transposition results in the linked research drafts. It does not constitute independent human review or formal verification.

## Which hypotheses enter

* The two-row estimate uses odd $a$ twice. Pure markers at size $s-1$ commute while small sites of size $s$ alternate. The bound on residual $V$ types can be imposed coefficientwise. The complementary $A^*$ label is read before fixing individual basis letters of the large factors.
* The correction equations in CC, Section 5 use $ks+R-B+1>ks+1$. The stronger lower bound on the surplus in the old proof ensured a large symbol containing all the first $s$ letters. Here one separates the components that have such a symbol and applies (4) to the rest.
* At $T=S$ the strict content estimate is unavailable. At $g=1$ the equality argument in the preceding draft uses $k-D=k$ and gives a contradiction already from $w>0$ once a full large site occurs. For larger gaps the present statement retains $T>S$.
* The degree lemma uses a generic dependence on $a-1$ columns of dimension $a-2$. At $N=2$ the first homogeneous comparison already requires $d+1\ge2$. When $L=1$ the bound in (9) just says the original degree is nonnegative.
* In the direct test a single old distinguished site can contribute. The asymmetric allocation makes its remaining power exactly $a-2$. The mixed test uses both color bounds and vanishes on functionals from the full-symbol derivative. This last point is needed when the two sorts of contribution coexist.

The four [checks](README.md#reproduction) are reproducible supporting calculations. In particular the coefficient evaluations concern labelled terms and the moment tests concern a necessary condition only. The argument for the infinite family and for the general inequalities is in [the draft](Proof.md).
