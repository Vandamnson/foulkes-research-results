# Fixed intervals on both sides of the rectangle

[Comparison](Proof.md) · [Equations](Lift.md) · [Regularity](Moments.md) · [Root count](Roots.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification of this argument and its dependencies are pending.

**Proposed comparison.** In characteristic zero fix integers $r,L,K\ge0$. For $b\ge a+2$ and $a$ sufficiently large the ordinary Foulkes inequality holds if, after padding a partition of $ab$ to $a$ rows,
$$
             \sum_{i\le a-r}\operatorname{dist}(\lambda_i,[b-L,b+K])
                                           \le \eta a .
$$
The allowance $\eta>0$ and onset depend only on $r,L,K$ and are nonexplicit. The source vanishes for partitions longer than $a$. The [earlier result](../sliding-window/Proof.md) applies to the gap one case with lower endpoint $b$. The unrestricted problem remains open here.

At a reference width $p\le a$ the target shift is nonpositive. We attach a determinant character to keep track of the site count, use a higher exterior power for the equations and count negative roots using only sets at least as large as the smallest occupied set. [The first example](Proof.md#5-a-family-below-the-previous-endpoint) has $p=a-2$. [The gap two family](Proof.md#6-the-smallest-dimensions-at-gap-two) has $p=a$ and positive source with a proposed ratio bound $T/S\ge c a^{17}$ eventually.

## Reproduction

Run with standard-library Python 3.10 or later, assertions enabled. The tests import [rational rank](../fixed-window/pivots.py), [ordinary enumeration](../marked-factors/comparison.py), [symmetric recurrence](../paired-sites/ordinary.py) and [exterior recurrence](../cubic-projection/counts.py).

```sh
set -eo pipefail
for name in ranks bounds roots exchange twist ordinary family
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Test | Record | Scope |
| --- | --- | --- |
| [Ranks](ranks.py) | [Log](ranks.txt) | Contraction, wedge, derivative and product matrices on the same tuple over the rationals |
| [Bounds](bounds.py) | [Log](bounds.txt) | Dimensions, availability of pivots, transverse counts and strict exponent gains |
| [Roots](roots.py) | [Log](roots.txt) | Parity minima, pair changes and class sizes including the four-position overlap |
| [Exchanges](exchange.py) | [Log](exchange.txt) | Direct count for families of supported subsets, including replacements, plus finite row eigenspaces |
| [Twist](twist.py) | [Log](twist.txt) | Scalar kernel, parity of both exterior lists and determination of the site count |
| [Ordinary](ordinary.py) | [Log](ordinary.txt) | Direct multiplicities against mixed characters in both orientations at nonpositive shifts |
| [Families](family.py) | [Log](family.txt) | Area, paired columns, strict margins and the two example bounds |

These are finite reproducibility checks of individual steps. They cannot certify the asymptotic argument.
