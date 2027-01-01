# Restoring two skew shapes in harmonic multiplicities

The [restoration theorem](Proof.md#1-statement) proposes a lower bound for adding two skew shapes on $m=\lfloor a^{0.01}\rfloor\lfloor a^{0.22}\rfloor$ additional sites. It allows either permutation character and arbitrarily large individual degrees on the original sites. The first nonzero site-degree histograms of several small harmonic representations separate their products.

The [sampling estimate](Sampling.md) controls column heights for a fixed vector under restriction to randomly selected groups of tensor positions. The [removal argument](Removal.md) uses the estimate to set sites aside and recover harmonic vectors on the others. The [projection estimate](Cross.md#6-a-version-without-a-bound-on-the-total-loss) controls the additional skew heights even if a large number of boxes move. The [last section](Proof.md#6-what-remains-for-the-ordinary-comparison) explains the two conditions that still need proof to use these results for general ordinary multiplicities.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in blocks sampling cross_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Blocks](blocks.py) checks skew tableaux, the incidence interpolation polynomial on every permutation through eight sites, and initial products of explicit harmonic spaces. See [results](blocks.txt).
* [Sampling](sampling.py) checks tableau ratios by the branching recurrence, conditional second moments for grouped positions, and counts at the light cutoff. See [results](sampling.txt).
* [Casimirs](cross_check.py) checks integer operator identities, then uses ranks modulo 1000003 for small systems of highest and contraction equations. See [results](cross_check.txt).
