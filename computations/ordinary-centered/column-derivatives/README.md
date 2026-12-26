# Column derivatives in the ordinary Foulkes comparison

[Main proof](Proof.md) · [Determinant tests and extension of coefficients](Tests.md) · [Internal review](REVIEW.md)

Take $b=a+1$ and $g=\sum_{i<a}(b-\lambda_i)_+$, excluding the last row. The proposed sufficient conditions for the ordinary inequality $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ are

* $b\ge3g+10$ for even $b$,
* $b\ge8g+10$ at either parity.

At even $b$ there is a sharper test using the largest and the number of shortfalls. It includes [a family with $g/b\to1$](Proof.md#6-a-full-overlap-in-the-leading-row) even with the entire excess in the first row. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open in this work.

## Reproduction

Run with Python 3.9 or later, assertions enabled, from this directory with the surrounding project files in place. The standard library suffices. The ordinary examples import the earlier [symmetric coefficients](../hook-projection/small.py), [Schur transitions](../three-groups/finite.py) and [power-sum routine](../linear-output/characters.py). The final calculation can take longer than the other four.

```sh
set -eo pipefail
for name in bounds fourteen frames marks ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Bounds](bounds.py) with [output](bounds.txt) test dimensions, first exponents, transfer conditions and the full-overlap examples.
* [Exceptional binary list](fourteen.py) with [output](fourteen.txt) checks all ordered second lists at degree 14 in dimension five.
* [Moving frames](frames.py) with [output](frames.txt) tests the leading squarefree coefficients and changes of pivot.
* [Marked determinants](marks.py) with [output](marks.txt) checks uniqueness of first-row choices and signs in the final pairing.
* [Ordinary examples](ordinary.py) with [output](ordinary.txt) compute the source, the square, the restricted count, the loss allowance and the target.

The new comparison is argued uniformly. The checks are supplementary.
