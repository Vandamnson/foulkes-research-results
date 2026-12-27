# The sum of three rows in the ordinary Foulkes comparison

[Proof draft](Proof.md) · [Splitting a bracket](Proof.md#5-splitting-one-bracket-into-two) · [Assignment](Proof.md#7-assignment-and-recovery) · [Internal review](REVIEW.md)

The draft proposes the ordinary characteristic-zero comparison for any $b\ge a\ge2$ and $\lambda\vdash ab$ when
$$
                  \lambda_2+\lambda_3+\lambda_4\le a+2\ell(\lambda)-4 .
$$
The proof allows the third and fourth rows to coincide. It separates contributions at the same pair of horizontal strips by divisibility by the first linear bracket. A second difference adds one site when the scalar multiplication argument cannot do so. The draft gives a strict family at consecutive degrees and full height with about $a^2/2$ boxes below the first row.

Independent mathematical review and formal verification are pending. The unrestricted ordinary conjecture remains open.

## Reproduction

Run the following from this directory in Bash or Zsh with Python 3.10 or newer and assertions enabled. Only the standard library and sibling directories are used.

```sh
set -eo pipefail
for name in split routing counts ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Evidence |
| --- | --- |
| [Two splitting maps](split.py) · [record](split.txt) | Direct expansion in three letters, 4,540 commutators, 902 diagonal coefficients and six exact rank tests modulo the first linear bracket. |
| [Horizontal strips](routing.py) · [record](routing.txt) | 72,673 assignments on 1,104 samples. Checks the inverse and the old paths at the same levels. |
| [Site and degree counts](counts.py) · [record](counts.txt) | Scalar primitives, 441,986 label choices, 1,441,552 pairs of lift margins and the inequalities of the strict family. |
| [Ordinary multiplicities](ordinary.py) · [record](ordinary.txt) | Seven boundary examples by two character calculations. Also checks mixed differences, counts both large degrees even when equal and tests the reserved quotients with positive demand. |

The programs reuse [strip enumeration](../second-site/routes.py), [Newton transitions](../linear-output/characters.py) and [permutation averages on the centered locus](../sum-bound/characters.py). In the second ordinary calculation the reciprocal symmetric series for excluded degrees contributes exterior powers. Three excluded factors are impossible in the selected tests by the sum of three parts. Two equal factors contribute the odd second parts in the tensor square. The finite examples check the argument and do not certify a general sign.
