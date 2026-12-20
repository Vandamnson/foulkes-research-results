# Centered frames and the differential order of Foulkes transfers

[Six-page paper](output/pdf/Jets.pdf) · [Argument](Jets.md) · [Internal review](REVIEW.md) · [Earlier incidence construction](../common-refinements/Refinements.md)

Byline-free research draft of 20 December 2026 developed with OpenAI Codex. Independent mathematical review and formal verification are pending. The ordinary characteristic-zero Foulkes conjecture remains open.

## A common polynomial ring

Write $S^j=\operatorname{Sym}^j$ and take $2\le a<b$. In dimension $b-1$ use $b$ vector arguments summing to zero. All types occurring in the source $S^a(S^b V)$ are visible in this dimension. The target $S^b(S^a V)$ is exactly the space of invariant polynomials of degree $ab$ vanishing to order at least $a$ at every zero site. The input has order at least $b$ at $a$ specified sites and is symmetric there. [Section 2](Jets.md#2-recovering-a-polynomial-from-its-centered-restriction) proves a general inverse using signed maximal minors. [Section 3](Jets.md#3-a-graded-algebra-and-its-transfers) gives the action of the elementary transfers on this graded algebra.

Summing the input over all choices of occupied sites is injective. For $b\ge a+2$ the image has zero intersection with the target. For $b=a+1$ the intersection consists exactly of the input types with $\lambda_a\ge a$. Thus preserving the input while adding symmetry still leaves a separate vanishing problem.

## How many differentiations are necessary?

The model in [Section 1](Jets.md#1-what-must-a-transfer-accomplish) allows arbitrary polynomial coefficients and sums over placements of the $a$ distinct input sites. Any equivariant injection of order $r$ in this model must satisfy

$$
             r\ge a(b-a)/10,\qquad
             r\ge (b-a)(2a-b).
$$

The proof tests just the one-row representation. In the adjacent family the exact order on this representation is $a-1$. [Section 6](Jets.md#6-an-exact-adjacent-threshold) also shows how a formula at this order can fail on two coordinates. These are bounds in the specified differential model. They give no obstruction to ordinary multiplicity comparison by other means.

## Reproduction

Run from this directory with Python 3 and SymPy. The recorded checks used Python 3.13.5 and SymPy 1.14.0 with assertions enabled.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in frames witness restriction
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

[frames.py](frames.py) computes the dimensions by vanishing equations and by shifted slot weights, and checks the change of variables symbolically. [witness.py](witness.py) constructs the triple polynomials over the rationals and checks the grouping bounds. [restriction.py](restriction.py) works directly in the scalar centered ring and tests the failure of the formula in two coordinates. The outputs are [frames.txt](frames.txt), [witness.txt](witness.txt) and [restriction.txt](restriction.txt).

To typeset the paper run `python3 -B reading_copy.py` with TeX Live. [The generator](reading_copy.py) reuses the [earlier TeX header](../sparse-increments/reading_copy.py). PDF bytes may depend on the TeX installation.
