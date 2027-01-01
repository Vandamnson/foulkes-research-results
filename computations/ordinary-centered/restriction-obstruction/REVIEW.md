# Scope and checks

This is an AI-assisted research draft. The formulas, the kernel argument and the independent certificate received internal review by other AI readers. Independent mathematical review and formal verification are pending.

The map here pulls polynomials back along the operation of appending zeros to **centered** configurations. No claim about an arbitrary equivariant map follows from failure of this one. In particular this result does not contradict an ordinary multiplicity inequality.

## The argument

* A functional that merely misses part of the unrestricted space would be insufficient. For each obstruction the test vanishes on the kernel of restriction, so it descends to a functional on the smaller unrestricted space. We evaluate that functional on a polynomial obeying the source cap before centering.
* Replacing an integer number of extra zero sites by a negative integer is polynomial evaluation in the falling-factorial basis. The cap is checked on the original source polynomial. Its lift need only be an unrestricted centered polynomial.
* The even formula uses the four prescribed differences. Their two cases have the same sign $(-1)^J$ for both even and odd $J$. Thirteen examples check the formula. In the odd case the determinant sign is paired with a Vandermonde sign. The short Vandermonde calculation includes both kinds of nonzero determinant at the added site and uses interpolation on the marked scalar values. Twenty-eight evaluations check the two constructions.

## Exact ranks

Work first on independent sites with variables in the letters of $\rho$. Use as a basis the averages over **all** site permutations of each monomial orbit representative. Store only the list of occupied sites as a multiset of exponent vectors. Simultaneous derivatives and adjacent letter raising commute with averaging. Their action is computed on the representative by summing over positions with their usual derivative coefficients. Their joint kernel at weight $\rho$ and cap $c$ is precisely $F_{n,c}(\rho)$. Integer elimination gives bases of both kernels.

Appending $b-a$ zeros to $a$ independent sites multiplies an orbit average of support size $s$ by $\binom as/\binom bs$, because this is the fraction of assignments where the occupied labels are retained. The script clears one common denominator. To pass to centered sites reduce modulo the ideal of the row sums, spanned here by a row sum times an orbit average at the weight reduced in that row. This suffices by averaging the coefficients of a representation in the ideal. The spanning calculation here uses all site degrees.

Let $r$ be the rank of the restricted target modulo this ideal, and $r'$ the rank after including the source. The dimension missed in the source is $r'-r$, while the intersection has dimension $\dim S-(r'-r)$. The six cases in [the rank output](rank.txt) include two with zero intersection. The first has an independent five by five certificate. At $(5,6,(16,10,2,2))$ the source has dimension eight, the target has dimension thirteen, the restricted target has dimension twelve and the intersection has dimension four.

These examples give exact ranks for the indicated partitions. The theorem proves noncontainment throughout the families, with no uniform assertion that their intersections vanish.
