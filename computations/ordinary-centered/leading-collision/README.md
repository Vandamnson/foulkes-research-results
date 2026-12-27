# The first nonzero coefficient at a pair of equal arguments

[Proof](Proof.md) · [Internal review](REVIEW.md)

This note studies the two-operator lift at $b=a+1$ for $\lambda$ of length $a$ and last part one. Suppose a lost alternating input first has a nonzero term of order $r\ge3$ at two coinciding arguments. The proposed theorem says that applying the derivative determinant $r$ times to that coefficient gives zero. The proof retains a free tangent direction and then uses two coefficients of a polynomial identity in the direction parameters.

For each odd $a\ge5$ it gives rank at least $(a-1)/2$ on the type $(2a+1,(a+1)^{a-2},1)$ before removing the first column. The construction detects a subspace of dimension $(a-5)/2$ on which the first derivative and the evaluation at two equal arguments are both zero. The ordinary comparison on this particular type was already known in this project. The unrestricted conjecture is open here.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks use only the standard library. Run these in the current directory in a shell supporting pipefail.

```sh
set -eo pipefail
for name in polarized orders frames
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [Determinants](polarized.py) computes (8) directly by expanding the derivative determinants. The [counts](polarized.txt) include all parameter monomials at each indicated size.
* [Orders](orders.py) uses rational interpolation of the cofactor formulas on a frame and also evaluates the mixed derivative at coincidence modulo 10009. The [values](orders.txt) include the cancellation in the extra combination in Section 5.
* [Frames](frames.py) calculates the actual two-operator lift on the displayed vectors modulo the determinant relations, at $a=5,7,9$. See the [evaluation matrices](frames.txt). The check uses a finite-field specialization of the Gaussian integers. It proves independence in these three cases.

These tests are finite checks on a proposed argument. Independent review remains pending.
