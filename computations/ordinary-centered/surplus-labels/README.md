# Singletons with a bounded excess of labels

The [draft](Proof.md) considers hypothetical ordinary failures for adjacent powers along which some fixed balanced determinant monomial $Q$ repeats on arbitrarily many disjoint sets. At fixed omission rank $r\ge2$, one can keep this repetition while restricting all additional products on fresh labels. For $k$ brackets on $k+1$ labels, at most $2r+24$ labels can occur exactly once. This estimate allows arbitrarily high degrees on the other labels.

For $k+s$ labels there is a bound for each fixed $s$ and fixed maximum degree. The proof works by moving singleton positions to previously used labels, allowing repeated attachments, and testing coefficients of the adjacent transfer. It uses the [balanced case](../singleton-blocks/Proof.md) and the [bounded coefficient theorem](../bounded-pieri/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in counts routing
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Counts](counts.py) checks attachment multiplicities including all partitions through ten extra labels, as well as the inequalities for the induction and the number of transfers. See its [output](counts.txt).

[Routing](routing.py) enumerates squarefree choices in 192 small active products of ranks two and three, with zero through three extra labels. It checks the support of each retained set and the identity of the surviving choices, then evaluates the prescribed residual coefficient at integer points. See its [output](routing.txt). These finite checks test the counts and the selection mechanism. They do not certify the existence of preimages in large degrees or the asymptotic argument.
