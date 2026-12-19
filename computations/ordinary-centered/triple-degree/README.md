# Ordinary Foulkes comparison through $3a$ boxes below the first row

[Read the manuscript](output/pdf/Three-a.pdf) · [Proof](Comparison.md) · [Review record](REVIEW.md)

18 December 2026. Research draft developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and Lean verification are pending. No priority claim is made.

## Proposed result

Let $b\ge a\ge1$ and $\lambda\vdash ab$. In characteristic zero, at every height, the proposed bound is

$$
           ab-\lambda_1\le3a \quad\Longrightarrow\quad
           [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$

The new layer is $ab-\lambda_1=3a$. The [preceding draft](../next-derivative/README.md) and its [cap separation argument](../cap-separation/README.md) treat smaller tails and supply several lemmas. For example, at $(a,b)=(9,10)$ the multiplicities of $(63,11,8,8)$ are $7{,}727$ and $12{,}369$ respectively. Both start from $7{,}519$ at the diagonal with the same tail.

The unrestricted conjecture remains open in this work. This bound concerns ordinary multiplicities. No claim about injectivity of the canonical Foulkes–Howe map is needed.

## How the proof fits together

| Section | Role |
|---|---|
| [Comparison](Comparison.md) | Express the ordinary difference as a sum of increments at fixed tail. Handle the final five-site block for two symmetric donors and identify the finite ranges. |
| [Powers](Powers.md) | Express relations among powers of site ideals by skew contributions on pairs. Establish the needed compatibility when sites are set to zero. |
| [Derivative](Derivative.md) | Control the first derivative at coefficient degree $2n-3$, where the intermediate high terms can intersect. |
| [Detection](Detection.md) | Bound the classes missed by leaving two sites free. Exhibit an actual missing rectangle $(p-1,p-1)$ for every $p\ge5$. |
| [Separation](Separation.md) | Separate families at the lower cutoff. Show that at odd steps the possible lost copy can be taken from an unused profile. |
| [Replacement](Reserve.md) | Use two equal largest site degrees and a quotient on the remaining sites to dominate the loss. Reduce the uniform comparison to finite initial ranges by an explicit shift. |

## Reproduction

Keep the sibling directories in this repository. With Python 3.10 or newer and assertions enabled, run the following from this directory.

~~~sh
python3 -B reproduce.py --jobs 2
~~~

The default run verifies the manifest and checks eight transcripts using the Python standard library. It includes every finite step required in this extension. The default job count is one. Use `--hashes-only` for an integrity check. The [review record](REVIEW.md) gives the individual tests, ranges and limitations.

For ten transcripts including the larger exploratory rank computations, run the following on macOS or Linux with a C++17 compiler.

~~~sh
python3 -B reproduce.py --extended --jobs 2
~~~

The same rank calculations can be run separately with `python3 -B ranks.py --python` and `python3 -B partial.py --python`. These take substantially longer. The preceding drafts have their own reproduction commands.

The PDF is included. To rebuild it with ReportLab and TeX Live with the New PX fonts, then refresh the local archive and manifest, use the following in a working copy.

~~~sh
python3 -B reading_copy.py
python3 -B package.py
~~~

The portable archive is written to the parent directory. The PDF creation time can change its byte hash.
