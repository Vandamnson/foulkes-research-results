# Internal review

Separate readings checked the proof, the scalar counts and the orbit injection. The results are proposed for independent mathematical review. They have not been formally verified.

## Points checked

* In [the proof](Proof.md) the section from dual functionals to marked families is chosen linearly. Each summand acts on identities of the initial minors before site averaging. This permits the exchange in every summand. Even at $e=E$, the number $m$ of simultaneous powers satisfies $m+e\le E+1$.
* The cost $L$ includes the scalar restriction at degree $K$, even though this degree is removed from the unrestricted source loss. This gives the full marked comparison at the adjacent step. Propagation reduces $D$ and $K$ by the same amount.
* The substitution lemma uses a left inverse before taking a quotient. Scaling a complement of a coordinate span gives the support assertion. Substitution need not take $F_E(N+1)$ into the lower output filtration. The kernel after the output quotient is contained in $F_E(N+1)$, so an input complement suffices.
* The [scalar proof](Scalar.md) counts exclusions separately for the empty tail. Column tails at full support require a check on determinant powers. At $e=1$ the sign and trivial representations agree. For other types diagonal weights detect nonconstant weights, and off-diagonal operators preserve full support when the common weight is at least two.
* In [the orbit injection](Coding.md) an output assignment may split a stabilizer block. The map on permutation modules sums over a fiber, which explains why the output stabilizer must be contained in the input stabilizer.

## Finite checks

* [Arithmetic](growing_arithmetic.txt) covers 9,212 propagated parameter sets and 606 corollary endpoints. The numerical substitutions give $(H-q)/a\le566573/4096000<0.15$.
* [Substitution](growing_restriction.txt) constructs initial minors and performs exact elimination for 13 small shapes. These test the lemma in isolation, including cases where the output projection has nonzero kernel.
* [Orbit enumeration](coding.txt) tests all 66,253 input orbits across twelve pairs with $2\le D\le5$ and $2D\le q\le 2D+2$, plus 287 boundary and larger inputs. The decoder uses combinatorial ranking of weak compositions. Both exact recovery and the stabilizer test are checked.
* [Scalar and sign checks](scalar.txt) compute 4,795 full-support characters, with sign multiplicities by cycle averaging. The scalar calculation checks 109 lower-support and 42 upper-support comparisons at $K=90D$ for $2\le D\le5$. The eight individual deficits in the lower test were all column tails, with sufficient surplus on the tested companion types. These parameter choices test the separate scalar estimate, which does not require the bound involving $H$.
