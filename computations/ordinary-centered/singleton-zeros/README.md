# A constant penultimate row in the adjacent Foulkes comparison

For $b=a+1$ and all sufficiently large $a$, the [draft](Proof.md#1-the-comparison) gives
$$
              \boxed{\lambda_{a-1}\ge19\quad\Longrightarrow\quad
                     [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].}
$$
If $\lambda_a=0$, a penultimate row of length 18 suffices. This combines a finite calculation with the [earlier result for boundedly many exceptional rows](../reverse-growth/Theorem.md#1-statement). The onset is nonexplicit.

**Finite result.** Under the row test at $a\ge18$, for $\ell(\lambda)\le a$ a kernel in the averaged one-letter transfer can occur only with all but at most 16 rows equal to $b$ at even $b$, or all but at most five equal to $b+1$ at odd $b$. [Proposition 3](Proof.md#6-a-bound-on-lost-copies-at-odd-width) bounds the number of copies lost at odd width. The comparison follows already for $b\ge7w-6$ at odd $b$ or $b\ge6w+4$ at even $b$, where $w=\lambda_1-b$.

The proof chooses eighteen determinant derivatives, maximizes the number of repeated labels and then minimizes the excess on those labels. In one graph each repeated position gets its own leaf. In another, redirecting a leaf lets one commute the transfer on a singleton with a transfer from a zero position.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled, and a C++17 compiler supporting 128-bit integers. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in stars small_support branching examples
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
bin=$(mktemp -d)
c++ -std=c++17 -O3 odd.cpp -o "$bin/odd"
"$bin/odd" | diff -u odd.txt -
echo "reproduced odd"
shasum -a 256 -c SHA256SUMS
```

The programs test the graph construction, branching, thresholds and [examples](Proof.md#7-examples-with-positive-source). The argument uses no computer rank certificate.
