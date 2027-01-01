# Two powers and the sum of the second and third rows

The [main argument](Proof.md) proposes the ordinary Foulkes comparison for
$$
                    b\ge a\ge4,\qquad \lambda_2+\lambda_3\le2a+2.
$$
The [marked decomposition](Cap.md) makes the exchanges hold separately in each summand. The [last power](Two.md) uses the action on the columns and an explicit subtraction of a kernel. The [adjacent calculation](Combined.md) combines this with the previous scalar comparison and treats the case with only two scalar degrees available.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in endpoints combined pairs
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [endpoint calculation](endpoints.py) uses [direct Schur recurrence](../linear-output/characters.py). The [scalar checks](combined.py) import the [previous calculation](../last-power/one.py). The [pair check](pairs.py) builds the actual full-support equations in a one-row family and computes ranks over the rationals. Only the first test is used to finish the proof.
