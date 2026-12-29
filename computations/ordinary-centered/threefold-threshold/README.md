# A necessary density of triple occurrences in every fixed omission rank

The [draft](Proof.md) proposes a necessary condition for ordinary failures at adjacent powers. For any fixed omission rank, if the surviving determinant products have unbounded order, they include repetitions of a fixed pattern with at least as many nondistinguished labels of degree three as factors. Up to $r$ other labels may be shared between copies. In higher rank these patterns have yet to be excluded.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in selection receivers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The selection program tests the convex cost, the separation between degree ranges and the mark counts with the final strict or equality steps. The receiver program checks the two threshold formulas and their consequences on a finite grid using exact hundredths. Its further filtering assumes the center exclusions proved in the draft. For the missed twos it suffices to stop at two in this check, since further misses add a whole unit each. These finite tests do not verify the invariant-theory arguments or the unrestricted comparison.
