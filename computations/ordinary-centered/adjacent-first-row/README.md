# A sublinear first-row threshold at every gap

The [main draft](Proof.md) proposes the ordinary inequality at every height and all $b\ge a$, for sufficiently large $a$ and $\lambda_1\ge a+a^{.999}$. It completes the adjacent case of [the earlier first-row estimate](../two-unit-receivers/Proof.md). Neither the onset nor an injectivity assertion about a specified map is part of the result.

[Two modes](Squeeze.md) treats the case of few high occupations of a selected excess letter, using [prescribed cell removals](Trim.md) for the last row correction. [The receiver argument](UniformReceiver.md) treats many high occupations. In that case several independent positive transfers feed the same set of receivers. A test by the original excess degrees distinguishes their positions after taking the permutation character.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in squeeze_check predecessor_check activation_check uniform_receiver_check rare_interval_check scale_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [squeeze_check](squeeze_check.py) tests the two-mode amplitudes and ladder identities with 72-digit decimal arithmetic for five parameters and occupations through 128.
* [predecessor_check](predecessor_check.py) projects first derivatives on two-by-two matrices through degree 12. It checks the exact norm ratio $m f^\mu/f^\lambda$ on all 2,814 basis columns over 78 removable edges, and the mixed commutator for 200 site-balancing tests.
* [activation_check](activation_check.py) compares the Gram operator with a rank-one change on 890 columns and tests two consecutive increases in contraction rank.
* [uniform_receiver_check](uniform_receiver_check.py) checks the commutator, its positive column term and binomial identities. It also checks full column ranks modulo $1000003$ for two groups acting on common receivers.
* [rare_interval_check](rare_interval_check.py) tests 411,167 possible receiver placements, including minimal corrections using negative letters. It records cases where ordering only by the sum of squares would be insufficient.
* [scale_check](scale_check.py) checks strict comparisons of exponents in thousandths. This only compares the powers. No finite example verifies the limiting estimates.
