# Two-sided rectangle comparisons by a matrix integral

Let $a<b$, $\lambda\vdash ab$ with at most $a$ rows, $q=a+s\ge b$, $t=q-b$, $m=\binom{2s-1}s$. Count the total deviation from width $q$ among the first $a-t$ rows by $D=\sum_{i\le a-t}|\lambda_i-q|$. The [proof draft](Proof.md) proposes
$$
 T\ge (1+b/m)^{.746m}S
 \qquad\text{if}\qquad
 s\ge40,\quad a\ge 2^{40}s^4,\quad D\le\min(m/(64s),b/(2^{20}s)).
$$
The total deviation counts both missing and excess boxes. The two shapes can vary independently at fixed feasible areas. The first row may exceed the chosen width.

* [Extraction](Extraction.md) gives an exact alternating character formula for a signed list of row lengths.
* [Harmonics](Harmonics.md) gives a second derivation and a lower bound from two systems of equations in ordinary letters or four in mixed letters. Its last example tests the need for the mixed cut conditions.
* [The comparison](Proof.md) estimates both costs with the [shifted matrix method](../shifted-matrix/Proof.md). It includes a criterion for positive source multiplicity and treats $q=b$ in §6.
* [The exterior appendix](Exterior.md) extends the nonvanishing estimates to examples in which the fraction of occupied monomials tends to one.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in check_identity neighbors boundary exterior
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The scripts use helpers from [mixed complements](../mixed-complements/characters.py), [shifted matrix estimates](../shifted-matrix/coupling.py) and [the original torus integral](../first-order-torus/branching.py). The saved transcripts are [identities](check_identity.txt), [couplings](neighbors.txt), [boundary cases](boundary.txt) and [exterior powers](exterior.txt). The finite checks do not prove the analytic statements.
