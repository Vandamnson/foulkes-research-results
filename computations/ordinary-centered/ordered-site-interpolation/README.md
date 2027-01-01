# Recovering a permutation character after ordering sites

The [draft](Proof.md) compares harmonic multiplicities with an ordered subset to multiplicities with the full site character. It assumes spare cells in a fixed number of leading positive rows and in one negative row. The latter can have ties on either side. The output increases both sizes by the same prescribed amount, leaves the positive tail unchanged and loses at most one horizontal strip in the negative tail. The [two-site estimate](Pairs.md) controls transfers even when the ordered sites have large degrees.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in pair_check interpolation
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first calculation constructs spin vectors independently in every weight, compares the adjacent matrix entries with signs, and checks positive definiteness of the transfer inequality for small pairs of spins. The second checks a numerical record shift, exact interpolation at small incidence points, both permutation characters and the interval choice in the proof. These tests do not establish the asymptotic theorem or the applicability of its margins in the ordinary conjecture.
