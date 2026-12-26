# Fixed intervals with two short rows at even upper powers

[Theorem and comparison](Proof.md) · [Stabilizers and equality](Roots.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification are pending for this argument and the earlier project inputs.

Fix $r,L,K\ge0$ and $0<\rho<1$. For $a\le b$ and sufficiently large $a$, allow a partition of $ab$ padded to $a$ rows to have total distance through row $a-r$ from $[b-L,b+K]$ at most $\eta a$, with $\eta>0$ depending only on those fixed parameters. The draft gives the ordinary comparison when $\lambda_{a-1}\le(1-\rho)a$. Only the case $b=a+1$ even needs this extra condition by the [odd comparison](../odd-shift/Proof.md) and the [earlier gap result](../two-sided-window/Proof.md).

The new argument counts negative roots when the smallest exterior size has only two additional copies. It characterizes a possible equality and gives a [second realization of the same moments](Proof.md#3-regularity-and-a-second-realization) using three explicit core forms. A [positive-source family](Proof.md#6-a-family-with-positive-source) has eventual target to source ratio at least a positive constant times $a^{103}$.

For fixed intervals this reduces the remaining problem to $r=1$, $b=a+1$ even and $\lambda_a\le2$. The constants are nonexplicit. The unrestricted ordinary conjecture remains open.

## Reproduction

Use standard-library Python 3.10 or later with assertions enabled. Run here in a shell supporting pipefail. Imports include [rational rank](../fixed-window/pivots.py), the [joint matrices](../consecutive-window/ranks.py) and [ordinary comparison](../consecutive-window/ordinary.py) with their project dependencies.

```sh
set -eo pipefail
for name in roots classes moments spectra endpoints characters example
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Output | Scope |
| --- | --- | --- |
| [Roots](roots.py) | [Record](roots.txt) | Which entries in a simultaneous kernel can act nontrivially |
| [Classes](classes.py) | [Record](classes.txt) | Support counts using every permitted replacement, including explicit ties |
| [Moments](moments.py) | [Record](moments.txt) | The exceptional spectrum, row support ranks and core stabilizer |
| [Spectra](spectra.py) | [Record](spectra.txt) | Eigenspace losses below the full exterior degree |
| [Endpoints](endpoints.py) | [Record](endpoints.txt) | Simultaneous ranks and dimension gains |
| [Characters](characters.py) | [Record](characters.txt) | Ordinary multiplicities and both signs of the reference shift |
| [Example](example.py) | [Record](example.txt) | Counts, proportions, cyclic assignments and exponent in the family |

The finite tests check individual steps. They do not establish the asymptotic theorem.
