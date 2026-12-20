# Interpolation and the missing letter in Foulkes transfer

[Nine-page paper](output/pdf/Pointed.pdf) · [Proof](Pointed.md) · [Internal review](REVIEW.md) · [Previous paper](../marked-transfer/Binary.md)

Research draft of 20 December 2026 developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and Lean verification are pending. The unrestricted ordinary Foulkes conjecture remains open in this work.

## What the paper does

With $a$ labeled points $v_i$, prescribe the values of a symmetric multilinear form on all products $\prod_{j\ne i}v_j$. Its coefficients can depend polynomially on all the points. Two prescribed values must agree when their two omitted points coincide.

* [Theorems 1 and 2](Pointed.md#1-values-on-products-with-one-point-omitted) separate the labeled problem from the symmetric one. At uniform coefficient degree $b-1$, pairwise agreement suffices if $b\ge\max(a,(a-1)(a-2)+1)$. The [interpolation formula](Pointed.md#3-clearing-denominators-in-one-interpolation) uses one fewer denominator at each point other than the distinguished one. At $b=a$ and even $a\ge4$, the [rectangular calculation](Pointed.md#5-a-rectangular-obstruction-and-its-symmetry) exhibits a compatible tuple that has no lift. Its obstruction changes sign under transpositions and vanishes on averaging.
* [Theorem 3](Pointed.md#6-omitting-several-points) allows arbitrary subsets of $q$ points to be omitted. On $a$ points one can prescribe their values independently when they are multiples of the determinant to power $\min(q,a-q)$. In the symmetric problem the [missing letter map](../strip-relations/Strips.md#111-detecting-a-missing-letter) at fixed $a$ only needs to be tested at the square in dimension $a-1$. The paper gives this test at $a=4$.
* [Theorem 4](Pointed.md#7-how-many-letters-must-come-from-the-last-row) applies for every $b\ge a\ge2$ and every partition with exactly $a$ rows. If the last row has length $l<a$, the projection retains only terms using the last letter at least $\lfloor l/2\rfloor$ times. If $l\ge a$ one can retain just the pure power of that letter. This restricts the possible horizontal strips in the kernel estimate (20). The [binary estimate](../marked-transfer/Binary.md#6-the-ordinary-comparison-and-the-square-kernel) is a separate restriction. Neither provides the general comparison with the reverse kernel.

## Reproduction

Use Python 3.10 or newer with assertions enabled and NumPy installed. Keep the neighboring folders. Run here in Bash or Zsh.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in formulas labeled frames marked singular strips
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Program | Record | Scope |
| --- | --- | --- |
| [Cleared formulas](formulas.py) | [Output](formulas.txt) | Reciprocal coefficients including pole substitutions, subset projectors and elementary symmetric functions |
| [Labeled points](labeled.py) | [Output](labeled.txt) | Ranks of evaluation and pairwise differences over the rationals or modulo 10009 |
| [Frames](frames.py) | [Output](frames.txt) | Rational squarefree projections on 15 translation kernels |
| [Marked transfer](marked.py) | [Output](marked.txt) | Balanced weights of the map on permutation invariants |
| [Singular square](singular.py) | [Output](singular.txt) | A highest vector of type $(12,6,3,2,2)$, a scalar computation and all its receiver coefficients |
| [Strips](strips.py) | [Output](strips.txt) | Application to five-row partitions of 30 and two independent character calculations |

The scripts reuse [rational elimination](../gradient-lift/three.py), [weight bases and modular rank](../gradient-lift/staircase.py), [gradient routines](../gradient-lift/gradient.py), [elimination](../square-correction/eliminate.py), [tuple operations](../exterior-transfer/reverse.py), [square calculations](../tangent-transfer/square.py), [highest vectors](../averaged-pairs/flags.py), [character routines](../sum-bound/characters.py), [square list and multiplicities](../cartan-relations/weights.py) and [composition routines](../cartan-relations/koszul.py). The [PDF script](reading_copy.py) uses the [shared header](../sparse-increments/reading_copy.py), Python, ReportLab and TeX Live. The PDF hash can depend on the installation.
