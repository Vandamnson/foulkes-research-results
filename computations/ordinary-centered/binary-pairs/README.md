# Two interacting corrections

[Proof](Pairs.md) · [Internal review](REVIEW.md) · [Marked part sizes](../binary-jets/README.md) · [Three corrections](../binary-interaction/README.md)

The [proposed theorem](Pairs.md#1-statement) treats two consecutive corrections at the same shear degree. It allows both $q$ and $q-2$ below row two with $2B\le L(L-2q)$ if $q$ occurs once there, or if $B\le 2a+q-2+\binom v2$ where $v$ is its multiplicity there. This concerns ordinary multiplicities. The argument and the earlier results it uses await independent review.

## Reproducing the checks

Use Python 3.9 or later in this directory of the repository without optimization. The calculations use the standard library and nearby project files.

```sh
set -eo pipefail
for name in restriction terms incidence ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

* [restriction.py](restriction.py) compares first transvection with division by a bracket followed by restriction on a spanning set of alternants. Integer elimination checks the image by binary weight. [Output](restriction.txt).
* [terms.py](terms.py) checks the cancellation for paired copies, the sums over divisor assignments, the support of the costs and the removal of two maximum parts. [Output](terms.txt).
* [incidence.py](incidence.py) compares the Euler characters from the divisor complex and the filtration by assignments. It includes an example with a nonzero cost at $t=2$. [Output](incidence.txt).
* [ordinary.py](ordinary.py) computes both actual ordinary multiplicities from centered characters and checks the proposed lower bound in 31 examples. Its last column shows the separate expressions before allowing for the map between them. [Output](ordinary.txt).

Local inputs include [threshold.py](../binary-jets/threshold.py), [corners.py](../binary-tableaux/corners.py), [increments.py](../binary-tableaux/increments.py), [diagonal.py](../binary-diagonal/diagonal.py) and [cluster.py](../common-roots/cluster.py).
