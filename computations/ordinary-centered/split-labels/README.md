# An all-height bound for ordinary Foulkes by splitting labels

The [main draft](Proof.md) proposes the ordinary characteristic-zero comparison uniformly at all heights and gaps for sufficiently large $K=\lambda_2-a-1$, assuming
$$
              a-1-\lambda_3\ \ge\ (1+\epsilon)h\log h,\qquad
           h=\sqrt{6K}/\pi,\quad\epsilon>0\ \text{fixed}.
$$
This removes the extra size condition for the coefficient one in the [previous bound](../sharp-increment/Proof.md). The onset is ineffective. The proof combines the [exact comparison of marked losses](Exact.md), a [partition estimate](FastGain.md), a [test for growth](Budget.md), and estimates for [changing the scalar weights](Weights.md) while [splitting labels](Splitting.md). An [exact calculation and limit law for two full columns](Tall.md) shows the leading constant one is sharp for the stronger adjacent estimate when the area below row two divided by $h$ tends to infinity. Those examples satisfy ordinary Foulkes.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in batches cap_check fast_gain_check inequalities tall_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [batches.py](batches.py) compares two power-sum calculations for a simultaneous permutation of batches, including several new labels of equal degrees. It checks dimensions, containment and the transverse multiplicity inequality.
* [cap_check.py](cap_check.py) evaluates marked losses at consecutive ranks, compares unrestricted scalar coefficients in two ways, and tests the bound in [Exact](Exact.md). It uses [tails.py](../logarithmic-barrier/tails.py), [example.py](../logarithmic-barrier/example.py) and the import in [transition.py](../logarithmic-barrier/transition.py).
* [fast_gain_check.py](fast_gain_check.py) enumerates the largest-part identity and tests the interval used for the partition estimate. The last three outputs also probe shorter length cutoffs outside the hypotheses of the main argument.
* [inequalities.py](inequalities.py) tests the hook estimates and mean changes with rational arithmetic, the numerical budget and the greedy choice of odd splitting counts.
* [tall_check.py](tall_check.py) checks two Gaussian formulas against each other and, in small examples, against the Newton recursion in [characters.py](../linear-output/characters.py). The two rows at $K=400$ in the [limit law](Tall.md) use exact integers. The later ratios use rounded displays.

All five checks are finite. They cannot verify an asymptotic assertion or give a uniform numerical cutoff.
