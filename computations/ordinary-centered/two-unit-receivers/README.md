# A first-row bound away from adjacent degrees

The [main draft](Proof.md) proposes the ordinary characteristic-zero comparison whenever $b\ge a+2$ and $\Lambda_1\ge a+a^{.999}$, for all sufficiently large $a$. The proof uses the [sparse occupation alternative](../sparse-excess-channel/Proof.md) and handles its other branch by [selecting donor sites](Donors.md), [moving two units per receiver](QuadraticTransfer.md), and [joining the two permutation classes](Merge.md).

There is no occupation assumption in the first-row bound. The proof does not give a numerical onset and excludes the adjacent gap $b=a+1$. It concerns ordinary multiplicities.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in commutators transfer_rank_check merge_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first check expands integer differential operators on monomials, including the commutators in the quadratic transfer and the derivative estimate. The second builds rational transfer matrices with indeterminate symmetric donor matrix and either site character for small inputs. Full column rank modulo $1000003$ certifies full column rank over the rationals in these tests. An integer example distinguishes the full family from a diagonal specialization. The third check compares mean weights, degree codes, zero adjacency, and record changes.

These finite examples probe the calculations within the argument. They do not establish the asymptotic result. See also the tests of the [local deficit isometries](../sparse-excess-channel/README.md#reproduction), [character recovery](../ordered-site-interpolation/README.md#reproduction) and [restoration](../harmonic-restoration/README.md#reproduction).
