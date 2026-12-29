# Uniform detection by repeating products of determinants

The [draft](Proof.md) proposes that from every sufficiently large surviving product of determinants one can set aside a bounded number of labels, keep the rest in their original places, and refill to obtain an arbitrarily repeatable product of the same order. If all but a fixed number of column degrees are bounded, a version with prescribed shared labels changes only a bounded number of individual entries.

For the [ratios $\rho_t$](../fractional-degrees/Proof.md#1-statement), after removing the $H$ largest degrees the mass at degrees at least $t$ is at most $t\rho_t k$, simultaneously for every order $k$ and threshold $t$. This removes the threshold-dependent error. The central algebraic argument is a uniform bound on the derivative order needed to detect a polynomial modulo an ideal on lists of symmetric tensors with contractions.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in derivatives templates
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [derivative tests](derivatives.py) use a nonradical monomial model with zero, one and two designated centers. They also check the implication for disjoint factors in a separate monomial ideal. The [template tests](templates.py) expand all products on five rank-two columns of orders two through seven. In the quotient by the intersection over $h$ of $(y_i:i\ne h)^2$, all but one determinant of a surviving product must use a common label, and $\rho_t=1/t$. One can achieve this ratio by taking $t$ copies of one bracket per template with only one end shared across templates. The recorded outputs are [derivatives.txt](derivatives.txt) and [templates.txt](templates.txt). These finite calculations do not prove the general theorem.
