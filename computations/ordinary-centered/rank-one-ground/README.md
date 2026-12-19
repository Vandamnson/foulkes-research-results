# Lifting restricted polynomials for Foulkes multiplicities

[Eight-page paper](output/pdf/Rank-one-ground.pdf) · [Editable proof](Comparison.md) · [Internal review](REVIEW.md)

Research draft of 19 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

## Equal rows and unique lifting

Let $\lambda\vdash nd$ have at most $n$ rows. Pad it to $n$ entries, and suppose its smallest $L$ entries agree. The [mixed polynomial model](../harmonic-products/Algebra.md) expresses $[s_\lambda]h_n[h_d]$ as the dimension of a highest kernel in variables called brackets.

[Theorem 1](Comparison.md#1-when-setting-variables-to-zero-is-exact) identifies this kernel with the full kernel of a smaller system. Every solution of the restricted equations lifts uniquely. With the indicated reference widths, the following variables can be set to zero.

| Inner degree | Reference width | Ground variables one can delete |
|---|---|---|
| Odd $d$ | $d+1$ | $[Y_i]$ for $1\le i<L$ |
| Even $d$ | $d+2$ | $[Y_iY_j]$ for $1\le i,j\le\lfloor (L-1)/2\rfloor$ |

The theorem also gives a bound for deleting variables of positive $X$ degree. In the ordinary comparison $[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]$ with $b>a$, the right side has $L\ge b-a$ whenever the left side is nonzero. The [vanishing proof](Comparison.md#2-a-vanishing-argument-for-the-raising-operators) uses the repeated parts to exclude the cohomology types that could obstruct a lift.

## Differences between widths

[Theorem 3](Comparison.md#4-a-restriction-of-degree-two) computes the effect of imposing a single equation of bracket degree two. It identifies the correction for too few sites and the correction for a tie of parts. For odd $b=a+1$, [Section 7](Comparison.md#7-width-increments-for-the-ordinary-comparison) holds fixed the last part and the deviations of the other parts from $c=b+1$. Where the smaller label fits, the gains on both sides when $c$ increases by two are kernel dimensions.

* On the source keep terms through first order in $[x]$.
* On the target impose $[x^2][y^2]-[xy]^2=0$. [Proposition 4](Comparison.md#6-one-operator-on-a-rank-one-matrix) gives the kernel of one nonlinear operator on a fixed polynomial algebra.

At $\lambda=(11,6,3,0)$ the operator goes from dimension 105 to 114 with rank 102. Its linear part alone gives kernel dimension ten instead of three. This example also features in the [rotation calculation](../orthogonal-flags/README.md). The general inequality between the increments would suffice together with the starting values. It remains unproved here, as does the unrestricted ordinary conjecture.

## Reproduction

Run in this directory with Python 3.10 or later and assertions enabled. Keep the repository siblings in place. The computations use only the standard library.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in deletion height compare first_order residual
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Script | Scope |
|---|---|
| [Restriction](deletion.py) | [39 isomorphism checks](deletion.txt) and examples of failure outside the bound |
| [Determinant](height.py) | [504 rational evaluations](height.txt) before taking site invariants |
| [Comparison](compare.py) | [101 pairs](compare.txt) including 29 with direct plethysm, two further tie tests and the seven widths of Section 7 |
| [First order](first_order.py) | [Source dimensions](first_order.txt) using the square-zero quotient |
| [Residual operator](residual.py) | [Target dimensions](residual.txt) with and without the nonlinear terms |

The scripts use the integer [kernel reduction](../orthogonal-flags/rotation.py), [partitions](../binary-stability/orbits.py), [mixed coefficients](../mixed-center/mixed.py) and their cycle helpers. The [reading copy builder](reading_copy.py) uses TeX Live with newpx, Python with ReportLab and the [earlier template](../sparse-increments/reading_copy.py).
