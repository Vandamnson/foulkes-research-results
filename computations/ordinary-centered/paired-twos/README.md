# Two twos at every gap

[The proof draft](Proof.md) proposes the ordinary characteristic-zero Foulkes comparison for every $(A,B,2,2,1^{m-2})$ with $m\ge2$. It removes the size cutoff for this family. At odd gaps of at least three and $m\le a-2$, it gives a stronger comparison with the difference at $(A+1,B+1,2,1^{m-2})$. The proof uses the derivative estimate in Section 5 to compare multiplicities in products of Gaussian polynomials.

[The internal review](REVIEW.md) discusses the sign tests, the initial and terminal indices, and the scope. Independent mathematical review is pending. The unrestricted conjecture remains open in this work.

## Reproduction

Run from this directory in the repository with Python 3.10 or later and assertions enabled. The scripts use the standard library.

```sh
set -eo pipefail
for name in identities ordinary weights
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

* [Symbolic identities](identities.py) and [output](identities.txt) compare Laurent polynomials in the four independent variables $z,z^X,z^m,z^d$. Each check clears a common denominator and expands the bracket numerators by integer convolution. These checks apply to the full ranges in the proof.
* [Ordinary characters](ordinary.py) and [output](ordinary.txt) test all $4\le a\le13$, $1\le d\le9$ and $2\le m\le a-2$, and four additional triples. They compare the decompositions at odd gaps $d\ge3$ as full binary Laurent polynomials and check the signs of each summand used. For $a\le11,d\le8$ they also compare the two plethysms via [transverse involution](../root-contraction/involution.py), using the neighboring [common-roots](../common-roots/README.md) directory. For $a\le7,b\le10,m\le4$ they check each top pair against [direct weight enumeration and Weyl extraction](../polarized-quotient/mixed.py).
* [Weights](weights.py) and [output](weights.txt) check the individual multiplicity estimates of Lemma 4, the string arguments of Lemma 3, and the comparison of pairs in Proposition 5. They enumerate all the low pairs in the specified 336 triples, including pairs of multiplicity zero. The character checks use [independent Gaussian arithmetic](../hook-recurrence/neighbor.py).

The finite calculations test the arguments. The comparison for unbounded parameters uses the identities and the maps on highest vectors.
