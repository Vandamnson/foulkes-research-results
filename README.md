# Ordinary Foulkes multiplicities

This repository collects Lean proofs and exact computations comparing the multiplicity of a partition $\lambda$ in $h_a[h_b]$ with its multiplicity in $h_b[h_a]$, for $a\le b$ in characteristic zero. **The unrestricted conjecture and the full fixed-rank asymptotic conjecture remain unresolved in this work.** The checked results cover specific families, including families at $b=a+1$.

## Research drafts on ordinary multiplicities

[Splitting the receivers in the Foulkes comparison](computations/ordinary-centered/split-receivers/output/pdf/Split.pdf) proposes a quadratic residual area bound for three missing rows at every fixed limiting ratio $1<b/a<2$, subject to the column condition. For fixed $L\ge3$ missing rows the upper endpoint for $b/a$ becomes $1+\min(1,1/(L-2)+1/L)$. The [examples](computations/ordinary-centered/split-receivers/Split.md#8-examples-with-positive-source) include a family with three missing rows, $b/a\to2$ from below and growing source multiplicity. See the [guide and checks](computations/ordinary-centered/split-receivers/README.md) and [internal review](computations/ordinary-centered/split-receivers/REVIEW.md).

[Removing the last receiver constraint in the Foulkes comparison](computations/ordinary-centered/receiver-descent/output/pdf/Descent.pdf) proposes an injectivity test for $L\ge2$ missing rows. For two missing rows it gives a quadratic residual area bound at every fixed limiting ratio $1<b/a<2$, subject to the column condition. For fixed $L$ the upper endpoint is $1+1/(L-1)$. The [comparison of the two bounds](computations/ordinary-centered/receiver-descent/Descent.md#9-comparing-the-two-bounds) gives infinite families in each direction. See the [guide and checks](computations/ordinary-centered/receiver-descent/README.md) and [internal review](computations/ordinary-centered/receiver-descent/REVIEW.md).

[Several missing rows in the Foulkes comparison](computations/ordinary-centered/several-free-slots/output/pdf/Several.pdf) gives a proposed injectivity test with any prescribed number $L$ of missing rows. For fixed $L$ it allows a quadratic number of boxes below row one after removing the specified columns when $(b-a)/a$ tends to a positive number below $1/L$. A family lets the gap, the number of missing rows and the source multiplicity all grow. The column and row restrictions remain essential to this argument. See the [bounds and checks](computations/ordinary-centered/several-free-slots/README.md) and [internal review](computations/ordinary-centered/several-free-slots/REVIEW.md).

[Independent receivers in the Foulkes comparison](computations/ordinary-centered/one-free-slot/output/pdf/Independent.pdf) proposes an injectivity test for diagrams with $a-1$ or $a$ rows. Keeping the new arguments independent reduces the number of repeated extractions to two regardless of the gap. Two families have $(b-a)/a\to1/3$ and unbounded source multiplicities. One has $a-1$ rows and the other has last part one. See the [bounds and checks](computations/ordinary-centered/one-free-slot/README.md) and [internal review](computations/ordinary-centered/one-free-slot/REVIEW.md).

[What survives averaging in the Foulkes comparison](computations/ordinary-centered/switched-coefficients/output/pdf/Switched.pdf) identifies the coefficients that can mix under averaging. For $b=a+g$, the draft gives an injectivity test at height $a$ covering two families with last part two, unbounded gap and growing multiplicities. At every height it bounds a possible obstruction by relations on part of the canonical square kernel. The unrestricted conjecture remains open. See the [paper and calculations](computations/ordinary-centered/switched-coefficients/README.md) and [internal review](computations/ordinary-centered/switched-coefficients/REVIEW.md).

[Matchings in the ordinary Foulkes comparison](computations/ordinary-centered/alternating-recovery/output/pdf/Matchings.pdf) proposes two finite tests at height $a$ for $b=a+g$ with $1\le g\le a/2$. At adjacent degrees the [companion paper](computations/ordinary-centered/alternating-recovery/output/pdf/Recovery.pdf) gives the comparison for $p<\lfloor a^2/4\rfloor+2a-2$ boxes below the first row. A separate row test reaches families with growing gaps, $p/(ab)\to1$ and unbounded source multiplicity. The unrestricted conjecture remains open. See the [proofs and checks](computations/ordinary-centered/alternating-recovery/README.md) and [internal review](computations/ordinary-centered/alternating-recovery/REVIEW.md).

[Interpolation and the missing letter in Foulkes transfer](computations/ordinary-centered/pointed-interpolation/output/pdf/Pointed.pdf) proposes a last-row restriction at every $b\ge a$ for partitions of height $a$. When the last row has length $l\ge a$, the kernel multiplicity is bounded by that of the single predecessor obtained by removing $a$ boxes from that row. For $l<a$ the estimate retains only strips removing at least $\lfloor l/2\rfloor$ boxes from it. An infinite family of obstructions to labeled interpolation disappears on averaging. The general ordinary comparison is open. See the [proof and checks](computations/ordinary-centered/pointed-interpolation/README.md) and [internal review](computations/ordinary-centered/pointed-interpolation/REVIEW.md).

[Two receivers in the Foulkes transfer](computations/ordinary-centered/marked-transfer/output/pdf/Binary.pdf) proposes that discarding the binary part of one extracted factor preserves injectivity on every successive order of vanishing on split forms for $2\le a\le b$. A type vanishing to order at least $r$ must have at least $b-a+3r$ boxes below row two. The paper also gives the exact ordinary multiplicity difference with two boxes below row two and raises the lower bound on independent square coefficients to $b-a+4$ for $b>a$. The general comparison is open. See the [proof and checks](computations/ordinary-centered/marked-transfer/README.md) and [internal review](computations/ordinary-centered/marked-transfer/REVIEW.md).

[One exchange for the Foulkes transfer](computations/ordinary-centered/gradient-lift/output/pdf/Gradient.pdf) proposes an exact test for the transfer image by exchanging two letters after a fixed sequence of inverse transfers. At every gap $d=b-a\ge1$ it puts both ordinary multiplicities on one domain. A nonzero tensor passing the letter test with coefficients in the canonical square kernel must use at least $d+3$ independent coefficients. Comparing the two ranks on every irreducible multiplicity space remains open. See the [proof and checks](computations/ordinary-centered/gradient-lift/README.md) and [internal review](computations/ordinary-centered/gradient-lift/REVIEW.md).

[Successive corrections at the Foulkes square](computations/ordinary-centered/successive-corrections/output/pdf/Successive.pdf) proposes a way to compare all later degrees by matching one summand at a time. An ordinary failure would force all allowed corrections on a nonzero remainder to be strictly upper triangular in a common basis on each multiplicity space. At gap one they would all vanish there. The existence of such a remainder is open. See the [proof and checks](computations/ordinary-centered/successive-corrections/README.md) and [internal review](computations/ordinary-centered/successive-corrections/REVIEW.md).

[A test at the square for all Foulkes degrees](computations/ordinary-centered/square-correction/output/pdf/Correction.pdf) proposes a necessary condition for an ordinary counterexample at any gap. A function on partitions at degree $a+1$ would have to restrict to the orthogonal projector onto one irreducible copy in the canonical kernel at the square. Excluding these projectors in general remains open. See the [argument and checks](computations/ordinary-centered/square-correction/README.md) and [internal review](computations/ordinary-centered/square-correction/REVIEW.md).

[Removing the tangent directions in Foulkes transfer](computations/ordinary-centered/tangent-transfer/output/pdf/Tangent.pdf) proposes canonical injectivity through $2b-a+3$ boxes below the first row at every height, with a second bound involving the third and later rows. The argument removes a fixed space of multipliers at each degree. It also gives an asymptotic inversion on a family of set partitions with a fixed number of pairs. The unrestricted conjecture remains open. See the [proof and checks](computations/ordinary-centered/tangent-transfer/README.md) and [internal review](computations/ordinary-centered/tangent-transfer/REVIEW.md).

[Linear relations from the Foulkes square](computations/ordinary-centered/cartan-relations/output/pdf/Presentation.pdf) proposes a presentation of every later slot degree from one multiplication. It reduces the ordinary question to comparing the images of two fixed spaces of linear relations after multiplication. The [companion paper](computations/ordinary-centered/cartan-relations/output/pdf/Cartan.pdf) gives bounds for missing generators and an interpolation argument excluding low ranks in later degrees. The image comparison remains open. See the [proofs and checks](computations/ordinary-centered/cartan-relations/README.md) and [internal review](computations/ordinary-centered/cartan-relations/REVIEW.md).

[Relations between successive Foulkes transfers](computations/ordinary-centered/strip-relations/Strips.md) gives a matching argument for overlapping relations and a separate geometric test for all degrees at once. Every hyperplane of the multiplier space still generates the next degree of the cokernel from the square onward. Whether one isomorphism at the square respects the required relations remains open. See the [paper](computations/ordinary-centered/strip-relations/output/pdf/Strips.pdf), [checks](computations/ordinary-centered/strip-relations/README.md) and [internal review](computations/ordinary-centered/strip-relations/REVIEW.md).

[A filtration for averaged Foulkes transfers](computations/ordinary-centered/averaged-pairs/Averaging.md) gives a simultaneous rank bound at arbitrary degrees and heights. A single parameter separates the contributions of intermediate partitions and recovers a known loss under averaging. The [paper](computations/ordinary-centered/averaged-pairs/output/pdf/Averaging.pdf), [checks](computations/ordinary-centered/averaged-pairs/README.md) and [internal review](computations/ordinary-centered/averaged-pairs/REVIEW.md) identify the remaining rank comparison. The unrestricted ordinary conjecture remains open.

[Harmonic numbers in the Foulkes transfer](computations/ordinary-centered/pair-equations/Pairs.md) gives a local formula for recovering an extra letter at each marked receiver for all gaps. The same pair operator repairs a known loss under averaging for $b=ha+1$ and $a\ge3$. The [paper](computations/ordinary-centered/pair-equations/output/pdf/Pairs.pdf), [checks](computations/ordinary-centered/pair-equations/README.md) and [internal review](computations/ordinary-centered/pair-equations/REVIEW.md) describe the rank gain and the remaining issue of full injectivity.

[Separating one letter](computations/ordinary-centered/transfer-signature/Signature.md) gives two criteria for injectivity of the operator in the adjacent last-part-one comparison. One allows a general space of forms of asymptotic density one third in the relevant dimension. The other uses a common factor and an exact signature calculation. The [paper](computations/ordinary-centered/transfer-signature/output/pdf/Signature.pdf), [checks](computations/ordinary-centered/transfer-signature/README.md) and [review](computations/ordinary-centered/transfer-signature/REVIEW.md) explain why arbitrary sums remain open.

The [reverse-transfer draft](computations/ordinary-centered/exterior-transfer/Exterior.md) tests the ordinary comparison at adjacent degrees with last part one. For $a\ge4$ in the required dimension, a nonzero relation killed by this transfer must involve at least $a+3$ independent forms of degree $a-1$. Larger supports remain open. See the [paper](computations/ordinary-centered/exterior-transfer/output/pdf/Exterior.pdf), [guide](computations/ordinary-centered/exterior-transfer/README.md) and [review](computations/ordinary-centered/exterior-transfer/REVIEW.md).

The [centered-frame draft](computations/ordinary-centered/centered-jets/Jets.md) describes both sides by orders of vanishing in one ring. Averaging preserves the source but its image is disjoint from the target when $b\ge a+2$. An equivariant injection in the specified differential model requires order at least $a(b-a)/10$. See the [paper](computations/ordinary-centered/centered-jets/output/pdf/Jets.pdf), [guide](computations/ordinary-centered/centered-jets/README.md) and [review](computations/ordinary-centered/centered-jets/REVIEW.md).

The [common-refinement draft](computations/ordinary-centered/common-refinements/Refinements.md) gives two injections for all degrees. For $a\ge3$ and $b=ha+1$, the leading transfer loses an irreducible copy, and the next coefficient recovers it outside the old image. This gives a generic rank increase. Full rank remains open. See the [paper](computations/ordinary-centered/common-refinements/output/pdf/Refinements.pdf), [guide](computations/ordinary-centered/common-refinements/README.md) and [review](computations/ordinary-centered/common-refinements/REVIEW.md).

The [permutation transfer](computations/ordinary-centered/forest-transfer/Transfer.md) proposes a single family of equivariant maps for all degrees. The [five-page note](computations/ordinary-centered/forest-transfer/output/pdf/Transfer.pdf) proves injectivity before extracting equal degrees and explains a failure of transfers supported on forests. Full rank after extraction for unequal degrees remains open. See the [guide](computations/ordinary-centered/forest-transfer/README.md) and [internal review](computations/ordinary-centered/forest-transfer/REVIEW.md).

The [paired-column draft](computations/ordinary-centered/paired-columns/Comparison.md) proposes the ordinary comparison for all sufficiently large $b$, uniformly in $a\le b$, when $\lambda_1\le b+2$. The [18-page paper](computations/ordinary-centered/paired-columns/output/pdf/Paired-columns.pdf) also proposes a polynomial degree bound for evaluation of covariants and a separate multiplicity gain at fixed gap. The [guide](computations/ordinary-centered/paired-columns/README.md) and [internal review](computations/ordinary-centered/paired-columns/REVIEW.md) list the hypotheses, earlier draft dependencies and checks.

The [fixed-gap draft](computations/ordinary-centered/fixed-gaps/Comparison.md) proposes an exponential multiplicity comparison at each fixed gap when most of the deviation from a nearby even width lies in a fixed number of rows. The [19-page paper](computations/ordinary-centered/fixed-gaps/output/pdf/Fixed-gaps.pdf) constructs positive sources with any fixed number of missing rows and additional even deficits of small total size. It also gives finite determinant and polarization arguments. See the [guide](computations/ordinary-centered/fixed-gaps/README.md) for the precise hypotheses and the [internal review](computations/ordinary-centered/fixed-gaps/REVIEW.md) for the scope of the checks.

The [growth draft](computations/ordinary-centered/commuting-raises/Comparison.md) proposes an exponential multiplicity comparison for even $a$ and gaps one through three. With reference width $a+2$ and total excess $v\ge10^{48}$, the residual mass outside the first three deficits and first excess must be at most $10^{-8}v$. The [nine-page paper](computations/ordinary-centered/commuting-raises/output/pdf/Commuting-raises.pdf) also compares width increments for gaps one and two and gives a positive example with linearly many exceptional rows. See the [guide](computations/ordinary-centered/commuting-raises/README.md) for the full hypotheses and the [internal review](computations/ordinary-centered/commuting-raises/REVIEW.md) for the checks.

The [lifting draft](computations/ordinary-centered/rank-one-ground/Comparison.md) gives a condition under which equal smallest rows allow variables to be set to zero with unique lifting of every solution. Its [eight-page paper](computations/ordinary-centered/rank-one-ground/output/pdf/Rank-one-ground.pdf) also computes the gains at adjacent odd widths by two kernels and identifies the corrections at the initial width. The [guide](computations/ordinary-centered/rank-one-ground/README.md) and [review](computations/ordinary-centered/rank-one-ground/REVIEW.md) describe the remaining inequality and the exact checks.

The [rotation and shear draft](computations/ordinary-centered/orthogonal-flags/Comparison.md) gives operator descriptions of individual plethysm coefficients for both parities of the inner degree. At odd $b=a+1$, its [seven-page paper](computations/ordinary-centered/orthogonal-flags/output/pdf/Orthogonal-flags.pdf) expresses the target loss as one rank and the cancellation in the previous formula as a quotient dimension. For $(11,6,3,0)$ that quotient explains the drop from 115 to 65. The [guide](computations/ordinary-centered/orthogonal-flags/README.md) and [internal review](computations/ordinary-centered/orthogonal-flags/REVIEW.md) give the remaining inequality and exact checks.

The [alternating formula draft](computations/ordinary-centered/binary-rows/Comparison.md) proposes the ordinary comparison at odd $b=a+1$ for at most $b+K$ boxes moved from $(b^a)$ when $b\ge8K+18$. Its [seven-page paper](computations/ordinary-centered/binary-rows/output/pdf/Binary-rows.pdf) also computes the two differences from the limiting multiplicities at all these odd adjacent widths with $\lambda_a\le2$, without restricting the number of moved boxes. It exhibits an obstruction to lifting the first term on its own. The [guide](computations/ordinary-centered/binary-rows/README.md) and [internal review](computations/ordinary-centered/binary-rows/REVIEW.md) give the bounds and tests.

The [transfer action draft](computations/ordinary-centered/binary-strings/Comparison.md) gives a new $\mathfrak{sl}_2$ action on the finite correction at odd $b=a+1$. For $e=\lambda_a\le2$, $w=\sum_{i<a}|\lambda_i-(b+1)|$ and $\sigma_1=\max(0,b+1-\lambda_{a-1})$, it proposes the comparison for $b\ge2w+4-\sigma_1$. The [six-page paper](computations/ordinary-centered/binary-strings/output/pdf/Binary-strings.pdf) uses interpolation on products of chains to recover the high spins from a small part of their central weight spaces. See the [guide](computations/ordinary-centered/binary-strings/README.md) and [internal review](computations/ordinary-centered/binary-strings/REVIEW.md) for the hypotheses and checks.

The [finite correction draft](computations/ordinary-centered/binary-correction/Comparison.md) proposes a comparison at odd $b=a+1$ for $e=\lambda_a\le2$ when $4b\ge7w+16+e$, where $w=\sum_{i<a}|\lambda_i-(b+1)|$. It converts the correction into a dimension and injects that space into the extra stable target copies. The [six-page paper](computations/ordinary-centered/binary-correction/output/pdf/Binary-correction.pdf) includes a positive-source family where the loss at finite width grows without bound. The [guide](computations/ordinary-centered/binary-correction/README.md) and [internal review](computations/ordinary-centered/binary-correction/REVIEW.md) give the hypotheses and checks.

The [adjacent odd-width draft](computations/ordinary-centered/binary-stability/Comparison.md) proposes exact limiting multiplicities and a series measuring the loss at finite width. For $b=a+1$ odd, write $w=\sum_{i<a}|\lambda_i-(b+1)|$. The [five-page paper](computations/ordinary-centered/binary-stability/output/pdf/Binary-stability.pdf) gives the comparison when $b\ge2w-1$, including a boundary where one target copy can disappear. It also gives a comparison for $M\le b+K$ boxes moved from $(b^a)$ whenever $b\ge12K+23$. See the [guide](computations/ordinary-centered/binary-stability/README.md) and [review record](computations/ordinary-centered/binary-stability/REVIEW.md) for the hypotheses and checks.

The [rectangle draft](computations/ordinary-centered/rectangle-window/Comparison.md) measures how many boxes $M$ are moved from $(b^a)$. It proposes the ordinary comparison for $M\le b+\sqrt b/(2\cdot10^6)$, uniformly in $a\le b$ for sufficiently large $b$. For odd $b$ at fixed gap it allows a positive fraction of a second row to move. The [twelve-page paper](computations/ordinary-centered/rectangle-window/output/pdf/Rectangle-window.pdf) gives finite criteria, an exact projection using products of forms, and two families with positive source multiplicity. The [guide](computations/ordinary-centered/rectangle-window/README.md) and [internal review](computations/ordinary-centered/rectangle-window/REVIEW.md) detail the dependencies and five checks. The uniform onset is implicit.

The [exterior-power draft](computations/ordinary-centered/exterior-rectangle/Comparison.md) proposes a comparison for each fixed $q\ge1$ and $j\ge2$ when $b=a+q$, $c=b+j-1$ is odd, $\lambda_{a-j}\ge c$ and $a$ is sufficiently large. Any number of the long rows can exceed $c$. Transposing one alphabet allows polynomial multiplication within a kernel of contraction operators. A count on partial flags gives a polynomial gain in multiplicity when the number of rows of length at least $c+2$ is sufficiently large. The [ten-page paper](computations/ordinary-centered/exterior-rectangle/output/pdf/Exterior-rectangle.pdf), [guide](computations/ordinary-centered/exterior-rectangle/README.md) and [internal review](computations/ordinary-centered/exterior-rectangle/REVIEW.md) explain the parity restriction, earlier dependencies and checks. The onset is implicit.

The [one-short-row draft](computations/ordinary-centered/one-deficit/Comparison.md) proposes the ordinary comparison for every $b=a+1$, $a\ge2$ and $\lambda_{a-1}\ge b$. Any number of boxes may move from the last row of the rectangle to the rows above it, including the entire last row. At even widths at least ten a projection loses exactly the extra symmetric power gained by adding a vector. Odd widths use a separate multiplication argument. The [eight-page paper](computations/ordinary-centered/one-deficit/output/pdf/One-deficit.pdf), [guide](computations/ordinary-centered/one-deficit/README.md) and [internal review](computations/ordinary-centered/one-deficit/REVIEW.md) give the proof and finite checks.

The [Veronese transfer paper](computations/ordinary-centered/veronese-transfer/Comparison.md) proposes a sharp injectivity criterion for inserting an arbitrary number of symmetric sites of degree $t$ from one donor. At $t=1$ the operator is the usual two-position lowering operator. A calculation on projective space gives the kernel and image for whole matrices of transfers in a specified range. For selected terms with consecutive site counts, the paper calculates the exact overlap for one transfer and gives another that separates the inputs under additional hypotheses. The [eight-page paper](computations/ordinary-centered/veronese-transfer/output/pdf/Veronese-transfer.pdf), [guide](computations/ordinary-centered/veronese-transfer/README.md) and [review record](computations/ordinary-centered/veronese-transfer/REVIEW.md) explain what remains for the full inequality.

The [height-independent trace draft](computations/ordinary-centered/outer-scale/Comparison.md) proposes the ordinary comparison for every height and every $b\ge a\ge2$ when

$$
             \sum_{j\ge2}\lambda_j^2\le 10^{-60}a^3 .
$$

For sufficiently large $a$ the constant can be increased to $10^{-18}$. This covers every family with $\lambda_2=O(a)$ and $ab-\lambda_1=o(a^2)$ eventually. The [eleven-page paper](computations/ordinary-centered/outer-scale/output/pdf/Outer-scale.pdf), [guide](computations/ordinary-centered/outer-scale/README.md) and [review](computations/ordinary-centered/outer-scale/REVIEW.md) include a finite criterion with the larger constant, a simultaneous test for several degree-two sites and five exact checks. Independent review and formal verification are pending.

A [companion note](computations/ordinary-centered/linear-limit/README.md) shows why the same pair transfer cannot work in general if all low-degree sites must stay linear. The obstruction concerns the restricted target, and occurs even in a family where the ordinary comparison holds.

The [nonlinear-site follow-up](computations/ordinary-centered/nonlinear-sites/README.md) overcomes that obstruction for the specified inputs using the fewest nonlinear low sites permitted by the cap. The [paper](computations/ordinary-centered/nonlinear-sites/output/pdf/Nonlinear-sites.pdf) gives a further reduction for small quadratic tail area under an additional third-row hypothesis. Bounding the remaining contribution is open in this work.

The [pair trace paper](computations/ordinary-centered/pair-trace/Comparison.md) proposes the ordinary inequality for every $b\ge a\ge2$ under either of the following bounds, with $h=\ell(\lambda)$ and $\mu=(\lambda_2,\lambda_3,\ldots)$.

$$
         100\sum_j\mu_j^2\le h^3
          \qquad\text{or}\qquad
         256\sum_j\mu_j(\mu_j-h/8)_+\le h^3 .
$$

The proof controls overlapping contributions by a sum of traces and treats intermediate transfers together. The [seven-page paper](computations/ordinary-centered/pair-trace/output/pdf/Pair-trace.pdf), [guide](computations/ordinary-centered/pair-trace/README.md) and [internal review](computations/ordinary-centered/pair-trace/REVIEW.md) give a stronger criterion, a strict family with both $a-h$ and $b-a$ growing linearly, and five exact checks. Independent review and formal verification are pending.

The [degree shift draft](computations/ordinary-centered/degree-shift/Comparison.md) proposes a bound for $b>a\ge2$, $h=\ell(\lambda)\le a$ and $d=ab-\lambda_1$. With $Z=\max\{a-h+1,\min(b,\lambda_2)-a\}$, it gives

$$
           16Zd\le h^2\quad\Longrightarrow\quad
                   [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

At $b=a+1$ and $h=a$ this covers every shape with $d\le a^2/16$. The proof shifts equal site degrees together, allowing linearly many sites to attain the cap in a strict family. The [seven-page paper](computations/ordinary-centered/degree-shift/output/pdf/Degree-shift.pdf), [guide](computations/ordinary-centered/degree-shift/README.md) and [internal review](computations/ordinary-centered/degree-shift/REVIEW.md) give the construction and checks. Independent review and formal verification are pending.

The [second-site draft](computations/ordinary-centered/second-site/Comparison.md) proposes a comparison without row-gap assumptions for $b\ge a\ge2$ when

$$
                  \lambda_2+\lambda_3\le a+\ell(\lambda)+1.
$$

A separate argument in the same draft allows a growing excess above $a+\ell(\lambda)$ when there is a gap between the third and fourth rows. It includes a strict family with positive source at $a=40s$, $b=a+1$ and excess $2s+2$. The [eight-page paper](computations/ordinary-centered/second-site/output/pdf/Second-site.pdf), [guide](computations/ordinary-centered/second-site/README.md) and [internal review](computations/ordinary-centered/second-site/REVIEW.md) give the hypotheses, the two constructions and exact checks. Independent review and formal verification are pending.

The [earlier draft on adding sites](computations/ordinary-centered/polarized-quotient/Comparison.md) proposes the ordinary comparison for $b\ge a\ge2$ under the finite condition

$$
                        \lambda_2+\lambda_3\le a+\ell(\lambda).
$$

The proof compares increases in the site count and the degree cap together. It gives strict comparison with positive source at $b=a+1$ for every odd $a\ge5$ and $\lambda=(3a-3,a+1,(a-1)^{a-2})$. The [six-page reading copy](computations/ordinary-centered/polarized-quotient/output/pdf/Adding-sites.pdf), [guide](computations/ordinary-centered/polarized-quotient/README.md) and [internal review](computations/ordinary-centered/polarized-quotient/REVIEW.md) include the remaining obstruction and reproducible checks. Independent review and formal verification are pending.

The [redistribution argument](computations/ordinary-centered/redistribution/Comparison.md) proposes the ordinary inequality at every height for $b\ge a\ge2$ when

$$
            ab-\lambda_1\le \left(\frac{a}{10^7\log a}\right)^2 .
$$

This includes every fixed multiple of $a$ below the first row for sufficiently large $a$, even for $b=a+1$. A stronger test ignores short rows and gives strict comparison with positive source in a family of height $1+a/2$ and tail size of order $a^2/\log a$. The [eight-page manuscript](computations/ordinary-centered/redistribution/output/pdf/Redistribution.pdf), [guide](computations/ordinary-centered/redistribution/README.md) and [review record](computations/ordinary-centered/redistribution/REVIEW.md) include the proof dependencies and reproducible checks. Independent review and formal verification are pending.

For $d=ab-\lambda_1$, the [common-factor argument](computations/ordinary-centered/shared-factor/Comparison.md) proposes the ordinary comparison at every height through $d=2b-a-8$ under an explicit finite test. It suffices that $b>a\ge12$ and $b\le a^2/100$. The test also holds eventually along sequences with $a\to\infty$ and $a<b=o(a^2)$. The proof uses the [quotient by pair relations](computations/ordinary-centered/shared-factor/Factor.md) and [two disjoint choices of degree profiles](computations/ordinary-centered/shared-factor/Matching.md). The [guide](computations/ordinary-centered/shared-factor/README.md) and [internal review](computations/ordinary-centered/shared-factor/REVIEW.md) give finite examples and reproduction details. Independent review and Lean verification are pending.

The [degree-profile argument](computations/ordinary-centered/sum-bound/Sum.md) proposes the ordinary comparison through $d=a+b$ for $b\ge2a+1$ and $a\ge3$, where $d=ab-\lambda_1$. Combined with the [earlier manuscript](computations/ordinary-centered/triple-degree/output/pdf/Three-a.pdf), the proposed range at every height is

$$
                 d\le\max(3a,a+b),\qquad b\ge a\ge3 .
$$

The [second argument](computations/ordinary-centered/sum-bound/Larger.md) retains both caps. It gives a further finite criterion and an asymptotic comparison for all $d\le(1+\eta)b$ with fixed $0<\eta<1/3$ when $a=o(b)$ and $b=o(a^2)$ as $a$ grows. The [proof guide](computations/ordinary-centered/sum-bound/README.md) and [internal review](computations/ordinary-centered/sum-bound/REVIEW.md) include checks against the full plethysms. Independent mathematical review and Lean verification are pending.

The [earlier proof through $3a$](computations/ordinary-centered/triple-degree/README.md) uses relations between powers of site ideals and additional copies from two equal largest degrees. Its [review record](computations/ordinary-centered/triple-degree/REVIEW.md) gives the computational dependencies.

The follow-up notes address the unrestricted problem. The [rank formula](computations/ordinary-centered/pieri-cuts/README.md) tests a family of maps through the preceding degree for arbitrary partitions. The [kernel calculation](computations/ordinary-centered/first-collision/README.md) explains why the derivative formula changes beyond the displayed range. The [corner identities and trace test](computations/ordinary-centered/corner-weights/README.md) give a formula for the best rank of the Pieri construction using positive scalings. A uniform estimate proving injectivity is still missing.

The [power-sum filtration](computations/ordinary-centered/moment-deformation/README.md) compares the individual orders of the two multiplicities. For a tail of height $h\ge2$ it gives an order-by-order comparison through tail degree $b+h$. The [determinant argument](computations/ordinary-centered/moment-deformation/Height.md) identifies the first relation at each height.

The [formal curve argument](computations/ordinary-centered/moment-deformation/Jets.md) handles repeated copies in the least order allowed by degree. For $d=ka-s$, $k\ge2$, $0\le s<a$, it proposes the comparison in order $k$ for every tail $\rho$ when $2s<a$, and for $d-\rho_1\le a-s$ throughout the range. The [review and checks](computations/ordinary-centered/moment-deformation/Jets-review.md) include examples beyond $3a$. The larger orders can still contribute to the ordinary multiplicities.

The [preceding draft](computations/ordinary-centered/next-derivative/README.md) treats $3a-1$. It identifies one summand missed by a partial polarization test and replaces it using two equal high degrees.

The [cap separation manuscript](computations/ordinary-centered/cap-separation/output/pdf/Cap-separation.pdf) treats the range through $3a-2$ at every height. It separates the terms lost to the degree cap from the images of two polarizations. See its [proof guide](computations/ordinary-centered/cap-separation/README.md) and [review record](computations/ordinary-centered/cap-separation/REVIEW.md).

The [earlier one-site manuscript](computations/ordinary-centered/block-restriction/output/pdf/One-free-site.pdf) reaches $3a-2$ at height $a$. It includes a [strict family](computations/ordinary-centered/block-restriction/README.md) and an [exact reduction for adjacent degrees](computations/ordinary-centered/block-restriction/Adjacent.md).

The [polarized products manuscript](computations/ordinary-centered/critical-kernel/output/pdf/Critical-kernel.pdf) proposes the comparison for **all** shapes with $L\le 2a+3$ for $b\ge a\ge2$. Its [review](computations/ordinary-centered/critical-kernel/REVIEW.md) describes the finite rank calculations used in that argument.

The [draft on arbitrary height](computations/ordinary-centered/sparse-increments/output/pdf/Sparse-increments.pdf) proposes eventual comparison whenever $\lambda_2=O(a)$ and $\lambda_{K+2}=o(a)$ for some fixed $K\ge1$, uniformly over $b\ge a$. Its sufficient threshold is very large. The [research index](computations/ordinary-centered/README.md) explains the ranges and links the earlier degree-cap work.

These are partial results under internal review. The computations have been replayed. Independent mathematical review and Lean verification of the drafts are pending.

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
