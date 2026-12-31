# A single area bound beyond column a + 2

[The proof](Proof.md) proposes the ordinary Foulkes comparison at every gap and height, in both parities, for all sufficiently large $a$ under the single condition
$$
                    \sum_{i\ge2}(\lambda_i-a-2)_+
                           \le 10^{-10} a^{2/3}.
$$
Rows of length $a+2$ cost nothing in this sum. The scale is asymptotic. A second sufficient condition in (2) allows a choice of cutoff. The [earlier mixed comparison](../mixed-cutoff/Proof.md) permits more area when the second row is shorter.

The first row of the excess partition can now exceed both the cutoff and the initial space available for branching. The proof splits some of the high degrees when too few distinct ones occur, uses one simultaneous transfer to correct the marks, then branches in a cyclic order. The intermediate labels separate the contributions with different totals at a given step.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in records transfer skew
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [records.py](records.py) recovers synthetic profiles after the monotone splits, simultaneous mark changes and cyclic shifts. In the [transcript](records.txt), the ratio of $K$ to $C$ is enlarged for affordable examples with nontrivial transfers. The examples test the integer operations. They need not support highest vectors.
* [transfer.py](transfer.py) computes ten [ranks](transfer.txt) for (8), including symmetric powers with additional factors. The matrices are integral, so full column rank modulo $1000003$ certifies injectivity over the complex numbers in those tests.
* [skew.py](skew.py) checks (11) using Weyl alternants and compares tensor multiplicities with the sums along selected paths. The [transcript](skew.txt) also exhibits failures without disjointness. In 7676 of the tests with three successive high factors, several lists of mark totals contribute to one final label.

The [earlier checks](../mixed-cutoff/README.md) cover the cutoff and the orthogonal calculation. The computations do not establish an onset for the asymptotic argument.
