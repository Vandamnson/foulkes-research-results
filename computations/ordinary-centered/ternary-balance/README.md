# Excluding repeated balanced products of ternary determinants

At adjacent ordinary failures, the [proof](Proof.md) gives a uniform bound on the number of disjoint groups of ternary determinant operators that use as many labels as factors and can act nontrivially together. After a bounded initial choice, every nonempty additional subproduct on fresh labels needs more labels than factors. The proof combines a bound from the stabilizer of a cubic with a reduction to binary transfers inside a fixed coefficient.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in large_degrees cubic_slice shared_column binary_steps
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [large-degree checks](large_degrees.py) test donor counts and the square estimate. The [binary forms](cubic_slice.py) and [common-column checks](shared_column.py) test the discriminant calculation, signed coefficients and substitution identities. The [binary step checks](binary_steps.py) test the numerical exclusions and final transfer inequalities. The nonexplicit constants and the general statements about invariant rings and multiplicities use the written arguments.
