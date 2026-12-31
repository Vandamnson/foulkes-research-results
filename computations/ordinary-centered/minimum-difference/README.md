# The first nonzero difference at every height

Research drafts developed with OpenAI Codex. For $2\le a<b$ put $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$. Fix a height $3\le L\le a$.

* The [minimum formula](Proof.md) gives the least cost of a nonzero difference for **every positive increasing weighting** of the residual rows $\beta_i=\lambda_{i+1}-1$. It also determines all coefficients on that layer. They are nonnegative. At equal prices the first difference appears at $a+L-1$ boxes below the first row, uniquely at $(ab-a-L+1,a-L+3,2^{L-2})$, with value one.
* [Two padding parameters](Padding.md) extend the [one-box identity](../weight-faces/Embedding.md). Arbitrarily long sequences of equalities can be followed by a difference equal to any prescribed symmetric plethysm coefficient. This gives hardness of strictness on adjacent families even with very small tail excess, or with almost all rows of length two.

The argument gives a boundary description of the support. The sign of the full difference requires additional information. No priority claim is intended.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in minimum padding
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [minimum calculation](minimum.py) checks the unit, tied and unequal cost formulas against ordinary Schur counts in the [record](minimum.txt). It uses 3,706 coefficient pairs and tests 7,010 choices of parameters and costs. The [padding calculation](padding.py) includes 494 pairs, 452 comparisons for persistence and 22 checks by full ordinary alternants. See the [examples](padding.txt). The coverage of these finite tests is separate from the proposed proofs.
