# An interval of power width

[Main proof](Interval.md#1-result) · [Two small diagrams](Small.md) · [Explicit exponents](Quantitative.md#1-a-quantitative-version) · [Examples](Interval.md#8-example-and-remaining-range) · [Internal review](REVIEW.md)

Research draft of 23 December 2026, developed with OpenAI Codex. Byline left blank for review. Independent mathematical review and formal verification are pending, including for the earlier arguments used here. No claim of priority is intended.

## Proposed result

Work in characteristic zero. Append zeros to a partition $\lambda\vdash ab$. For every fixed $k\ge3$ the draft proposes that, for all sufficiently large $a$ depending on $k$, uniformly over $b\ge a$,
$$
       \boxed{\quad \lambda_{k+1}\le a^{1/(10^{13}(k+1))}
           \quad\Longrightarrow\quad
                [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].\quad}
$$
The first $k$ rows are unrestricted. [Theorem 1](Interval.md#1-result) gives the existence of a positive power. [Theorem 2](Quantitative.md#1-a-quantitative-version) gives the displayed choice and a trade between the width and the allowed number of exceptional boxes. The exponent is very small and the starting value of $a$ is unknown. This concerns ordinary multiplicities. It supplies no general injectivity result for a specific map. The unrestricted ordinary Foulkes conjecture remains open in this work.

For example at $k=3$ the new sufficient condition eventually allows any fixed power of $\log a$ for the fourth row. Take $b=a+1$ and give half the lower rows length $\lfloor(\log a)^2\rfloor$ and the others length zero. The distance from every interval of width $O(\log a)$ is then of order $a(\log a)^2$. The [preceding logarithmic criterion](../growing-interval/Interval.md#1-result) misses these examples, even with its allowance for exceptional boxes. [Section 8](Interval.md#8-example-and-remaining-range) specifies the leading lengths and compares the criteria. Other results in the archive can overlap this range.

More generally, take an interval $[r,r+d]$ of integer lengths. Count the boxes needed to move the lengths in rows $k+1$ through $a$ into this interval, adding or deleting boxes. Write $C_k=10^{12}(k+1)$. The supplement permits at most $a^{1-\sigma}$ such changes under either of these conditions.

* For $(\log a)^{-1/4}\le\sigma\le1/10$ take $d\le a^{\sigma/C_k}$ and either $r=0$ or $b-a\le a^{1-\sigma}$.
* For $(\log a)^{-1/5}\le\sigma\le1/10$ take $d\le a^{\sigma/(3C_k^2)}$ with arbitrary $r$ and gap.

The earlier [fixed-width result](../leading-interval/Interval.md#1-statement) can allow more exceptions. The December 6 adjacent comparison for two full columns is a separate result, discussed in the [project history](../four-slot-transfer/README.md).

## How the argument changes

* The two small diagrams can have combined area larger than the smallest retained column height. [Transposing both diagrams](Small.md#1-separation-after-transposition) changes the troublesome reciprocal factors into elementary factors. The [mixed differences](Small.md#2-the-two-alphabet-estimate) keep interactions between the diagrams.
* There are exponentially many subsets of the retained columns. [Only the symmetric factors near poles](Interval.md#4-selecting-the-factors-to-expand), together with the empty subset at base zero, require character expansions. Keeping whole orbits within groups of close column prices preserves the character argument at ties.
* [The local integral](Interval.md#6-the-local-integral-and-its-sign) controls the determinant in growing dimension. The positive contribution constructed by [rounding selected counts](Interval.md#7-one-list-and-the-conclusion) then dominates the error. [The supplement](Quantitative.md) tracks the powers in these steps.

## Reproduction

Run in this directory in the full repository with Python 3.10 or newer and assertions enabled. Only the standard library is needed. The checks import [leading.py](../leading-interval/leading.py), [interval.py](../ternary-interval/interval.py), [columns.py](../ternary-pairs/columns.py), [exact.py](../ternary-deviations/exact.py), [full.py](../common-roots/full.py), [cluster.py](../common-roots/cluster.py), [operators_check.py](../mixed-deletions/operators_check.py) and [characters.py](../ternary-interval/characters.py). Keep the sibling directories in place.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in cut mirror boolean interaction selection curvature orbits exponents
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

| Check | Finite evidence |
| --- | --- |
| [Cutoff](cut.py) | [504 lists and 1,224 distance identities](cut.txt), including 162 lists with retained columns and discarded area above the cutoff. |
| [Two transpositions](mirror.py) | [576 evaluations of 137 ordinary coefficients](mirror.txt) against cycle traces. Dropping the contraction changes 86 answers. |
| [Mixed differences](boolean.py) | [Nine regular representation tests](boolean.txt) in products of two symmetric groups, including repeated centers and noncommuting restrictions. |
| [Coupled exponential](interaction.py) | [Twelve rational models](interaction.txt) of a mixed site term with both lists of roots. Checks one-box branching independently at the first two scales. |
| [Selection](selection.py) | [980 rational orbit counts](selection.txt) and compressed examples up to 512 columns. The rational test uses $1/3$ for the near-pole threshold. |
| [Curvature](curvature.py) | [63 exact positive matrix tests](curvature.txt), including 36 direct comparisons to subset sums. The test uses first powers of site weights in selected progressions. |
| [Block extraction](orbits.py) | [970 extractions and 81 highest lines](orbits.txt) with two groups of two columns. Omitting the roots between groups changes 20 answers. |
| [Exponents](exponents.py) | [33 arithmetic comparisons](exponents.txt) of the powers in the estimates over the indicated parameter range. |

The samples overlap. Decimal errors in the interaction test are for display. The checks cover particular identities, sample models and exponent arithmetic. They cannot certify the uniform bounds, determine the onset, or replace a proof review.
