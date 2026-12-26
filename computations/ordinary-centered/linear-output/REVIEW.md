# Internal review

This is a self-review. Independent mathematical review and formal verification of the argument and its project dependencies remain pending.

## 1. The test after projection

The earlier [cubic test](../fixed-intervals/Separation.md) applies with the count verified in Section 3 of [the proof](Proof.md). This step only constrains the lowest-size representation of a possible kernel. Its [uniform minor bound](../uniform-minors/Minors.md) ensures that at least $m-1$ copies of the first coordinate occur in every monomial of a low highest vector. The [coefficient calculation](Low.md) is equivariant before fixing the faces, so the intersection of kernels can be checked on highest vectors. The two contributions at the chosen faces have the same relative sign on the pure power. The calculation with one changed row uses both the row permutation and the contraction sign.

The order of input components is essential in the [binary test](Binary.md). A marked quadratic with a loss on a higher position is excluded by maximality of the decreasing list at minimal higher count. A marked higher power with no quadratic loss is excluded by minimality alone. With two or more quadratic losses, increasing a higher position is permitted in the input but the test gives zero without the order restriction. Averaging within equal sizes preserves the desired tensor since its core word is constant in each size. The other placements are killed on labeled words.

## 2. Finite part of the proof

The six [rank computations](coefficients.py) are part of the proof. Each unknown is the coefficient of a single monomial, identified across permutations of the special quadratics. Accordingly the derivative row sums over positions before equal columns are merged. The column count is the number of orbits, without orbit sizes in the coefficient definitions. Independent calculation of the ranks and the link from the matrix to the prescribed coefficients are useful review targets.

The rational [word checks](words.py) solve the same systems for sample degrees and independently check translation invariance on unsorted words. The correction for a pair of quadratics is checked before averaging, including the negative contribution needed from the separate pairs. The remaining scripts provide consistency checks only.

## 3. Ordinary character checks

For clarity, the [character script](characters.py) uses
$$
 n h_n[h_d]=\sum_{j=1}^n p_j[h_d] h_{n-j}[h_d]
$$
with the additional sign $(-1)^{j-1}$ for an exterior outer power. To compute the coefficient from a smaller shape, multiply the Weyl numerator by $p_j[h_d]$, which adds $j$ times a nonnegative vector of sum $d$. A matching of shifted exponents must preserve residues modulo $j$ and weakly increase each matched exponent. Within each residue the matching determinant has nested sets of allowed columns. It is nonzero exactly when the smaller shifted exponents, sorted decreasingly, are in the disjoint intervals ending at the corresponding larger exponents and open at the next smaller one. The sign is the sorting sign. This gives the recursion used in the calculation.

For $n$ slots, complement in the rectangle of width $\lambda_1$ by dualizing the slot representation and twisting by the determinant to that power. This takes slot degree $d$ to $\lambda_1-d$ and changes the permutation symmetry for odd width. The script uses both calculations on the displayed examples and compares a smaller selection with direct weight enumeration. Some examples are below the thresholds. The last four satisfy (1) for $K=2$ with $m=1,1,2,2$, respectively.

The $m=0$ inequality is already included in the [one-deficit result](../one-deficit/Comparison.md). This proof gives an explicit map in its stated range. There is no claim about injectivity of the canonical Foulkes–Howe map.
