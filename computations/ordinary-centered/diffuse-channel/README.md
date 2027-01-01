# An occupation test at every gap

The [main draft](Proof.md) gives a sufficient condition for ordinary Foulkes positivity, expressed entirely on the original harmonic source. Under its shape and gap hypotheses, a large subspace with very little weight above a small occupation cutoff implies a multiplicity gain of at least $\exp(a^{.56})$. The [local operators](Operators.md) and [additional letters and labels](Tags.md) implement the construction. The test allows ties immediately above the selected excess row and does not assume bounded rank for either lower alphabet.

The preceding [site bound](../site-occupation-bounds/Proof.md) changes the permutation symmetry and cannot by itself verify the hypothesis. Neither this test nor its finite calculations establish the hypothesis in general.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in diffuse_check letters
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first check builds normalized monomial matrices for both isometries in small dimensions. The second tests replacement by several new letters including gap one, the phase and variance calculations, and finite label separation in a reduced alphabet. It also records some strict exponent comparisons. The dimension and projection arguments are mathematical, and the finite tests do not give a threshold for the asymptotic statement.
