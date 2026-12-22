# Pair diagonals in the Foulkes transfer

[Proof](Orders.md) · [Internal review](REVIEW.md) · [The order-five example](Orders.md#6-the-square-of-order-five)

22 December 2026. Research draft developed with OpenAI Codex. The byline is blank for review. Independent review and formal verification are pending. The ordinary conjecture remains open in this work.

When two inputs of a symmetric polynomial coincide, every positive order of vanishing drops by exactly two under a single Foulkes transfer with $b\ge a$. This controls [successive transfers](Orders.md#1-the-leading-coefficient) and gives [upper bounds on the canonical kernel](Orders.md#5-the-ordinary-comparison) one order at a time.

In $a$ letters and for a partition with $a$ rows ending in one box, [Theorem 2](Orders.md#3-when-the-last-coordinate-is-absent) detects every vector by keeping only terms of the transfer that use the last letter in the receiver if $b\ge 2a-5$, with $a\ge3$ and $b\ge a$. There is also a criterion by the number of boxes below row one. The calculation includes the endpoint at $a=b=5$. The statement concerns one extraction before full averaging.

## Exact checks

Keep the sibling directories in the repository. With Python 3.10 or newer and assertions enabled, run the following from this folder. Only the standard library is used.

~~~sh
python3 -B replay.py
~~~

| Check | Saved result | Contents |
| --- | --- | --- |
| [Highest vectors](transfer.py) | [Log](transfer.txt) | Form the filtration by integer elimination and verify the rank of the induced transfer on each positive order at eight pairs. |
| [Equality in the frame estimate](frame.py) | [Log](frame.txt) | Compare direct differentiation of the signed minors with the formula in (8) and test the linear threshold. |
| [Kernel at order five](profiles.py) | [Log](profiles.txt) | Use the published decomposition and evaluations on split forms, then expand all terms of the pair substitution through its first nonzero coefficient. |
| [Horizontal strips](strips.py) | [Log](strips.txt) | Compare the older last-row estimate, the order estimate, and the justified combination on 148 five-row shapes with positive source. |

The calculations import [highest-vector elimination](../tangent-transfer/square.py), [basis routines](../averaged-pairs/flags.py), [the determinant columns](../square-flags/jets.py), [their multiplicities](../square-flags/increments.py) and [character and Pieri routines](../cartan-relations/weights.py). The square calculation uses [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6(b)](https://arxiv.org/pdf/1509.03944#page=3). Part (a) already settles the pair $(5,6)$. The numerical comparison measures the strength of the estimates.
