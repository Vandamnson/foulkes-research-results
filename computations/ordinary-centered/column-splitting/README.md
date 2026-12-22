# A linear allowance for deviations in ordinary Foulkes multiplicities

[Eight-page paper](output/pdf/Splitting.pdf) · [Proof](Splitting.md) · [Internal review](REVIEW.md)

Byline-free research draft of 21 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. This continues [Alternating columns](../alternating-columns/README.md). The unrestricted ordinary conjecture remains open here.

## What the linear allowance measures

Let $b>a$ and $\lambda\vdash ab$ with at most $a$ rows. Pad by zeros through $b$ and fix a positive integer width $c$. Below the first two rows, let $D$ count the total number of boxes added to or removed from width $c$. Let $H$ count the rows changed. Thus
$$
         D=\sum_{i=3}^b|\lambda_i-c|,\qquad H=\#\{3\le i\le b:\lambda_i\ne c\}.
$$
The final $b-a$ zeros count. In particular $D\ge(b-a)c$.

[Theorem 1](Splitting.md#1-the-comparison) proposes a single absolute $\epsilon>0$ with the following consequence. For each fixed $0<\delta<1$, for all sufficiently large $a$ and every $b>a$,
$$
             D\le\epsilon a,\quad H\le a^{1-\delta}
                    \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
The full row condition in (2) also allows $H\le a\exp(-(\log a)^\delta)$ eventually. The second row and the width can vary. No numerical onset or value of $\epsilon$ is supplied. This improves the earlier allowance $\epsilon_\delta a/\log\log a$ in this regime.

[Theorem 2](Splitting.md#1-the-comparison) gives a quantitative ratio estimate with the second row specified. The main step is [a count across successive column splits](Splitting.md#6-counting-boxes-across-stages). A large alternating column either has small relative multiplicity or forces many boxes into columns that will be split at later stages.

## Reproduction

Run the following in this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -B reproduce.py
~~~

This verifies [the hashes](SHA256SUMS), runs three checks and compares their output byte for byte. Keep the shared modules [alternating](../alternating-columns/alternating.py), [grouping](../alternating-columns/grouping.py) and [characters](../sum-bound/characters.py) in their repository locations.

* [Subgroup bound](diagonal.py) compared 5,249 sign multiplicities with sums over common sets of letters. See [output](diagonal.txt).
* [Two successive splits](records.py) tested the same destination receiving multiple blocks. It checked 1,490 path identities, 616 endpoints and 275 character coefficients for two variables. See [output](records.txt).
* [Real weights](weights.py) checked 837 column deletions and 1,931 single-box steps by direct semistandard branching over the rationals. See [output](weights.txt).

For the optional PDF rebuild, run `python3 -B reading_copy.py` with pdfLaTeX, ReportLab and the [shared template](../sparse-increments/reading_copy.py). The recorded PDF hash is specific to the build environment.
