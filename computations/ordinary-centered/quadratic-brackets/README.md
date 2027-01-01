# Quadratic brackets and a fourth boundary step

For $b\ge a\ge4$ the [proof draft](Proof.md) proposes the ordinary comparison for every partition of $ab$ satisfying
$$
                  \lambda_2+2\lambda_3\le2a+4 .
$$
The boundary arguments use [one linear bracket](Third.md) at third part three, [a product of two translation kernels](Exchange.md) at third part four, and [positive quadratic exchanges](Dense.md) for the remaining range. They apply to ordinary multiplicities.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in third_small exchange_small dense_small boundary quadratic_check dense_ranges
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first three programs use the sibling [Schur recurrence](../linear-output/characters.py). Their tables give the smaller parameter, number of labels, sum of the source multiplicities and sum of the target multiplicities. The fourth program uses a separate character computation, prepends the third part and appends a minimum difference with a witnessing tail. All 440 finite comparisons are made individually.

The last two programs are supplementary tests. The first compares explicit polarized products and their projections in 20 instances. The second tests arithmetic and separation of bracket degrees for $5\le q\le20$, $\max(5,q-1)\le x\le65$ and every allowed height.
