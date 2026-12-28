# A binary multiplication kernel and tails beginning with two fours

The [draft](Proof.md) compares the kernels of polynomial multiplication in the two orientations of a binary character formula. An [exterior-power estimate](Exterior.md) handles the final summand.

In the ordinary Foulkes problem the calculation supplies the sign of the extra term for tails consisting of fours and twos in the [earlier decomposition](../four-splitting/Proof.md#1-binary-multiplicities). The [resulting comparison](Proof.md#1-two-results) covers $\lambda_3=\lambda_4=4$ at every gap of at least two, as well as adjacent orders with unequal leading rows. A range of adjacent equal-row multiplicities is still open in this argument.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later, assertions enabled. The Python checks use the standard library and the neighboring research directories.

```sh
set -eo pipefail
for name in arcs ends five identities narrow other
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The following checks are part of the proof.

* [arcs.py](arcs.py) checks the rational bounds for the integrals and dimension ratios. See [output](arcs.txt).
* [ends.py](ends.py) checks the two exterior inequalities through odd length 257 using [Gaussian and string operations](../two-column-splitting/binomial.py). See [output](ends.txt).
* [narrow.py](narrow.py) checks the small exterior indices by univariate forward differences. See [output](narrow.txt).
* [other.py](other.py) checks the exceptional Gaussian ranges in the adjacent calculation using [the exterior routine](../adjacent-twists/spectrum.py), [weight subtraction](../adjacent-twists/short.py) and [Gaussian products](../odd-exterior/gaussian.py). See [output](other.txt).
* [five.py](five.py) checks twist one on five sites using those Gaussian routines, [the quartic count](../adjacent-twists/verify.py), [ordinary Weyl extraction](../root-contraction/involution.py) and [binary operations](../root-contraction/cluster.py). The ordinary calculation also loads [cycle operations](../common-roots/full.py) and [weights](../common-roots/weights.py). See [output](five.txt).

[identities.py](identities.py) is a supplementary check of the polynomial identities and 550 comparisons in the indicated ranges. See [output](identities.txt). The proof also invokes earlier drafts that include their own finite checks.
