# Bounding the first row by using the source layers

The [proposed theorem](Proof.md) requires, on failures with $\lambda_3\le a$, that the first row be $O(a(1+k+g+M))=O(a\log a)$. Here $k=(\lambda_2-a-1)/a$, $g=b-a$ and $aM$ is the sum of the absolute deviations of rows three through $a$ from their median, including any zeros. There is a [conditional extension above $a$](Proof.md#1-statements). The proof uses earlier project drafts and gives no numerical onset.

* [Assigning positions](Positions.md) treats the shorter intervals needed when $1+k+g+M$ is small.
* [Saving scalar degree](Slack.md) handles partial classes, occupied weight values and charges shared by several extra labels.
* [Inserting the scalar row](Shear.md) enforces the shear condition even for some third rows longer than $a$.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in shear characters saving positions
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The exact worked example has $(a,b)=(14,15)$ and $\lambda=(171,23,16)$. The script uses smaller feasible mark parameters in this one example. It evaluates a nonzero symmetric polynomial obtained by the two insertions and checks the predicted coefficient, translation symmetry, degrees and shear by integer arithmetic. The character script recomputes the plethysm multiplicities by a second method. The saving and position scripts exercise deterministic parts of the auxiliary arguments. The latter uses scaled clocks and extra early stages. None of the finite checks establishes a probability estimate or an asymptotic theorem.
