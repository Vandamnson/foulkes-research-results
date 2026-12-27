# All orders in four families of the adjacent determinant lift

[Proof](Proof.md) · [Internal review](REVIEW.md)

The proposed result gives **injectivity of the two-operator lift on the entire highest weight space** for odd $a\ge7$, $b=a+1$, and partitions of length $a$ satisfying
$$
             \lambda_a=1,\qquad \lambda_{a-1}\ge a+1,\qquad \lambda_1\ge2a-1 .
$$
It removes the order restriction in the [half-width result](../maximal-moments/Proof.md#1-results). The first coordinates of the frame are free. Varying three slots of a centered polynomial bounds the degree in each first coordinate. A large number of occupied first coordinates then singles out a receiver. A short product of moments is handled using independence by number of factors.

For $\lambda=(2a+1,(a+1)^{a-2},1)$ the rank equals $p(a)-p(a-1)$, where $p$ counts partitions. At $a=25$ this gives $383$, and at $a=101$ it gives $23\,911\,834$. The [ordinary inequality](../one-deficit/Comparison.md) already holds in this project for these families. The unrestricted conjecture remains open in this work. Independent review and formal verification are pending.

## Checks

Use Python 3.10 or later with assertions enabled, and SymPy (tested with 1.14.0). Run in this directory in a shell supporting pipefail.

```sh
set -eo pipefail
for name in coefficients moments evaluation
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Program | Purpose | Record |
|---|---|---|
| [Symbolic determinants](coefficients.py) | Exact factorization of the three matrices in Section 4 | [Factors](coefficients.txt) |
| [Finite certificate](moments.py) | Integer evaluations at $a=9$, $r=5$, $p=2$ in Section 7 | [Matrix and determinant](moments.txt) |
| [Second calculation](evaluation.py) | Interpolation from ordinary evaluations, without square-zero variables | [Comparisons](evaluation.txt) |

The finite certificate uses only the Python standard library. The second calculation reads the recorded finite matrix, checks its determinant and compares every entry modulo $10009$. It also checks sample specializations of the symbolic rows by enumerating placements. The symbolic identities hold as rational functions by the first program.
