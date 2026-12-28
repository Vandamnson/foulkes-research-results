# Two-column tails and binary collisions in all degrees

[Proof](Proof.md) · [Character formula](Proof.md#1-the-formula) · [Strictness](Proof.md#6-an-all-gap-comparison-with-one-row-missing) · [Internal review](REVIEW.md)

This draft proposes two finite results about ordinary plethysm in characteristic zero. Independent mathematical review is pending.

* For every $n,c\ge1$ and every tail $\nu$ of width at most two, we give a sum of genuine binary characters that recovers each multiplicity of $(A,B,\nu)$ in $h_n[h_c]$. The [marked-line formula](../marked-line/Marked-line.md) had the restriction $c\ge n-2$. We prove that every upper bound in the same collision filtration is attained without this restriction. [Lemma 2](Proof.md#3-grouping-by-the-number-of-clusters) sums the terms at a fixed number of distinct points.
* For $a\ge5$, $b>a$ and $\nu=(2,1^{a-4})$, the proposed proof shows that the ordinary difference in $h_b[h_a]-h_a[h_b]$ is strictly positive precisely at the legal second rows
$$
                         B\ge a+\binom{a-3}{2}.
$$
  It is zero below this range and one at its start. For instance, at $(a,b)=(10,17)$ the entire interval is $31\le B\le81$. The argument removes a character denominator using two consecutive exterior powers on the projective line.

These results do not establish positivity of the difference for all two-column tails. At larger widths the upper bound may be strict. The unrestricted conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled. In the repository run the following from this directory. The checks use the standard library and files in [common-roots](../common-roots/README.md), [root-contraction](../root-contraction/README.md) and [polarized-quotient](../polarized-quotient/README.md).

```
set -eo pipefail
for name in clusters series ceilings single
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Collision sums](clusters.txt) compare 4,560 binary characters, including 3,550 below the earlier degree cutoff. There are also 6,115 individual checks by direct Weyl alternation.
* [Centered sums](series.txt) test the recursion, both truncation rules and 11,960 instances of the binomial identity. One example gives dimension seven where premature truncation would give ten.
* [Dimension identities](ceilings.txt) expand both transverse variables separately for 620 pairs of parameters.
* [One missing row](single.txt) tests 837 pairs, including 147,200 positive coefficients. In 42 pairs the check also computes each orientation by two other methods. The output records a negative coefficient obtained by prematurely removing the transverse factor.

These are finite arithmetic checks. The argument for unbounded parameters is in the draft.
