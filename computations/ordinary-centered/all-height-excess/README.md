# Counting boxes beyond column $a+1$ at every height

The [draft](Proof.md) proposes an ordinary Foulkes comparison for $\lambda\vdash ab$, $a<b$, if $2\le\lambda_2-a\le2^{-36}a$ and $E=\sum_{i\ge2}(\lambda_i-a-1)_+\le a/48500$. For even $a$ or $b\ge a+2$ the allowance is $a/1201$. Neither test restricts the height. A second criterion uses only the sum of the gap and the number of missing rows in the same second-row range.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in constants profiles cover
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [covering criterion](Cover.md) and its tests are included here. The latter use [small character extraction](../dual-count/small.py), [Newton recursion](../omission-count/newton.py), [determinants](../second-width/vertices.py) and [monomial routines](../second-width/monomials.py).

The numerical scripts use rational arithmetic for normalized inequalities and partitions with runs of equal parts. The log bounds are explicit. The profile checks test inequalities without evaluating enormous plethysm coefficients. The covering checks include small exact plethysm coefficients.
