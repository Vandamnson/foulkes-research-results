# A square root and logarithm bound at every height

The [main argument](Proof.md) proposes an ordinary Foulkes comparison in characteristic zero for $b\ge a\ge4$. Set $K=\lambda_2-a-1$ and $E=a-1-\lambda_3$. A sufficient condition is
$$
       E\ge\max\{2^{18},4\lceil\sqrt K\rceil\lceil\log_2(K+1)\rceil\},
$$
with the second term zero for $K\le0$. In particular the allowed second row can grow as $a^2/(\log a)^2$ if the third stays below a fixed fraction of $a$. There is no bound on the gap $b-a$.

[Testing the first row](Row.md) controls the terms with large scalar powers by using one missing site in each raw coordinate. [The scalar comparison](Scalar.md) uses a positive recurrence for partitions, a slide of a standard tableau and a count of errors due to the finite first row.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in arithmetic growth tableaux row_ranks
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Arithmetic](arithmetic.py) checks 10,710 parameter choices including endpoints, the changes of parameters in propagation, and the three linear consequences.
* [Partition growth and slides](growth.py) verifies the numerical bounds with rational arithmetic, exhausts slides through size eleven and tests the major-index series, the repeated-largest-part construction and the product factorization.
* [Tableaux](tableaux.py) checks the two unrestricted counts and signed finite corrections in small degrees, including cases in which the invalid tableaux occur at the degree being subtracted.
* [Row ranks](row_ranks.py) computes ranks by exact integer elimination for ten small high-generator spaces. These test the isolated row calculation, without requiring the global numerical hypotheses. See the [rank conventions](REVIEW.md#rank-conventions).

These checks test components of the argument. They do not enumerate the large representations in the theorem.
