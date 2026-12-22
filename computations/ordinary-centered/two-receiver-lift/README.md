# Four or five full columns at gap two

[Proof](Two.md) · [Internal review](REVIEW.md) · [Previous six-column result](../disjoint-transfer/README.md)

For $b=a+2$, this draft gives the ordinary characteristic-zero Foulkes inequality for any partition of $ab$ with $a$ rows satisfying
$$
       \lambda_a\ge
       \begin{cases}
         4,&a\text{ even},\\
         5,&a\text{ odd}.
       \end{cases}
$$
The [two-receiver construction](Two.md#2-two-independently-chosen-sets-of-donors) combines all pairs of donor sets into one map. It builds on the December 14 coefficient recovery argument. For even $a$, the only non-strict cancellation of a product of transfers uses [injectivity in odd degree](../four-slot-transfer/Four.md#1-statements). The [December 6 proof guide](../../ordinary-1015/bottom-comparison.txt) already describes that odd-degree result. The rectangular source at even $a$ has a separate direct construction.

Research draft of 22 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending. The unrestricted comparison remains open.

## Reproduction

Use Python 3.10 or later and the standard library, with the sibling [rank routine](../plane-transfer/ranks.py) in place.

~~~sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in chart joint
do
    python3 -B "$name.py" | diff -u "$name.txt" -
done
~~~

* [Complete permutation averages for five examples](chart.py) · [Results](chart.txt)
* [Ranks on nine weight spaces](joint.py) · [Results](joint.txt)
