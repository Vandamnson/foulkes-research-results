# A hook projection for consecutive symmetric powers

The [main draft](Proof.md) proposes the ordinary characteristic-zero Foulkes inequality for every $b=a+1$, $a\ge2$, and $\lambda_{a-1}\ge a$. This removes the even-width cutoff of the [previous draft](../three-groups/Proof.md). The argument remains subject to independent mathematical review and formal verification.

* [Binary tests for a hook](Words.md) and [the first variation](Projection.md) determine a Pieri kernel on general products. The last section of the main draft explains why the site symmetries eliminate it.
* [The intermediate multiplicity](Gain.md) gives [109 strict families](gain.txt), checked by [gain.py](gain.py).
* [The finite calculation](Endpoints.md) gives the exhaustive ranges and [internal review](REVIEW.md) records the checks and limitations.
* [Small ordinary comparisons](small.txt), [small odd heights](odd_height.txt), [outside lists](outside.txt) and [local ranks](local.txt) are used in the proof. The [rotation calculation](rotations.txt) and [variation tests](variation.txt) provide additional checks.

Run with Python 3.10 or later, with assertions enabled and no third-party packages. Keep the project directory structure. The scripts use [the preceding Schur transitions](../three-groups/finite.py), [word enumeration](../three-groups/torus.py), [Newton transitions](../linear-output/characters.py) and [scalar diagonal](../one-deficit/projection.py). From this directory run

```sh
set -eo pipefail
for name in small odd_height outside local variation rotations gain
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
