# Moving a fifth of a second row in the ordinary Foulkes comparison

[Statements and proof](Proof.md) · [Missing columns](Proof.md#3-what-a-missing-column-costs) · [Counting the splits](Proof.md#5-counting-all-splits-at-once) · [Examples with positive source](Proof.md#6-an-example-with-nonzero-source) · [Internal review](REVIEW.md)

Let $M$ be the number of boxes moved from $(b^a)$ to obtain a partition $\lambda$ of $ab$. The proposed ordinary characteristic-zero comparison holds **at either parity**, for each fixed $\epsilon>0$ and all sufficiently large $b$, uniformly in $1\le a\le b$, if
$$
                            M\le(6/5-\epsilon)b .
$$
Moving all the boxes of the last row uses $b$ of this allowance. A finite sufficient condition with $q=b-a>0$ is $5(M-b)+204q b^{2/3}\le b$. The gap-independent estimate in equation (3) has an explicit but impractically large constant. The diagonal is equality.

The even-width argument bounds how much negative degree a relation can have outside its largest $q+1$ sites. Splitting large parts and counting incoming and outgoing edges then compares entire sums of multiplicities. The [odd-width proof](../staged-lift/Proof.md) uses a different construction. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled and SymPy, tested with 1.14.0. The checks import [pivot operations](../repeated-parts/pivots.py) and [determinant expansions](../repeated-parts/blocks.py).

```sh
set -eo pipefail
for name in normal switch blocks_test splits estimates
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Program | Recorded checks |
|---|---|
| [Normal coefficients](normal.py) | [Seven polynomial kernel calculations, including attainment by cofactors](normal.txt) |
| [Changing pivots](switch.py) | [Five relations with the maximum number of missing columns](switch.txt) |
| [Blocks](blocks_test.py) | [Initial determinants, 12,000 assignments and a rank-two marked test](blocks_test.txt) |
| [Splits](splits.py) | [Small graphs enumerated in both directions and edges at the actual cutoff](splits.txt) |
| [Estimates](estimates.py) | [2,438 derivative and width checks, two example families and 20,000 finite implications](estimates.txt) |
