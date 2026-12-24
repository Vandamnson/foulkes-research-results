# Long columns

The [draft](Even.md) treats the ordinary characteristic-zero Foulkes inequality for partitions $\lambda=(ab-B-p,B,\nu)$, with $p=|\nu|$. Its [internal review](REVIEW.md) lists dependencies and limitations. Independent mathematical review is pending.

Write $h=\ell(\nu)$ and $v_j=\nu'_1+\cdots+\nu'_j$. Fix $C\ge2$, $0<\epsilon<1/4$ and an integer $k\ge1$. Set $L=\lceil128(1+\log\log a)\rceil$. The proposed comparison holds for all sufficiently large $a$ and all $b\ge a$ when

* $p\le Ca$ and $v_L\le(2-\epsilon)a$, and
* either $h\le(1/2-\epsilon)a$ or $2h+\epsilon a\le v_k$.

In particular $h\le a/(128(1+\log\log a))$ suffices when $p\le Ca$. The [example in Section 9](Even.md#91-an-example-with-height-close-to-the-smaller-degree) has height approaching any fixed fraction sufficiently close to one times $a$. Its third row equals $a$. Deleting any fixed number of initial rows of $\nu$ still leaves more than $2a$ boxes. The draft gives eventual strictness for this family.

## Reproduction

Run in this directory with standard Python 3.10 or later and a shell supporting pipefail. Assertions must be enabled. No packages are needed.

~~~sh
set -eo pipefail
for name in sectors missing filling split large_component restore scalar ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
~~~

The tests import [groups](../repeated-sites/groups.py), [projection](../repeated-sites/projection.py), [polarization](../slot-complex/polarization.py), [comparison](../slot-complex/comparison.py), [complexes](../slot-complex/complexes.py), [full](../common-roots/full.py) and [cluster](../common-roots/cluster.py) in their sibling directories. The manifest covers this directory except itself.

## What the tests check

| Test | Method and scope |
| --- | --- |
| [sectors](sectors.py) | Applies a signed column assignment to the complements of prefix letters. Compares 1,450 ranks on simultaneous highest vectors with the bound in (11) for (ii). Uses separate power-sum decompositions for that bound. |
| [missing](missing.py) | Makes 4,568 rank comparisons for selection of generators missing the distinguished columns. Requiring $\theta\subseteq\beta$ lowered 134 bounds, including 132 with positive image. There were 50 positive tests with a repeated odd degree, nonempty distinguished columns and nonempty residual diagram. |
| [filling](filling.py) | Verifies exact degrees and the matching construction in 2,116 sorted and 300 unsorted lists. Checks 405 small Schur multiplicities by characters. |
| [split](split.py) | Checks (13) at 16,334 cuts of sorted lists and on 480 unsorted lists. Compares the crossing count with an exhaustive minimum in 1,276 cases and verifies all 1,276 filled constituents. |
| [large_component](large_component.py) | Extracts multiplicities in products of exterior powers by weights and compares with the transposed character calculation. Checks 522 completions, including 399 with starting multiplicity above one. Four controls change if the odd-degree sign is omitted. |
| [restore](restore.py) | Counts 21,512 skew paths or families of paths to test (15). Checks 6,132 restored products by characters with a tensor power on the small residual diagram. |
| [scalar](scalar.py) | Exercises the reservation on 3,500 inputs and the final distinct-pair selection on 480 lists. These isolate the arithmetic with freely chosen scales. |
| [ordinary](ordinary.py) | On 546 small diagrams compares both ordinary plethysm coefficients from direct weights and the Weyl denominator with a calculation using cycle characters and strip deletion. There were 371 strict differences. |

The saved outputs have the same base names with extension .txt. These are finite tests of components and sample comparisons. They give no threshold for the asymptotic assertions.
