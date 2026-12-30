# The adjacent transfer at even width with one short row

The [research draft](Proof.md) proposes a classification of the kernel of the one-letter transfer $M$ for even $b=a+1\ge4$ and $\lambda_{a-1}\ge b$. Its only losses in this range are a single copy at $(2b,b^{a-2},0)$ and, at $b=6$, one additional copy at $(8,8,8,6,0)$. The same exchange $N$ repairs both. The pencil $M+\tau N$ works simultaneously at every transcendental $\tau$. The [ordinary comparison](../one-deficit/Comparison.md) was already in the project.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in dimensions signs six unmarked marked
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [dimensions.py](dimensions.py) counts both multiplicities for the exceptional type at width six by multiset enumeration and the Weyl denominator.
* [signs.py](signs.py) compares raw determinant permutations and falling factorials against the coefficient rules on products of linear powers. It uses all ordered-by-label binary edges with repetition at width four, and seeded samples at six and eight.
* [six.py](six.py) checks the transfer by exact interpolation on a dense chart and evaluates the exchange by two integer methods. Section 7.2 explains why the grid suffices.
* [unmarked.py](unmarked.py) expands perfect matchings and the special three-label test for even widths four to sixteen. It imports the expansion procedure from [marked.py](marked.py).
* [marked.py](marked.py) tests both parities of the support and the signed coefficients of the pair and marked blocks through width sixteen. For each partition and allowed distinguished mark the scripts specify every possible first pair and use a fixed completion for the remaining pairs.

Only the width-six interpolation and nonzero evaluation serve as finite certificates in the proof here. The other calculations provide checks on the arguments.
