# One free site in the ordinary Foulkes comparison

[Read the ten-page manuscript](output/pdf/One-free-site.pdf) · [Proof in Markdown](One-site.md) · [Review record](REVIEW.md) · [Supplement on individual coefficients](Restriction.md)

18 December 2026. Research draft developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and Lean verification are pending. No priority claim is made.

## Three sufficient conditions

Let $b\ge a\ge2$ and let $\lambda$ be a partition of $ab$. Write $L=ab-\lambda_1$, the number of boxes below the first row. Put $r=\ell(\lambda)$. Use zero for missing parts. In characteristic zero we propose

$$
[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$

whenever **at least one** of these conditions holds.

| Test | Condition |
|---|---|
| Delete the first row and column | $L\le 2a+r-2$ |
| Count rows two and three twice | $L+\lambda_2+\lambda_3\le 4a+3$ |
| Restrict the second row | $\lambda_2\le a+1$ and $L\le 3a-3$ |

At height $a$ the first test reaches $L=3a-2$. At $a=9,b=10$ the third test includes $(66,10,10,4)$, where the other two fail. Its multiplicities are 4,080 and 5,568. Section 6 also gives a parity refinement.

For every even $a\ge6$ and every $b>a$, the full-height partition $(ab-3a+2,a+2,2^{a-2})$ has positive source and a proposed gap of at least the number of partitions of $a-4$ into parts at least two. This follows from the more general strict comparison in Section 5.

**The unrestricted ordinary conjecture remains open here.** The statements concern multiplicities and make no claim about injectivity of the canonical Foulkes–Howe map.

## What remains in the adjacent case

The [adjacent reduction](Adjacent.md) expresses the exact gap for $b=a+1$ and $2a+2\le L\le 3a-3$ as a difference of characters of two explicit spaces. It gives a horizontal-strip test at larger second rows. The remaining comparison of those two spaces is open here. The 255 tested shapes are reproducible with the command below.

~~~sh
python3 -B residual.py --details
~~~

## How the argument works

Allow one centered site to approach zero in an arbitrary direction. This gives a derivative of multiplication by a polarized form. In Section 3 an ordering of the transfers proves the needed injectivity even at the endpoint. Section 7 gives the full derivative kernel in a slightly shorter degree range by separating high powers of the different site ideals. Section 8 constructs a disjoint subspace using two polarizations and checks the correction when two sites reach the cap.

The only finite computation used for these three bounds is the small table in Section 7.3. The [previous kernel manuscript](../critical-kernel/README.md) proposes a comparison for all $L\le 2a+3$, including shapes outside the new bounds. It has separate finite rank dependencies. The [supplement](Restriction.md) studies coefficients in the free algebra and uses a small calculation from [Pairs and triples](../sparse-increments/Blocks.md). Neither argument is required for the three tests above.

## Reproduction

Keep the sibling directories together. From this directory use Python 3.10 or later with assertions enabled. The proof checks use only the standard library.

~~~sh
python3 -B reproduce.py --jobs 2
~~~

This checks file hashes, compares two methods on seven ordinary gaps and replays eight programs against the recorded transcripts. The direct examples use two subprocesses and can take several minutes. Add `--quick` to omit only that direct replay. Add `--previous` to replay all 28 companion checks as well. See [REVIEW.md](REVIEW.md) for what each test establishes.

The hash paths are relative to the parent directory. After intentional changes, rebuilding the reading copy with `python3 -B reading_copy.py` requires ReportLab and TeX Live with the newpx fonts. The PDF hash can change. Running `python3 -B package.py` then regenerates the manifest and a portable archive.
