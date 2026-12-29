# A determinant multiplier for a fixed placement

The [proof](Proof.md) proposes one multiplier that enforces a chosen placement of a minimal permutation prime on all fresh columns. It allows the scalar center labels to be reused at unbounded degree. The second statement fixes further generic points of the ordinary zero set after choosing a minimal kernel. The multiplier itself must be retained in applications.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in placements minors
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [monomial check](placements.py) for Section 7 enumerates generator products recursively and compares membership at 89,760 multidegrees with the quotient prediction. The [rank check](minors.py) for Section 4 evaluates powers of determinants of linear combinations at integer matrices modulo 1009, with a fixed random seed. It compares the ranks with the rectangular dimensions for the 20 parameter triples in [the table](minors.txt). These are finite checks of the example and a span assertion.
