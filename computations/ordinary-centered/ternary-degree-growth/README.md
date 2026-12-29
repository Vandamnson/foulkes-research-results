# Growth of a single degree in ternary omission products

The [draft proof](Proof.md) proposes a restriction at ordinary adjacent failures. At sufficiently large order $k$, if a product omitting three labels per determinant acts nontrivially, another nonzero product of that same order must use one label more than any prescribed fixed number of times. The thresholds depend on that number. The proof includes a simultaneous coefficient lemma for mixed derivatives.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in receivers weights transfers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The receiver check counts local exponent changes directly, with main receiver degrees through 12, up to 14 main misses and offsets from $-11$ to $13$. The weights check tests projections and tangent corrections on monomial inputs. The transfer check tests donor order, commutation and the compression trace. These calculations do not establish the orbit extension, the asymptotic thresholds or the theorem by enumeration.
