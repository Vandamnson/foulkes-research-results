# Two transferred degrees and a bound from the first rows

[The proof](Proof.md) gives a criterion for the ordinary comparison using partial sums of $\mu=(\lambda_2,\ldots)$. At $0<\lambda_2-a\le2^{-36}a$ the [companion argument](Area.md) works at all heights and all $b>a$ if either $|\mu|\le a^2/10000$ or $\sum_{j=1}^{p+1}\mu_j<a+1+p(3p+1)$ with $p=\lfloor a/238\rfloor$. The first proof also gives tests for larger second rows and an alternative using $\lambda_3$.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in counts ranks middle
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The rank tests use [the exact rank routine](../singleton-angles/angles.py) for the negative controls. The files check integer inequalities, profile assignments and finite matrices. They do not verify the general representation-theoretic argument.
