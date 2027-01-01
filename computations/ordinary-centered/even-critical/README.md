# The critical alternating transfer in even degree

The [proposed classification](Proof.md) gives the full kernel of the critical extraction on $\bigwedge^{d+1}S^d V$ in every even degree $d\ge2$. Together with the [odd case](../alternating-critical/Proof.md) it gives both parities. In even degree the two types are the binary rectangle and $((d+1)^d)$, counting the common label once for $d=2$.

The [one-omission argument](EvenDepth.md) and [three-receiver lemma](Third.md) lead to two possibilities. The [forbidden extensions](Forbidden.md) and [Pieri detection argument](Detection.md) eliminate the second. The [remaining case](Overlap.md) uses the [six-slot calculation](ZPath.md) and the [overlap lemma](ManyOverlap.md). All steps are algebraic.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The first three checks use only the standard library. The last also uses SymPy, tested with version 1.14.0.

```sh
set -eo pipefail
for name in extraction paths six z_projector
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [direct extraction check](extraction.py) uses [divided monomials](../alternating-critical/wedge.py). The [two exchanges and strip test](paths.py) and [degree-six check](six.py) use [the pattern routines](../critical-factor/chains.py). The last script checks the [alternative symbolic identity](Z.md) in the rational function field. None is required for the proof. The [review record](REVIEW.md) explains their scope.
