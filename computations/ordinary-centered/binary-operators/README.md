# Natural operators in the binary comparison

[Classification](Operators.md#1-a-classification) · [Kernels and cokernels](Operators.md#5-the-first-exceptional-operator) · [Composition](Operators.md#6-a-composition-criterion) · [Internal review](REVIEW.md)

The draft determines all equivariant maps between two individual binary families that respect symmetric coefficient multiplication and exterior contraction, for the source parameters in Theorem 1. It gives a criterion for two such maps to have nonzero composite. The project previously used several [special cases](../binary-ties/Ties.md#3-restrictions-and-natural-maps). The step from individual families to the [general filtration](../binary-syzygies/Syzygies.md#2-the-input-and-the-finite-comparison) remains open. Independent review is pending.

## Reproduction

Run with Python 3.9 or later and assertions enabled in this directory. Only the standard library is needed.

```sh
set -eo pipefail
for name in equations ranks composition
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [equations.py](equations.py) solves rational linear systems for coefficient multiplication and unipotent invariance, using the first spectator to test sharpness. [Output](equations.txt).
* [ranks.py](ranks.py) computes the exceptional map on alternating determinants and compares all ranks by second weight with Proposition 2. It uses the elimination routine in [equations.py](equations.py). [Output](ranks.txt).
* [composition.py](composition.py) expands the bracket products and evaluates compositions on the first final output. It includes examples of vanishing with nonnegative excess. [Output](composition.txt).

The checks test the formulas at finite parameters. The proofs in [the draft](Operators.md) address the uniform assertions.
