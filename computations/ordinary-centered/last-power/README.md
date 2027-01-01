# The last scalar power and the next row-sum bound

The [main proof](Proof.md) proposes the ordinary comparison for every $\lambda\vdash ab$ with
$$
                 b\ge a\ge4,\qquad \lambda_2+\lambda_3\le2a+1 .
$$
It also extends the comparison of first differences through $\lambda_2+\lambda_3\le a+b$ when $\lambda_2\ge b$ under the assumptions of (2) there. The [adjacent argument](One.md) treats the last scalar power by restriction to a second hyperplane and accounts for the two smallest supports jointly.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in one endpoints padding
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first program uses the [principal specialization calculation](../simultaneous-powers/charge.py) to check the scalar estimates. The second verifies all 742 finite endpoints by [centered cycle characters](../marked-restriction/boundary.py), with [direct Schur recurrence](../linear-output/characters.py) checks at $a\le7$. The third computes both ordinary differences directly at $x+q=a$ for $4\le a\le7$ and $b=a+1,a+2$. Only the endpoint table is needed in the proof.
