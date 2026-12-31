# Fixed-tail monotonicity near the second-row threshold

Fix $a$ and the tail $\mu$ below the first row. Let $D_b$ be the multiplicity of $(ab-|\mu|,\mu)$ in $h_b[h_a]-h_a[h_b]$. The [main draft](Proof.md) proposes that $D_b$ is nondecreasing at **every consecutive pair of legal orders** $b-1,b\ge a$ if
$$
                    a\ge2^{40000},\qquad \mu_1\le a+a^{1/50}.
$$
More generally a step at $b\le\mu_1$ is covered if $(\mu_1-a)(b-a)\le a^{1/25}$. Steps at $b>\mu_1$ are automatic. The threshold is explicit and very large.

The diagonal starts with difference zero whenever $|\mu|+\mu_1\le a^2$. Otherwise the initial legal order still needs its own comparison. In the indicated range the argument reduces the question for each tail to its initial order, and earlier estimates handle many of those initial orders too.

The proof combines [an earlier increment bound](../growing-excess/Proof.md) with a long-first-row estimate at $a\ge2^{48}$ that uses [direct transfers](Small.md). Further results include [removing a height restriction](Angles.md) and [a quantitative comparison of the increments](Near.md) with a factor depending on the gap.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in endpoints increments restriction transfers angles joint duality weights
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The restriction check also uses the repository's [small complement calculation](../dual-count/small.py), [Newton recursion](../omission-count/newton.py), [determinants](../second-width/vertices.py) and [monomial routines](../second-width/monomials.py). Run it in a checkout containing those directories. These are exact finite tests of particular formulas and examples. They do not verify the general mathematical arguments.
