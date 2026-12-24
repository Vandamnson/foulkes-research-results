# An interval of row lengths

[Proposal](Interval.md#1-statement) · [Coefficient formula](Interval.md#3-the-exact-coefficient) · [Equal heights](Interval.md#62-alternation-at-the-stationary-point) · [Examples](Interval.md#8-how-the-interval-changes-the-range) · [Internal review](REVIEW.md)

Research draft of 23 December 2026 developed with OpenAI Codex. Byline left blank for review. The proof and its earlier dependencies await independent review. There is no formal verification or claim of priority.

## Proposed comparison

For any fixed integer $d\ge0$ and all sufficiently large $a$, this draft proposes
$$
                [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]
$$
in characteristic zero for every $b\ge a$ when the lengths in rows four through $a$, padded by zeros, belong to some interval $[r,r+d]$. The three leading rows, the frequencies in the interval and the integer $r\ge0$ may all vary. In particular **every fixed bound on the fourth row suffices**.

The draft also allows changes to the lower rows costing at most $\epsilon_d U$ boxes in total, where
$$
                  U=\min\{a,\max((\lambda_2\lambda_3)^{1/3},
                                                a/(\log a)^{2/3})\}.
$$
The onset and the positive constant are unevaluated. The unrestricted comparison remains open.

The [two-length draft](../ternary-pairs/Pairs.md) gives $d=1$. The [three-length draft](../ternary-three/Three.md) has an additional restriction at the middle length. Here a fixed number of columns can be extracted together. The proof expands a group of symmetric factors in Schur functions and varies the point of coefficient estimation separately for each significant term. The [rounding argument](Interval.md#7-a-close-list-of-sufficient-size) supplies one term of sufficient mass even when a count has large fluctuations.

## Reproduction

Use Python 3.10 or later with assertions enabled. The checks use the standard library and the sibling modules [columns.py](../ternary-pairs/columns.py), [exact.py](../ternary-deviations/exact.py), [full.py](../common-roots/full.py) and [cluster.py](../common-roots/cluster.py). Run from this directory.

```sh
set -eo pipefail
shasum -a 256 -c SHA256SUMS
for name in interval poles characters scalar walls means paired
do
    python3 -B "$name.py" | diff -u "$name.txt" -
    echo "reproduced $name"
done
```

| Check | Recorded scope |
| --- | --- |
| [Column formula](interval.py) | [1,279 exact evaluations](interval.txt) against ordinary cycle traces, including 1,028 with repeated heights and 129 with both small alphabets |
| [Individual poles](poles.py) | [357 changes of expansion](poles.txt), 347 with nonzero partial contributions |
| [Characters](characters.py) | [98 Cauchy identities, 399 restricted highest weights and 1,365 tensor products](characters.txt) including 954 reordered remainders |
| [Scalar factors](scalar.py) | [468 principal specializations, 1,632 cap and lower bounds each and 234 increments](scalar.txt), including controls outside the positive range |
| [Equality of heights](walls.py) | [75 alternants](walls.txt) against the hook-content formula in a binomial model, with the error of its leading approximation at three scales |
| [Rounded means](means.py) | [252 floating point checks](means.txt) of the derivative, count and mass bounds, including large differences between the mean and the continuous mode |
| [Paired degrees](paired.py) | [508 paths](paired.txt) from 140 distinct inputs, with fixed columns and the additional deficit row |

Some grids overlap. These are diagnostics of finite identities and estimates. They do not verify the uniform asymptotic argument.
