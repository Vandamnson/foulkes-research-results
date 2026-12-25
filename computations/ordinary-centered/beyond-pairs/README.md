# Beyond exterior pairs

[Proposed proof](Proof.md) · [Internal review](REVIEW.md)

For $n\ge10$, set $a=300n-9$, $b=a+1$, $c=b+2$ and
$$
                 \lambda=((c+241)^n,(c+1)^{59n},c^{a-3-60n},0^3).
$$
Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$. The proposed results give a positive source for every such $n$ and $T\ge Cn^5S$ for every sufficiently large integer $n$. The [remainder argument](Proof.md#removing-the-divisibility-restriction) handles degrees outside an auxiliary arithmetic progression. The constant and onset are nonexplicit. A second construction gives [arbitrarily many excess columns](Proof.md#6-arbitrarily-many-excess-columns) with the same quantifiers for each fixed family.

The [obstruction](Proof.md#2-a-necessary-condition-on-the-pairs) concerns a restricted method. The first row in the transposed model requires $60n$ letters while the pure pairs can supply at most $56n$ of them. The proof uses four-letter sites to restore the required row differences. It then uses variables of degree 120 in the row letters for a multiplicity estimate. The ordinary conjecture remains open in this work. Independent review and formal verification are pending.

## Checks

Run in this directory in the repository with Python 3.10 or newer, using the standard library with assertions enabled. The harmonic check imports [the site arithmetic](../uniform-pairs/operators.py). Each script has a matching text transcript.

```sh
set -eo pipefail
for name in families dimensions alternation harmonic
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

* [families](families.py) checks sizes, core degrees, row counts, the cubic capacity polynomial and progression and remainder arithmetic using sample divisibilities.
* [dimensions](dimensions.py) checks the source count and the middle binomial estimate, including the exponents for $k=241$.
* [alternation](alternation.py) expands small alternating products and tests row raising, core signs and the cubic invariant on eight sites.
* [harmonic](harmonic.py) tests the odd projections in dimensions three and four at a fixed nonzero empty form, including products with repeated letters.

The checks support the local identities. Direct enumeration of the full multiplicities at the stated large dimensions is not used.
