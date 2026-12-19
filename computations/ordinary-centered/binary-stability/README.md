# Exact stabilization at adjacent odd widths

[Five-page paper](output/pdf/Binary-stability.pdf) · [Proof](Comparison.md) · [Internal review](REVIEW.md)

Research draft of 19 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification remain pending.

## Proposed result

Take $b$ odd, $a=b-1$, $\lambda\vdash ab$ with at most $a$ rows, padded to $a$ parts. Put $c=b+1$. Record the positive deficits and excesses of the first $a-1$ rows from width $c$ in decreasing lists $\sigma,\theta$. Let $w=|\sigma|+|\theta|$. The last row is forced to have length $2+|\sigma|-|\theta|$.

[Theorem 1](Comparison.md#1-the-comparison-and-the-correction) gives two explicit integers $A\le B$ depending only on $\sigma,\theta$. With $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$, the proposed equalities are
$$
 b\ge w+1\ \Longrightarrow\ S=A,\qquad
 b\ge w+1+\sigma_1+\theta_1\ \Longrightarrow\ T=B,
$$
where an empty partition has first part zero. [Proposition 3](Comparison.md#4-a-series-for-the-entire-correction) gives the exact correction $B-T$ for $w\le b$. At $b=2w-1$ the target loses one copy if both smaller partitions have at most one part and none otherwise. An extra monomial in the limiting space compensates for the loss, giving **the ordinary comparison for $b\ge2w-1$**.

In terms of boxes moved from $(b^a)$, this gives
$$
 M=\sum_i(\lambda_i-b)_+\le b+K,\qquad b\ge12K+23
 \qquad\Longrightarrow\qquad S\le T
$$
for $K\ge0$ integral. For an empty last row, $b\ge12K+13$ suffices. [Section 6](Comparison.md#6-returning-to-the-original-rectangle) uses the [earlier transfer comparison](../disjoint-transfer/Surplus.md) for a last row of length at least three.

The [earlier rectangle paper](../rectangle-window/README.md) treats both parities and more general gaps. Its odd-width bound at gap one requires $b\ge72K+566$ in the corresponding finite test. The new argument exploits the binary ground character to compute the multiplicities themselves in the stated stable range. The [last section](Comparison.md#7-why-the-universal-projection-costs-degree) also proves a necessary degree bound for the earlier universal projection. The full conjecture remains open here.

## Reproduction

Use Python 3.10 or later and keep the repository siblings in place. The checks need only the standard library.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in orbits correction boundary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Check | Scope |
|---|---|
| [Monomial orbits](orbits.py) | [163 mixed comparisons](orbits.txt), of which 28 also use direct plethysm |
| [Correction](correction.py) | [112 coefficient comparisons](correction.txt) at orders zero through eight |
| [Boundary](boundary.py) | [Balanced witnesses](boundary.txt), two limiting pairs, and three inconsistent moment systems below the necessary degree |

The scripts import [the mixed routines](../mixed-center/mixed.py) and their [cycle calculation](../rectangular-labels/cycle.py), and [the moment test](../rectangle-window/moments.py) with its [composition helper](../rectangle-window/restriction.py). The [PDF builder](reading_copy.py) uses TeX Live with newpx, Python with ReportLab and [the existing template](../sparse-increments/reading_copy.py).
