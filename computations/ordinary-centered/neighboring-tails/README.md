# Shifting the number of ones in the ordinary comparison

The [draft](Proof.md) proposes all-gap results including equal leading rows for the three families of [free occupied-site modules](../occupied-splitting/Proof.md), extending several ranges. At the last adjacent twist the possible negative factor becomes a sum of two genuine coefficients with the number of ones shifted by two. The weaker range at the beginning of Theorem 1 still leaves a possible equal-row exception. The unrestricted conjecture remains open here. [Internal review](REVIEW.md) is complete. Independent mathematical review is pending.

## Reproduction

Run with Python 3.10 or later and assertions enabled from this directory in the repository.

```sh
set -eo pipefail
for name in neighbors characters boundary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
shasum -a 256 -c SHA256SUMS
```

[neighbors.py](neighbors.py) extends the [direct Euler coefficient calculation](../hook-generators/residue.py) to twist zero. At 364 fixed choices of the remaining columns, starting number of ones and site excess it checks the disappearance of degree $s+1$, independence in degree $s$ and the shift by two in degree $s-1$. The identity tests include instances outside the sufficient ranges. See [output](neighbors.txt).

[characters.py](characters.py) starts from [ordinary Weyl extraction](../root-contraction/involution.py), with a small [cycle check](../common-roots/full.py) and [binary operations](../common-roots/cluster.py). It directly inverts both graded series and tests nonnegativity, the last two generators, absence of the extra degree and the adjacent ordinary comparison. The [output](characters.txt) gives the inclusive site ranges. These tests at the indicated small degrees include the first single-part example gained by using distinct monomials.

[boundary.py](boundary.py) shows a failure of the two-series inversion at $q=6$, $f=N-1$. Separately it computes Schur coefficients in the stable centered algebra via logarithmic differentiation of the monomial product and a Weyl determinant. It checks Lemma 3 through area 11, a sequence of hooks and the centered shape permitted by the shuffle test at the excluded parameters. See [output](boundary.txt).

All tests here are supplementary. Earlier comparison results used in the proof include finite exact checks.
