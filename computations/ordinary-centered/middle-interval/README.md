# A finite first-row test from a middle interval of site degrees

The [finite theorem](Proof.md#1-statements) proposes a comparison with explicit constants and a bound on the two increments from the square. Write $b=a+g>a$, $\lambda=(A,B,\nu)$ with $B>a$ and at most $a$ rows. Choose an integer $H$, put $z=a-H$, and use
$$
     L=1+\frac{B-z+\sum_{i=1}^{a-2}|\nu_i-z|+(g+1)z}{a},
     \qquad F=g+1+\#\{1\le i\le a-2:\nu_i<31a/32\}.
$$
The proposed sufficient conditions are $128L\le H\le a/32$ and $a\ge4096F^2$. [Section 4](Proof.md#4-consequences-and-a-family) includes a family with a positive source and third row asymptotic to $3a/2$, and derives the necessary bound $A=O(B+a(1+M+g))$ on large failures using earlier drafts. In particular $A=O(a\log a)$ if $M+g=O(\log a)$, with no condition on the third row.

The function `passes(a, b, A, B, rows, H)` in [criterion.py](criterion.py) checks (1). Supply positive or zero row lengths below the first two in decreasing order as pairs of length and count. It fills omitted final zeros. For a valid input, a false answer means this test does not decide the inequality. The function `gain_factor` gives the coefficient in (1a) for inputs meeting (1).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in criterion middle_check profiles transfers
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks cover arithmetic, translation complexes, the recovery of outside degrees, and two-letter matrices for individual transfers. The finite examples illustrate separate parts of the proof. They do not compute the full plethysms at the large inputs of Section 4.
