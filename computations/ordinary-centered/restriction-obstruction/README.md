# Centered restriction can miss the entire source

The [proposed proof](Proof.md) gives an obstruction at **every** pair of integers $b>a\ge4$. Keep the tail $(2a,2^{a-3})$ fixed as $b$ varies and use the first part giving a partition of $ab$. The centered restriction of the capped target fails to contain the actual capped source. The paper gives further families, including [odd determinant powers](Odd.md).

At $(a,b,\lambda)=(4,5,(10,8,2))$ the two spaces inside the unrestricted centered space have dimensions two and three and intersect in zero. [Section 4](Proof.md#4-a-five-by-five-certificate) gives a certificate modulo seven. The ordinary Foulkes inequality holds in this example, and the [two-powers argument](../double-power/Proof.md) covers the entire fixed-tail family above. The obstruction is to this particular map.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in witness virtual moving dimensions rank
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [witness.py](witness.py) checks the five explicit polynomial evaluations and the ordinary dimensions by independent monomial counts.
* [virtual.py](virtual.py) checks the even formula by ordered assignments, both directly at the formal multiplicity $-g$ and by interpolation from nonnegative numbers of extra zero sites.
* [moving.py](moving.py) checks the two odd formulas by taking coefficients in the varying scalar row.
* [dimensions.py](dimensions.py) computes both ordinary and both unrestricted dimensions by [Schur-basis Newton identities](../linear-output/characters.py). The unrestricted computations use a site cap equal to the width of the highest type, which is automatic by the determinant realization.
* [rank.py](rank.py) computes the full intersection by exact elimination. It imports the [sparse elimination routine](../growing-row-sum/growing_restriction.py) and cross-checks the dimensions against the Newton calculation. The largest case takes longer than the other tests.

The [internal review](REVIEW.md) describes the normalization of the centered restriction and the row-sum quotient.
