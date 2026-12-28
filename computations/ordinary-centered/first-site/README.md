# The first site in the hook calculation

The [draft](Proof.md#1-the-ordinary-comparison) proves a proposed comparison for the alternating part of the last remaining site in [the calculation for threes and twos](../two-sites/Proof.md). In particular it gives the ordinary comparison at every gap for $(A,B,3^\ell,2^2)$ with $\ell\ge1$. For more twos, Theorem 1 states the ranges that follow directly. The remaining terms have a realization by sections on a product of two projective spaces.

The [hook comparison](Proof.md#2-a-decomposition-into-shifted-terms) uses two different tests for nonnegative multiplicities. [Products.md](Products.md) gives the analytic argument for the first one. Some of its rational summands have poles at roots of unity. Only their sum is assumed to be polynomial.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled, and a C++17 compiler supporting 128-bit integers. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in scale integral outer edge examples exterior verify
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The default check reproduces the short calculations, verifies counts and repeats samples from the two long calculations. For a full reproduction of the latter as well, run

```sh
python3 -B verify.py --full | diff -u verify.txt -
```

Allow several hours for the full run, depending on hardware. The large finite sweep and the partial fraction calculations in the proof use all the cases recorded, including those omitted from the default replay.

* [scale.py](scale.py), [integral.py](integral.py), [outer.py](outer.py) and [edge.py](edge.py) check the constants, integrals and estimates in the analytic argument. See [scale](scale.txt), [integrals](integral.txt), [outer intervals](outer.txt) and [large tilts](edge.txt).
* [finite.cpp](finite.cpp) tests the shifts through twice the upper index in the finite range. [bounded.cpp](bounded.cpp) covers the rest of that range by the second test. See [finite sweep](finite.txt) and [bounded parameters](bounded.txt).
* [profiles.py](profiles.py) forms the rational products for one unbounded parameter. [bounds.py](bounds.py) checks the partial fraction bounds. See [output](bounds.txt).
* [examples.py](examples.py) tests the identities and the coefficient profiles, and checks the single exceptional input of the second test directly. [exterior.py](exterior.py) tests the short exterior differences. See [examples](examples.txt) and [exterior tests](exterior.txt).
* [verify.py](verify.py) checks the sweep inventory, recompiles both programs in a temporary directory and compares the outputs. See [verification](verify.txt).
