# Mixed differences and the ordinary Foulkes comparison

[Proof](Proof.md) · [Coinvariant comparison](Proof.md#21-comparing-successive-filtrations) · [Finite formula](Proof.md#31-finite-boundary) · [Internal review](REVIEW.md)

Keep $(B,\nu)$ fixed below the first row, write $p=|\nu|$, and let $D(a,b)$ be the coefficient of $s_{(ab-B-p,B,\nu)}$ in $h_b[h_a]-h_a[h_b]$. An illegal label has coefficient zero. Put
$$
       I(a,b)=D(a,b)-D(a,b-1),\qquad M(a,b)=I(a,b)-I(a-1,b).
$$
The proposed theorem is that $M(a,b)\ge0$ for $b>a\ge a_0$, $p\le\epsilon a$ with absolute constants $\epsilon>0,a_0$. It allows every legal second row. It also gives the first positive coefficient, the full eventual support and an explicit fraction $1/128$ in the regime $(B-2a-b)_+=o(a^2)$. The constants for all second rows and the onset in the latter regime are not numerical. The [preceding comparison](../all-second-rows/README.md) studied the sign of $I$.

The [finite theorem](Proof.md#11-support) needs no onset. For $2\le p\le a$, $B\le3a+b-3p$ and all four labels legal, it expresses $M$ by a positive series with an explicit correction of at most one. For example, for $\nu=(p)$ the series starts with one at $B=2a+b-1-2p$. The first correction occurs $a+1-p$ places later.

[Proposition 3](Proof.md#21-comparing-successive-filtrations) gives a separate inequality on centered coinvariant characters in every degree. One can change the number of sites while controlling the scalar polynomial degree needed to mark the new site. It gives a sign for every pair in a signed formula for $M$. The pairs alternate, and fixing the smaller index can still give a negative sum. An exact example is included. The unrestricted ordinary conjecture remains open in this work. All statements are in characteristic zero. Independent mathematical review and formal verification are pending.

## Reproduction

Use Python 3.10 or later with assertions enabled. The programs use the standard library and [successive-orders](../successive-orders/README.md), [linear-area](../linear-area/README.md), [binary-asymptotics](../binary-asymptotics/README.md), [common-roots](../common-roots/README.md) and [polarized-quotient](../polarized-quotient/README.md). Run from this directory.

```sh
set -eo pipefail
for name in front steps coinvariants interpolation signed
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Support](front.txt) evaluates the first coefficients for 183 noncolumn types through degree 11. The calculation uses power sums, principal specialization and the removal of the even and odd rows.
* [Mixed differences](steps.txt) evaluates 90,212 labels, including 31,121 with $B-2a-b+1\ge a^2$. The finite formula is checked before the correction 20,028 times and at it 401 times. A separate calculation of the full plethysms checks 1,702 labels at $p=a-1,a$ with $\ell(\nu)\le4$. The two additional small-order zeros in the record concern the eventual strictness rule.
* [Coinvariants](coinvariants.txt) compares graded invariant spaces to the free algebras, tests both sides of the scalar filtration bound and checks the negative coefficient before taking cumulative sums. It uses symmetric group characters through transverse degree eight and up to seven sites.
* [Interpolation](interpolation.txt) keeps the cap parameters and transverse power sums independent over a prime field. It checks the width step, vanishing on columns, changes of the count variable, and the recursion removing the last alternating factor.
* [Pair reconstruction](signed.txt) checks (12) on 2,450 labels, including 1,435 above the first correction, and verifies the negative partial sum at $(14,15)$.

The checks cover these finite inputs. They do not certify the asymptotic estimates.
