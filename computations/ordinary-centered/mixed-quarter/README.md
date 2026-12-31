# A quarter-area bound beyond column a + 2

[The draft](Proof.md) proposes the ordinary Foulkes inequality uniformly in $b>a$, height and parity whenever
$$
 \lambda_2\le a+\frac{\sqrt a}{\log^3(2a)},\qquad
 \sum_{i\ge2}(\lambda_i-a-2)_+\le(1/4-\varepsilon)a ,
$$
for fixed $0<\varepsilon<1/4$ and sufficiently large $a$ depending on $\varepsilon$.

In the [mixed comparison](../mixed-cutoff/Proof.md) one can bound the leading binary coordinate by using first parts of the other labels. At odd $a$ and the adjacent gap, setting selected degree-one factors to zero simplifies the upper bound on highest vectors. These two observations allow more area when the second row is short. The [single area bound](../mixed-reserves/Proof.md) allows longer second rows for smaller total area.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in shear extractions pairs allocations
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

Section 10 of the [proof](Proof.md) describes the four checks. They cover the upper triangular substitutions, the one- and two-row character calculations, small ordinary comparisons and the recovery of marked multisets. The calculations also exhibit failures of the extraction identities when their hypotheses are dropped.
