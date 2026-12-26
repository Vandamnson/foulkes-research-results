# An interval of excesses at the lower odd width

[Proof](Proof.md) · [Leading components and interpolation](Module.md) · [Boundary argument](Boundary.md) · [Internal review](REVIEW.md)

Fix $r\ge2$ and $K\ge3$. Let $b>a$ with $d=r+b-a\ge5$, odd $c=b+r-2$ and $K\le\binom{2d-4}{d-2}$. Pad $\lambda\vdash ab$ to $a$ rows when its length is at most $a$. The proposed comparison for all sufficiently large $a$ is
$$
 \sum_{i\le a-r}\left((c-\lambda_i)_++(\lambda_i-c-K)_+\right)
           \le\eta_{r,K}a
    \ \Longrightarrow\ [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$
The allowance and onset depend only on $r,K$, with no numerical values. In particular $K=20$ works throughout the stated gap range. For every fixed $K$ the dimension condition holds eventually as $d$ grows. There is no estimate here for $K$ growing with $a$.

The [twenty-column family](Proof.md#7-twenty-columns-at-gap-one) and the [four-column boundary family](Proof.md#8-four-columns-on-the-boundary) have positive source and gap one. The [earlier argument](../odd-bottom/Proof.md) also covers a large bottom with no upper length bound. The unrestricted odd-width case and the full ordinary conjecture remain open.

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with the standard library from this directory.

```sh
set -eo pipefail
for name in weights dimensions interior boundary matrices family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Weights](weights.txt) uses rational arithmetic to split a decreasing weight into triples and singles and checks rounding of a convex combination by pairing integral step functions. The chosen steps test divisibility and do not assert minimal invariant degrees.
* [Dimensions](dimensions.txt) checks normalization room, the growth exponents and the allowed lengths of the interval.
* [Interior](interior.txt) checks the parity choice, degree equalities and cofactor congruences at synthetic counts.
* [Boundary](boundary.txt) tests the change of the two row degrees, the twist and the central congruence for imposing the labels in sequence.
* [Matrices](matrices.txt) checks cyclic matrix pivots, invariance under additions, determinant covariance and the triangular derivative blocks.
* [Family](family.txt) verifies the full contraction rank in the twenty-column example, computes the quintic multiplicities and checks both families.

These diagnostics do not establish the asymptotic comparison or certify its earlier project inputs.
