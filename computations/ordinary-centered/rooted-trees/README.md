# Trees in components containing a cycle

The [draft](Proof.md) bounds the sum of positive degrees beyond two by 20 over **all** components containing a cycle in the residual family for adjacent ordinary failures with $\lambda_{a-2}\to\infty$. This includes the attached trees. If cycles share a vertex, only that vertex may have degree above two in these components and the bound drops to 17. Separate tree components and pure doubled matchings remain possible.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in straighten transfer
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The straightening check verifies the polynomial identities by rational elimination and tests their forest operations on recursive trees with up to eight edges. The transfer check enumerates active choices with the block labels occupied, including the possible release of a label in a hit block. It checks signs and endpoints. The block exclusions, endpoint exchange and general termination argument are in the proof.
