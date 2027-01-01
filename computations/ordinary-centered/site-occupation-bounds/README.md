# Controlling single-site degrees in mixed harmonic spaces

The [draft](Proof.md) proposes an occupation estimate for mixed harmonic row highest vectors. With near-linear total size and rank slack, setting aside $\lceil n^{1-\xi}\rceil$ ordered sites permits a subspace of at least half the initial dimension in which degrees above $n^{\xi+\eta}$ have squared norm smaller than any prescribed inverse power. The cutoff concerns the sum of both site degrees.

The harmonic and row equations and the individual signed degrees are preserved exactly. The permutation character is guaranteed only outside the ordered sites. An application to the ordinary Foulkes comparison must restore that symmetry.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in angular branching
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Two-site calculation](angular.py) constructs weight-zero eigenvectors by lowering binary forms and checks the moment bound using exact factorial norms. It also tests the mixed terms in the moment recursion. See [values](angular.txt).
* [Branching](branching.py) checks Weyl dimensions under insertion of a zero and all interlacings in a small box. It verifies the symmetric-power average by composition counts. See [values](branching.txt).
