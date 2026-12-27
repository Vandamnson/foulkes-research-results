# A quadratic tail bound at every gap

[Proof](Proof.md) · [Compression](Proof.md#3-two-rules-for-lowering-degrees) · [Intersections](Proof.md#6-intersections-among-the-images) · [Review](REVIEW.md)

For $b\ge a\ge2$, $\lambda\vdash ab$ with $h=\ell(\lambda)\le a$, write $d=ab-\lambda_1$. The draft proposes the ordinary characteristic-zero comparison
$$
                     [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
at **every gap** when
$$
          2^{32}d\le a^2,\qquad
          a-h+2\le\max\{\sqrt a/64,\ a/(2^{20}(\log a)^2)\}.
$$
At full height the area condition alone suffices. A prefix test in the proof permits more general tails.

The area constant is small. The [preceding proof](../height-and-gaps/Proof.md) gives a larger area allowance near consecutive powers. Here several receiving sites generate new pairs. We undo their insertions one at a time. For sparse upper levels, removing blocks of empty levels lets us bound the number of possible originals by counting partitions. The [strict family](Proof.md#9-a-strict-family-and-remaining-restrictions) has a quadratic second row and $b=2a$.

Research draft of 27 December 2026. Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open in this work.

## Reproduction

With Python 3.11 or later and assertions enabled, run from this directory in Bash or Zsh, keeping the sibling directories.

```sh
set -eo pipefail
for name in grid planes bounds examples
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | What it tests |
|---|---|
| [Block records](grid.py) · [output](grid.txt) | Exhaustive small inversions with reduced block size, 720 tests at the stated block sizes, overshoots and cumulative partition counts. |
| [Several donors](planes.py) · [output](planes.txt) | Exact rational ranks. With two donors one example has individual ranks summing to 18, then grouped ranks summing to 15 and joint rank 9. Also checks leading terms of the full pair operators. |
| [Parameters](bounds.py) · [output](bounds.txt) | 26,044 tests of the estimates for the numbers of receivers, insertions and available levels, including the changes of regime. |
| [Examples](examples.py) · [output](examples.txt) | The parameters of the strict family. Two separate large lists exercise both compression rules and packing into receivers. |

The matrix tests import the [earlier exact transfer code](../height-and-gaps/transfer.py) and its sibling dependencies. The parameter checks use high-precision decimal logarithms for numerical tests and integer arithmetic for the degree bounds. They do not certify the general inequalities. Large examples are counts of parameters and degrees. No full character evaluation at billions of sites is claimed.
