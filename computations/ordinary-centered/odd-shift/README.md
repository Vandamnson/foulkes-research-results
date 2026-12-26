# Fixed intervals at odd upper powers

[Theorem and examples](Proof.md) · [Regular moments](Geometry.md) · [Four positions](Four.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and its project inputs are pending.

For fixed nonnegative integers $r,L,K$, the draft proposes the ordinary comparison for $a\le b$ with odd $b$ and sufficiently large $a$ whenever a partition $\lambda$ of $ab$ padded to $a$ rows satisfies
$$
           \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-L,b+K])
                                     \le\eta a.
$$
The positive allowance $\eta$ and onset depend only on $r,L,K$ and are nonexplicit. Longer partitions have zero source.

The step here is at $b=a+1$ with just one short row. It uses [incidence vectors of pairs](Geometry.md#4-opposite-rotations) in the stabilizer calculation and [binary discriminants](Four.md#3-keeping-the-large-row-representation) for a separate four-position argument. There is also an [exact source formula](Proof.md#5-the-endpoints-of-the-family) for a family with top row $b+3$ and an eventual target lower bound of order $a^6$ when the number of such rows is at least a fixed positive fraction of $a$.

For these fixed intervals the remaining consecutive case is at even $b$ with at most three rows of limiting ratio below one and a positive fraction above $b+2$. The unrestricted ordinary conjecture remains open.

## Reproduction

Run in this directory in a shell supporting pipefail with standard-library Python 3.10 or later and assertions enabled. The tests use the earlier [rational rank](../fixed-window/pivots.py), [ordinary enumeration](../marked-factors/comparison.py), [mixed recurrence](../paired-sites/ordinary.py) and [character utilities](../cubic-projection/counts.py).

```sh
set -eo pipefail
for name in incidence skew finite ranks degrees quartics comparison family strips
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Test | Record | Scope |
| --- | --- | --- |
| [Incidence](incidence.py) | [Log](incidence.txt) | Root dimensions by rational rank, overlap of pairs, and the two transverse inequalities |
| [Skew forms](skew.py) | [Log](skew.txt) | Symplectic negative weights and strictness at both endpoints |
| [Finite orders](finite.py) | [Log](finite.txt) | Eigenspace losses for orders dividing 2 through 5 |
| [Ranks](ranks.py) | [Log](ranks.txt) | Joint contraction and wedge maps, the Gram differential and the pure-cube list |
| [Degrees](degrees.py) | [Log](degrees.txt) | Counts and shifts in the two comparisons |
| [Quartics](quartics.py) | [Log](quartics.txt) | Scalar and near-scalar multiplicities, including the discriminant factor |
| [Ordinary characters](comparison.py) | [Log](comparison.txt) | Multiset enumeration against both orientations of the mixed formula |
| [Family](family.py) | [Log](family.txt) | Multigraph weights and Weyl alternation |
| [Strips](strips.py) | [Log](strips.txt) | All twenty reduced signed path counts used in the exact formula |

Finite checks do not establish the general asymptotic theorem.
