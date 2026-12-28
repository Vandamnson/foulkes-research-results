# Internal review of the single-four calculation

The [result](Proof.md) is an ordinary multiplicity comparison. The arguments use characteristic zero. Independent review of the geometry, sign estimates and earlier dependencies is pending.

## Points checked

* The row of type $(3,2^d)$ cannot start at the length bound. After removing two determinant columns, one transverse letter would remain. The extra centered factor in (1) also vanishes identically there.
* At degree two the shortening removes precisely the first four. The hypothesis $v+f>0$ excludes an additional even-row kernel. At degree three, the local primitive on a divisor has the product of the other linear factors, so the primitives agree on intersections. The construction takes place before projection to the transverse type.
* The two rational Schur calculations use the alternating site action after the three full determinant columns are removed. The correction for a missing nonpolynomial summand is killed by a transposition on two unused slots. Both formulas have been tested at the lowest admissible twists.
* The row starting at $M$ contributes an exterior cohomology term in degree $t-J$. At equality this term must be kept in the degree-zero extension. The test of the free numerator includes the cases of negative total degree in outer inversion.
* The polynomial part at the second variable can survive near the first site count. Section 7 uses the shift identity in the first variable independently of this issue. It checks the three short offsets separately and keeps the correction at the very first site distinct from the Euler coefficient.
* The first-moment argument in the mixed case uses the presence of the cells in the first three rows specified in Section 2. It does not require a second four. The checks retain the unbounded family at $f=1$.
* The parity exclusion in (11) is used only after controlling losses at positive weights. The small exterior factors require their own checks, including the odd bracket lengths. The five-site nonadjacent exception is evaluated on ordinary multiplicities.

The [tests](README.md#reproduction) give finite certificates for the ranges indicated in the proof and additional consistency checks. They do not verify the geometric identifications or establish the general claim on their own.
