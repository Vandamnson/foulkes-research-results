# Internal review

27 December 2026. This self-review accompanies the [draft](Proof.md). Independent mathematical review and formal verification are pending.

## Scope

The statement on $B$ uses the order of the original alternating polynomial. In the application, the [joint kernel criterion](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction) is used to deduce $BF=0$ from loss. No condition on the penultimate row enters the transfer argument. The rank conclusion restricts the input to $X_{\ge R}[\mu]$. It gives no right to add another rank contribution without a further separation argument.

## Order calculation

* $N_1$ has the order of a single swapped term at the corresponding diagonal. The only possible zero of $1+A_i^{-1}$ is on the last pair index, so lower indices are excluded even when the multiplier has a zero.
* At the old pair the swapped terms combine by a difference because the input alternates. The comparison of $N_2$ with its interchange uses the degree $a$ at $x$ before differentiation. It gives $a-j$ at order $j$. The commutator with $E_{u y}$ produces $-E_{z y}$, which is injective on the indicated coefficient by the degree difference.
* In the next steps $E_{u y}$ commutes with $E_{z y}$. The transfer back uses $t^{-1}E_{y z}$, hence the jet at degree $b$ can use the original jet through $b+h$. The strict inequality $b+h<s$ is necessary. The replacement of the pair spectrum by (7) is done separately for each round trip. Simply substituting the spectrum of the unequal-degree pair into $P_c$ would give the wrong falling factorial.
* The exact [transfer checks](transfer.txt) expand $P_c$ directly against the factorial products, compare the two scalar formulas for $1\le c\le80$ and include 1,200 cases of the binary construction. The example shows sharpness of the local loss and has no required extension to a kernel element of the lift.

## Paths and polarization

* In the path calculation each derivative in the fresh argument pairs one source with one destination. On a path the last arrow must act first, so differentiation never hits a coefficient supplied by a preceding arrow. The common vertices off the paths account for all remaining permutations. Keeping them together allows the application of the norm identity to both sides of the pairing. A bound on one cross term alone would miss the count of path systems.
* The [direct checks](propagation.txt) differentiate monomials and separately evaluate the path expansion. For the determinant tests take a square matrix of the $k+q$ arguments and use its determinant to power $r$ times the product of first coordinates of degrees $c$ on $S$, $c-1$ elsewhere. If $|X\setminus S|=t$, the scalar taking this input to the corresponding input for $X$ under $D_X^*D_S$ is
  $$
                   \sum_{j=0}^{k-t}\binom{k-t}j r^{\underline j} c^{k-j}(k-j)! .
  $$
  Indeed replace each source column by itself plus an independent multiple of $z$ and use the rank-one determinant expansion. In the adjoint substitute $z=\sum_{i\in X}t_i v_i$ and take the squarefree product of those parameters. Each derivative of the determinant power must then use a different common position. The second calculation groups transfers by path length, with factor $c$ per path arrow since these transfers kill the determinant. These are tests of the expansion and estimates on this family.
* Substitution in $BF=0$ first leaves the swapped position unpolarized. The other slots already provide at least $a-m-1$ multiples of $u$. The resulting divisibility by the required power of $t$ persists after polarization. Using the equation at $w=u$ alone would still give a factor $u$ in each slot outside the set where a square is required.
* Moving $w,u$ oppositely ensures that a change in a square position uses two powers of the parameter. This makes the number of exponent-zero slots strictly decrease in every correction. When it falls to zero the second count is strictly smaller, so the base case covers it even at the endpoint. The sum over the unchanged square positions is taken with the original ordering. All terms have the same conversion factor $a^{-m}$.

## Examples

The [integer tables](examples.txt) check the simpler sufficient test against the path sum through $a=201$. The first $M=2$ example listed for (16) uses $a=19$, with guaranteed order $13$. At $a=15$ the guaranteed order $9$ is insufficient for (5), though the two extractions still differ on the polynomial.

In (16) the sum is over injections, with ordered labels even for repeated factors. The transverse frame gives the prescribed signed minors up to a common nonzero scalar. The table normalizes this scalar to one. Coefficients are counted by assigning the two possible bracket terms, with any pure square positions assigned last, and by multinomial expansion of $L_A,L_B$. The [independent computation](coefficients.txt) expands all bracket choices for the small examples, including $a=15$ as an algebraic check only. At $a=9$ the additional grid test uses coordinate orders four and three. The target exponents are one below these respective orders, so homogeneity prevents any other monomial with the same residues. The direct coefficient is $-380160$, congruent to $182$ modulo $10009$.
