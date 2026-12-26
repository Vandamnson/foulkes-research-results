# A direct transfer on the exact five-column interval

[Theorem and map](Proof.md) · [Binary separation](Binary.md) · [Internal review](REVIEW.md)

Research draft developed with OpenAI Codex. Independent mathematical review and formal verification of the argument and its inputs are pending.

The draft gives the ordinary Foulkes comparison uniformly over $b\ge a$ for sufficiently large $a$ if
$$
                  b-2\le\lambda_i\le b+3 \qquad (1\le i\le a-1).
$$
In the new case there is an explicit injection on ordinary multiplicity spaces in the signed model. It applies when $b=a+1$ is even, $a\ge15$, $\lambda_a\le2$, and at least five of the first $a-1$ rows have length $b-2$. The proof adds one site and uses five contractions. Two tests on the binary core recover the added site after symmetry and projection.

This treats the [two singular boundaries](../alternating-pair/Proof.md#7-two-actual-moment-inequalities-at-five-columns) in this exact interval. Tails outside the interval can introduce new equations. The comparison with sublinear tails and the full conjecture remain open here.

## Reproduction

Use standard-library Python 3.10 or later with assertions enabled, in a shell supporting pipefail. Imports include the [rank routine](../fixed-window/pivots.py) and [ordinary character test](../consecutive-window/ordinary.py) with its project dependencies.

```sh
set -eo pipefail
for name in counts exterior cubic gram characters packed
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
shasum -a 256 -c SHA256SUMS
```

| Check | Record | Scope |
| --- | --- | --- |
| [Counts](counts.py) | [Log](counts.txt) | Site and core counts, range and family |
| [Exterior calculation](exterior.py) | [Log](exterior.txt) | All 715 skew monomials in degree four, signs, ranks and incidence minima |
| [Cubics](cubic.py) | [Log](cubic.txt) | Raising, lowering and marking the quartic discriminant factor |
| [Gram matrix](gram.py) | [Log](gram.txt) | Rational eigenvalues including every case of the short range |
| [Weights](characters.py) | [Log](characters.txt) | Newton recurrence on individual core weights |
| [Simultaneous weights](packed.py) | [Log](packed.txt) | The same identity with exact integer evaluation in the core |

The two character calculations also compare to direct ordinary multiset counts at five small shapes. The Gram matrix calculation is used for a finite part of the proof. The family computations illustrate the result.

For the second family member the [longer log](large.txt) was reproduced in both modes. The following optional checks include this last row. The individual-weight calculation may take several minutes.

```sh
set -eo pipefail
python3 -B packed.py --full | diff -u large.txt -
python3 -B characters.py --full | diff -u large.txt -
```
