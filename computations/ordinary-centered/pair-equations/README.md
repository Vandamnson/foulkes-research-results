# Harmonic numbers in the Foulkes transfer

[Seven-page paper](output/pdf/Pairs.pdf) · [Argument](Pairs.md) · [Internal review](REVIEW.md) · [Earlier projection test](../transfer-signature/Signature.md)

Byline-free research draft of 20 December 2026 developed with OpenAI Codex. Independent mathematical review and formal verification are pending. The unrestricted ordinary comparison remains open.

## The construction

The marked transfer sends one letter from each of $a$ input slots to each of $b-a$ receivers. Give a receiver one more letter and symmetrize it into that slot. [Section 3](Pairs.md#3-recovering-a-marked-letter) recovers the letter by an explicit operator on pairs of slots. Its eigenvalues are consecutive harmonic numbers. The proof works for every gap, even for several initial letters recovered in different orders. [Section 4](Pairs.md#4-why-the-coefficients-are-forced) proves uniqueness up to an additive constant among equivariant pair operators in this formula.

There are two applications.

* [After averaging](Pairs.md#5-a-correction-after-full-averaging), the operator repairs the known lost copy of shape $(ab-b,b)$ for $b=ha+1$ and $a\ge3$. The proof measures the rank increase modulo the whole old image. It uses the witness from [Common refinements](../common-refinements/Refinements.md#4-a-vector-lost-and-recovered) and evaluates a signed sum.
* [In the adjacent exterior comparison](Pairs.md#6-one-commutator-for-two-tests), one commutator contains both the reverse transfer and the gradient test. Their simultaneous vanishing is stronger than vanishing of the reverse transfer alone. The three-letter example illustrating this distinction lies outside the dimension needed for that particular ordinary comparison.

The recovery rule uses the distinction between the two groups of slots. Recovering letters before averaging leaves open the question of preserving all input multiplicities under full symmetry.

## Reproducible checks

* [harmonic.py](harmonic.py) compares divided powers and spectral interpolation, and checks the local operator identity against an inverse transfer. [Results](harmonic.txt)
* [markers.py](markers.py) recovers several marks in every order and solves for initially unknown coefficients using symmetric binary inputs. [Results](markers.txt)
* [trace_test.py](trace_test.py) checks the trace identity on arbitrary outputs and measures the dimension satisfying the recovery tests. [Results](trace_test.txt)
* [averaging.py](averaging.py) tests the nonzero rank witness by acting directly on the binary monomials. [Results](averaging.txt)
* [combined.py](combined.py) compares the commutator with the two older calculations and checks their ranks. [Results](combined.txt)

Use Python 3 with NumPy and assertions enabled. The recorded runs used Python 3.13.5 and NumPy 2.3.1. The scripts import [reverse.py](../exterior-transfer/reverse.py) and [gradient.py](../exterior-transfer/gradient.py) from the earlier paper.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in harmonic markers trace_test averaging combined
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

To regenerate the reading copy run `python3 -B reading_copy.py` with TeX Live and ReportLab. [The generator](reading_copy.py) reuses [the project header](../sparse-increments/reading_copy.py). PDF bytes can vary with the TeX installation.
