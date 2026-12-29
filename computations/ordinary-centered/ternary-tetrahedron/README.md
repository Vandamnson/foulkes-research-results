# A four-label test for all balanced products in rank three

The [draft](Proof.md) proves a polynomial identity for balanced groups of three-row minors. Arbitrarily many disjoint balanced groups can be reduced to arbitrarily many disjoint factors from the squarefree kernel or arbitrarily many copies of the tetrahedron $[123][124][134][234]$.

On a sequence of adjacent ordinary failures the [squarefree-row result](../squarefree-descent/Proof.md) excludes the former. Thus a single four-label pattern tests repetition of **any** balanced groups, with no bound on individual degrees. If a fixed number of disjoint tetrahedra already gives zero, every nonzero bounded-degree monomial has a positive linear excess of labels over its order, up to a constant. The proof passes from a closed orbit to binary quadratics and then returns to separate labels by polarization.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in incidence contraction
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Incidence](incidence.py) expands the tetrahedron, checks the signs on its multilinear row coefficient and computes the full restriction to a common factor times a binary quadratic. See [the exact coefficients](incidence.txt).

[Contraction](contraction.py) checks the quadratic contractions of binary forms, including examples in which only testing linear combinations detects a nonsingular quadratic. It also tests the scaling on pure powers and finite lists of norm weights. See [the output](contraction.txt). These checks do not test the quotient argument or uniformity over all list lengths.
