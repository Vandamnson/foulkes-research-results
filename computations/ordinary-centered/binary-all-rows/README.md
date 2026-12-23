# A comparison for arbitrary lower rows

[Proof draft](AllRows.md) · [Insertion across shear degrees](AllRows.md#4-the-insertion-across-different-shear-degrees) · [Finite comparison](AllRows.md#8-the-ordinary-comparison) · [Internal review](REVIEW.md)

For $b>a$, $\lambda\vdash ab$, $4\le L=\ell(\lambda)\le a$ and $q=\lambda_3\ge3$, the draft proposes
$$
         2\lambda_2\le L(L-2q)
       \quad\Longrightarrow\quad
         [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
There is no further restriction on the lower rows. The [single-degree argument](../binary-creation/Creation.md) and the [earlier drop criterion](../binary-ties/Ties.md) had additional conditions. The proof transfers the insertion to a complex with all required shear degrees and controls the leading boundaries at total degree zero. The bound is finite. A separate [asymptotic consequence](AllRows.md#9-consequences-and-scope) uses the [quadratic second-row theorem](../quadratic-second/Second.md) and has no explicit onset. Independent mathematical review is pending. The unrestricted conjecture remains open.

## Reproduction

Run with Python 3.9 or later and assertions enabled in this directory. All programs use the standard library and files in this repository.

```sh
set -eo pipefail
for name in transfer incidence bounds signed ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [transfer.py](transfer.py) compares exact ranks on 184 filtered model complexes before and after transfer. It tests the signed negative tail, changes of degree, and nonzero differentials of orders two through four. [Output](transfer.txt).
* [incidence.py](incidence.py) tests the local rank comparison on two-term diagrams with a quotient as incidence map. [Output](incidence.txt).
* [bounds.py](bounds.py) checks weight inequalities and compares 140 incidence characters using three formulas. [Output](bounds.txt).
* [signed.py](signed.py) computes the two sides of the change in the signed sum using the model complexes. [Output](signed.txt).
* [ordinary.py](ordinary.py) computes eight ordinary comparisons with the degree cap enforced and tests for multiple nonzero shear cohomology groups. [Output](ordinary.txt).

The model tests do not identify abstract complexes with the Lie algebra cochains of the proof. The ordinary checks use the [capped calculation](../binary-incidence/two_sites.py) with at most two excluded sites. Project inputs include [relations.py](../binary-syzygies/relations.py), [equations.py](../binary-incidence/equations.py), [diagonal.py](../binary-diagonal/diagonal.py), [cluster.py](../common-roots/cluster.py), [terms.py](../binary-pairs/terms.py), [threshold.py](../binary-jets/threshold.py), [corners.py](../binary-tableaux/corners.py) and [increments.py](../binary-tableaux/increments.py).
