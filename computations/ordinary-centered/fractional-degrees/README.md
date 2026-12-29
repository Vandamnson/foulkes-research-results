# Redistributing degrees in repeated determinant products

The [draft](Proof.md) studies products of determinants surviving modulo a permutation-invariant ideal. When a finite list of templates repeats jointly, one can redistribute any ordinary degree among smaller degrees with rational multiplicities, up to a common multiple. The replacement preserves the individual center degrees after scaling and repeats jointly with the old templates in the presence of a fixed multiplier.

If $\rho_t$ is the largest asymptotic number of labels of degree at least $t$ per determinant, then outside a fixed number of exceptional labels the mass at those degrees is at most $t\rho_t k+O_t(1)$ at order $k$. The sequence $t\rho_t$ decreases weakly to an integer $e$. The error $\rho_t-e/t=O(t^{-2})$ has the best possible order in general. The results constrain possible failure families in the adjacent problem.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in redistribution tails
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [contraction check](redistribution.py) verifies one-factor identities by exact real and imaginary parts, rational mixtures, and a concrete redistribution with a common center. The [tail check](tails.py) expands rank-two products in the square-zero quotient on six labels and verifies the attaining construction through threshold 80. The outputs are [redistribution.txt](redistribution.txt) and [tails.txt](tails.txt). These are finite diagnostics. The general arguments appear in the draft.
