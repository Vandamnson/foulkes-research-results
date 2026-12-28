# Two moments and the ordinary comparison for two initial fours

The [proof draft](Proof.md) gives the characteristic-zero ordinary Foulkes inequalities for every partition with $\lambda_3=\lambda_4=4$ and every $1\le a\le b$. It uses the [occupied decomposition](../four-splitting/Proof.md) and the [multiplication kernel comparison](../binary-kernel/Proof.md) from the preceding drafts.

The outstanding adjacent scalar multiplicity can receive contributions from many generator degrees. An exact identity relates the spread of binary weights to the first two moments of those degrees. An inequality for Gaussian characters then allows a lower bound for the whole sum. Most of the parameter space is covered by a first-moment test of degree at most five. The remainder uses explicit generator characters.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in moments crosscheck rank envelope binary small edge
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The following calculations are part of the proof.

* [rank.py](rank.py) tests the correction and covers the parameter space by polynomial shifts. See [counts and families](rank.txt).
* [binary.py](binary.py) checks the bounded binary estimates by weight subtraction. See [counts](binary.txt).
* [envelope.py](envelope.py) checks an infinite range for four fixed degrees by bounding the nonidentity poles. See [counts](envelope.txt).
* [edge.py](edge.py) computes the remaining scalar tests by the [complementary calculation](../four-splitting/partner.py) and the [direct calculation](../neighboring-tails/neighbors.py) using [occupied series](../hook-generators/residue.py). See [output](edge.txt).
* [small.py](small.py) checks the ordinary comparison at the small adjacent pairs via [Weyl extraction](../root-contraction/involution.py). See [output](small.txt).

Two further checks are for validation.

* [moments.py](moments.py) recovers the virtual generators from ordinary characters using [binary operations](../neighboring-tails/characters.py) and checks the moment identities using Jacobi–Trudi. See [output](moments.txt).
* [crosscheck.py](crosscheck.py) compares the first-moment polynomial with horizontal strip removal, the rank bound with exact ranks, and the Gaussian rows with [Pascal recursion](../root-contraction/cluster.py). See [output](crosscheck.txt).
