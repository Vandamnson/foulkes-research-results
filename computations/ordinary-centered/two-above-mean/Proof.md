# Ordinary Foulkes two boxes above mean two

Research draft of 1 January 2027, developed with OpenAI Codex. This is a proposed proof in characteristic zero, pending independent mathematical review and formal verification.

Let $1\le a\le b$ and $\lambda=(A,B,\nu)\vdash ab$. Put
$$
        m=\ell(\nu),\qquad N=\sum_{i=1}^m\max(\nu_i-2,0).
$$

**Theorem.** If $m\ge24$, $|\nu|=2m+2$ and $N\ge10$, then
$$
                   [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
On this layer $N$ is exactly two plus the number of parts of $\nu$ equal to one. Thus this is an all-gap result with at least eight ones in the tail. There is no further condition on $A,B$. For example the tail
$(m+3,1^{m-1})$ is included, along with every intermediate distribution of the excess among the large parts satisfying the hypotheses.

The [previous comparison](../one-above-mean/Proof.md) covers every $|\nu|\le2m+1$. The present theorem does not treat the entire next layer. In particular it makes no new general assertion for tails with fewer than eight ones. It concerns the ordinary multiplicity inequality and does not require injectivity of the canonical Foulkes–Howe map.

## Proof guide

The [main argument](PlusTwo.md) compares the contributions from each possible number of occupied sites. A site is occupied when it carries a letter beyond the first two. The difficult cases have the smallest possible numbers of occupied sites and, separately, one binary scalar at adjacent orders.

1. At the minimum $s=m+2$, [the determinant argument](TwoFirst.md) removes one full column. It leaves alternating sites and a single extra cohomology row. One very narrow partition also has a generator in degree $s+1$, so the usual generation statement alone would miss it. Sections 4–5 of that argument account for this generator.
2. Above the minimum [the projection to a binary line](LineSlice.md) computes the relation modules even when the site cap initially loses some centered terms. [The two-box comparison](TwoPair.md) handles those modules. [The Koszul comparison](Omega.md) supplies the signs needed at the minimum and applies to all the indicated shifted syzygies.
3. For the free terms, [the two rank estimates](TwoRank.md) cover the first two counts above the minimum when the shortened partition has few rows. Further out, shifting the number of ones by two in either direction proves positivity of the dangerous first twist. Section 3 of the [main argument](PlusTwo.md#3-the-remaining-moments) treats the remaining bounded set by exact moments.

The certificate ranges, earlier dependencies and reproduction instructions are in the [check guide](README.md). The [review record](REVIEW.md) distinguishes the mathematical deductions from the finite checks.
