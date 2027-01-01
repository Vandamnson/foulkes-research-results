# A bound on the distance from the square

The [proposed proof](Proof.md) gives the ordinary comparison for every fixed $\eta>0$ and all sufficiently large $a$, uniformly in $b\ge a$, if $\sum_{i=1}^a|\lambda_i-a|\ge a^{1+\eta}$. Thus every sequence of counterexamples would have total deviation $a^{1+o(1)}$, counting both the missing and excess boxes. In particular $\lambda_1=a^{1+o(1)}$.

The central proposition treats any fixed number of leading rows separated from the variation below them. It gives a multiplicity ratio bound in that regime, including the example in the introduction at gap one. The deduction for all diagrams also uses the earlier [polynomial-gap](../corner-response/Proof.md), [absolute row](../absolute-rows/Absolute.md) and [middle-interval](../middle-interval/Proof.md) results. No numerical onset is supplied.

See the [internal review](REVIEW.md). Independent mathematical review and formal verification are pending. The unrestricted conjecture remains open here.

## Reproduction

Run in this repository directory with Python 3.10 or later and assertions enabled. The checks use only the standard library.

```sh
set -eo pipefail
for name in branches distance fixed_check
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

The tests use exact arithmetic. The stored outputs are [signed branches](branches.txt), [distance and example](distance.txt) and [construction](fixed_check.txt).

* `branches.py` evaluates skew characters on cycle types using Jacobi–Trudi. It checks signed multiplicities against the enumeration of refinements by colors, and separately checks the terminal branching identity.
* `distance.py` checks the gap-one family using compressed lists and tests center and distance inequalities on all 210,456 partitions in the indicated small ranges.
* `fixed_check.py` tests rectangular and annular encoding, the slot and suffix Casimir formulas, monomial exchanges, terminal strips, leading corrections, detector sets, degree budgets, projective ratios and simultaneous donor coefficients. The finite budgets use prescribed scales to exercise the bookkeeping and do not simulate the asymptotic choice of parameters.

These checks test individual steps. They do not certify the argument for unbounded ranks or degrees.
