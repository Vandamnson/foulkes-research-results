# A binary lift for ordinary Foulkes multiplicities

[21-page manuscript](output/pdf/Lift.pdf) · [Editable proof](Lift.md) · [Internal review](REVIEW.md) · [Exact example](Lift.md#14-a-finite-calculation-at-full-height)

Research draft developed with OpenAI Codex on 21 December 2026. Byline blank for review. The new proof and its earlier inputs await independent mathematical review. No priority claim or formal verification is intended.

## Proposed comparison

For all sufficiently large $a$ the proposed result is
$$
 \boxed{\quad b\ge 2a,\qquad \lambda_2\ge a^2/2
        \quad\Longrightarrow\quad
            [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].\quad}
$$

The partition can have any height. Write $\nu=(\lambda_3,\lambda_4,\ldots)$ and $e=|\nu|-\ell(\nu)$ for the number of boxes of the tail outside its first column. [Theorem 8](Lift.md#13-the-boundary-at-one-half) proposes that at $b\ge2a$ a failure must have $\lambda_2<(1/2-\kappa)a^2$ and $e>\kappa a$ for an absolute $\kappa>0$. The proof gives no numerical value of $\kappa$ or threshold for $a$. The unrestricted comparison at $b=2a$ remains open here.

The first restriction uses [Equal coordinates, Theorem 1](../thin-classes/Thin.md#1-the-comparison) and [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3). The argument does not require the earlier [linear degree bound](../linear-degree/README.md). The [direct comparison](Lift.md#1-a-comparison-at-ratio-two) at bounded ratio and linearly bounded tail size gives the main argument under an extra margin on the second row. [Theorem 7](Lift.md#11-beyond-the-finite-interval) treats $e=o(a)$ at **every second row** for $b\ge2a$, $|\nu|>b-a$ and $\ell(\nu)\le a-2$. [Proposition 6](Lift.md#10-a-finite-estimate-near-the-first-weight) gives an explicit sufficient inequality near the first weight.

## Method

The [shear lift](Lift.md#4-recovering-the-shear-coefficients) restores full highest weights from a binary representation at the same site degree. It uses $O(\sqrt a)$ extra sites, or a bounded number when every site has at most two letters from the tail. The [hook-content ratio](Lift.md#7-comparing-the-hook-lengths-in-the-two-orientations) compares the binary characters in the two orientations. When most of the occupied sites are accounted for by a single column, [redistributing their degrees](Lift.md#8-changing-the-degrees-when-one-column-dominates) or [removing the first column](Lift.md#9-a-tail-close-to-a-full-column) gives a different comparison. The binary first difference is retained even at equal top rows.

## An exact finite result

Take $a=100$, $b=200$ and $\lambda=(19896-m,m,7,1^{97})$. Two separate integer calculations agree for all 9,942 legal choices of $m$, including choices below $a^2/2$.

| Second row $m$ | Source and target multiplicities |
|---|---|
| $7$ through $4386$ | Both zero |
| $4387$ | Equal and positive |
| $4388$ through $9948$ | Target strictly larger, source positive |

The [mixed calculation](column.txt) gives the actual integers at equal top rows. The [odd-letter calculation](odd.txt) checks every entry in both orientations. These computations use no asymptotic threshold.

## Reproduction

Use Python 3.10 or newer with assertions enabled from this directory in the full repository. Keep the neighboring directories. The checks need only the standard library. The optional PDF build uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py).

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for entry in polarization evaluation products column odd edges \
             ../thin-classes/branching ../thin-classes/subsets \
             ../thin-classes/projection ../thin-classes/transfers \
             ../thin-classes/signed ../thin-classes/binary \
             ../mixed-center/mixed ../finite-edge/window
do
    python3 -B "$entry.py" | diff -u "$entry.txt" -
done
python3 -B reading_copy.py
~~~

| Program | Recorded scope |
|---|---|
| [Polarization](polarization.py) | [92 shear and permutation checks and 99 rows of explicit minors](polarization.txt) |
| [Binary evaluation](evaluation.py) | [521 full ranks among 588 requests](evaluation.txt) |
| [Product ratios](products.py) | [2,121 tableau checks and 1,848 ratios](products.txt) |
| [Full column calculation](column.py) | [130 direct Weyl checks and six full sets of upper rows](column.txt) |
| [Independent extraction](odd.py) | [20,822 multiplicities compared with the first algorithm](odd.txt) |
| [First weights](edges.py) | [Two-unit comparison, growth, finite errors and integer parameter tests](edges.txt) |

The [review](REVIEW.md) describes the limits of these checks and the parts of the proof that need particular attention.
