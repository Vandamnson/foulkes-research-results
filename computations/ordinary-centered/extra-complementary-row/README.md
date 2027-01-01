# The extra row in the ordinary Foulkes comparison

For $b\ge a$, $\lambda\vdash ab$, put $E=a-1-\lambda_3$, $K=\lambda_2-a-1>0$. The [proposed bound](Proof.md) is
$$
        E\ge(160+\epsilon)(K^2/a)^{1/3}\quad\Longrightarrow\quad
             [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
$$
for each fixed $\epsilon>0$ and all sufficiently large $a$, uniformly in height and gap. In particular every positive constant on $\sqrt K$ suffices eventually. The asymptotic application uses the [polynomial-gap draft](../corner-response/Proof.md) and has no numerical onset.

The [finite theorem](Proof.md#1-statements) instead gives numerical conditions using the number of short rows. Its [example family](Proof.md#a-family-satisfying-the-finite-test) has positive source, growing height and a growing number of missing rows. There $K=a-1$ and $E=200(a-1)^{1/3}$.

The proof studies centered restriction at cap $a-1$ and the dimension gained at cap $a$. Complementing the transverse diagram introduces an additional row. We use [interpolation with minors](Flags.md) and [regrouping of exponent classes](Orbits.md) to bound the gain, including the multiplicity cost when different inputs have the same output.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in assignment bounds characters minors
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks test the finite inequalities and representation identities in the proof. The large example parameters are evaluated in compressed form, without computing their plethysm dimensions.
