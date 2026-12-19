# A second large site in the ordinary Foulkes comparison

[Eight-page reading copy](output/pdf/Second-site.pdf) · [Proof](Comparison.md) · [Internal review](REVIEW.md)

19 December 2026. Research draft developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and Lean verification are pending. The unrestricted conjecture remains open in this work.

For $b\ge a\ge2$, $\lambda\vdash ab$, write $h=\ell(\lambda)$ and $(m,w,v)=(\lambda_2,\lambda_3,\lambda_4)$, with missing parts zero. Write $k=m+w-a-h$. The ordinary comparison asks for $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$ in characteristic zero.

## Two proposed results

* **No condition on the fourth row.** [Section 8](Comparison.md#8-one-extra-box-without-row-gaps) proves the comparison for $k\le1$. It uses an average over two equal-degree sites. Full height in the relevant term leaves at most two linear sites, ruling out a possible sign cancellation. The endpoint reductions use two earlier results listed below.
* **An excess growing with the degrees.** For $k>0$ with $w\le a$, assume $h-v\ge5k$ and $w-v\ge3k$. Then [Sections 1 to 6](Comparison.md#1-a-row-criterion) give the comparison if $w\le h$, $w+k\le a+1$, or $h-v\ge(k+1)^2+1$. The [finite test](Comparison.md#2-a-finite-test-for-the-two-bounds) also applies to some tuples that fail these inequalities.

For an example of the second result, take $a=40s$, $b=a+1$ and prescribe the rows below the first as $(52s+2,30s,(18s)^{40s-3})$. Then $k=2s+2$. The paper gives strict comparison with positive source for every $s\ge1$ by exhibiting a separate positive contribution. There are $720s^2+28s+2$ boxes below the first row. In the first example $a=40$ and the tail has 750 boxes.

## Method and dependencies

The [previous proof](../polarized-quotient/Comparison.md) compares the increase in multiplicity when both the site count and the site degree cap are raised. Its linear-site transfer leaves an explicit cost from two or more large degrees. Here an additional filtration by the largest remaining site degree isolates unused target multiplicities. A rule on pairs of horizontal strips assigns the second large degree to one of them. The [worked example](Comparison.md#51-an-example-with-positive-cost) shows the transfer with the cap still enforced.

Both results use the preceding paper, including its first and second cohomology estimates. Section 8 also uses the [comparison through tail size $3a$](../triple-degree/Comparison.md) and [Two missing factors, Theorem 2](../second-width/main.tex) for the case of a single short column. The main argument of Sections 1 to 7 does not need either of these additional inputs. These are research drafts with their own dependencies. No assertion concerning injectivity of the canonical map is needed.

## Reproduction

Use Python 3.10 or newer, with assertions enabled and the sibling folders in place. The tests use only the standard library. Run in this directory in Bash or Zsh.

~~~sh
set -e
set -o pipefail
for script in routes parameters capacities ordinary equal
do
    python3 -B "$script.py" | diff -u "$script.txt" -
done
shasum -a 256 -c SHA256SUMS
~~~

| Check | Purpose |
| --- | --- |
| [Paths](routes.py) · [record](routes.txt) | Test both horizontal removals, separation from existing contributions and exact recovery of input paths. |
| [Parameters](parameters.py) · [record](parameters.txt) | Check the pair counts, lifting inequalities and degree budgets of the strict family. The function `certificate(a,h,m,w,v)` checks the finite criterion for the indicated range, uniformly in $b$. |
| [Multiplicities](capacities.py) · [record](capacities.txt) | Check residual spaces by characters of the standard permutation representation and direct capped calculations. |
| [Full shapes](ordinary.py) · [record](ordinary.txt) | Evaluate both plethysms by a Weyl alternant at 15 full-height labels. |
| [Equal sites](equal.py) · [record](equal.txt) | Interpolate the symmetrized transfer, include a zero control, and check the mixed comparison on the new boundary. |

Run `python3 -B reading_copy.py` with ReportLab and TeX Live to rebuild the PDF. It uses the [shared typesetting header](../sparse-increments/reading_copy.py).
