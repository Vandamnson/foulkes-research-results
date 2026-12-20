# Splitting the receivers in the Foulkes comparison

[Eleven-page paper](output/pdf/Split.pdf) · [Proof](Split.md) · [Examples](Split.md#8-examples-with-positive-source) · [Internal review](REVIEW.md) · [Checksums](SHA256SUMS)

Research draft of 20 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending. The unrestricted ordinary conjecture remains open here.

## The gap range

Let $b=a+g$. Fix $L\ge3$ and consider partitions of $ab$ with $a-L$ rows. Set $t=g+2L(L+1)$ and suppose $\lambda_{a-L}\ge t$. If $b/a$ has a fixed limit strictly between one and the new upper endpoint below, the [corollary](Split.md#1-a-comparison-of-multiplicities) gives a constant $c>0$ such that the ordinary multiplicity comparison holds eventually for
$$
                    \sum_{i=2}^a(\lambda_i-t)_+<c a^2 .
$$
The constant depends on $L$ and the limit. These endpoints compare only this criterion and the [previous one](../receiver-descent/Descent.md) for the indicated area bound.

| Missing rows | Previous upper endpoint for $b/a$ | New upper endpoint |
|---:|---:|---:|
| 3 | $3/2$ | $2$ |
| 4 | $4/3$ | $7/4$ |
| 5 | $5/4$ | $23/15$ |
| 6 | $6/5$ | $17/12$ |
| $L\ge3$ | $1+1/(L-1)$ | $1+\min(1,1/(L-2)+1/L)$ |

The [finite theorem](Split.md#1-a-comparison-of-multiplicities) also allows other cuts and checks two prefixes separately. It gives injectivity on a type for the map sending one letter from every old position to each of the $g$ new ones before averaging. The earlier criterion can have smaller degree requirements or better area constants.

## The argument

1. [Split the tests](Split.md#3-fixed-and-free-tests) into free forms and forms in one fixed direction. The fixed forms participate in the full average.
2. [Return marked positions](Split.md#5-returning-one-position) one at a time. Keeping $g-f$ tests fixed lowers the cost of a return from $g$ to $f$ up to a constant depending on $L$.
3. [Recover an interval](Split.md#6-recovering-an-interval-at-the-last-position) of degrees using one derivative and repeated projections. The extra factor in the derivative is necessary because the two groups of positions have unequal powers.
4. [Repeat the argument](Split.md#7-repeating-the-argument), increasing the free group up to $q$ in $n$ rounds. The two leading costs are $(L-2)q+\lceil q/n\rceil$ for the return steps and $L(g-q)$ for the last extraction. They are tested separately.

## Examples

At $(a,b)=(6912,11520)$ the partition $(47616384,16632,4632^{6907})$ has 6,909 rows. Its residual area is 12,000. The two thresholds are 2,568,508 and 12,230. The construction gives at least thirteen source copies.

The [families](Split.md#8-examples-with-positive-source) give unbounded source multiplicities for every fixed $L\ge3$, and also allow $L$ to grow. In the second family $L=3$, $b/a=2-1/N$ and the source contains at least $N+1$ copies. These lower bounds come from independent highest vectors. The comparisons still require restrictions on the diagrams.

## Reproduction

Keep the sibling directories in place. Run the following here in Bash or Zsh with Python 3.10 or later and assertions enabled. The six checks use the standard library and the shared code for [polynomial arithmetic](../several-free-slots/splitting.py), [ordered transfers](../several-free-slots/blocks.py) and [rational elimination](../alternating-recovery/operators.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in fixed last span dominance degrees family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

The [review](REVIEW.md) records the scope of each calculation. To rebuild the reading copy run `python3 -B reading_copy.py` with pdfLaTeX, the packages used in the [shared header](../sparse-increments/reading_copy.py) and ReportLab installed. The checksum is for the distributed PDF. A different TeX installation can change the bytes.
