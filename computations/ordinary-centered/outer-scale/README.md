# A height-independent trace bound for ordinary Foulkes multiplicities

[Eleven-page paper](output/pdf/Outer-scale.pdf) · [Editable proof](Comparison.md) · [Internal review](REVIEW.md)

19 December 2026. Research draft developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and Lean verification are pending.

## Proposed comparison

Let $b\ge a\ge2$, $\lambda=(ab-d,\mu)$ and $d=|\mu|$. The draft gives a sufficient condition in characteristic zero,
$$
       \sum_j \mu_j^2\le10^{-60}a^3
          \quad\Longrightarrow\quad
       [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

The coefficient can be increased to $10^{-18}$ for sufficiently large $a$. In particular, the draft covers every family with $\sum_j\mu_j^2=o(a^3)$ eventually. For $\mu_1=O(a)$ this includes every $d=o(a^2)$, uniformly in the height and in $b-a$. The constants are small. For many shapes the [previous height test](../pair-trace/Comparison.md) gives better finite estimates.

The [main proposition](Comparison.md#1-from-the-height-to-the-outer-degree) uses the larger constant at finite $a$ when $\mu_1>a$ and $d\ge a\lceil(a\mu_1)^{1/3}\rceil$. It gives a factor of $201/200$ in the comparison of increments. The remaining range in the stated theorem uses [redistribution](../redistribution/Comparison.md). The final section gives a strict example with positive source and area proportional to $a^2$.

The ordinary conjecture remains open in this work. In particular, many shapes with long rows exceed the allowed sum of squares. The proof makes no claim about the canonical map.

## Argument

The [site count filtration](Comparison.md#2-separating-the-short-lists) keeps the entire piece with few occupied sites together until the linear brackets can be removed by translation. The [pair trace estimate](Comparison.md#3-the-two-bounds-from-pair-traces) then applies on the scale of $a$ to the other terms.

The new contribution to the target comes from [several degree-two sites](Comparison.md#4-independent-contributions-from-several-double-sites). A simultaneous evaluation on triples reduces to a product of disjoint antisymmetrizers. A positive sum proves independence in the quotient. The [selection of large positions](Comparison.md#6-most-of-the-rank-tests-succeed) and [reconstruction of the degrees](Comparison.md#7-recording-the-count-in-the-target) use this space to get a uniform surplus.

## Reproduction

Keep the sibling folders in place. Run with Python 3.10 or later, assertions enabled, in Bash or Zsh. The five tests use the standard library. The increments test imports the earlier [ordinary multiplicity recurrence](../scalar-channel/direct.py).

~~~sh
set -e
set -o pipefail
for script in bounds doubles ranks pieri increments
do
    python3 -B "$script.py" | diff -u "$script.txt" -
done
shasum -a 256 -c SHA256SUMS
~~~

| Program and record | Scope |
| --- | --- |
| [bounds.py](bounds.py) · [output](bounds.txt) | Integer margins, rounding and parameters of the strict example |
| [doubles.py](doubles.py) · [output](doubles.txt) | Formula (8) by exact polarization and the triple test by two expansions |
| [ranks.py](ranks.py) · [output](ranks.txt) | Both degree transformations, repeated entries, inverse lists and actual collisions |
| [pieri.py](pieri.py) · [output](pieri.txt) | Interlacing paths, multiplicity costs and discarded pair projections |
| [increments.py](increments.py) · [output](increments.txt) | Direct comparison of the sum in (7) with ordinary increments for small parameters |

The [reading copy script](reading_copy.py) requires TeX Live and ReportLab. It uses the preamble from [the sparse increments paper](../sparse-increments/reading_copy.py). Run <code>python3 -B reading_copy.py</code> to rebuild the PDF. Different TeX installations may produce different PDF hashes.
