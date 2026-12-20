# Removing the last receiver constraint in the Foulkes comparison

[Ten-page paper](output/pdf/Descent.pdf) · [Proof](Descent.md) · [Comparison with the previous bound](Descent.md#9-comparing-the-two-bounds) · [Internal review](REVIEW.md) · [Checksums](SHA256SUMS)

Research draft of 20 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending. The unrestricted ordinary Foulkes conjecture remains open in this work.

## What improves

Let $b=a+g$ with $g>0$. For diagrams with $a-L$ rows and $L\ge2$ fixed, this method gives a region with quadratic residual area whenever $g/a$ tends to a number strictly between zero and $1/(L-1)$. The [previous method](../several-free-slots/Several.md) has upper endpoint $1/L$. Both require enough long columns.

For $L=2$, remove $t=g+12$ columns, assuming $\lambda_{a-2}\ge t$. The table gives the limiting sufficient upper bound on $\sum_{i=2}^a(\lambda_i-t)_+$, divided by $a^2$. The inequalities in the actual tests are strict. A dash means the earlier gap condition fails.

| Limit of $b/a$ | Earlier area coefficient | New area coefficient |
|---:|---:|---:|
| $11/10$ | $4/75$ | $1/48$ |
| $5/4$ | $1/48$ | $1/48$ |
| $5/3$ | — | $1/48$ |
| $19/10$ | — | $1/200$ |

[Section 9](Descent.md#9-comparing-the-two-bounds) gives infinite families in each direction. In each family one theorem works and the other fails for every choice of its auxiliary parameters. Both families have unbounded source multiplicity.

## Finite sufficient condition

Take $C=L(L+1)$, $B=2LC$, $t=g+2C$, $d=b-t$ and $I=a-t-C+1-L$. Suppose $a\ge208L$, $(L-1)g+B+L^2\le a$ and $\lambda_{a-L}\ge t$. Put $P_j=\sum_{i=2}^{j+1}(\lambda_i-t)_+$. The [theorem](Descent.md#1-the-bound) proposes the ordinary multiplicity comparison over $\mathbb C$ if both tests below hold, possibly at different indices,
$$
 \begin{aligned}
 P_k&< kI-\binom{k}{2}-L &&(1\le k\le\min(I,a-L)),\\
 P_h&< h(d+1)-B\binom{h+1}{2}-L^2
                   &&(1\le h\le\min(\lfloor d/B\rfloor,a-L)).
 \end{aligned}
$$

The paper permits other cuts. The map transfers one letter from each original argument into each new one before averaging. It tests ordinary Foulkes multiplicities.

## Why the gap changes

Some original arguments can exchange roles with the new ones under averaging. The proof [returns these arguments](Descent.md#6-returning-a-mark-to-the-ordinary-group) to the ordinary group one at a time. At the [last argument](Descent.md#7-the-final-marked-position) a differential identity saves one entire factor of the gap. A second proof uses an auxiliary variable and two transfers. The final common extraction takes only $B$ letters from each position, independent of the gap.

[Section 8](Descent.md#8-two-families-with-growing-multiplicity) includes $(a,b)=(432,720)$ with 430 rows and at least ten source copies. Another family has $a=48N^2$, $b=2a-12N$ and at least $N+1$ source copies for $N\ge6$. These multiplicity lower bounds come from explicit independent highest vectors.

## Reproduction

Keep the sibling directories in place. From this directory run the following in Bash or Zsh with Python 3.10 or later and assertions enabled. The six checks use the standard library and shared code for [polarization](../several-free-slots/splitting.py), [ordered transfers](../several-free-slots/blocks.py) and [exact ranks](../alternating-recovery/operators.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in sections last spectral dominance family comparison
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

The [review](REVIEW.md) describes each test and its limits. To rebuild the PDF, run `python3 -B reading_copy.py` with pdfLaTeX, the packages in the [shared header](../sparse-increments/reading_copy.py) and ReportLab installed. The PDF checksum identifies the distributed copy and may differ with other TeX installations.
