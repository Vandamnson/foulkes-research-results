# Sharing quadratic factors in the ordinary Foulkes comparison

[Proof draft](Proof.md) · [Two exact divisions](Proof.md#3-two-divisions-on-the-first-column) · [Growing strict family](Proof.md#7-a-strict-family-at-the-lower-width) · [Internal review](REVIEW.md)

For $b=a+1$, $\lambda\vdash ab$ and $g=\sum_{i<a}(b-\lambda_i)_+$, the draft gives the ordinary comparison
$$
                2b\ge9g+20\quad\Longrightarrow\quad
                [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$
The proof at odd width uses alternation in the first column to divide the [earlier harmonic lifts](../binary-brackets/Proof.md) by common quadratic factors. The [even estimate](../column-derivatives/Proof.md) remains $b\ge3g+10$. The proof and its earlier inputs await independent review and formal verification. The unrestricted conjecture remains open in this work.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks use the standard library and two earlier calculations for [lists](../binary-brackets/budget.py) and [pairing](../binary-brackets/determinants.py).

```sh
set -eo pipefail
for name in small sharing split
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Calculation | Scope |
|---|---|
| [Small parameters](small.py) | [6,449 lists](small.txt), checked by two enumerations and two subset recurrences. This is the finite part of the proof. |
| [Sharing](sharing.py) | [4,900 pair identities and 225 alternating determinants](sharing.txt) |
| [Degree estimates](split.py) | [126,859 numerical tests](split.txt), 10,000 placements, the quartic pairing and 100 family parameters |
