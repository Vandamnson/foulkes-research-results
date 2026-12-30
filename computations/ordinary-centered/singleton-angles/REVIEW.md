# Internal review of the fixed-tail comparison

Two Codex workers reviewed the assembled argument and the Koszul calculation. Both contributed to the development. This is internal review. The draft awaits independent review and formal verification.

## Points checked

* The path changes the first part at each step. Each increment compares the same tail, and the two endpoints alone have the same size. The cap stabilizes at its first tail part.
* In the source, the coefficient of a maximal site gives an upper bound. The low translation kernel is retained until passing to the filtration. In the target the exact count follows from the vanishing and the alternating character calculation. Equality in the second filtration is used only with at least $L+1$ nonlinear sites.
* In the [appendix](Koszul.md), the exterior-degree-one comparison has the sign $[E_{0j},E_{k0}]=\delta_{jk}E_{00}-E_{kj}$. The parameter in the resolvent estimate is chosen strictly above $(R-1)/(r-1)$. The bound $H<r$ eliminates degree two in the original power complex. The norm calculation in Section 3.1 of the [proof](Proof.md) is optional.
* The small-input bounds use $j\ge h$ and $\ell\ge h-1$. For negative $\delta$, it is $H_*+G-1\le h-2$ that gives $r>H$. The three-site correction uses $x\ge3$ and includes the lower terms before leading profiles are taken.
* For the other inputs, the choice of $r_0$ and the second injection are constant in a group. All old occurrences of $y$ are retained in the labelled test. The other new degree $X$ must be separate. The final count adds dimensions over groups and allows overlap between different groups.

## Reproduction and limits

The [checks](README.md) include ten positive transfer examples and a negative control of rank $9$ out of $12$. In the second check the positive blocks have a total of 1,082 columns and the tests detect seven pair relations in the examples allowing them. There are 6,075 parameter tests, including 1,610 with $n\ge i$. These checks do not compute the complete path at the parameters of the theorem and do not establish the unrestricted conjecture.
