# Boundary generators and a shifted Schur formula

The [proof](Proof.md) separates the two requirements on the ordinary comparison for $(3^v,1^f)$ with $v\ge2$, $f\ge1$. The occupied sum is covered at every gap when $2v\le3f+7$ or when $f\ge5$ and $2v\le4f+12$. For the correction it gives a new sufficient condition at either parity by shifting two-row Schur characters. [Theorem 1](Proof.md#1-ordinary-comparison) states the combined result. Independent review is pending. The unrestricted conjecture remains open.

See the [internal review](REVIEW.md). This directory continues [the calculation of the occupied relations](../shared-row/README.md).

## Checks

Use Python 3.10 or newer with assertions enabled, from this directory in the repository.

```sh
set -eo pipefail
for name in coefficients exceptions comparison strings
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

- [exceptions.py](exceptions.py) is part of the proof of (10). It uses the [40 exceptional Gaussian pairs](../adjacent-twists/spectrum.txt) from [the adjacent calculation](../adjacent-twists/spectrum.py) with the larger parameter range in Section 4. The [output](exceptions.txt) gives the number of raw losses and verifies the binary multiplier each time.
- [coefficients.py](coefficients.py) checks (9) with formal Laurent monomials. It compares (6)–(8) with [Euler extraction](../neighboring-tails/neighbors.py) using the [full transverse expansion](../hook-generators/residue.py). It also tests positivity of the free characters and (11). See [counts](coefficients.txt).
- [comparison.py](comparison.py) reconstructs (5) from [ordinary Weyl multiplicities](../root-contraction/involution.py), testing adjacent differences, generator degrees, both top coefficients, and their positivity. The [output](comparison.txt) gives the full site ranges and dimensions. It uses the [signed coefficient operations](../shared-row/transfer.py) from the earlier draft.
- [strings.py](strings.py) uses [Gaussian products](../odd-exterior/gaussian.py) and a two-row determinant for (13). It checks both multiplier lengths, then checks the sufficient bound at small gaps on a separate grid. See [output](strings.txt).

Only the finite list in the first check is needed in the proof. The remaining numerical grids are supplementary.
