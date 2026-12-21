# Internal review

This is a self-review of a proposed argument. It has not received independent mathematical review or formal verification. The main claim is asymptotic. The calculations below do not constitute a proof of it.

## Dependencies

The comparison of ordered weights uses [Minors, equation (2)](../logarithmic-traces/Minors.md) on the original partition. Its hypotheses are checked at every intermediate rank. The trace estimate uses [the ordinary branching martingale and concentration](../balanced-flags/Chain.md), the [real flag integral](../balanced-flags/Flow.md), [relative concentration](../balanced-flags/Relative.md), and [the Fourier identity for a corner](../random-corners/Fourier.md). These are earlier draft arguments. The last two use, respectively, the unitary logarithmic Sobolev inequality and the orbital integral formula, with sources in the linked notes. The [preceding area test](../shifted-layers/Layers.md) and the [growing-depth test](../logarithmic-traces/Growing.md) are used for context only.

## Proof audit

1. **Which partition is used.** Clipping in [Section 1](Clipping.md#1-a-test-at-every-gap) defines a real statistic. Both multiplicities concern the original integral partition. The rank change in Section 2 uses the same cutoff $bH^{40}$ at both endpoints. The exact change in the numerator is $gM(1+M/(ab))$ and includes the linear pair sum. When this change is large, the original Weyl gain covers the full cost of projecting the target.
2. **Conditioning.** [Lemma 3](Clipping.md#3-coupling-the-two-restrictions) couples ordinary dimension laws using the commuting isotypic measurements, followed by reweighting on the actual child. Imposing balanced contents independently on both children would require a different argument. A strip may shrink to the empty strip. Normalized traces average over the actual balanced law when the deleted slots are fixed.
3. **Signs and constants.** The variance concentration uses both sides of the width bound. The exponential estimate for many upper extremes uses just the upper width, and the reversed negative list gives the lower estimate. The centering window is proportional to $\eta^2$ to retain a positive exponent after changing the center on every coordinate. In [Section 5](Clipping.md#5-transporting-a-clipped-diagram), $B_1$ is fixed to make failure sufficiently rare before increasing $B_0$. The cumulative error $O(B_1/B_0)$ is a small fixed constant. The many additions at the first step can lower the squared negative deviations only by the number of additions times the square of the smaller width. This is the reason for tracking signs.
4. **The last ordinary restriction.** The [resolvent proof](Clipping.md#7-a-corner-with-no-large-cluster) is needed for clusters as small as a tenth of the rank. Selecting a maximum determinant gives a lower bound on the imaginary part of the compressed resolvent. One must invert after compressing. The resulting Schur complement depends on the complementary Gaussian rows through a matrix differing from the diagonal by a low-rank correction. The union over the selected rows and integer centers comes after the fixed-choice calculation. The trace bound is dropped before using Gaussian independence.
5. **Fourier error.** In [Section 8](Clipping.md#8-returning-to-the-discrete-label) the Taylor order grows as $Hr^2$. Truncating at $r^2$ alone would leave an error too expensive on a ball of radius $b^3$. The characteristic-function comparison is integrated only after Gaussian smoothing. It gives no deterministic coupling of the two corner spectra.
6. **Few moved coordinates.** [The tree expansion](Clipping.md#9-integrating-a-character-by-trees) regularizes the eigenvalues by changing radii one cycle at a time. Distinct radii within one cycle would need separate justification. At most one entering edge per moved vertex is discarded, and fixed phases are integrated over the full torus. In [equation (20)](Clipping.md#10-few-moved-coordinates) an extreme row pays for possible collapse of the width of the complementary list. The powers in the final estimate give $8-0.8\cdot24+9=-2.2$ in the least favorable split. The remaining $O(kH)$ is absorbed since $k<H^2$ and $r$ is of order $H^4$.

## Computational evidence

| Program | Output | What it checks |
| --- | --- | --- |
| [Coupling](coupling.py) | [Log](coupling.txt) | Exact integer flows after clearing the two denominators for 1,463 horizontal strip transport problems. Also 441 martingale identities and 5,547 joint moment inequalities. |
| [Transport](transport.py) | [Log](transport.txt) | Directional index shifts, positive and negative square losses, mean correction and linear error on 22,311 pairs of labels, with 9,910 mixed directions. |
| [Corner](corner.py) | [Log](corner.txt) | 120 seeded numerical trials for the maximum determinant selection, inverse of the compressed resolvent, singular values and conditional covariance. Exact arithmetic on the exponents in (13) and (15). |
| [Trees](trees.py) | [Log](trees.txt) | 6,961 spanning trees in 16 graphs, followed by 2,760 exact dimension and separation checks. In 605 splits the width ratio exceeds eight. |
| [Traces](traces.py) | [Log](traces.txt) | Balanced dimensions from interlacing, character traces from cycle alphabets, and 2,015 checks of branching at a fixed slot among 2,932 trace values. Also 28 small ordinary comparisons. |
| [Shapes](shapes.py) | [Log](shapes.txt) | Exact clipping and rank identities for 19,123 lists, and compressed area bounds for the two examples at three powers of two. The constants in the theorem are unspecified, so the sample scales do not certify that its onset has been reached. |

See the [reproduction instructions](README.md#reproduce-the-checks).
