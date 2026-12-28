# Internal review

28 December 2026. This is a self-review of a proof draft with computer-assisted steps. Independent mathematical review and formal verification are pending.

## Scope and dependencies

The result concerns ordinary multiplicities at $\lambda_3=\lambda_4=4$ in characteristic zero. It includes arbitrarily many additional fours, threes, twos and ones and both equal and unequal leading rows. It makes no assertion of injectivity of a distinguished map. A tail containing exactly one four lies outside the theorem.

The [previous comparison](../binary-kernel/Proof.md#5-ordinary-multiplicities) supplies the reduction and sign of the nonfree correction, the [splitting](../four-splitting/Proof.md) supplies the genuine generators and late pairing, and the [adjacent theorem](../adjacent-twists/Proof.md) isolates the losses. These dependencies have their own finite checks. The checks here do not independently validate all those arguments.

## Points checked

* At inner degree two the signed term of the continued series can be negative. It is included in the Euler moment identity and the inversion check. The actual comparison treats the two correction terms together. Section 5 pays for deleting them from the bound. The last generator is never used twice.
* The parity of a generator at twist $t$ is $s(t+1)$ modulo two for even tail area. The finite test computes the parity from the highest weight of the product itself. Higher binary weights beyond the square-root cutoff have a nonpositive proposed lower bound.
* The sign argument involving products of two or three strips requires care for shapes of width below three. Section 3 uses $s-i\ge m+2$ when the third column might disappear. Section 7 adds the outstanding short-column inputs to the explicit calculation.
* The degree bound for interpolation is obtained by Vandermonde divisibility before specialization. The certificate includes zero shifts, lower-dimensional slices and the branch with a free number of threes. The additional comparison against (15) tests the hook factors, index shifts and truncated Newton expansions.
* At the center of each Gaussian, nonidentity poles can be significant. The envelope uses absolute coefficient bounds for the remainder on each residue, also at the small negative indices. The two sector parametrizations differ at the last half-sector.
* The last term of (17) is necessary when there is a late generator. For every unbounded family the two extraction methods agree at three short lengths, and the cleared scalar formula is checked against the generator character once in the stable range.
* At the small adjacent orders the direct plethysm checks include both exceptional site counts at once. This avoids any interaction between overlapping exceptions.

See the [reproduction instructions](README.md#reproduction) for the exact checks, assertions and dependencies.
