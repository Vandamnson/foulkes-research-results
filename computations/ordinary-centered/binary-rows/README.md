# An alternating formula for all deficit rows

[Seven-page paper](output/pdf/Binary-rows.pdf) · [Proof](Comparison.md) · [Review record](REVIEW.md)

Research draft of 19 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

## Comparison near the rectangle

Let $b\ge3$ be odd, $a=b-1$, and $\lambda\vdash ab$. Write $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ over the complex numbers. If $M=\sum_i(\lambda_i-b)_+$ counts boxes moved from the rectangle, [Corollary 2](Comparison.md#1-the-ordinary-comparison) proposes
$$
                 M\le b+K,\quad b\ge 8K+18\quad\Longrightarrow\quad S\le T .
$$
Here $K\ge0$ is integral. At $\lambda_a=0$, $b\ge8K+10$ suffices. The [earlier estimate](../binary-correction/README.md) used $2b\ge21K+51$ in the general case.

Pad to $a$ rows, since longer partitions have zero source. Put $e=\lambda_a$, and let $\sigma,\theta$ list the deficits and excesses among the first $a-1$ rows from width $b+1$. Write $h=|\sigma|$, $w=|\sigma|+|\theta|$, $\ell=\ell(\sigma)$ and $L=2w-b-1$. At $e\le2$ either of the following conditions gives the proposed comparison.

* At $L<2(\ell-1)$ both multiplicities already equal their limits by a [row count](Comparison.md#2-the-height-bound).
* At $h\ge L+\sigma_2+6$ the [determinant construction](Comparison.md#5-lifting-the-quadratic-factors-together) absorbs the correction to the target limit. The [example](Comparison.md#6-an-unbounded-family) has positive source and allows the number of short rows and the loss to grow together.

The [disjoint transfer](../disjoint-transfer/Surplus.md) handles $e\ge3$. The unrestricted ordinary conjecture remains open here.

## An exact formula beyond the bound

For the same odd adjacent widths and $0\le e\le2$, the [site calculation](Comparison.md#3-the-number-of-sites) and [row formula](Comparison.md#4-deleting-successive-rows) apply without any bound on $w$. For the [limiting multiplicities](../binary-stability/README.md) $A,B$ they give
$$
           A-S=C_1,\qquad B-T=C_2+F_1-F_2+F_3-\cdots .
$$
Here $C_1,C_2$ account for the finite number of sites. Each $F_i$ counts certain spin copies for the [transfer action](../binary-strings/README.md). Even an appended zero part can contribute. For $\lambda=(11,6,3,0)$ and $b=5$, [Section 7](Comparison.md#7-why-separate-injections-cannot-suffice) gives $F_1=115>B=68$, while the full loss is $65$. This rules out a direct extension that tries to fit the entire first term into the stable target. The exact formula by itself gives no general inequality.

## Reproduction

Run in this directory using Python 3.10 or later with assertions enabled. The standard-library scripts use the adjacent [spin calculation](../binary-strings/strings.py), [signed series](../binary-stability/correction.py), [orbit calculation](../binary-stability/orbits.py), [mixed characters](../mixed-center/mixed.py) and their cycle helpers.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in rows sites blocks
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | Scope |
|---|---|
| [Row formula](rows.py) | [1,324 comparisons](rows.txt) with the signed product, plus five examples of the determinant bound |
| [Site terms](sites.py) | [16 mixed character checks](sites.txt), including nine direct plethysm calculations, and the obstruction of Section 7 |
| [Polynomial substitutions](blocks.py) | [706 symbolic tests](blocks.txt) of the shear derivatives and the leading terms, including 566 with several brackets |

The [PDF builder](reading_copy.py) uses TeX Live with newpx, Python with ReportLab and the [project template](../sparse-increments/reading_copy.py).
