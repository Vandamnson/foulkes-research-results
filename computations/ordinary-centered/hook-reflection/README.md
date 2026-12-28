# The ordinary Foulkes comparison through third part two

[Proof](Proof.md) · [Internal review](REVIEW.md)

For $1\le a\le b$, this draft proposes a proof of
$$
       [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
          \qquad(\lambda\vdash ab,\quad \lambda_3\le2).
$$
The height, gap and first two rows are unrestricted. In the outstanding odd-gap range Theorem 2 supplies a positive lower bound by a product of three binary characters. The proof uses the [two-column reduction](../odd-exterior/Proof.md) and [Fourier estimates](../long-strings/Proof.md), together with a reflection argument for adjacent exterior powers. Independent mathematical review is pending. This proves no rank assertion about the canonical map. The unrestricted ordinary conjecture remains open here.

## Reproduction

Use Python 3.10 or newer with assertions enabled and a C++17 compiler supporting unsigned 128-bit integers, such as Clang or GCC. From this directory run

```sh
shasum -a 256 -c SHA256SUMS
for name in bounds finite verify
do
    python3 -B "$name.py" | diff -u "$name.txt" - || exit 1
done
```

- [bounds.py](bounds.py) checks the rational numerical inequalities of Sections 3 and 4, using the recurrence and integral bounds in [tails.py](../long-strings/tails.py). [Output](bounds.txt).
- [finite.py](finite.py) builds [finite.cpp](finite.cpp) in a temporary directory and runs the exact check in Section 5. Set the environment variable `CXX` to the compiler executable if needed. [Output](finite.txt).
- [verify.py](verify.py) checks all weights in 972 small and seven larger comparisons, the shift choices, and the strengthened ordinary inequality in 45 cases. It recomputes the short multiplicities of 21 finite samples by direct Gaussian products and compares 64-bit digests. These extra tests are evidence, separate from the exhaustive check. [Output](verify.txt).

The cross-checks use [Gaussian products](../odd-exterior/gaussian.py), the [two equivalent hook formulas](../odd-exterior/residual.py), and [ordinary multiplicities](../two-column-splitting/splitting.py). The earlier results have their own reproduction instructions.
