# One extraction for ordinary Foulkes multiplicities

20 December 2026 · Research draft · Byline left blank for review

[Paper in PDF](output/pdf/Single.pdf) · [Source](Single.md) · [Internal review](REVIEW.md) · [Checksums](SHA256SUMS)

For $b=a+g$, let $L\ge2$, $a\ge16L^2$, $1\le g\le L^2$ and $g+2L(L+1)\le t\le a/4$. The [proposed theorem](Single.md#1-the-result) gives the characteristic-zero ordinary comparison on partitions with
$$
        \lambda_{a-L}\ge t,\qquad
         \sum_{i=2}^a(\lambda_i-t)_+\le\frac{a^2}{12L^2}.
$$
The [finite test](Single.md#2-a-finite-test) uses only a prefix of the diagram after the cut. The proof asserts injectivity of the displayed averaged transfer on these types. It makes no claim of injectivity for the canonical Foulkes--Howe map. The unrestricted comparison remains open.

## What the result adds

The [recovery lemma](Single.md#4-recovering-a-common-power) keeps all original receivers together. It gives a [single extraction](Single.md#5-one-extraction-on-every-position) of order $q\le g+L^2+L$ per variable on the remaining highest vector. All positions are eligible for the same prefix estimate, including those whose output labels were ambiguous.

* With $a=64L^3$, $L\ge17$, the [family in Section 6](Single.md#6-examples-beyond-the-preceding-finite-test) has $a-L$ rows, second row $a/4+aL$ and at least $a/8+1$ source copies. It is outside [Theorem 3 of the preceding paper](../square-root-height/Height.md#5-allowing-a-longer-second-row) for all choices of its parameters.
* The previous test retains advantages when $g$ is large. For $\lambda_2\le a$, [padding](Single.md#7-the-distinction-at-short-second-rows) already gives the ordinary comparison at all heights. Proving that a particular operator works is an additional question.

## Reproduce the checks

Run in this folder with Python 3.10 or later, assertions enabled. The tests use the standard library. Keep the sibling [extraction program](../transfer-jets/extraction.py) in place. The [review](REVIEW.md) describes the exact scope of each check.

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in cost recovery mixed common family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

To rebuild the paper, run the following with pdfLaTeX and the packages in the [shared preamble](../sparse-increments/reading_copy.py). The checksum refers to the distributed PDF. Timestamps may differ on rebuilding.

~~~sh
python3 -B reading_copy.py
~~~
