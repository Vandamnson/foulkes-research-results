# Two rows at odd height

The [proof](Proof.md) proposes the ordinary comparison for $b>a$, $a$ odd, $\ell(\lambda)=a$, $\lambda_2=a+s$ with $s\ge2$ and
$$
             3P+s\le3a-7,\qquad P=\sum_{i=2}^a(\lambda_i-a)_+ .
$$
There is also a stronger condition involving the distribution of the tail. No extra first-row, last-row or gap hypothesis is required for the displayed bound. When $\lambda_3\le a$ it reaches $s=\lfloor(3a-7)/4\rfloor$. The proof includes an infinite family missing both extra hypotheses of the [previous tail bound](../tail-excess/Proof.md).

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in pieri boundary moments coefficients
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [pieri.py](pieri.py) enumerates horizontal strips and tests the two-row inequality. It also checks the integer count in equation (5) over a superset of admissible site profiles.
* [boundary.py](boundary.py) tests the numerical implications through odd $a=141$, the cutoffs for the three types of test and the boundary family.
* [moments.py](moments.py) computes ranks modulo 1009 for translation-invariant polynomial solutions of the moment equations from (8). The first tested kernel is at the Vandermonde degree. These are auxiliary equations and their kernels need not give kernels of the entire one-site map.
* [coefficients.py](coefficients.py) evaluates individual terms of (10) by bordered minors modulo 1009. At two direct and two mixed examples it checks the orientations of the distinguished pair and the indicated vanishings when old positions are used. Mixed derivatives use two formal variables with square zero.

These tests check local implications of the proof. They do not compute or certify all the multiplicities in the stated range.
