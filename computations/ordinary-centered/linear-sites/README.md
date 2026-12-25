# Linear sites and a one-sided bound

Research draft, 25 December 2026. The comparison and the separate multiplicity formula have received an internal review. Independent mathematical review and formal verification are pending. **The unrestricted ordinary Foulkes conjecture remains open in this work.**

## Main result

Fix $g=b-a\ge1$ and $r\ge2$, with $c=b+r-1$ odd. For a partition of $ab$ padded to $a$ parts, count the missing boxes through row $a-r$ at width $c$,
$$
                     E=\sum_{i\le a-r}(c-\lambda_i)_+ .
$$
The [proposed theorem](Proof.md#1-statement) gives a constant $\eta>0$ depending on $g,r$ such that, for all sufficiently large $a$,
$$
           E\le\eta a\quad\Longrightarrow\quad
           [s_\lambda]h_b[h_a]\ge
           \left(1+\left\lfloor\frac b{16(g+r)^3}\right\rfloor\right)
           [s_\lambda]h_a[h_b] .
$$
The last $r$ rows may be empty. The condition puts no separate limit on the long rows. If at least $\epsilon a$ rows through row $a-r$ reach $c+2$, the proposed gain is at least $C_\epsilon a^4$ with a possibly smaller deficit allowance. The proof does not give numerical values for the allowance or the onset.

The [main proof](Proof.md) transposes the excess partition. The [normalization lemma](Slice.md) solves three interacting families of equations on the resulting algebra of commuting and anticommuting variables. Averaging then preserves prescribed values on a plane of forms. See the [internal review](REVIEW.md) for dependencies, including a [correction to the balanced plane lemma](../exterior-rectangle/REVIEW.md#correction-to-the-fixed-locus-dimension-estimate).

## Separate finite results

* [Section 8](Proof.md#8-a-finite-nonvanishing-statement-for-two-missing-rows) gives a positive source for two missing rows under explicit size and divisibility conditions.
* [A stable source formula](Stable.md) works when the excesses are equal to $\binom{2r-1}{r}$. The width threshold is explicit. For $(a,b)=(101,102)$ and $\lambda=(106^{39},103^{59},91)$ it gives $[s_\lambda]h_a[h_b]=199\,064\,406$. This is a source computation only.
* A [boundary calculation](Stable.md#4-why-the-width-check-is-needed) gives a false prediction if the stable formula is used one step too early.

## Reproduction

Run in this directory with Python 3.10 or later, the standard library and the neighboring project directories present. The scripts compare their results with the recorded outputs. The manifest covers the files in this directory. The internal review links to the other routines used.

```sh
set -eo pipefail
for name in capacity planes normalize transposed binary stable newton ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```
