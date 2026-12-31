# Shifting a matrix integral for larger complement tails

[The proposed proof](Proof.md) extends the [earlier square-root estimate](../first-order-torus/Proof.md) to
$$
 s\ge40,\qquad a\ge 2^{40}s^4,\qquad B\le\min(m/(64s),b/(2^{20}s)).
$$
Here $s=\lambda_1-a$, $t=\lambda_1-b\ge2$, $m=\binom{2s-1}s$ and $B$ counts boxes below row $t$ in the complement of $\lambda$ in $(\lambda_1^a)$. Under these hypotheses the target multiplicity is at least $(1+b/m)^{.746m}$ times the source multiplicity. The proof couples neighbouring highest weights by a partial trace and estimates the change in their multiplicities by shifting a matrix integral. The examples include nonzero sources in both signs with $B/\sqrt b$ tending to infinity.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in coupling tilt wick
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The first two scripts use the character helpers from [the preceding draft](../first-order-torus/branching.py). The checks test coupling supports, character calculations, orbital expansions, Gaussian moments and numerical margins. The full comparison depends on the analytic argument.
