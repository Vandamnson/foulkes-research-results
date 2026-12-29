# A quadratic bound on the penultimate row

For $a\ge2$, $g=b-a\ge3$ and $\lambda\vdash ab$ with at most $a$ rows, the [proof draft](Proof.md) proposes injectivity of the symmetrized transfer
$$
       \mathcal M=\operatorname{Av}_b \prod_{\alpha=1}^g\prod_{j=1}^a
          (X_{u_\alpha}\cdot\partial_{X_j})
$$
on type $\lambda$ whenever $\lambda_{a-1}\ge225(g+1)^2$. This implies the ordinary Foulkes inequality in that range, even when the last row is absent. The proof uses the rank-one form of the [coefficient rule](../fixed-centers/Proof.md#71-the-coefficient-rule), builds projections from a symmetric tensor and distributes the additional columns of determinants among several old labels.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in thresholds marks corrections columns
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks cover the following parts of the argument.

* [thresholds.py](thresholds.py) checks sizes, congruences and integer bounds for $3\le g\le500$, including the exceptions at $g=3$. For $g\ge4$ it checks all integer block sizes in the indicated interval purely as dimensions. It also enumerates the equality patterns in the first support estimate through 60 displaced receivers.
* [marks.py](marks.py) compares signed complementary differentiation against square-zero mark expansion on products of powers. It tests 300 examples before averaging over the receiver set, including the falling factorials.
* [corrections.py](corrections.py) constructs the rank-three and rank-four invariants from determinant contractions and differentiates the two corrective polynomials in exact arithmetic. It checks all 48 mixed directions used in rank four.
* [columns.py](columns.py) checks the signs and the cofactor factor $2^g$ in the single-column argument, evaluates a full polarized rank-four block on every possible number of receiver hits, and checks the paired-column product.

The programs test specific identities and numerical bounds. They do not decide injectivity at the dimensions of the theorem. The proof of the uniform statement is mathematical.
