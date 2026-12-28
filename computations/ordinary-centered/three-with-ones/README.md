# A three followed by arbitrarily many ones at every gap

The [draft](Proof.md) proposes the ordinary characteristic-zero comparison for every $\lambda=(P,Q,3,1^{k-1})$, $a\le b$. For $a<b$ and $2\le k\le a-2$ it gives the first positive difference, one at $Q=a+\binom{k-1}{2}$. Independent review is pending. The unrestricted conjecture remains open.

The proof uses the [central concavity theorem](../binary-concavity/Proof.md) for Gaussian polynomials, [even-gap positivity](../even-gap-transfer/Proof.md) and the [single-three result](../super-characters/Three.md). The [internal review](REVIEW.md) describes the checks and their limitations.

## Reproduction

Run from this directory in the repository with Python 3.10 or later, assertions enabled. No external packages are needed.

```
set -eo pipefail
for name in expansions witnesses ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

- [expansions.py](expansions.py) proves the normalized identities by integer Laurent expansion. It includes the special boundary at gap two. See [expansions.txt](expansions.txt).
- [witnesses.py](witnesses.py) reads the division table in the draft, checks the elementary tests on their parameter domains, and resolves the finite box left by the central concavity argument. The [output](witnesses.txt) lists every row for which the quotient is tested directly.
- [ordinary.py](ordinary.py) checks the selected expansions and the first positive contribution. It checks all eight general identities at smaller sizes, compares 288 full binary characters with a separate extraction and checks 712 individual multiplicity differences using the full Weyl formula. See [ordinary.txt](ordinary.txt).

The calculations use [binary arithmetic](../hook-recurrence/neighbor.py), [transverse involution](../root-contraction/involution.py), [full Weyl extraction](../polarized-quotient/mixed.py) and their existing dependencies. The Gaussian theorem has its own [reproduction instructions](../binary-concavity/README.md).
