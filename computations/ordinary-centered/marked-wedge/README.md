# Exterior insertion and the shear equations on a marked line

[Research draft](Proof.md) · [Internal review](REVIEW.md)

At fixed sum of the two Foulkes parameters the alternating model uses one exterior algebra. Adding sites by exterior multiplication gives a concrete image problem. For one insertion at any tail, or for any number of insertions at a full-height tail or one of width at most two, the intersection with the new shear kernel consists exactly of products with pure binary sites. The proof also gives a module decomposition for two columns, with an explicit map to a Koszul complex.

The ambient symplectic and spinor injections violate a first derivative condition on every nonzero input with at least two marks. Orthogonal projection remains a separate possible construction. These results concern a choice of map. The ordinary conjecture remains open here. Independent mathematical review is pending.

## Checks

Run with Python 3.9 or newer, assertions enabled, from this folder in the repository.

```sh
shasum -a 256 -c SHA256SUMS
for name in descent fibers pairing koszul
do
    python3 -B "$name.py" | diff -u "$name.txt" - || exit 1
done
```

| Program and output | Calculation |
| --- | --- |
| [descent.py](descent.py) · [output](descent.txt) | Compares pure multiplication and the intersection using raw shear equations, the alternating product and ranks at each weight. |
| [fibers.py](fibers.py) · [output](fibers.txt) | Imposes the separate divisibilities by specializing one auxiliary root at each occupied site. Compares the entire binary character with (6) for 30 choices including the lowest allowed twist. |
| [pairing.py](pairing.py) · [output](pairing.txt) | Forms the symplectic exterior operator on the alternating highest vectors, then measures its forbidden monomials and its pairing with actual target highest vectors. |
| [koszul.py](koszul.py) · [output](koszul.txt) | Constructs (10) on singletons with a Young symmetrizer. Checks its rank on 20 spaces, then compares its kernel with reductions of shear cycles and its next image with Koszul cycles on 12 small examples. |

The programs use the rank routine in [transfer.py](../even-gap-transfer/transfer.py), the highest-vector matrices in [line.py](../marked-line/line.py) and independent ordinary weight counts in [full.py](../marked-line/full.py) and [cluster.py](../marked-line/cluster.py). They use the prime 1,000,003 for linear algebra and integer cycle traces for the independent counts. The intersection checks report modular ranks. The pairing checks also certify the indicated finite characteristic-zero column ranks by the dimension comparison described in the review.
