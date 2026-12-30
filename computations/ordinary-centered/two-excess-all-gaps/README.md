# The second row $a+2$ at every gap

The [main statement and even case](Two-letters.md) and [complementary pair construction](Proof.md) propose
$$
 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
 \qquad(\lambda\vdash ab,\ b>a,\ \lambda_2=a+2)
$$
for all $a\ge2^{120}$ and already for odd $a\ge2^{85}$. Neither the height nor the number of rows tied with the second part is restricted. These are explicit sufficient bounds. They leave a large finite range after fixed-tail reduction to the first two gaps.

Start with the [pair argument](Proof.md) for the exact decomposition of the target, odd case and the contribution of the larger groups in both parities. The [two-letter proof](Two-letters.md) handles the remaining even inputs. The [earlier all-height estimate](../all-height-excess/Proof.md) and [small separation result](../dual-count/Two-excess.md) restrict the diagrams needed in the proof. The results concern the ordinary multiplicity inequality. They do not prove injectivity of the canonical map.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in counts complexes even binary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

Each script checks a different part of the proof. The counts, rank identities, character formulas and rational estimates are described in [the review](REVIEW.md). The checks do not evaluate individual plethysm coefficients at the large thresholds.
