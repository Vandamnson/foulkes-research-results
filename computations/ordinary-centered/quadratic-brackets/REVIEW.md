# Internal review of the quadratic bracket comparison

Two readings of the arguments and separate finite calculations were carried out during development. This is an internal audit. Independent mathematical review and formal verification are pending.

## The reductions

The statement uses the earlier shear comparison through $2a+3$. At equality $B+2q=2a+4$ the adjacent value is $s=a+3-q$. For $q\ge5$, outside the height criterion and the immediate staircase range $l\le q-2$, one has $q-1\le l\le x$. Failure of the three-row bound gives $2l\le s+\nu_2$. No assumption about the adjacent first row being legal is needed for the earlier reductions, which already concern the ordinary comparison at the requested gap. At $q=2$, the general differential bound can miss the second step. The proof records both the direct theorem for this width and an argument using the even-gap theorem at that step.

## Checks of the constructions

* In [Third](Third.md) the second extraction of a maximal site leaves the unique transverse type $\eta$. The generator argument for width three allows only $(2^k)$ and $(3,2^k)$, with multiplicity at most one. The Koszul resolution keeps the total linear count including exterior positions. Its cohomological shifts give $t\ge r-1$. The endpoint $s=10$ uses integrality in $l\le s-4$. Both scalar constructions were checked for the site count, cap and nonzero leading term, including the $k=0$ cases.
* In [Exchange](Exchange.md) the transfer of $e$ letters uses the reciprocal of $\binom\beta e$ and averages over all bijections to the chosen positions. Whole exchanges of sizes two and three act diagonally. The two estimates for size four allow both one quartic and two quadratic brackets. In the low-height part the two exceptional values $s=9$ and $s=10$ were checked in the lifting inequalities. The assignment at $2d=\alpha+1$ can share a degree with a different assignment. The joint product estimate and then the separate mixed-bracket projections distinguish them.
* In [Dense](Dense.md) the positive operator is obtained after embedding the quadratic factors in tensor space. For each chosen subset of pairs the full symmetrizer is positive semidefinite. The sum over subsets preserves the symmetry between pairs. When the fifth-power derivation is used before replacing the donor, a surviving term must take each selected linear transverse bracket to $20[y^2][y^3Z_i]$. A forbidden factor cannot be repaired by a later application. At the exceptional indices a vector with a nonzero zero-linear part necessarily has a nonzero one-linear part. The minimum positive count can therefore be used there. For the cohomology bound at $M=q-1$, at most $M$ resolutions contribute and the degree satisfies $t\ge v-M+1$.
* The projection onto a range of numbers of linear brackets is equivariant. Tests that keep particular scalar and mixed brackets establish independence within this projection. They are used before tensoring with the largest bracket on the specified Pieri path. When comparing with the differential contribution, all terms of that contribution have at least the prescribed number of linear brackets, including those of larger bracket degree.

## Two computations at the finite endpoints

The Schur recurrence uses the power-sum expansion of a complete symmetric function and applies the Weyl alternant. Independently, [boundary.py](boundary.py) takes cycle averages on the sum-zero representation $V_n$. Write
$$
   I_n(j,\rho)=\dim(\operatorname{Sym}^j V_n^*\otimes S_\rho V_n^*)^{\mathfrak S_n}.
$$
For a permutation of cycle lengths $c_i$ the generating function for complete symmetric functions is $(1-z)\prod_i(1-z^{c_i})^{-1}$. Jacobi–Trudi gives the Schur value. At $b=a+1$ all tested labels are legal and $B+q<2(a+1)$. Starting one inner-degree step above either original orientation, the first-row gap is at least the number of sites, so the [marked-site equality](../marked-restriction/Proof.md#1-the-restriction-theorem) applies to every further increment up to $B$. The cap at $B$ is automatic. Consequently
$$
 \begin{aligned}
 S_b&=I_a(0,(B,\nu))-\sum_{0\le j<B-b}I_{a-1}(j,\nu),\\
 T_b&=I_b(0,(B,\nu))-\sum_{0\le j<B-a}I_{b-1}(j,\nu).
 \end{aligned}
$$
These calculations agreed on all 19 rows of counts and sums, covering 440 individual comparisons. Both tested each inequality. The smallest difference at the 35-label endpoint of Dense was 114.

The [operator test](quadratic_check.py) covers 20 instances and checks the derivative and highest equations as well as the exact coefficients after projection. The [parameter test](dense_ranges.py) covers 17,303 triples and checks marker coincidences, caps and cohomological inequalities. These are checks on the arguments. The general inequalities are proved in the drafts.
