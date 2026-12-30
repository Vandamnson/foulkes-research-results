# Odd adjacent injectivity at every fixed distance from the bottom

The [first part](Proof.md) and [second part](Square.md) propose that for odd $b=a+1$ and every fixed $r\ge1$, the one-letter transfer is injective on all source types with $\lambda_{a-r}\ge B_r$. The thresholds are nonexplicit for $r>1$.

The first part reduces the problem to lists of tensors simultaneously at most linear in some common direction. The second part lifts the earlier two-variable tests by recovering a plane from quadratic, cubic and higher probes. Sections 8–9 compute the contribution when a cubic probe is the receiver and another probe is unmarked.

Together with the [even descent](../adjacent-descent/Proof.md), [gap-two proof](../two-color-transfer/Proof.md) and [polynomial row thresholds](../fixed-rank-polynomials/Proof.md), this gives a specified family of maps at every positive gap with a sufficient polynomial threshold in the gap for each fixed $r$. At even adjacent width one uses the exchange correction. The dependence on $r$ is uncontrolled.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in pieri balance graphs jets exchanges
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The checks cover incident frames and Pieri projections, degree counts, contraction spans, binary coefficients, the mixed Taylor terms of the recovered plane and the final exchange formulas. They test specific parts of the argument. They do not establish the general theorem by computation.
