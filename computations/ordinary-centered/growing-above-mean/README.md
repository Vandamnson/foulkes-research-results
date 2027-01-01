# Ordinary Foulkes with a growing excess above mean two

The [proposed theorem](Proof.md) treats all gaps for tails satisfying three shape tests. For $m\ge48$ rows below the first two, the excess $d=|\nu|-2m$ can grow linearly in $m$. The last section constructs tails passing the tests up to the exact limits of the criterion in each parity.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in tail_examples arbitrary expanded
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [shape test](tail_examples.py) checks the construction of the corollary. The [first parameters](arbitrary.py) and [extended parameters](expanded.py) test the binary-line presentation, support inequalities and the choice of comparison parameters. All three are supplementary. The proof also uses earlier results linked from [the initial argument](Arbitrary.md) and [the extension](Expanded.md).
