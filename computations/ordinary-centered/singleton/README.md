# One below the rectangle with any fixed upper offset

[Theorem and examples](Proof.md) · [Counting the stabilizer roots](Roots.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and the earlier project inputs are pending.

Fix $K,r\ge0$. For $b\ge a$ and $a$ sufficiently large, the proposed ordinary comparison covers all partitions of $ab$ whose first $a-r$ rows have summed distance at most $\eta a$ from $[b-1,b+K]$. Both the positive allowance and the onset can depend on $K,r$. The proof gives no effective values.

At even $b=a+1$ with one omitted row, we isolate the line of the singleton. A stabilizer root can only act on its complement. This leads to the [strict bound](Roots.md#3-strictness) in every dimension $k\ge5$, with the four-position case handled by [pairings](../four-pairing/Proof.md). For every $K\ge4$ we give a [positive-source family](Proof.md#5-positive-sources-at-every-new-upper-endpoint) with both endpoints represented in positive limiting proportions. The unrestricted Foulkes comparison remains open.

## Reproduction

Use standard-library Python 3.10 or later with assertions enabled, in a shell supporting pipefail. Imports include the [rank routine](../fixed-window/pivots.py) and the [ordinary character check](../consecutive-window/ordinary.py) with its project dependencies.

```sh
set -eo pipefail
for name in roots ranks counts characters
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Roots](roots.py) | [Log](roots.txt) | Candidate counts on finite support families and rational stabilizer matrices on a subset |
| [Ranks](ranks.py) | [Log](ranks.txt) | The five preliminary systems, last contractions and source family witness |
| [Counts](counts.py) | [Log](counts.txt) | Padded shapes, degrees, finite-order estimates and growth exponents |
| [Characters](characters.py) | [Log](characters.txt) | Ordinary characters and the mixed formula at small consecutive powers |

The tests check individual calculations. The general argument is in the two mathematical notes.
