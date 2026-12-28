# An exact correction in the ordinary Foulkes comparison

The [research draft](Proof.md) proposes the ordinary inequality at every even gap for tails $(3^v,2^w,1^f)$ with $v,w,f\ge1$, and two related families when one multiplicity vanishes. It also gives [an unbounded-width theorem](Proof.md#1-ordinary-multiplicities) by appending twos and ones to an arbitrary core. All these comparisons include every legal first and second part.

The central identity is [(13)](Proof.md#5-the-exact-formula). When only one pair of indices contributes to higher shear cohomology, the exact correction is a sum of centered standard-tableau polynomials times binary strings. Both endpoints of each string are retained. The identity allows either parity of the original gap. The proof of positivity has additional hypotheses.

Independent mathematical review and formal verification are pending. See the [internal review](REVIEW.md). The unrestricted conjecture remains open here.

## Reproduction

Run in this directory with Python 3.10 or later, assertions enabled, and the neighboring directories in this checkout available. Only the standard library is used.

```sh
set -eo pipefail
for name in generation character projection obstruction
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

| Check | What is tested |
| --- | --- |
| [Generation](generation.py) · [output](generation.txt) | Enumerates minor incidences and tests the two possible obstructions. Checks the complete width-three list on 3,150 tails and 176 padded examples at several widths. |
| [Character identity](character.py) · [output](character.txt) | Reconstructs occupied characters by outer inversion from transverse Weyl extraction. Checks 3,036 full binary characters, 1,281 past the area where the projected contribution must vanish and 646 individual comparisons against ordinary Weyl extraction. |
| [Projection](projection.py) · [output](projection.txt) | Calculates the projected rank independently by the raising equations in the ordinary monomial basis, reducing modulo two primes. Checks nine examples, including one with 14,862 monomials. |
| [Comparison](obstruction.py) · [output](obstruction.txt) | Compares each occupied summand, the signed correction, and its expression by strings and hooks on 744 choices of orders and tail. Counts 39,864 legal first-row pairs. Includes odd inner gaps outside the simple sufficient tests. |

The character calculations reuse [transverse involution](../root-contraction/involution.py), [ordinary Weyl extraction](../polarized-quotient/mixed.py), [centered multiplicities](../binary-tableaux/increments.py) and the binary character arithmetic in [cluster.py](../common-roots/cluster.py) and [full.py](../common-roots/full.py). Hashes cover the files in this directory. The finite and modular checks are diagnostics. The theorems use the arguments of the draft.
