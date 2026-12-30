# Comparing ordinary multiplicities with at most two added sites

The [proof draft](Proof.md) proposes the ordinary comparison at **every positive gap** $b-a$ for full-height labels $\lambda\vdash ab$ with
$$
 \lambda_2=a+s,\quad s\ge2,\qquad
                   2s+\sum_{i=3}^a(\lambda_i-a)_+\le a .
$$
For instance, when $\lambda_3\le a$ this covers all second parts from $a+2$ through $\lfloor 3a/2\rfloor$. There is no condition on the gap relative to $s$ and no extra lower bound on $\lambda_1$.

We compare with the space obtained by adding one or two sites. An order-of-vanishing argument separates the first space from earlier contributions. When that separation is unavailable, a bound on the earlier terms shows they are absent. A direct two-site projection then suffices.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in finite independent tests cutoff
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

## Checks

* [finite.py](finite.py) gives the [thirteen comparisons](finite.txt) used in Section 6 by the character recurrence described there. For the ten cases through $a=6$ the two original plethysms are evaluated separately.
* [independent.py](independent.py) rederives [the same thirteen pairs](independent.txt) from permutation cycle classes and skew Jacobi–Trudi determinants. It uses the first log only to compare answers.
* [tests.py](tests.py) evaluates the one-site and two-site functionals using bordered determinants over the field of 1009 elements. For the latter it also evaluates the full projection at the diagonal, verifies vanishing with other distinguished sites and compares with (9). The [observed ranks](tests.txt) attain the Newton counts for the bounded highest spaces in 36 positive tests, totaling 79 dimensions.
* [cutoff.py](cutoff.py) evaluates (4) on lines passing through a zero of the lower means. Coefficients of orders below $n$ recover the [full expected ranks](cutoff.txt) in 182 positive tests totaling 403 dimensions. At the exception $j=n=s=2$ the restricted rank is zero on a one-dimensional space.

The last two are diagnostics. They sample the indicated coefficient maps directly, including some parameters outside the theorem to test individual steps. All modular ranks are lower bounds in characteristic zero by reduction of integer evaluations. Only the first check is required by the proof.
