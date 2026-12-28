# A transvectant comparison for threes followed by twos

The [proposed proof](Proof.md#4-the-first-exterior-multiplier) gives the ordinary Foulkes comparison for $\lambda=(A,B,3^\ell,2^w)$ with $\ell,w\ge1$ for all $1\le a\le b$. It addresses the scalar multiplicities left by [the reduction to adjacent equal leading rows](../last-layer/Proof.md#6-earlier-sections).

Two arguments about sections are central. [Theorem 1](Proof.md#1-a-section-inequality) pairs the overlaps of first transvectants with independent relations. [Lemma 2](Proof.md#3-differentiating-at-the-linear-factor) uses the derivative in the other binary form, followed by a restriction to a range of irreducible summands. The injectivity test uses a form with just six nonzero coordinates.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in higher lines projections
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [higher.py](higher.py) computes exterior multiplicities for four pairs and verifies the two small twists at $t=i+2$ by direct Gaussian products and partial fractions. See [output](higher.txt).
* [lines.py](lines.py) checks the exterior coverage for $10\le X\le21$ and certifies the remaining inequalities for $2\le X\le9$. See [output](lines.txt).
* [projections.py](projections.py) tests the stronger restricted sum in Theorem 1 on simple bundles and checks ranks in Lemma 2 by explicit Clebsch–Gordan vectors. See [output](projections.txt). The proof of the lemma is uniform and does not depend on these sample ranks.
