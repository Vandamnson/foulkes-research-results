# Equations on forms with a linear factor

The [main draft](Proof.md) studies equations of degree $d+1$ on degree-$d$ forms vanishing on every form having a linear factor. It proposes vanishing for odd $d$ and, for even $d$, exactly a single rectangular type at full length $d+1$. The only possible additional types have between six and $d$ rows and require even $d\ge10$.

The main inputs are [full-height descent](Descent.md), a [two-donor lemma](Pair.md), the [rank endpoint](Endpoint.md), the earlier [two-factor theorem](../two-linear-factors/Proof.md) and a [finite four-receiver certificate](Four.md) for the last step in degrees six and eight. The full-height proof also covers a labelled marked transfer.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in four_receivers critical_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The [certificate](four_receivers.py) uses [rational pattern formulas](chains.py) at two primes with different implementations of symmetry. The [direct check](critical_check.py) instead expands degree-$d+1$ monomials on linear multiples. It checks six weights by sparse modular elimination. The direct check is independent evidence and is not used in the proof.
