# Internal review of the exponential factor

22 December 2026. This is an internal mathematical and computational review, with no formal verification or independent review. The theorem is a partial result in characteristic zero.

## Proof checks

1. **Which interior.** The [hypotheses](Diffuse.md#1-a-comparison-in-the-interior) are stronger than an upper bound on the number of extra boxes. The first $d$ heights divided by $M$ tend to infinity. Their distances from the full height at all steps must either be $o(M)$ or much larger than $M$. The odd distances are checked at $a+1$ because $R_j$ cannot increase. These conditions ensure that perturbing the fixed labels by $O(M)$ keeps the real parity problem feasible using only symmetric types.

2. **Projection.** The bound (7) is used after enlarging the marked site to ordered $Z$ slots. The first block of $v$ slots carries a Specht module with diagram contained in $\tau$. Both dimensions of $\tau$ are needed for its lower dimension bound. The diagonal projection commutes with the remaining general linear actions, so it can be estimated within their multiplicity spaces. Once one column is marked, the remaining smaller diagram determines the original one for the specified size. Summing by scalar levels prevents any penalty of order $M\log M$ in the logarithm. The comparison with the reference contribution is on the scale $f^\tau$.

3. **Conditional estimate.** [Extra boxes](../extra-columns/Extra.md#3-the-fixed-number-of-letters-with-extra-scalar-factors) uses $o(M)$ scalar boxes for its simpler estimate. Lemma 2 redoes the scale comparison at $O(M)$. The same normalized extra product occurs on both sides of (11). For residues, using the actual critical radius gives a saving from the symmetric array. For small remaining indices use monotonicity at a smaller $L$. The lower bound from a long row and the upper bounds on the extra derivatives give the required variance estimates. The proof still depends on the finite inverse of [E, Section 5](../extra-columns/Extra.md#5-inverting-the-crossing-factors-on-the-fixed-letters) and the [scalar estimates](../fixed-columns/Fixed.md#3-scalar-estimates). The earlier papers have not been independently checked.

4. **Reversing paths.** Multiplication by the dual character gives the adjoint coefficient in (12). The cutoff on the last row of the positive singleton makes the entire operation polynomial, since $v\le g\ell(\tau)=o(M)$. The two inverse factors have degrees at most $\tau_1$ each. The last mixed strip is bounded by $|\beta|$. Thus no term can travel from outside the first cutoff to inside twice that cutoff. The sizes of $\theta$ and $\psi$ can vary across lists. The first has both dimensions $o(M)$, the second has size $o(M)$.

5. **Summing the signs.** For fixed degrees, (14) follows from branching and the trace estimate. It is an additive approximation, valid also if $N/L$ tends to zero. The sum over $\gamma$ produces ordered additions, so collisions must be handled in the sum. The residue identity in (18) does this even with exact ties of unshifted row lengths. The upper bound for large degrees uses only the [strip generating function](../short-suffix/Dual.md#2-a-single-inverse-factor) at fixed multiples of $1/L$. Its exponential bound is uniform because $t/L$ is bounded. This is what permits taking the degree cutoff to infinity after calculating the main terms.

6. **Signs and absolute errors.** A relative approximation to each conditional expression cannot be summed without an absolute estimate. Equations (12) and (19) bound the sum of absolute leading weights by a constant times the corresponding unsigned sum at a weaker cutoff. Lemma 2 at two cutoffs makes the boundary portion negligible. This comparison and the uniformity of the fixed-letter estimates are the main points for independent scrutiny.

## Finite checks

* [Grouping](grouping.txt) compares the direct character in (5) with adjoint multiplication on the first rank two block, ordinary products on the second and vertical Pieri on the tensor product. There are 484 degree and initial shape choices with 44,403 monomial weights and 6,487 Schur labels. Of 3,207 receiving lists, 780 have multiplicity greater than one. It uses the [earlier character routines](../extra-columns/restore.py) for tableau generation, multiplication and alternants.
* [Ratios](ratios.txt) evaluates principal specializations at $3/5$ and $17/19$. All 13,860 addition tests agree with the exact precursor of (18), including 4,620 forbidden additions. The residue identity is checked on the same grid. In 2,548 cases the rotated square-complement formula used for the numerical calculation agrees with the direct hook formula.
* [Specht](specht.txt) uses alternating coefficient extraction for symmetric group characters through degree ten. It tests 7,162 diagonal projections to the trivial or sign representation, including all pairs of irreducibles at the tested degrees. It also tests 3,444 normalized trace bounds for nonidentity classes using the number of ordered tuples avoiding the support of the other cycles.
* [Exponential](exponential.txt) evaluates real scalar ratios with 52 decimal digits of working precision. The two singleton alphabets have length $F$. In the first rank one block only $\gamma=(v)$ occurs. The sum over the shortened square is computed by multiplying $h_{u_0}h_{u_1}e_v$ and taking the rotated complement of each resulting partition in the square. This is the rectangular Littlewood–Richardson coefficient by determinant duality. In transposed parity the complement is transposed as well. The hook ratio for deleting the rotation of $\chi$ from a square of side $m$ is
$$
    q^{N(\chi)-(m-1)|\chi|}
       \prod_{(i,j)\in\chi}
          \frac{(1-q^{m+j-i})(1-q^{m+i-j})}
               {(1-q^{h(i,j)})(1-q^{F+i-j})},
           \qquad N(\chi)=\sum_i(i-1)\chi_i .
$$
This follows from the bounded-row hook formula by setting the shifted row lengths to $m+i-1-\chi_i$ in reverse order. The sum is complete at sides four and eight, and through degree 24 at sides 16, 32, 128 and 512. There is no rigorous truncation error claimed for these numerical illustrations. They concern the local scalar factor. They do not compute the full plethysm.

These tests do not establish eventual positivity or determine an onset.
