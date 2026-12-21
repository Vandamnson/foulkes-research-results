# Linear and square-root ranges for ordinary Foulkes multiplicities

[Ten-page paper](output/pdf/Height.pdf) · [Source](Height.md) · [Adjacent comparison](Height.md#1-an-adjacent-comparison) · [General gap](Height.md#2-choosing-the-positions-that-may-move) · [Longer second rows](Height.md#5-allowing-a-longer-second-row) · [Review](REVIEW.md) · [Checksums](SHA256SUMS)

Research draft of 20 December 2026, developed with OpenAI Codex. The byline is blank for review. The results have had an internal check. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open in this work.

## The shortest result

Let $\lambda$ partition $a(a+1)$ with at most $a$ rows, padded by zeros. Suppose $\lambda_2\le a$. The draft proves the ordinary characteristic-zero inequality
$$
                 [s_\lambda]h_a[h_{a+1}]\le [s_\lambda]h_{a+1}[h_a]
$$
if for some $1\le l<a$ with $l-1\le a/2$ the bottom $l$ parts sum to more than $l(l+1)/2$. The [proof](Height.md#3-a-normalized-averaging-matrix) ends in Section 3. It uses a column separation and one estimate for a matrix of transfers. It is independent of the Taylor recursion.

For $a=16u^2$ a [family](Height.md#8-families-with-growing-multiplicity) has $3a/8-4u$ missing rows and source multiplicity at least $u+1$. For instance $a=256$ gives $\lambda=(23776,256,240^{174})$ and at least five copies on each side. The comparison holds for the full multiplicities.

## General gap

For $b=a+g$, $1\le g<a$, [Theorem 2](Height.md#2-choosing-the-positions-that-may-move) treats $\lambda_2\le a$ with a range of bottom sums. At $b=3a/2$ it covers a family with $\sqrt a/8$ missing rows, a quadratic number of boxes remaining below the first row after a specified cut, and source multiplicity at least $a/16+1$. The key [change of variables](Height.md#4-cancelling-the-linear-term) cancels the linear term of the receiver polynomial.

[Theorem 3](Height.md#5-allowing-a-longer-second-row) allows $\lambda_2>a$. It strengthens the [previous finite criterion](../transfer-jets/Jets.md#2-a-finite-test) at the same parameters. Two changes reduce the cost.

* The new matrix estimate needs $a\ge16L^2$ in this application.
* The [number of positions returned](Height.md#7-counting-the-positions-returned) on one recursive chain is at most $K-1$. The cost now uses $\min(K,L)(B+1)$ in place of $L+\binom{L+1}{2}B$.

The [examples](Height.md#8-families-with-growing-multiplicity) include one with $\sqrt a/16$ missing rows and $\lambda_2>a$. These results are subject to shape conditions. They concern the transfer followed by averaging, which differs from the canonical Foulkes--Howe map.

## Reproduction

Use Python 3.10 or later with assertions enabled. The five checks need only the standard library and the sibling [ordered derivative code](../several-free-slots/blocks.py). From this directory in Bash or Zsh run

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in selection matrix highest recursion bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

The [review](REVIEW.md) gives the dependencies and the exact scope of the checks. For the Taylor identities used in Sections 6 and 7 see also the [previous reproduction instructions](../transfer-jets/README.md#reproduction). Rebuild the PDF with `python3 -B reading_copy.py` using pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py). The PDF checksum can depend on the TeX installation.
