# Marked partitions and the even-gap comparison through third part three

[The proof](Proof.md) gives a proposed ordinary Foulkes comparison for every $\lambda_3\le3$ when $b-a$ is even. It proves the sign of each of the four corrections for a tail of threes at **either parity**. The occupied contribution at odd gaps is a separate question in this argument.

The supporting notes give the [formal coefficient estimate](Formal.md) for products that may have poles on the unit circle and the [exact computational inequalities](Arithmetic.md) for the finite and unbounded ranges.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled, and a C++17 compiler supporting 128-bit integers. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in scale integral outer edge identities verify
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The default verification reconstructs the parameter counts, compiles all three finite checks, runs samples and checks the files containing the complete outputs. To repeat all longer computations and compare the results with those files, run the following as well. This can take hours.

```sh
python3 -B verify.py --full | diff -u verify.txt -
```

* [identities.py](identities.py) checks 1,848 comparisons against both the alternating expressions and the marked-partition formula. It checks the quadratic bounds at three inputs and the signs of the individual paired terms. See [output](identities.txt).
* [scale.py](scale.py), [integral.py](integral.py), [outer.py](outer.py) and [edge.py](edge.py) use integer bounds for all numerical estimates. See the [scale](scale.txt), [integral](integral.txt), [outer](outer.txt) and [edge](edge.txt) outputs.
* [finite.cpp](finite.cpp), [single.cpp](single.cpp) and [bounded.cpp](bounded.cpp) cover the [two-prefix](finite.txt), [one-prefix](single.txt) and [short-parameter](bounded.txt) tests.
* [rays.py](rays.py) and [endpoints.py](endpoints.py) certify polynomial bounds over the unbounded parameter ranges. Their complete outputs are [formal comparisons](rays.txt) and [endpoints](endpoints.txt). The [verification](verify.py) records its [counts and sample results](verify.txt).
