# Evaluating symmetric powers at the first coordinates

The [proof](Proof.md) proposes the ordinary Foulkes multiplicity comparison in characteristic zero for $M=\sum_i(\lambda_i-b)_+\le1.25025b$ at all sufficiently large widths of either parity, uniformly in $a\le b$. The gap-dependent sufficient bounds of the [previous proof](../uniform-quarter/Proof.md) are unchanged. The uniform onset remains unspecified. The unrestricted conjecture remains open in this work.

The [evaluation lemma](Proof.md#2-an-injective-evaluation) allows complete removal of two symmetric powers while preserving the relevant highest space. Exterior Cauchy then bounds the combined lengths of two tails. The [target construction](Proof.md#3-changing-the-target-degrees) counts degrees after that restriction. Its finite criterion includes a multiplicity gain. A [family with source one](Proof.md#6-a-positive-family-approaching-1252) reaches a moved fraction tending to $1.252$.

This is a research draft awaiting independent review. See the [internal review notes](REVIEW.md) for the scope of the checks.

## Reproduction

Use Python 3.10 or later with assertions enabled in a checkout containing the sibling directories. From this directory use a shell supporting pipefail, with shasum installed.

```sh
set -eo pipefail
for name in evaluation lengths patterns coordinates balance bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Test | What it checks |
|---|---|
| [evaluation](evaluation.py) | Exact ranks of the joint raising operators before and after adjoining evaluation |
| [lengths](lengths.py) | Simultaneous highest weights in exterior powers of tensor products by Weyl differences |
| [patterns](patterns.py) | Size and length counts after removing the two full symmetric powers |
| [coordinates](coordinates.py) | Inverse bidegree test on auxiliary coordinates and determinants with a nonzero off-diagonal block, using the [earlier odd signs](../beyond-quarter/operators.py) |
| [balance](balance.py) | Compressed lists including changed core degrees, residues, ground sites and full negative reserve |
| [bounds](bounds.py) | Rational estimates for the numerical deduction and 3,000 family parameter choices |
