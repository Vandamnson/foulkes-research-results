# A height bound and staircase contractions

The [main draft](Proof.md) and [height argument](Height.md) propose the ordinary characteristic-zero Foulkes comparison for $b\ge a\ge4$ whenever
$$
                       2\lambda_2+\lambda_3\le3a+3 .
$$
There is also a more detailed sufficient condition (B) involving the height and the individual rows. Theorem C gives a necessary and sufficient condition for a family of squarefree contraction maps to span the Cartan component. These are auxiliary maps in the proof.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in identities sharp ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [identities.py](identities.py) checks 29,552 Koszul weights, the two scalar polynomials, the determinant 54 and the path extension through nine sites.
- [sharp.py](sharp.py) compares the exact criterion to 490 direct rank calculations in dimensions through five, including 41 spanning cases past the sufficient condition of the preceding lemma. It uses the [minor expansion](../squarefree-wedges/wedges.py) and [integer elimination](../site-differentiation/differential.py).
- [ordinary.py](ordinary.py) tests 18,380 comparisons under (A) or (B) for $4\le a\le9$, $q\ge2$, $a<b\le B$, through height $a$ for $a\le8$ and height six at $a=9$. These include 6,767 tests against the unrestricted source dimension and 4,216 first-difference tests. The script uses [centered characters](../marked-restriction/boundary.py) and cross-checks 889 comparisons by [direct Schur extraction](../linear-output/characters.py). Four larger examples follow the grid. The counts labelled “outside previous two tests” refer specifically to (A) and (B) of [the simultaneous determinant draft](../squarefree-wedges/Proof.md).

The test of all minor products in dimension five is the slowest step.
