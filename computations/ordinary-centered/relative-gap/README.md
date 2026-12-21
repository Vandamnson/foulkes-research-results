# A fixed relative gap for ordinary Foulkes multiplicities

[18-page paper](output/pdf/Ratio.pdf) · [Editable proof](Ratio.md) · [Self-review](REVIEW.md) · [Finite interval](Ratio.md#3-a-finite-interval-for-the-difference) · [One-box formula](Ratio.md#12-an-exact-difference-for-one-extra-box)

Research draft of 21 December 2026 developed with OpenAI Codex. Byline left blank for review. The proof and its earlier inputs await independent mathematical review. No formal verification or claim of priority is intended.

## Proposed result

[Theorem 1](Ratio.md#1-main-assertion-and-inputs) proposes the following in characteristic zero. For each fixed $\delta>0$ there exists $a_0(\delta)$ such that
$$
 a\ge a_0(\delta),\qquad b\ge (1+\delta)a
 \quad\Longrightarrow\quad
 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
 \qquad(\lambda\vdash ab).
$$
The height is unrestricted. If the proof holds, along any sequence of failures with $a\to\infty$ the ratio $b/a$ must tend to one.

The proof gives **no numerical value of $a_0(\delta)$**. Taking $\delta=1/a$ is unjustified. The general ordinary conjecture, including the consecutive-degree problem, remains open here. The paper makes no claim about injectivity of the canonical map.

## How the argument works

Use $\lambda=(ab-m-p,m,\nu)$, $h=\ell(\nu)$, $p=|\nu|$, $e=p-h$. The [linear degree draft](../linear-degree/README.md) restricts a sequence of failures at a fixed relative gap to $m\gtrsim a^2$ and $b-a<p=O(a)$. Two cases remain after passage to subsequences.

* **Sublinear excess $e=o(a)$.** [Sections 2 to 7](Ratio.md#2-removing-a-column) pair the two character contributions before extracting a coefficient. [Section 6](Ratio.md#6-the-prefactor-and-the-sum-over-lists) gives a backward expansion when a signed sum initially grows. At the transition the limiting factor is $1/4$.
* **Linear excess $e\gtrsim a$.** [Sections 8 to 11](Ratio.md#8-a-linear-number-of-boxes-outside-the-column) modify the [binary comparison](../binary-lift/README.md) and [capped growth](../capped-growth/README.md). They limit the scalar derivatives used in the lift, evaluate part of an exterior tensor on existing arguments and impose a lower degree of two in the last pair calculation.

## Finite results

[Proposition 4](Ratio.md#3-a-finite-interval-for-the-difference) states explicit hypotheses and a strictness criterion. For example at every $a\ge1080$, $b=a+360$ and $\nu=(3,2,1^{358})$, the difference vanishes for $3\le m\le a+63901$ and is positive for $a+63902\le m\le a+64036$. This example is also covered by the [earlier finite formula](../finite-edge/Gap.md). At a one percent gap, $a=36000$, [the calculation](percent.txt) gives a difference of one at $m=99902$ and $19509505579797798$ at $m=100036$.

[Proposition 5](Ratio.md#12-an-exact-difference-for-one-extra-box) gives a single factorial quotient for the difference at $\nu=(2,1^{h-1})$ for every $1\le h\le a-2$, $b>a$. For the injectivity claim in this family see Mingchang Liu's [Maps and rank defects in the Foulkes problem](https://hexagonmath.org/pdf/2612.05491v1#page=1). Computing the product does not establish its unimodality in general.

## Reproduction

Use Python 3.10 or newer with assertions enabled, from this folder in the full repository. The eight new checks use standard-library Python and neighboring sources. The following also repeats sixteen checks in the preceding three drafts.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for e in mixed_check edge percent reverse evaluation cutoff eliminate one \
         ../capped-growth/caps ../capped-growth/cohomology \
         ../capped-growth/growth ../capped-growth/pair ../capped-growth/finite \
         ../binary-lift/polarization ../binary-lift/evaluation \
         ../binary-lift/products ../binary-lift/column ../binary-lift/odd \
         ../binary-lift/edges ../linear-degree/derivatives \
         ../linear-degree/interval ../linear-degree/markers \
         ../linear-degree/merge ../linear-degree/single
do
    python3 -B "$e.py" | diff -u "$e.txt" -
done
~~~

The [reading copy](reading_copy.py) uses pdfLaTeX, ReportLab and the [shared header](../sparse-increments/reading_copy.py). Run the following separately to rebuild it. Other TeX installations can change the bytes.

~~~sh
python3 -B reading_copy.py
~~~

The [review record](REVIEW.md#computations) describes what each comparison checks. Exact examples do not verify the limiting arguments.
