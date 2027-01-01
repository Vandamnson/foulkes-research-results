# The critical alternating transfer in odd degree

The [proposed theorem](Proof.md) gives the entire kernel of the one-letter common transfer from $\bigwedge^{d+1}S^d V$ in odd degree $d\ge3$. It consists of a two-row rectangle and a full-height rectangle. The [three-receiver lemma](Three.md) and [rank recovery lemma](Residue.md) give the induction.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in interlacing wedge
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [interlacing check](interlacing.py) checks the two branching filters through $P=40$, followed by an exact determinant computation on the six-dimensional space of binary quintics.

The [exterior-power check](wedge.py) uses divided monomial bases and computes ranks modulo $1{,}000{,}003$. In each column choose one letter from every factor, sort the remaining monomials with the exterior sign, and drop repetitions. The receiver weight is determined by the fixed total weight. The comparison uses Jacobi–Trudi to compute the weight multiplicity for the two-row rectangle, adding the determinant line when applicable. The [transcript](wedge.txt) covers six weight spaces at $d=3,5$. Neither test is required for the general proof.
