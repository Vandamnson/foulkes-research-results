# Ordinary multiplicities with a variable number of missing rows

The [proposed theorem](Proof.md) compares $h_a[h_b]$ and $h_b[h_a]$ at $b=a+g$ and length $a-m$ for a range of second parts $q=a+s$ with $s\ge2$. For fixed $m$ the sufficient lower bound on $q$ is linear in $J(s-1)$, with $J$ given by the cutoffs in Section 1. The explicit version requires $\lambda_1-q\ge(m+g)a$. A separate alternative uses a nonexplicit polynomial threshold. The [companion proof](Direct-blocks.md) gives the common reduction and another width bound.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in Cartan-check Direct-blocks-check Ordered-blocks-check generators ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

- The two Cartan tests in [Cartan-check.py](Cartan-check.py) and [Ordered-blocks-check.py](Ordered-blocks-check.py) compare alternating differentiation with the restricted line in 50 and 24 instances.
- [Direct-blocks-check.py](Direct-blocks-check.py) checks the coverage of separated words, cyclic omitting patterns and the arithmetic of the companion estimate.
- [Ordered-blocks-check.py](Ordered-blocks-check.py) also tests 95,928 exchange costs, 455 maximizing orders, 504,000 determinant terms and 336 parameter tuples for the linear estimate.
- [generators.py](generators.py) implements the exterior formula for the one-marker maps. It tests 207 nonzero generators, 1,281 contraction identities and a common nonzero derivative ratio at each of ten choices of rank, threshold and level.
- [ordinary.py](ordinary.py) checks the shape and parameters in 162 instances at the threshold. Separately, it computes 36 small comparisons for the family in Section 1 by the Newton identities and the ribbon rule for the power-sum substitutions. The small instances lie below the width bound. The [counts](ordinary.txt) give both multiplicities.

The finite checks treat parts of the argument and examples. They cannot establish either infinite range.
