# An interaction between three Foulkes corrections

Research draft of 23 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

The [note](Interaction.md) rules out adding the separate lower bounds of [the tableau draft](../binary-tableaux/Tableaux.md#2-the-precise-test-and-lower-bound) without its separation hypothesis. It identifies a differential of rank one that must be taken into account.

For every $L\ge12$ take $a=L+4$, $b=L+5$ and $\lambda=(ab-2L-4,5,5,2^{L-3})$. Both ordinary multiplicities equal **nine**. The separate tableau expressions give $1,0,0$. At the required binary weight in the $s=a$, $i=1$ complex the outer two graded pieces must cancel across the middle one. [Proposition 2](Interaction.md#3-a-forced-rank-one-differential) gives the precise map. The family satisfies the ordinary Foulkes inequality with equality. The full conjecture remains open.

## Reproduction

Keep the neighboring project directories in place and use Python 3.10 or later with assertions enabled. Run from this directory.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in stable ranks trial
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

| Calculation | Checks |
| --- | --- |
| [Stable calculation](stable.py) · [output](stable.txt) | Compute the four-variable series, verify 90 centered coefficients by cycle type and Jacobi–Trudi, and check the truncated hook factors against tableaux. |
| [Graded dimensions](ranks.py) · [output](ranks.txt) | Compute 228 entries by the divisor complex in the range $12\le L\le30$. Compare the cohomology dimensions used in the rank argument with the word bounds. |
| [Ordinary multiplicities](trial.py) · [output](trial.txt) | Compare direct extraction and the mixed formula in reference width two for both orientations at $L=12$, $u=3,4$ and every $5\le B\le12$. |

The [internal review](REVIEW.md) describes exact dependencies and what was checked. The rank is deduced by exactness and a vanishing argument. These calculations do not construct a matrix for the differential.
