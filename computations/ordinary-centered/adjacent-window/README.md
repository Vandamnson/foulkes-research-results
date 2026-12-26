# A fixed interval starting at the rectangle for consecutive powers

[Statement and even case](Proof.md) · [Odd case](Odd.md) · [Consequence for fixed gaps](Proof.md#5-consequence-for-fixed-gaps-and-a-positive-example) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and its dependencies remain pending.

**Proposed corollary.** Fix $g\ge1$ and $r,K\ge0$. Set $b=a+g$. For a partition $\lambda$ of $ab$ into at most $a$ rows, pad by zeros. For some $\eta>0$ and all sufficiently large $a$,
$$
        \sum_{i\le a-r}\big((b-\lambda_i)_++(\lambda_i-b-K)_+\big)
                       \le\eta a\quad\Longrightarrow\quad
              [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a] .
$$
Both constants may depend on all three fixed integers. No numerical threshold is obtained. In particular all but any fixed number of bottom rows may lie anywhere in $[b,b+K]$. The cost also allows deviations from this interval. The [example](Proof.md#5-consequence-for-fixed-gaps-and-a-positive-example) has an unbounded outlier, a zero last row and positive source.

This directory treats $g=1$ at both parities, completing the fixed-interval statement together with the [earlier result](../fixed-window/Proof.md#1-statement) for $g\ge2$. The full ordinary Foulkes conjecture remains open here.

## Proof guide

* At even $b$ a [cubic carrying two row letters](Slice.md#3-the-simultaneous-system) supplies the missing replacement directions. The [regularity and symmetry estimates](Geometry.md) include dimension three. The other small shift uses [three deficit columns](Three.md).
* At odd $b$ an [explicit tuple of quadrics](Linear.md#2-an-explicit-tuple-of-quadrics) preserves both prescribed moments while fixing the infinitesimal symmetries. At a tight pair of columns, [one simultaneous system](Joint.md#2-solving-two-translations-together) handles two kinds of odd operator.

## Reproduction

Run in this directory in the repository with standard-library Python 3.10 or later and assertions enabled. The checks import [rational elimination](../fixed-window/pivots.py), [exterior arithmetic](../paired-sites/translate.py), [ordinary multiplicities](../marked-factors/comparison.py), [the shifted symmetric series](../paired-sites/ordinary.py) and [the shifted exterior series](../cubic-projection/counts.py).

```sh
set -eo pipefail
for name in linear bounds joint slice small ordinary family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Linear forms](linear.py) | [Log](linear.txt) | Exact density identities and ranks of infinitesimal actions fixing the new direction |
| [Bounds](bounds.py) | [Log](bounds.txt) | Exponent margins and counts of free coordinates at the three shifts |
| [Joint system](joint.py) | [Log](joint.txt) | Exact ranks for the mixed and cyclic systems |
| [Even equations](slice.py) | [Log](slice.txt) | A finite exterior algebra test of normalization with a cubic and a linear form |
| [Small dimensions](small.py) | [Log](small.txt) | Two-variable tensor products and small finite-order conjugacy bounds |
| [Ordinary](ordinary.py) | [Log](ordinary.txt) | Nine ordinary multiplicity pairs, each compared with the two reference widths |
| [Family](family.py) | [Log](family.txt) | Areas, cyclic minor placements and the proposed exponent |

The checks address individual parts of the proofs. Finite calculations cannot certify an asymptotic comparison.
