# Leaving arguments free in the repeated-factor test

[Proof](Proof.md) · [Internal review](REVIEW.md)

Consider the two-operator lift for $b=a+1$, $\ell(\lambda)=a$ and $\lambda_a=1$. Either parity of $a$ is allowed and the other rows are unrestricted. For an alternating input of order at least five the draft shows that loss implies vanishing when all but one argument contain the same square factor. The omitted argument is arbitrary. The [previous test](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction) required that factor at every argument and had no order condition.

For order $r\ge5$, one can leave $M\ge2$ arguments free if
$$
                               a\ge(a-r+1)M^2+M-1 .
$$
The [sharper criterion](Proof.md#2-the-precise-test) uses a finite sum. An [infinite family](Proof.md#7-separating-the-extractions) distinguishes successive extractions. A separate [norm inequality](Proof.md#5-a-sum-of-transfers-from-different-subsets) controls cancellation when transferring from several possible subsets into one empty argument.

The conclusion for ordinary multiplicities is a lower bound on rank. These extractions can have kernels. Independent review and formal verification are pending. Unrestricted Foulkes remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled. These programs use the standard library.

```sh
set -eo pipefail
for name in transfer propagation examples coefficients
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Program | What is tested | Record |
|---|---|---|
| [Transfer spectrum](transfer.py) | Falling factorial identity, positivity and local sharpness | [Integers](transfer.txt) |
| [Path expansion](propagation.py) | Direct compositions in two letters and square determinant calculations | [Checks](propagation.txt) |
| [Bounds and examples](examples.py) | Sufficient thresholds, signed maximal minors and coefficients of the separating family | [Values](examples.txt) |
| [Independent coefficients](coefficients.py) | A grid of roots of unity and direct enumeration of index assignments | [Values](coefficients.txt) |
