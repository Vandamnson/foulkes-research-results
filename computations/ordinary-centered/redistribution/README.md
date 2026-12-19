# Redistributing degrees in the ordinary Foulkes comparison

[Eight-page manuscript](output/pdf/Redistribution.pdf) · [Editable proof](Comparison.md) · [Review record](REVIEW.md)

18 December 2026. Research draft developed with OpenAI Codex, with the byline left blank for review. Independent review and formal verification are pending. No priority claim is made.

## Proposed result

Let $b\ge a\ge2$, $\lambda\vdash ab$, $d=ab-\lambda_1$ and $\mu_i=\lambda_{i+1}$. In characteristic zero the proposed bound at every height is

$$
       d\le\left(\frac{a}{10^7\log a}\right)^2
       \qquad\Longrightarrow\qquad
       [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$

In particular, for each fixed $C$ this would cover **all** tails of size at most $Ca$ eventually, including at $b=a+1$. The constant is conservative. For small $a$ the [earlier bound through $3a$](../triple-degree/README.md) is much stronger. The unrestricted ordinary conjecture is open in this work.

The [more general test](Comparison.md#1-the-proposed-bound) takes $L=\lfloor\lfloor a/4096\rfloor/(128\log a)\rfloor$ and needs only

$$
                         \sum_i(2\mu_i-L)_+\le L^2/128.
$$

It ignores all rows of length at most $L/2$ in the tail. [Section 8.1](Comparison.md#81-strict-comparison-with-a-growing-number-of-long-rows) gives a family with $b=a+1$, height $1+a/2$, tail size of order $a^2/\log a$ and a strict inequality with positive source.

## How the argument works

The earlier [comparison by increments](../sparse-increments/Comparison.md) used a sharp drop between two successive rows to deal with long lists of occupied sites or large degrees. The list comparison here instead separates two cases.

* With few occupied sites, redistribute the largest degrees over many new sites of mutually distinct degrees.
* With many occupied sites, use existing sites of small degree. Position two equal largest degrees above the rest. After centering, the highest coefficient in one vector variable recovers the input and separates the different degree profiles.

The count in [Section 7](Comparison.md#7-summing-over-the-choices) includes every ordering and possible collision of outputs. The argument compares the full ordinary multiplicities. It does not require an injective canonical Foulkes–Howe map.

## Reproduction

Keep the sibling directories from this repository. From this directory use Python 3.10 or later with assertions enabled. The four checks use the standard library. Their scope and the earlier proof dependencies are listed in [REVIEW.md](REVIEW.md).

~~~sh
set -e
set -o pipefail
shasum -a 256 -c SHA256SUMS
for name in characters_check centered_pair transfers redistribution
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

For the earlier test suites used in this review, run the following commands from the same directory.

~~~sh
python3 -B ../sparse-increments/reproduce.py --jobs 2
python3 -B ../distributed-shear/reproduce.py
~~~

The PDF is included. To rebuild it, use ReportLab and TeX Live with the New PX fonts and run <code>python3 -B reading_copy.py</code>. The script reuses the TeX preamble from the earlier [reading copy script](../sparse-increments/reading_copy.py). Toolchain differences can change the PDF hash.
