# Fixed gaps and parts at a fixed distance from the bottom

For any fixed positive gap $g=b-a$ and fixed $r\ge1$, the [draft](Proof.md) proposes the ordinary characteristic-zero Foulkes comparison whenever $a$ and $\lambda_{a-r}$ are sufficiently large in terms of $g,r$. Pad the partition to $a$ parts. For $g\ge3$ the proof proposes injectivity of the map transferring one letter per donor to each receiver and averaging. For gaps one and two the argument reduces its possible kernel types in this range to shapes with boundedly many exceptions to a common row length.

The proof combines [finite tests for permutation-invariant ideals](../bounded-changes/Proof.md), [recovery of dual-number factors](../splitting-direction/Proof.md), and [a comparison with boundedly many exceptions](../reverse-growth/Theorem.md) for the two small gaps. There is no numerical bound here on either threshold.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in receiver_colors costs cofactors
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Receiver coefficients](receiver_colors.py) checks the determinant signs by listing 1,390,268 assignments. It compares two exact integer computations of transfer followed by differentiation in 444 cases at gaps one through four. It also checks the private and common donor counts in 2,800 cases.
* [Tensor costs](costs.py) enumerates monomial examples with old split factors, a square-zero ideal on two variables, free variables and additional ambient directions. It checks the contractions, replacing one contraction, the cubic bound, and 176,700 possible receiver counts.
* [Cofactors](cofactors.py) tests isolation on Vandermonde columns in 96 examples with up to four receivers. It compares 15,184 candidate donor patterns against the designated ones, including shared special columns and repeated donors in different colors.

The computations check pieces of the proof. The existence arguments and the asymptotic implications rely on the mathematical drafts.
