# Rotation bounds for ordinary Foulkes multiplicities

[Seven-page paper](output/pdf/Orthogonal-flags.pdf) · [Proof](Comparison.md) · [Review record](REVIEW.md)

Research draft of 19 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

## Two operator descriptions

For a partition $\lambda$ of $nd$, the paper proposes formulas for $[s_\lambda]h_n[h_d]$ over the complex numbers. A nonzero coefficient requires at most $n$ rows. Pad shorter partitions to length $n$.

* For $d$ even, take $c=d+2$. [Theorem 2](Comparison.md#2-the-polynomial-space-at-the-identity) fixes a symmetric matrix of quadratic moments to the identity. On the resulting harmonic polynomials one imposes signs, bounds on rotation frequencies in adjacent planes, and a degree bound in the last letter. [Section 3](Comparison.md#3-extension-across-the-leading-minors) proves the extension criterion.
* For $d$ odd, take $c=d+1$. [Proposition 4](Comparison.md#7-odd-inner-degree-and-a-fixed-vector) fixes a vector instead. Each component of the polynomial obeys a power of a single raising operator. Equivalently the largest first part of a general linear constituent cannot exceed the first deficit from $c$.

Both descriptions use the [mixed character identity](../mixed-center/Mixed.md) and its [harmonic realization](../harmonic-products/Algebra.md). The ordinary comparison between the two plethysms remains open here.

## An exact cancellation in the adjacent odd case

Suppose $b=a+1$ is odd and $\lambda\vdash ab$ has at most $a$ rows. With $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$, let $A,B$ be the [two limits](../binary-stability/README.md) for fixed deviations among the first $a-1$ rows from $b+1$. Write $F_1$ for the first term of the [spin calculation](../binary-rows/README.md).

[Theorem 1](Comparison.md#1-a-single-rank-for-the-loss) constructs two subspaces of one finite representation. It gives
$$
   T=\dim(U\cap V),\quad B=\dim V,\quad
   F_1=\dim(\mathcal W/U),\quad F_1-(B-T)=\dim\bigl(\mathcal W/(U+V)\bigr).
$$
The map $V\to\mathcal W/U$ therefore has rank $B-T$. This yields $0\le B-T\le F_1$ at every width in this family. At $\lambda_a\le2$ the last quotient accounts for the combined contribution of the later rows and the finite site term. [Section 8](Comparison.md#8-what-cancels) expresses the remaining comparison as a rank inequality between the rotation and shear operators.

The obstruction in the previous paper has $\lambda=(11,6,3,0)$, $a=4$, $b=5$. Direct matrices give $\dim\mathcal W=202$, $\dim U=87$, $\dim V=68$, $\dim(U\cap V)=3$. The apparent loss of 115 becomes 65 on $V$. Thus the quotient in the formula has dimension 50. The source has dimension 2.

## Reproduction

Run in this directory with Python 3.10 or later, assertions enabled and the sibling directories in place. The scripts use standard-library integer arithmetic and the earlier [weight calculation](../binary-strings/strings.py), [orbits](../binary-stability/orbits.py), [mixed characters](../mixed-center/mixed.py) and their helpers.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in compare spin source rotation
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | Scope |
|---|---|
| [Even degrees](compare.py) | [87 direct plethysm checks and 95 adjacent comparisons](compare.txt) |
| [Two rotations](spin.py) | [1,764 tests on irreducible rotation spaces](spin.txt) |
| [Odd degrees](source.py) | [118 direct checks and 69 source comparisons](source.txt), plus four widths for fixed deviations |
| [The obstruction example](rotation.py) | [Two integer matrix reductions](rotation.txt) giving the ranks 115 and 65 |

The largest matrix run took about 40 seconds locally. The [PDF builder](reading_copy.py) uses TeX Live with newpx, Python with ReportLab and the [project template](../sparse-increments/reading_copy.py).
