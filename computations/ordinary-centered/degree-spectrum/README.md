# Finite linear tests for repeated determinant degrees

The [draft](Proof.md) proposes finitely many systems of linear tests, fixed for an ideal and number of shared centers, for simultaneous frequencies of ordinary degrees and the individual center degrees. It gives an existence proof for these systems. A requested list can require a common multiple.

For the optimal numbers $\rho_t$ of labels of degree at least $t$ per determinant, there is one finite maximum of minima of covering costs valid for every $t$. The tests give a denominator bound, a comparison between thresholds, an eventual rational formula, and monomial examples realizing every stated formula. The [uniform finite-product bound](../uniform-detection/Proof.md#1-a-finite-product-and-its-repeating-part) connects these results to arbitrary surviving tests.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in covers tails joint
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [cover check](covers.py) minimizes over exact rational vertices and compares direct monomial lists with the shorter inequalities from boxes. The [formula check](tails.py) verifies matching packing and covering solutions, and the [joint check](joint.py) compares rank-two feasibility with discrete weight assignments after scaling, including prescribed coordinate centers. These tests concern finite linear systems. They do not verify the invariant theory or prove finite generation. Recorded outputs are [covers.txt](covers.txt), [tails.txt](tails.txt) and [joint.txt](joint.txt).
