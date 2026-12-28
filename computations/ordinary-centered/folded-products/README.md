# Symmetric weight shifts and the third occupied term

The [proof](Proof.md) gives a uniform range of symmetric shifts preserving nonnegative binary multiplicities for a Gaussian times a difference of consecutive exterior powers. It applies the estimate to the occupied sum in the ordinary comparison for $(3^v,1^f)$ with $v\ge2$ and $f\ge1$. The occupied sum is covered at all gaps for $v\le2f+6$, or at all $v$ for $a\le v+f+4$. The [correction tests](../boundary-generators/Proof.md#1-ordinary-comparison) are still required. See the [combined statement](Proof.md#1-claims) and the [internal review](REVIEW.md). Independent review is pending. The unrestricted conjecture remains open.

## Reproduction

Run from this directory in the repository with Python 3.10 or newer, assertions enabled and a C++17 compiler with unsigned 128-bit integer support. The default compiler is `c++`. To select another one set `CXX` to its path.

```sh
set -eo pipefail
for name in tails central finite third
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [tails.py](tails.py) verifies the inequalities for the Fourier integral using [cycle counts](../long-strings/tails.py) and [principal arc estimates](../long-strings/arcs.py). See [bounds](tails.txt).
- [central.py](central.py) certifies the narrow range by [polynomial interpolation](../binary-concavity/narrow.py) and [Gaussian products](../odd-exterior/gaussian.py). See [thresholds and counts](central.txt).
- [finite.py](finite.py) builds [finite.cpp](finite.cpp) in a temporary directory and rechecks the bottom range independently. The [output](finite.txt) gives the full exception list, with tuples ordered as $(n,p,D,j)$.
- [third.py](third.py) checks two assignments and the remaining finite set of paired ordinary terms. See [output](third.txt).

All four checks enter the proof. They verify finite steps and numerical inequalities. The arguments for applying them in the unbounded ranges are in the text.
