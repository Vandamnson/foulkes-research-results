# Ordinary comparison at an even common length above the mean

For $b>a$ and a partition $\lambda$ of $ab$ padded to $a$ rows, choose an even $c>b$. The [proposed theorem](Power.md) gives
$$
   \#\{i\le a:\lambda_i\ne c\}\le a^{10^{-20}}
    \quad\Longrightarrow\quad [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
for all sufficiently large $a$. The exceptions can have any lengths. This supplies a fixed positive exponent, with no numerical threshold on $a$.

[Start here](Proof.md) for the reduction, the subpower statement and the common ground multiplicity bound. The key distinction is how much total excess lies above $c$ and how many degree-$d$ monomials the long rows of the complementary partition support.

* [Large total excess](LargeReverse.md) uses auxiliary sites and a relative trace estimate. For inner degrees below 17 the corrections finish directly.
* [Few monomials](Narrow.md) transfers a whole space of short highest vectors. After normalization, the determinant charge on each intermediate letter is just the width of the short partition. Independence over the ground algebra permits multiplication and a Littlewood–Richardson selection.
* [Many monomials](Wide.md) uses a [single short highest vector](Tail.md) and encodes choices in the added coordinates.
* [Tracking powers](Power.md) quantifies the two cuts and the loss estimates.

This draft uses earlier results on the [gap](../corner-response/Proof.md) and [fixed distances from the bottom](../fixed-rank-polynomials/Proof.md) in its final reduction. The [evaluation and relative weight estimates](../symmetric-tensor-evaluation/README.md) enter the constructions. See also the [earlier common length comparison](../sparse-changes/Proof.md) for $c\le b$.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in tail_check slice_check mode_check large_reverse_check ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

Five test programs accompany the draft. Run inside the repository so that [ordinary.py](ordinary.py) can read [incidence.py](../sparse-changes/incidence.py) and [characters.py](../linear-output/characters.py).

* [tail_check.py](tail_check.py) checks skew tableaux, symmetric matrices and Pfaffians, mode dimensions and orbit normalization.
* [slice_check.py](slice_check.py) tests the four ordered substitutions, intermediate scaling and the denominator of alternating columns.
* [mode_check.py](mode_check.py) counts available modes and tests recovery of balanced choices even when fillers overlap the original atoms.
* [large_reverse_check.py](large_reverse_check.py) checks the site counts, sorted corrections, both inner-degree ranges and list recovery.
* [ordinary.py](ordinary.py) compares 2,731 pairs of ordinary plethysm coefficients with the alternating formula for the mixed harmonic character. It also tests 857 auxiliary-site lower bounds. For instance $(a,b,c)=(7,9,10)$ and $\lambda=(17,10,10,10,8,6,2)$ give $(S,T)=(33,14384)$ and lower bound 191 at cutoff 2.

These finite tests check particular identities and numerical steps. They cannot establish the asymptotic claims.
