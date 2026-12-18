# Ordinary Foulkes multiplicities and degree caps

[Latest paper](scalar-channel/output/pdf/Scalar-projection.pdf) · [Proof and checks](scalar-channel/README.md) · [Review record](scalar-channel/REVIEW.md)

For $b\ge a$ in characteristic zero, the ordinary question asks whether every partition $\lambda$ of $ab$ satisfies

$$
[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

This collection studies the inequality through polynomials symmetric in several vector arguments, called sites. Centering the sites removes simultaneous translations. The degree limit at each site is the remaining constraint in the multiplicity formula.

**Status on 17 December 2026.** The main manuscript is a proposed partial result. Its proof received an internal review and new exact checks. The earlier drafts are included as a research archive with their recorded tests. Their arguments have different dependencies and have not all received a fresh line-by-line review. No independent mathematical certification or Lean verification is claimed for these papers. The unrestricted comparison remains open in this work. The drafts were developed with OpenAI Codex and have no assigned byline.

## Several intermediate rows

Write $G=2^{20}K^2$ for an integer $K\ge2$. The [new draft](scalar-channel/Scalar.md) proposes the comparison when

$$
a\ge (2G)^{100K},\qquad
\lambda_2\le (1+1/G)a,\qquad
\lambda_{K+2}\le a/(2G^{K-1}).
$$

The rows between the two specified parts can vary freely within the partition. For each fixed $K$ this includes $\lambda_2=a+o(a)$ and $\lambda_{K+2}=o(a)$ eventually. There is also a separate criterion with $k\le a^{0.001}$ and a drop between parts $k+1$ and $k+2$. See Section 1 for all the hypotheses. Section 10 treats strict comparisons at $b=a+1$, including diagrams of height $a$.

The proof retains the highest weight of a group of scalar letters, encodes a further exponent using an isometry and then projects onto a sum of irreducibles. The estimate holds on arbitrary linear combinations in the input space. The appendix gives a separate argument for $\lambda_3<a/8$ using leading monomials.

## Earlier results and supporting drafts

The parameters and notation change between papers. Each entry points to its own statement and assumptions.

| Topic | Entry point |
|---|---|
| A first centered construction and explicit estimates | [Two distinguished sites](two-anchors/README.md) and [reserving scalar sites](scalar-sites/README.md) |
| A third row approaching the outer degree | [Distributed shear](distributed-shear/README.md) |
| An unrestricted third row or fourth row with other row bounds | [Three distinguished sites](three-sites/README.md) and [skew columns](fourth-row/README.md) |
| A growing block of wide rows | [Complementary shapes](fixed-block/README.md) |
| Transition at a degree cap | [Proof guide](logarithmic-traces/README.md), [relative estimate](logarithmic-traces/Relative-window.md) and [limiting formula with a cubic correction](logarithmic-traces/Saddle.md) |
| Balanced weights and a growing number of leading rows | [Balanced flags](balanced-flags/README.md), [several leading rows](logarithmic-traces/Several.md) and [growing depth](logarithmic-traces/Growing.md) |
| Height, occupation and symmetry | [Growing height](growing-height/README.md), [polynomial height](polynomial-height/README.md) and [simultaneous symmetry](batch-symmetry/README.md) |
| Short tails and direct calculations | [Binary asymptotics](binary-asymptotics/README.md), [full length](root-contraction/README.md) and [a marked line](marked-line/README.md) |

Some of the reference directories contain only the material needed by the archived papers. The existing formal results in this repository are documented [separately](../../docs/RESULTS.md).

## Reproduction

From this directory, run the following command with Python 3.10 or newer and assertions enabled. The main paper and its five tests are self-contained.

~~~sh
python3 -B scalar-channel/reproduce.py
~~~

For a faster check, add the option --quick to skip the direct multiset calculation. The following separate commands repeat the earlier six-paper comparison series, the degree-cap calculations including numerical diagnostics, and the longer sequence of inherited tests.

~~~sh
python3 -B fourth-row/reproduce.py --previous
python3 -B logarithmic-traces/reproduce.py --numeric --inherited
python3 -B batch-symmetry/reproduce.py --inherited
~~~

The longer runs can take several minutes. The numerical diagnostics use NumPy and SciPy. The checks were run with Python 3.13.5. Individual subdirectories document extra tests, dependencies and program-specific options. A successful transcript comparison confirms the indicated finite calculations. It leaves the uniform mathematical arguments for review.
