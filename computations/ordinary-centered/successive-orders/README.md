# Successive orders in the ordinary Foulkes comparison

[Proof draft](Proof.md) · [Finite formula](Proof.md#2-a-signed-expansion-for-the-increment) · [Explicit test](Proof.md#3-an-effective-comparison-beyond-the-first-correction) · [Internal review](REVIEW.md)

For a fixed tail $(B,\nu)$ with $p=|\nu|$, let $D_n$ be the coefficient of $(an-B-p,B,\nu)$ in $h_n[h_a]-h_a[h_n]$. Require the label at order $b-1$ to be a partition.

[Theorem 1](Proof.md#1-statement) proposes that along every sequence with $a\to\infty$ and $b>a$,
$$
         p\le a/64,\qquad (B-b)_+=o(a^2)
                       \quad\Longrightarrow\quad D_b\ge D_{b-1}
                       \quad\text{eventually}.
$$
It includes an exact rule for eventual strictness. This would settle the question on sublinear transverse area in [Liu, Section 9](https://hexagonmath.org/pdf/2612.06971v1#page=26). The argument uses a discrete change of width. At all previously present widths the change in the Gaussian factor shifts the marking variable by a full level. This allows the small increment to be estimated directly.

The asymptotic assertion has no numerical onset. [Theorem 2](Proof.md#11-first-support-and-finite-statements) gives a finite nonnegative formula up to the first correction and evaluates that correction, covering $p\le a$ and
$$
                   B\le b+\min(b,2a)+1-2p .
$$
[Theorem 3](Proof.md#3-an-effective-comparison-beyond-the-first-correction) gives a longer interval at smaller $p$ by bounding all later terms together. For example $a=4096$ and $p=1024$ permit every legal $B\le b+11363$ by the integer test. These claims concern ordinary multiplicities in characteristic zero. Independent mathematical review and formal verification are pending. The full ordinary conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled. The programs use the standard library and the adjacent directories [linear-area](../linear-area/README.md), [binary-asymptotics](../binary-asymptotics/README.md), [common-roots](../common-roots/README.md) and [polarized-quotient](../polarized-quotient/README.md). Run from this directory.

```sh
set -eo pipefail
for name in increments intervals interpolation levels
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Ordinary increments](increments.txt) checks 117,971 legal labels by computing the four ordinary multiplicities through direct monomial characters and Weyl extraction. It compares the leading expression 17,128 times and tests 441 first corrections. It also records a small order outside the uniform strictness claim.
* [Intervals](intervals.txt) checks the exponent identity and the integer comparison obtained by summing a rational series. The final columns use two different sufficient tests. Failure of a test does not show a negative increment.
* [Interpolation](interpolation.txt) tests the discrete identities, both changes of count, column cancellation and both alternating-factor recursions with independent formal parameters over a prime field. It uses the polynomial arithmetic in the earlier [interpolation script](../linear-area/interpolation.py).
* [Levels](levels.txt) checks the enlarged alphabets by rational arithmetic and verifies 413 further labels at $p=a$ by a separate full Weyl calculation, including the first correction.

The numerical checks cover the displayed finite inputs. They do not prove the uniform estimates in Sections 6–8.
