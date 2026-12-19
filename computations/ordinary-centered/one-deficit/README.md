# The ordinary Foulkes comparison with one short row

[Eight-page paper](output/pdf/One-deficit.pdf) · [Editable proof](Comparison.md) · [Review record](REVIEW.md)

Research draft of 19 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

## Proposed comparison

Start with the rectangle of $a$ rows and width $b=a+1$. Move any number of boxes from the last row to the other rows, keeping a partition. The last row can disappear. For every such $\lambda$, [Theorem 1](Comparison.md#1-moving-boxes-out-of-the-last-row) proposes
$$
                 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
Equivalently the hypothesis for partitions of $ab$ of length at most $a$ is $\lambda_{a-1}\ge b$ for $a\ge2$. The number of rows receiving boxes can grow. This is a partial result for the ordinary multiplicities. The full conjecture remains open here.

## The projection behind the comparison

For even $b\ge10$, put $D=\ell_1\cdots\ell_b$ in the symmetric algebra on $U$, with $b/2\le\dim U\le b$ and general linear forms. [Theorem 2](Comparison.md#3-a-projection-for-a-product-of-linear-forms) asserts that
$$
 \operatorname{Sym}^m U\longrightarrow \mathbb S_{(b,m)}U,\qquad
      f\longmapsto\operatorname{pr}_{(b,m)}(D\otimes f)
$$
is injective through $m=b-1$. At $m=b$ the kernel is spanned by the $b$ powers $\ell_i^b$. [Section 6](Comparison.md#6-returning-to-centered-polynomials) proves that the loss after returning to symmetric polynomials on centered vectors is exactly one copy of a symmetric power. Adding one vector supplies exactly that copy. The [odd widths](Comparison.md#7-alternating-polynomials-and-small-widths) use a separate argument on alternating polynomials.

## Reproduction

Use Python 3.10 or later in this directory with the sibling directories in the repository. All three checks use the standard library. The endpoint script imports the [mixed coefficient code](../mixed-center/mixed.py) and the associated [cycle recursion](../rectangular-labels/cycle.py).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in coupling projection endpoints
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Script | Evidence |
|---|---|
| [Coupling](coupling.py) | [Record](coupling.txt) of the 29,662 induction bases at widths 10 through 16, with further checks at 8, 18 and 20 |
| [Projection](projection.py) | [Record](projection.txt) using a separate binary projector and direct determinant evaluations in the deformation |
| [Endpoints](endpoints.py) | [Record](endpoints.txt) for the five starting multiplicities at odd widths and 133 labels at widths 4 through 8 |

The optional [reading copy builder](reading_copy.py) uses Python with ReportLab, TeX Live with the newpx fonts and the [earlier manuscript template](../sparse-increments/reading_copy.py).
