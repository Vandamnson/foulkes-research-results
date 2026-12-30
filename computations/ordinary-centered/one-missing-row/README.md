# A tail bound with one missing row

The [draft](Proof.md) proposes the ordinary comparison for $b=a+g$, $g\ge1$, when $\ell(\lambda)=a-1$, $\lambda_2=a+s$, $s\ge2$, and
$$
   2a\ge25s+30,\qquad P+5s+12\le a,\qquad
   P=\sum_{i=2}^a(\lambda_i-a)_+,
$$
with one of the following additional conditions.

* $\lambda_1-\lambda_2\ge(g+1)a$.
* $a\ge2P_2(g)$ with the nonexplicit polynomial in the [fixed-rank theorem](../fixed-rank-polynomials/Proof.md#the-result).

This includes an explicit family with linearly many copies of $a+s$ at fixed $s$ and two positive parts equal to one.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in signs adjoint bounds restriction
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

[Section 12 of the draft](Proof.md#12-finite-checks) describes the individual checks. In particular, the rank tests in [restriction.py](restriction.py) use the actual hyperplane substitutions, independently of the truncated-power argument in the proof. The calculations concern the coefficient tests and the inequalities used in the construction.
