# Two exceptional sites in the ordinary Foulkes comparison

The [main statement and example](Proof.md) give sufficient conditions on a tail of size $2m+d$ below the two leading rows. They allow $d$ growing linearly with the tail length $m$ and apply at every gap. The proof combines the [filtered cohomology calculation](TwoSites.md), [two binary contractions](TwoStrings.md) and [sharper bounds](ShortOffsets.md), building on the [earlier comparison](../growing-above-mean/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in short_offsets two_strings tail_examples
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [support and endpoint checks](short_offsets.py) test numerical inequalities and presentation characters. The [binary check](two_strings.py) uses the Gaussian routine from the same directory. It compares full products against their sums over exterior indices, including $h=s-5$ and $s-2-i=5$. The [tail check](tail_examples.py) tests the numerical threshold and constructs witnesses. These are supplementary tests. The arguments for unbounded parameters, filtration and cohomology are in the proofs.
