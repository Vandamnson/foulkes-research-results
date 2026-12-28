# A sign criterion for Foulkes corrections and a tableau classification

The [draft](Proof.md) gives a proposed proof of the ordinary comparison at even gaps for tails $(3^v,2^w)$ with $v,w\ge1$. The same proof gives results at third parts four and five under the generation and support conditions in [Section 6](Proof.md#6-width-four-and-width-five).

At either parity, Proposition 3 compares the two corrections from positive shear cohomology when the contributing degrees are separated in the precise sense of (4). This uses a classification of the negative differences through the middle of the major-index distribution for $(y,x+1,1^t)$, $y>x\ge1$, $t\ge1$. The proof builds on the [coefficient estimates](../hook-coefficients/README.md). Earlier proofs and their checks are linked in the text.

Independent review and formal verification are pending. The [internal review](REVIEW.md) describes what was checked. The unrestricted conjecture remains open here.

## Checks

- [The increments](separation.py) use a four-variable Schur coefficient, with a separate cycle computation, a translation test and two examples where separation fails. See [output](separation.txt).
- [Residue classes](residues.py) handle the two small quotients with four numerator factors and check the neighbors of the individual drops. See [output](residues.txt).
- [Polynomial strips](strips.py) cover the additional cases with a small sum of two parameters. See [output](strips.txt).
- [The shortened prefixes](prefix.py) give the two additional estimates for the integral. See [output](prefix.txt).
- [The finite sweep](thin.py) specializes [the preceding recurrence](../hook-coefficients/check.cpp) for the remaining cases through 400. See [output](thin.txt).

## Reproduction

From this directory use Python 3.10 or newer with assertions enabled and a C++17 compiler with unsigned 128-bit integers. This runs the additional checks. The earlier estimates have [their own instructions](../hook-coefficients/README.md#reproduction).

```sh
set -eo pipefail
for name in separation residues strips prefix thin
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
