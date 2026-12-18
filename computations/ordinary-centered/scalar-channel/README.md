# Ordinary Foulkes multiplicities with several intermediate rows

[Read the 17-page draft](output/pdf/Scalar-projection.pdf) · [Editable source](Scalar.md) · [Review record](REVIEW.md)

Revised 17 December 2026. Prepared with OpenAI Codex. The byline is blank for review. This is a proposed partial result in characteristic zero. Independent mathematical review and formal verification are pending. No claim of priority is made.

## What is being compared

For integers $b\ge a\ge2$ and a partition $\lambda$ of $ab$, let $S$ and $T$ be the multiplicities of $\lambda$ in $h_a[h_b]$ and $h_b[h_a]$, respectively. Missing parts are zero. The draft gives two sufficient conditions for $S\le T$.

* Fix an integer $K\ge2$, put $G=2^{20}K^2$ and assume $a\ge(2G)^{100K}$. It suffices that $\lambda_2\le(1+1/G)a$ and $\lambda_{K+2}\le a/(2G^{K-1})$. The intermediate rows $\lambda_3,\ldots,\lambda_{K+1}$ have no additional restrictions.
* For $a\ge 2^{4600}$, take an integer $2\le k\le a^{0.001}$ and put $G=2^{20}k^2$. Assume $\lambda_2\le(1+1/G)a$, $\lambda_3\ge a/8$, $\lambda_{k+1}\ge a^{0.99}$ and $\lambda_{k+2}\le4\lambda_{k+1}/G$.

For fixed $K$ the first statement applies eventually when $\lambda_2=a+o(a)$ and $\lambda_{K+2}=o(a)$. A family in Section 10 has height $a$, a positive source and a strictly larger target. The explicit thresholds are very large. The argument does not give a resolution for unrestricted partitions or an injectivity theorem for the canonical map.

## Reading the argument

Section 3 bounds the loss from capping the degree at each site by $Z$. Section 4 constructs elements of a restriction kernel of dimension $D$. Sections 5–9 transfer information on highest weights from the space counted by $Z$ and show $D\ge2^{kq} Z$ in the indicated range with a drop in row length, where $q=\lfloor a^{3/10}\rfloor$. Appendix A handles $\lambda_3<a/8$ separately.

The appendix includes the increment and lifting arguments used here. They draw on [Xuyang Peng, Asymptotic Foulkes’ conjecture in every fixed dimension, Section 2](https://hexagonmath.org/pdf/2612.01518v1#page=5). The earlier drafts in this series are not required to run these checks or follow the proof.

## Reproduction

Run this from the directory containing this file, with Python 3.10 or newer and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

This checks the SHA-256 manifest, runs five programs and compares their output byte for byte with the records. The checks use only the standard library. The direct high-dimensional multiset calculation takes most of the time. For the first four programs only, run with the option `--quick`.

| Record | Scope |
|---|---|
| [One-site and tensor calculations](isometry.txt) | 3,153 input labels, 49,709 output labels, 932,060 generator moves and 19 symmetric two-site states. The cross terms use exact rational square roots. |
| [Skew shapes and interlacing](sorting.txt) | 270,393 nonidentity permutations, 63 centered characters, 10,704 skew fillings, 85,748 horizontal strips and 8,000 insertions through rank 64. |
| [Bounds](bounds.txt) | 352 joint parameter checks, 561 first-drop pairs and seven small-third-row endpoint checks. Integer bounds also cover samples at the numerical thresholds. |
| [Appendix A](increments.txt) | 454 products of monomial symmetric functions and 180 direct finite checks of the increment bound. Both extra terms are nonzero together in 58 of the 180 cases. |
| [Ordinary coefficients](direct.txt) | Nine comparisons of both orientations. Centered quantities are computed separately by averaging Schur characters of the sum-zero representation. |

The PDF can be rebuilt with `python3 -B reading_copy.py` using ReportLab and TeX Live with the newpx fonts. This is optional. After intended changes to the files, `python3 -B package.py` refreshes the manifest and writes a self-contained review archive in the parent directory.
