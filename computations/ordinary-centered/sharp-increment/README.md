# Ordinary Foulkes below the sharp threshold for the unrestricted increment

The [main draft](Proof.md) separates the adjacent comparison with the full unrestricted marked dimension from the ordinary inequality of plethysm coefficients. Let $E=a-1-\lambda_3$, $K=\lambda_2-a-1$ and $h=\sqrt{6K}/\pi$. All logarithms are natural.

* For fixed $\epsilon>0$ the proposed ordinary comparison holds, at every height and gap, if $E\ge(\sqrt2+\epsilon)h\log h$ and $K$ is sufficiently large. A [further estimate](Dense.md) lowers $\sqrt2$ to $1$ here when $|\nu|\ge10^5h(\log h)^3$, where $\nu$ consists of the rows below the first two.
* For the stronger adjacent estimate, among lower partitions of width at least two the last obstruction at large $K$ comes from $\nu=(2)$. Its threshold is $3h\log h+O(h)$. The main draft gives a formula with an error tending to zero inside a ceiling.

The [proof for large lower partitions](Large.md) uses the [decomposition by singleton letters](Singleton.md), [scalar growth](Growth.md), [gain at one rank](Gain.md) and [balanced weights](Weights.md). The [horizontal-pair estimate](Pair.md) handles the smaller growing lower partitions for the sharp threshold. The comparison at bounded transverse size uses the earlier [fixed-partition transition](../logarithmic-barrier/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in singleton_check scalar_check weight_check pair_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [singleton_check](singleton_check.py) compares the full symmetric-group characters in 170 support quotients. The calculation on centered coordinates uses column determinants and rational elimination. The prediction decomposes by the exact transverse degrees and uses power sums. All 1,550 tested character values agree.
* [scalar_check](scalar_check.py) compares horizontal-strip counts with the hook products and tableau slides. It checks the change of rank, the finite sums in the scalar ideals, and both partition descriptions of the penalty. The last four lines give numerical examples of the relative gain.
* [weight_check](weight_check.py) tests multiplicities at dominated weights, counts joint orbits in two ways, constructs weights with matched sums, and checks the strict numerical margins of the large-area estimate.
* [pair_check](pair_check.py) checks 189,067 horizontal deletions, 259 skew Pieri identities with major indices, and 87 skew tableau series through weight nine.

The integer and character comparisons are exact. The printed gain ratios and real numerical margins use floating point. The asymptotic estimates have no asserted numerical onset.
