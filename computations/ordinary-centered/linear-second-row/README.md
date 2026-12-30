# A linear bound on the excess of the second row

The [draft](Proof.md) proposes the ordinary characteristic-zero Foulkes inequality at every $b>a$ for
$$
            \ell(\lambda)-1\le a/50000,\qquad
                    0<\lambda_2-a\le a/2^{36}.
$$
Both allowed parameters can grow linearly. The constant in the second inequality is very small. Section 1 also gives a criterion in terms of the tail area. Keeping constant brackets until after cutting by occupancy allows an entire range of coefficients to move to the opposite step in the fixed-tail comparison. A harmonic quadratic position separates another group of inputs.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in recovery projector bounds
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first two checks import the [exact arithmetic routines](../singleton-angles/angles.py). The recovery check tests the translation equations with constant brackets, the higher occupancy grades and transfers to repeated degrees. The projector check verifies the two correction coefficients using divided powers, compares the projected image with two powers less, and checks simultaneous ranks and the interlacing in (11). The bounds check samples the integer estimates with a fixed seed and includes equality cases. These are finite checks of ingredients.
