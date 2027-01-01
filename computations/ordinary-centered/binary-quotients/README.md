# Transvectants on first differences

For either $h_n[h_b]$ or $h_b[h_n]$, let $J_b$ be the first difference at a fixed tail $(B,\nu)$. For a starting first-row gap $m$ the [main argument](Proof.md) proposes
$$
 J_{b+1}(B+k,\nu)\ge J_b(B,\nu)
$$
in the indicated ranges below $m=n$. In particular $k=2,\ 2\le m<n,\ n\ge5$ works except at $(n,m)=(5,4),(7,6)$, where the draft gives actual drops and a bound on the loss. A [double-root argument](Paired.md) and a [perturbation argument](Variation.md) independently construct replacement vectors on the odd boundary.

The [Hahn recurrence proof](Hahn.md) also improves the range in the earlier [unquotiented calculation](../centered-raising/Even.md) to all even orders $k\ge6$ with $n\ge10k$ and $m\ge k$.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in binary hahn replacement characters
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The scripts import the earlier [binary rank](../centered-raising/rank.py), [pairing](../centered-raising/four.py) and [character](../minimum-sites/branch.py) routines in the same checkout. The [review](REVIEW.md) distinguishes exact finite steps of the argument from numerical tests of its consequences.
