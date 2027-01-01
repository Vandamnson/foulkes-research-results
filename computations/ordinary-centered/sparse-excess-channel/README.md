# An excess occupation alternative

The [main draft](Proof.md) reduces the ordinary Foulkes comparison, under two shape cuts and stated asymptotic conditions, to a concentration alternative. A failure must give a large subspace where a selected negative letter has large degree at many sites, after allowing a limited ordered subset. The proof combines [an isometry for one letter](LongChannel.md), [a deficit operation](XChannelSharp.md), [an extension to exceptional occupations](SparseY.md), [labels on eligible sites](Labels.md), [interpolation](../ordered-site-interpolation/Proof.md) and [smaller correction blocks](Restoration.md).

The implication concerns a subspace with some ordered sites. The concentration alternative is still a possible case in this draft.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in long_channel_check x_channel_check light_labels
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first script constructs the three amplitudes, tests the transition to fixed amplitudes beyond the cutoff and records exponent margins. The second tests normalized deficit isometries at finite parameter choices including several new letters. The third checks the eligibility register, separation of labels through one row operation and finite phase triangles. Numeric checks illustrate identities and do not prove asymptotic bounds. There is no explicit onset.
