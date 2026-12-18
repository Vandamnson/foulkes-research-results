# Ordinary Foulkes multiplicities

This repository collects Lean proofs and exact computations comparing the multiplicity of a partition $\lambda$ in $h_a[h_b]$ with its multiplicity in $h_b[h_a]$, for $a\le b$ in characteristic zero. **The unrestricted conjecture and the full fixed-rank asymptotic conjecture remain unresolved in this work.** The checked results cover specific families, including families at $b=a+1$.

## New research draft on several intermediate rows

The [17-page manuscript](computations/ordinary-centered/scalar-channel/output/pdf/Scalar-projection.pdf) proposes a comparison with no additional bound on the number of rows. For example, for each fixed integer $K\ge2$ it covers sequences with $\lambda_2=a+o(a)$ and $\lambda_{K+2}=o(a)$ for sufficiently large $a$, uniformly over $b\ge a$. The paper also gives explicit thresholds, a growing-row criterion and a strict family at height $a$. The unrestricted conjecture remains unresolved here.

See the [review record](computations/ordinary-centered/scalar-channel/REVIEW.md), [reproducible checks](computations/ordinary-centered/scalar-channel/README.md) and [earlier degree-cap results](computations/ordinary-centered/README.md). These are research drafts awaiting independent review, separate from the Lean theorems below.

## A theorem near the diagonal

Fix a rank $R\ge3$ and an integer $K\ge0$. There exist integers $A\ge600$ and $N$ such that the following holds for **every** $b\ge a\ge N$. Let $\lambda$ be a partition of $ab$ with at most $R$ parts. Write $r=\lambda_2$, $s=\lambda_3$, and $w=\sum_{i\ge4}\lambda_i$, taking missing parts to be zero. If

$$
A\max(0,r-a-1)\le a+1,\qquad w^3\le K(a+1)^2,
$$

then $[s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]$. The inequality is strict if also $b>a$, $r\ge a+1$ and $3s\ge a+1$. The constants can depend on $R$ and $K$. For example, this gives a **strict** comparison at $b=a+1$ for $\lambda=(ab-2(a+1),a+1,a+1)$ once $a$ is sufficiently large. [Lean statements and proofs](formal/CubicTail/CubicBand.lean)

A separate [three-row theorem](formal/BoundedGain/Bulk.lean) covers a different scale. For any fixed $c>0$, the inequality holds for all sufficiently large $a$, all $b\ge a$, and all three-row shapes with $\lambda_2\ge ca^2$ and $\lambda_3\ge ca$. In [every fixed rank](formal/LargeGap/Coincidence.lean), the sets of partitions occurring on the two sides eventually coincide. Comparing the multiplicities on that common support is the harder question.

## Finite computations and lifting drafts

The exhaustive calculations for **$(10,15)$ and $(10,16)$** found zero violations across 128,005,367 and 210,440,370 partitions with at most ten rows, respectively. The source multiplicity vanishes on longer partitions. The [computation guide](computations/README.md) links the code and independent checks. The [lifting notes](notes/README.md#where-the-lifting-idea-led) preserve proposed injections for restricted shapes, a conditional reduction for larger gaps, and a failed candidate map. Those arguments have a separate review status from the Lean theorems.

## Where to start

| Question | Entry point |
|---|---|
| What else was proved, and under what hypotheses? | [Theorem guide](docs/RESULTS.md) |
| How do I inspect the statements in Lean? | [ResearchResults.lean](ResearchResults.lean) and [build instructions](docs/VERIFY.md) |
| What is the complete formal record? | [Audited source tree](formal), [project inventory](formal/INVENTORY.html), [proof map](formal/NOTES.txt), [audit logs](formal/verification) |
| What did the exhaustive computations establish? | [Degree 150](computations/ordinary-1015/full/RESULTS.txt) and [degree 160](computations/ordinary-1016/RESULTS.txt) |
| Which other results depend on a written argument or a finite calculation? | [Computational and draft results](computations/README.md) |
| Where are the earlier papers, proof sketches and open directions? | [Research notes and dated archive](notes/README.md) |

The collection separates the audited December 8 Lean snapshot, reproducible computational evidence, and research drafts. No claim of priority is made.
