# Ordinary Foulkes comparison with an arbitrary common row length

Pad a partition of $ab$ to $a$ rows using zeros. Let $b\ge a$. The [proposed theorem](Proof.md#1-statements) gives the ordinary comparison whenever all but at most $a^{10^{-20}}$ of the rows have the same length, for sufficiently large $a$. The common length may be below, equal to or above $b$, of either parity. The exceptional rows may have any lengths. The threshold on $a$ is unspecified.

The argument here supplies the **odd case above the mean**. For odd $c>b$, put $n=b-a+\#\{i:\lambda_i\ne c\}$. When $n\le a^{10^{-12}}$ the proposed estimate gives
$$
        [s_\lambda]h_b[h_a]\ge
                   \exp(a^{0.99999}) [s_\lambda]h_a[h_b].
$$
For the other cases the deduction uses the [common length bound up to the mean](../sparse-changes/Proof.md), [even lengths above it](../short-row-modes/Power.md) and the [gap bound](../corner-response/Proof.md).

* [Density](Density.md) proves the exterior estimate with no parts above the common length. A determinant and a unitary integral estimate how many vectors from an independent occupation law survive highest-weight projection.
* [Mixed](Mixed.md) allows arbitrary longer rows. A harmonic cofactor construction handles small total excess. An incidence reduction, removal of pairs of letters and a common random addition handle the remaining excess.
* [FixedPower](FixedPower.md) verifies the bounds at the stated rank.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in density_check fixed_power_check ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[density_check.py](density_check.py) checks finite versions of the determinant and group calculations, the harmonic cofactor identities, the thinning probabilities and the operator transformations. [fixed_power_check.py](fixed_power_check.py) checks 40 strict exponent margins with rational arithmetic.

[ordinary.py](ordinary.py) compares both direct coefficients to the alternating exterior harmonic formula in 1,838 instances and tests 182 auxiliary-site inequalities. It reads [incidence.py](../sparse-changes/incidence.py) and [characters.py](../linear-output/characters.py). For example, at $(a,b,c)=(6,8,9)$ and $\lambda=(12,9,9,8,5,5)$, the ordinary multiplicities are 1 and 81. The auxiliary-site lower bound at cutoff 1 is 2.

The finite computations do not certify the asymptotic estimates.
