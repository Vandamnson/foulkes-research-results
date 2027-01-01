# Ordinary Foulkes comparison with a common row length

The [proposed theorem](Proof.md) treats all sufficiently large $a$ and every $b\ge a$ when some integer $0\le c\le b$ occurs in all but at most $\tfrac12a^{1/200}$ of the first $a$ rows, including trailing zeros. There is no explicit onset. All exceptional lengths are allowed.

The main proposition uses a separate set of hypotheses, including 500 deficits of size at least $a/20$. It gives $T\ge\exp(a^{0.97})S$ in that regime. At one parity the two multiplicities may both vanish. The reduction to the proposition uses the [distance bound](../leading-rows/Proof.md), the [polynomial-gap corollary](../corner-response/Proof.md) and the [fixed-distance row threshold](../fixed-rank-polynomials/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in orbits ledgers incidence
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* The [orbit checks](orbits.txt) expand signed orbit sums, reverse the encoded choices and test the auxiliary polynomial on the annihilator.
* The [degree checks](ledgers.txt) use integer powers, test the aggregate margins for five cases of the site difference and check distinct correction degrees and pure-power allocations. Their large scales are illustrative.
* The [incidence checks](incidence.txt) test (4) and (6) on 15,496 finite inputs, using the [ordinary Newton recurrence](../linear-output/characters.py) and a separate two-alphabet calculation. These checks use small admissible strip sizes, independently of the asymptotic parameter choices. In 310 instances the lower bound is positive, including two at negative sign.

These are local tests. They do not estimate an onset or prove the unrestricted conjecture.
