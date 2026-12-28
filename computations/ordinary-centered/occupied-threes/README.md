# The ordinary Foulkes comparison through third part three

The [proof draft](Proof.md) gives a proposed proof that $[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]$ for every $1\le a\le b$ and every partition of $ab$ with $\lambda_3\le3$. The main remaining family from the earlier drafts was a tail consisting of threes alone, at odd gaps.

The two supporting notes give a [generator bound by determinants](Generators.md), including projection onto a specified color symmetry, and the [coefficient estimates](Estimates.md) at the first two occupied site counts and at the connecting map. The argument also uses the companion [marked-partition comparison](../three-rectangle/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled, and a C++17 compiler supporting 128-bit integers. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in cutoff lift special cost determinants ordinary verify
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks above repeat the shorter computations, independently count the large ranges and rerun samples of the two C++ programs and the unbounded estimates. They can take several minutes. To repeat the longer checks in this directory as well, run

```sh
python3 -B verify.py --full | diff -u verify.txt -
```

* [ordinary.py](ordinary.py) reconstructs ordinary characters, both layers of the occupied Euler characteristic and the signed numerator formulas from transverse Weyl extraction. See [output](ordinary.txt).
* [cutoff.py](cutoff.py) computes the generators at small indices by complementary minors, including the exception to an intermediate bound. [lift.py](lift.py) compares Gaussian products in the remaining finite range. See [generator results](cutoff.txt) and [multiplicity counts](lift.txt).
* [determinants.py](determinants.py) checks the projected block coefficient, the signs in the exterior expansions and examples of the order-two jet. See [output](determinants.txt).
* [special.py](special.py) treats the short layers, progression bounds and transvectants. [cost.py](cost.py) verifies the six-site comparison. See [special cases](special.txt) and [cost checks](cost.txt).
* [early.cpp](early.cpp) and [image.cpp](image.cpp) test the two finite product ranges. Their outputs are [early products](early-small.txt) and [image products](image-small.txt). [early.py](early.py) and [image.py](image.py) verify the unbounded ranges, with [early](early.txt) and [image](image.txt) records. The [range verification](verify.py) gives [counts and samples](verify.txt).

The dependency directories are part of the research repository. The longer verification of the companion draft has [separate instructions](../three-rectangle/README.md#reproduction).
