# A weighted bound beyond the first possible cap loss

Research drafts developed with OpenAI Codex. Let $2\le a<b$, $\lambda=(ab-d,\mu)$ of height $h+1\le a$, $h\ge2$. Put $\beta=\mu-(1^h)$ and let $\Omega_{h-1}$ be the sum of the $h-1$ cheapest distinct monomial costs, including the constant, for any letter costs $1=p_1\le\cdots\le p_h$.

The [proposed comparison](Proof.md) is
$$
  p\cdot\beta<a+h+\Omega_{h-1}
  \quad\Longrightarrow\quad
  [s_\lambda]h_b[h_a]\ge [s_\lambda]h_a[h_b].
$$
At equal prices this includes $d\le a+3h-3$. At unequal prices the bound can allow quadratic tails. Formula (5) accounts for the effect of the degree caps even when the target loses copies. The [exterior argument](Exterior.md) also compares each separate term of a longer alternating sum when the two residual site counts are at least two.

These are applications of the project's [earlier transfer](../polarized-quotient/Comparison.md) and [minimum cost calculation](../minimum-difference/Proof.md). They overlap previous sufficient conditions, and we make no priority claim.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in compare exterior
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Ordinary counts and stable Pieri sums](compare.py) use the [Newton and alternant routines](../minimum-difference/minimum.py). The [output](compare.txt) checks 2,266 exact identities, including 484 cases with actual target loss. The [separate exterior calculation](exterior.py) checks both expansions term by term against mixed differences, with 6,398 expansions and 7,312 individual comparisons in [the transcript](exterior.txt). The finite checks supplement the arguments.
