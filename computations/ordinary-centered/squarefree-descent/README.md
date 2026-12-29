# A squarefree row in every fixed rank

The [draft](Proof.md) gives a necessary condition on an ordinary failure at $b=a+1$. In each fixed rank, after boundedly many determinant derivatives every further bracket polynomial on fresh labels acts through its squarefree coefficients in one row. This includes cancellations among products that admit distinct representatives. The result concerns each multidegree, with a common initial operator. It leaves the coefficients surviving that extraction uncontrolled.

The construction recovers a hyperplane from equations given by second derivatives and uses it to force selected marks in a transfer identity. It uses [bounded multiplicities](../bounded-pieri/Proof.md) and the [bounded-exception comparison](../reverse-growth/Theorem.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in projectors descent
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Projectors](projectors.py) checks recovery by signed minors in three different old ranks. It also distinguishes a simple point, a double point and three distinct directions. See the [output](projectors.txt).

[Descent](descent.py) computes the exact ranks after making the first one through all rows squarefree, with the number of independent source vectors counted by semistandard tableaux. See the [output](descent.txt). Neither finite computation supplies a uniform numerical threshold.
