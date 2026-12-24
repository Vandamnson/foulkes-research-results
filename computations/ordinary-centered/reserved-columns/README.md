# Reserving factors for an unmatched column

The [paper](Reserve.md) proposes an extension of [Long columns](../even-columns/Even.md#1-statements) for the ordinary Foulkes comparison. The [internal review](REVIEW.md) gives the checks on the proof and a list of its dependencies. Independent review is pending.

Let $p$ be the number of boxes below the first two rows of $\lambda\vdash ab$, $h$ the number of rows there and $v_j$ the number of those boxes in the first $j$ columns. Fix $C\ge2$ and $0<\epsilon<1/4$, and put $L=\lceil128(1+\log\log a)\rceil$. The proposed result for all sufficiently large $a$ and every $b\ge a$ is
$$
     p\le Ca,\quad h\le(1-\epsilon)a,\quad v_L\le(2-\epsilon)a
        \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$

The new point is that the tallest column can exceed the combined heights of the other measured columns. The [example](Reserve.md#8-an-example-and-the-remaining-restrictions) has $p/a\to5.1$, $h/a\to0.8$ and $v_L/a\to1.1$. The onset is unspecified. The general conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled and a shell supporting pipefail. No packages are required. Run from this directory.

~~~sh
set -eo pipefail
for name in contract attach products exchange ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
~~~

The programs use [sectors](../even-columns/sectors.py), [filling](../even-columns/filling.py), [groups](../repeated-sites/groups.py), [projection](../repeated-sites/projection.py), [comparison](../slot-complex/comparison.py), [complexes](../slot-complex/complexes.py), [polarization](../slot-complex/polarization.py), [full](../common-roots/full.py) and [cluster](../common-roots/cluster.py). The manifest covers this directory except itself.

## Checks and controls

| Calculation | What it tests |
| --- | --- |
| [Column contractions](contract.py) | Computes images of words under signed assignments of letters to the deleted columns. Checks 308 joint injections by adjoining the raising operators. Checks 4,602 filtered rank bounds using independent Schur products. In 16 cases the monomial support constraint tightened the bound. |
| [Restoring the first row after transposition](attach.py) | Compares 2,389 Littlewood–Richardson coefficients including 2,073 positive ones. Checks 138 maximal-column multiplicities by power sums. Omitting the exterior sign changed 63 answers. |
| [Complete small products](products.py) | Checks that the actual multiplicity after restoring the distinguished columns dominates the sum of the constructed multiplicities on 255 products, with 174 positive tests using a nonempty reservation. |
| [Exchanging groups](exchange.py) | Exercises 1,200 scalar allocations, 200 of them with little room, and 15,000 bounds on small groups. Also checks the supply of groups with one long column in 3,000 subset assignments. The parameters are synthetic. |
| [Ordinary multiplicities](ordinary.py) | Compares direct weight enumeration and cycle extraction on 192 partitions with unequal initial column heights below row two, giving 384 coefficient checks. Includes 40 diagrams with $p\ge2a$. |

The tests isolate the finite steps. They do not certify asymptotic estimates or thresholds. In particular the small ordinary examples test the coefficients themselves without requiring the large-degree hypotheses.
