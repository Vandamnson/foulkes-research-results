# Independent receivers in the Foulkes comparison

[Paper](output/pdf/Independent.pdf) · [Readable source](Independent.md) · [Internal review](REVIEW.md) · [Checksums](SHA256SUMS)

Research draft of 20 December 2026, developed with OpenAI Codex. The byline is blank for review. The argument concerns ordinary Foulkes multiplicities in characteristic zero. Independent review and formal verification are pending. The unrestricted conjecture remains open.

## A test for a partition

Let $b=a+g$, $g\ge1$ and $\lambda\vdash ab$ have at most $a$ rows. Pad by zeros. Choose an integer $t$ with
$$
        \max(5,g+2)\le t\le\min(a-3,\lambda_{a-1}).
$$
At $g=1$ one may also use $t=4$ with the same upper bound. Remove the first $t$ columns and count the boxes remaining below the first row. The [theorem](Independent.md#1-the-comparison) gives
$$
\sum_{i=2}^a(\lambda_i-t)_+
 < \min\left\{\binom{a-t-1}{2},\lfloor (b-t)^2/4\rfloor\right\}
 \quad\Longrightarrow\quad
 [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda .
$$
The proof proposes injectivity of a specified map on the entire type. The theorem includes stronger tests using only initial groups of rows. At $t=g+2$ and $g/a\to\alpha$ with $0<\alpha<1$, the area threshold divided by $a^2$ tends to $\min((1-\alpha)^2/2,1/4)$.

[Two families](Independent.md#7-a-family-with-growing-gap) have $a=12N$, $b=16N-2$ and at least $\lfloor N/2\rfloor+1$ independent source copies. One has $a-1$ rows. The other has $a$ rows and last part one. At $(a,b)=(24,30)$ the choice $t=8$ gives the following comparison.

| Shape | Residual area | Strict upper bound | Source copies at least |
|---|---:|---:|---:|
| $(448,64,12^{10},8^{11})$ | 96 | 105 | 2 |
| $(445,66,12^{10},8^{11},1)$ | 98 | 105 | 2 |

## Why the gap matters

The [earlier argument with columns](../switched-coefficients/Switched.md) detects families with two or more full columns. With one or zero full columns, averaging may move one marked original argument into a new position. A [polynomial that isolates the mark](Independent.md#4-a-polynomial-that-isolates-the-mark) vanishes on every unwanted product. We first specialize just one new argument and [keep the others free](Independent.md#5-one-fixed-receiver). Returning to all the arguments then gives [two extractions per slot](Independent.md#6-returning-to-all-receivers), independently of $g$. The [comparison of bounds](Independent.md#8-comparing-the-bounds) describes what this improves.

## Reproduction

Keep the sibling directories in place. Run the following in Bash or Zsh with Python 3.10 or later and assertions enabled. The four checks use the Python standard library.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in omissions identities ranks family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

See the [review](REVIEW.md) for the scope and dependencies of each check. To rebuild the PDF, run `python3 -B reading_copy.py` with pdfLaTeX, the packages in the [shared header](../sparse-increments/reading_copy.py) and ReportLab installed. The PDF checksum refers to the distributed copy. Other TeX installations can produce different bytes.
