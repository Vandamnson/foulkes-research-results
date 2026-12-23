# A profile of column heights for the ordinary Foulkes comparison

[Proof draft](Profile.md) · [Ordered weights](Profile.md#2-the-incidence-calculation-on-the-invariant-row) · [Positive source family](Profile.md#5-positive-source-at-the-boundary) · [Internal review](REVIEW.md)

For $b>a$, $\lambda\vdash ab$, $L=\ell(\lambda)\le a$, $B=\lambda_2$, $3\le q=\lambda_3<L$, the draft proposes the ordinary inequality whenever
$$
                  2B+2\sum_{j=d+1}^q\lambda'_j\le (L-d)^2
                         \qquad (0\le d\le q).
$$
This includes the [previous range](../binary-all-rows/AllRows.md) and allows $q/L$ to approach one. The test uses all column heights through $q$. A simpler sufficient pair is $2B\le(L-q)^2$ and $|\nu|+2q\le q(L-q)$ for $\nu=(\lambda_3,\lambda_4,\ldots)$. The [asymptotic consequence](Profile.md#6-the-height-of-a-possible-failure) holds when $L-q\ge\epsilon a$ for fixed positive $\epsilon$ and sufficiently large $a$. There is no numerical onset for that consequence. The finite criterion has no asymptotic hypothesis. Independent mathematical review is pending and the full conjecture remains open.

## Reproduction

Use Python 3.9 or later with assertions enabled. From this directory run the following checks, using only the standard library and project files.

```sh
set -eo pipefail
for name in profile_test incidence_test ordinary ordered
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [profile_test.py](profile_test.py) computes the minimum from rows and columns, checks the simpler bound and tests the example family. [Output](profile_test.txt).
* [incidence_test.py](incidence_test.py) checks estimates after taking divisors of forms with repeated roots and compares full characters using three constructions. [Output](incidence_test.txt).
* [ordinary.py](ordinary.py) computes ordinary multiplicities at ten boundaries with $2q\ge L$ and a genuine cap correction on each side. [Output](ordinary.txt).
* [ordered.py](ordered.py) tests the new estimate in the ordered resolution, using full characters of the diagonal and divisor complexes. [Output](ordered.txt).

The checks use [diagonal.py](../binary-diagonal/diagonal.py), [cluster.py](../common-roots/cluster.py), [equations.py](../binary-incidence/equations.py), [two_sites.py](../binary-incidence/two_sites.py), [terms.py](../binary-pairs/terms.py) and [increments.py](../binary-tableaux/increments.py). The [checks for the transfer argument](../binary-all-rows/README.md) are separate.
