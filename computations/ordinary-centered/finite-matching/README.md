# A polynomial threshold for the third-to-last row

The [draft](Proof.md) proposes an explicit injectivity theorem for the transfer $\mathcal M$ from $\operatorname{Sym}^a(\operatorname{Sym}^b V)$ to $\operatorname{Sym}^b(\operatorname{Sym}^a V)$, over $\mathbb C$. With $a\ge3$ and $g=b-a\ge3$, the proposed sufficient condition for a partition of length at most $a$ is
$$
                         \lambda_{a-2}\ \ge\ (g+10)^{2^{578}}.
$$
It implies the ordinary multiplicity inequality in this range. The last two rows may both vanish.

The new argument excludes a product of $(g+10)^{2^{575}}$ disjoint pair omissions in the transfer kernel. It uses seven stages of tests on tensors of degree at most three, a first-order correction of the candidate receiver directions, and descent by the number of exceptional arguments. Combining this with the [bounded matching result](../bounded-matching/Proof.md) removes its matching hypothesis. The exponent is a coarse upper bound and is far beyond a practical numerical cutoff. No estimate linear in $g$ for the matching number is claimed.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in strata pivots directions newton coefficients descent envelope
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks cover the seven stages, the single-column ideals, mixed cubic contractions, first-order corrections, signs and cofactor substitution, the degree schedule, and the size estimates. The finite-field calculations are diagnostics of particular identities. No check runs the full transfer at the stated threshold.
