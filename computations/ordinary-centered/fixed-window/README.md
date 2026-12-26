# A fixed interval independent of the number of bottom rows

[Comparison and examples](Proof.md) · [Even interior](Even.md) · [Equality cases](Edges.md) · [Cubics](Cubic.md) · [Quadrics](Quadratic.md) · [Two deficit columns](Two.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification remain pending. The unrestricted ordinary conjecture remains open in this work.

For fixed integers $g\ge1$ and $r,m_0,K\ge0$, take $b=a+g$, $p_0=b+m_0$. Suppose $p_0\ge a+2$. The [proposed comparison](Proof.md#1-statement) for partitions of $ab$ with at most $a$ parts, padded with zeros, is
$$
  \sum_{i\le a-r}\big((p_0-\lambda_i)_++(\lambda_i-p_0-K)_+\big)
      \le\eta a \quad\Longrightarrow\quad
             [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a]
$$
for some positive $\eta$ and all sufficiently large $a$, depending on the four fixed parameters. The constants are nonexplicit.

This gives $[b,b+K]$ at every fixed gap at least two and $[b+1,b+1+K]$ for consecutive powers, with any fixed number of bottom rows omitted. The [preceding interval theorem](../odd-support/Proof.md#1-statement) and [even comparison](../bottom-weights/Proof.md#1-a-one-sided-bound) instead use a lower endpoint depending on that number and have uniformity in the allowed gaps. There is no such uniformity claimed here.

At the lowest degree, the [padding argument](Quadratic.md#1-the-padding-lemma-for-old-degree-two) uses the pure powers of the new variable as a common subspace on which all strictly positive old directions act with negative weights. The [two-column calculation](Two.md#2-keeping-the-pure-deficit-pairs-separate) records pure pairs separately to leave enough coordinates for the new equations. The [examples](Proof.md#5-positive-source-and-a-growing-outlier) have positive source multiplicity and an unbounded outlier above the chosen interval.

## Reproduction

Run in this directory within the repository with assertions enabled, standard-library Python 3.10 or later. The ordinary check uses [ordinary weight enumeration](../marked-factors/comparison.py), [the mixed recurrences](../paired-sites/ordinary.py), [the exterior recurrence](../cubic-projection/counts.py) and [the transposed series](../paired-sites/source.py).

```sh
set -eo pipefail
for name in degrees symmetry pivots shifts family ordinary
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Degrees](degrees.py) | [Log](degrees.txt) | Copy counts, exponents and the smallest pair reserve |
| [Symmetries](symmetry.py) | [Log](symmetry.txt) | Cubic eigenspace and fixed-plane dimensions, plus interior estimates |
| [Pivots](pivots.py) | [Log](pivots.txt) | Exact derivative ranks on the two cubics, pure powers and alternating pairs |
| [Shifts](shifts.py) | [Log](shifts.txt) | Parity cases, reference changes and the two scalar identities |
| [Families](family.py) | [Log](family.txt) | Areas, cyclic placement of minors and growth exponents |
| [Ordinary](ordinary.py) | [Log](ordinary.txt) | Eight direct multiplicity pairs against two shifted computations in each orientation |

The tests cover individual steps. They neither certify the infinite argument nor give a numerical threshold.
