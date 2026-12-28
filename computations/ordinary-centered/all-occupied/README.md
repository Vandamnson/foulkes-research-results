# All occupied terms for threes followed by ones

For $\nu=(3^v,1^f)$, $v\ge2$, $f\ge1$, the [proof](Proof.md) gives the occupied comparison for every site count and gap. Thus the ordinary comparison holds throughout the ranges of [Corollary 2](Proof.md#1-ordinary-multiplicities), including all gaps of the parity of $v$ and every gap for $a\le2v+f+1$. The single correction (3) is left in general. The unrestricted conjecture remains open.

See [internal review](REVIEW.md). Independent mathematical review is pending. This continues [the shift estimate](../folded-products/README.md) and uses [the exact boundary calculation](../boundary-generators/README.md).

## Reproduction

Use Python 3.10 or newer, with assertions enabled, from this directory in the repository.

```sh
set -eo pipefail
for name in ranges exceptions direct verify
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [ranges.py](ranges.py) checks the parameter inequalities in the bounded ranges of Section 7. The [output](ranges.txt) gives counts and coordinate maxima in the order $(\rho,B,h,i,d,k,n,S)$.
- [exceptions.py](exceptions.py) verifies the 160 remaining parameter choices by matching weights above a threshold and exact products below. See [thresholds and counts](exceptions.txt).
- [direct.py](direct.py) checks the signed relation in the small range off (5) using both ordinary orientations, before the expansion by common index. See [counts](direct.txt).
- [verify.py](verify.py) is supplementary. It compares the two groupings on examples using all four methods of Sections 4–8. See [output](verify.txt).

The last three checks use [Gaussian weight arithmetic](../odd-exterior/gaussian.py). The first three are finite steps of the proof. The [shift theorem](../folded-products/Proof.md#1-claims) has its own checks.
