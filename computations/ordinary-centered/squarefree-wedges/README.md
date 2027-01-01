# Squarefree products in a simultaneous determinant lift

Let $B=\lambda_2,\ q=\lambda_3$ and let $\delta$ be the side of the Durfee square of the diagram remaining after removing the first two rows. The [draft](Proof.md) proposes the ordinary characteristic-zero Foulkes comparison for $b\ge a\ge4$ under either condition
$$
 \boxed{\ B+q+\max(2,\delta)\le2a+2\ }\qquad\text{or}\qquad
 \boxed{\ 3B+q\le4a+3\ }.
$$
For $\lambda_5\le2$ the first condition is just $B+q\le2a$. The proof uses simultaneous contractions of several enlarged determinants, interpolation on a quotient, and an adjacent comparison on fewer sites.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in wedges caps small auxiliary ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- [wedges.py](wedges.py) uses exact integer elimination on the maps (2) after projection to products of minors. It checks 13 spanning cases and seven rectangular obstructions one unit outside (1).
- [caps.py](caps.py) checks the rank of the scalar integral under the three minimal cap patterns for $x=2$ and $r=4,5$.
- [small.py](small.py) verifies both finite tables in Section 5. A separate [dual Jacobi–Trudi calculation](auxiliary.py) uses the one-site correction for both tables and reproduces all seven difference sums.
- [ordinary.py](ordinary.py) checks 7,904 steps under (A) or (B) for $4\le a\le8$, $q\ge2$, $a<b\le B$ and height at most $a$. It uses the same one-site correction, valid since $B+q\le2a+1$. Of these, 4,695 have $B+2q>2a+3$. The script compares 545 of the steps with direct Schur extraction and gives four further coefficient pairs.

The scripts use [sparse elimination](../site-differentiation/differential.py), [centered characters](../marked-restriction/boundary.py) and [plethysm](../linear-output/characters.py) from this repository. Finite tests of the maps and inequalities supplement the mathematical argument.
