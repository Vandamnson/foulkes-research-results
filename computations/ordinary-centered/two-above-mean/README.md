# Ordinary Foulkes two boxes above mean two

The [proposed theorem](Proof.md) compares the ordinary multiplicities for every $1\le a\le b$ when the tail below the first two rows has $m\ge24$ parts, size $2m+2$, and at least eight parts equal to one. Start with the [main proof](PlusTwo.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The Python checks use only the standard library. The step calculation requires a C++17 compiler with 128-bit integer support. Use a shell with `pipefail` and leave `ORDINARY_ROOT` unset.

```sh
set -eo pipefail
for name in first_scalar two_pair omega
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
build_dir="$(mktemp -d)"
c++ -O3 -std=c++17 omega_steps.cpp -o "$build_dir/omega_steps"
"$build_dir/omega_steps" | diff -u omega_steps.txt -
echo "reproduced omega_steps"
python3 -B two_remaining.py | diff -u two_remaining.txt -
echo "reproduced two_remaining"
shasum -a 256 -c SHA256SUMS
```

The two arithmetic checks for the first occupied count are [first_scalar](first_scalar.py) and the [Koszul calculation](Omega.md) with [finite tests](omega.py) and [large arrays](omega_steps.cpp). The [pair certificates](two_pair.py) cover the relation blocks at later counts. The [remaining moment check](two_remaining.py) enumerates all 267 tails in the specified finite range and covers every occupied count from $m+5$ to $2m+2$.

Use the repository layout and the default project root. Shared routines are the [moment routine](../mean-two/ranksweep.py), [Gaussian products](../odd-exterior/gaussian.py), [character utilities](../root-contraction/cluster.py), [first-site profiles](../first-site/profiles.py), [bounds](../first-site/bounds.py), [partial fractions](../hook-coefficients/narrow.py), [pair certificates](../all-occupied/ranges.py) and [Pascal test](../all-occupied/exceptions.py).
