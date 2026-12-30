# Repairing the adjacent kernel by one exchange

The [draft](Proof.md) proposes a single injective transfer on the full isotypic component of type $(2b,b^{a-2},0)$ at every even $b=a+1\ge4$. Before averaging, $N$ exchanges one letter between the new slot and one old slot after the ordinary transfer $M_u$. The resulting $N$ sends the unique missing copy outside the entire image of $M$. Thus $M+\tau N$ works for generic $\tau$, with an explicit integer choice depending on $b$. This is a result about a particular map on one family. The ordinary inequality there was [known earlier in this project](../one-deficit/Comparison.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in cofactors small triangles prior
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [Cofactors](cofactors.py) compares actual minor substitutions in $b-2$ letter coordinates against the planar formula for $N$ through $b=12$. See [values](cofactors.txt).
- [Small degrees](small.py) supplies the [three exact augmented determinants](small.txt) used in Section 4. The evaluation points are fixed in the script.
- [Triangles](triangles.py) tests [55 graph pairings and a control](triangles.txt) at $b=6$ by direct polynomial expansion.
- [Prior ranks](prior.py) reproduces the [ten finite ranks](prior.txt) used in Section 3 via the existing [planar certificate](../planar-kernel/certificate.py). Run with the sibling directory present.
