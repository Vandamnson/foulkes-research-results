# Internal review

These checks were made by the drafting system. Independent mathematical review and formal verification are pending.

## Coefficients

The polynomial uses the sum over ordered triples. For example the coefficient of a term with three distinct transverse sites is six times the corresponding symmetric entry. The shear equation on the polarized entries has coefficient one in each summand, including repeated sites. With two transverse sites held fixed the same two-by-two linear system determines both repeated entries. With one site held fixed the remaining bracket relation follows by cancellation over ordered pairs. Polynomiality of the last coefficient follows by coprimality of the two coordinates. These arguments work at the rational level when testing a target against an insertion.

The affine exponent of a source vector at degree $c$ is measured before multiplying by its pure Vandermonde. Adding $d$ slots shifts this exponent by the sum of the new indices less $\binom d2+sd$. This also follows from (3) since the degree added there is $\binom{n-3}2+3(n-3)$, whose change from $s$ to $n$ is exactly $\binom d2+sd$. The exterior factors have bound $N-1$ in both transforms. The distinct-site transform is injective on rational shear arrays.

## Finite arguments

In [certificate.py](certificate.py), all sums over symmetric exponent lists count repetitions. Sorting a wedge introduces the permutation sign. The [imported functions](../marked-wedge/descent.py) for the Vandermonde and its products use integers. The first calculation uses no modular reduction even though the same imported file also contains modular routines. A dependence after appending each transformed target column includes that column with nonzero coefficient. Induction on the columns proves containment over the rationals. The exact integer operations give kernel bases, whose dimensions also agree with the independent ordinary counts. The table through the center gives $2(1+2+5+6+8)+8=52$.

In [ranks.py](ranks.py) the central-weight rank of the combined columns is checked modulo a prime. Because the columns lift as actual integral products and the upper bound is the dimension over characteristic zero, equality proves spanning in characteristic zero. Pure ranks in the table alone are reported as lower bounds. The entire right side of (5) is equivariant. In each degree the central weight detects every constituent, since the parity is constant.

## Range and limitations

Increasing $d$ adds a distinguished root *after* division by the auxiliary Vandermonde. The new auxiliary degree is $s+h$ and the previous auxiliary degrees stay unchanged. Increasing $s$ takes the pure factor on the old side and requires one more degree in each auxiliary slot. The scalar from symmetrization is nonzero in characteristic zero.

The elementary product argument through seven sites requires $h\ge3$. If the chosen site is missing from a determinant, at most two incidences with the other determinants have used its degree. The remaining linear factor can be used without displacing that site from the other determinants. The inner generation step starts at $h=8$ and relies on three determinants of size three. It uses no assertion about the entire ring of shear invariants in higher transverse degree.

The strict example uses $h\ge4$, $s=4$. It measures what separate divisibility misses and is consistent with the earlier [one-insertion theorem](../marked-wedge/Proof.md). No classification of all two-insertion images is claimed.
