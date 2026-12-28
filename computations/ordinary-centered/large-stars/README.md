# Degrees of vertices lying on cycles

At $b=a+1$ consider possible ordinary failures with $\lambda_{a-2}\to\infty$. In the [residual family of the two-determinant proof](../common-receiver/Proof.md#6-a-residual-family-with-equal-pairings), a surviving graph can be multiplied by a maximal collection of disjoint differences or triangles and arbitrarily many additional disjoint doubled edges, in the sense of [Section 1](Proof.md#1-a-bound-counting-all-incident-edges).

[Theorem 1](Proof.md#1-a-bound-counting-all-incident-edges) bounds the total degree of every vertex on a cycle by 22. The [previous bound](../cycle-bound/Proof.md#1-statement) allowed any number of attached edges leading out of a cycle. The new bound still permits vertices of large degree outside cycles.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in amplitudes transfers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The scripts test the competing choices, the active coefficient signs, the hit blocks and the transfer counts. They require no imported code from other drafts. The argument uses the small [earlier rank certificate](../cycle-bound/slots.py) and the bracket identities of the [residual calculation](../common-receiver/Proof.md#7-a-single-possible-vertex-of-degree-above-two).
