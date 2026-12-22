# Four slots in the ordinary Foulkes comparison

[Proof](Four.md) · [Internal review](REVIEW.md) · [Equal omissions](Four.md#5-two-equal-omissions) · [Different omissions](Four.md#7-different-omissions)

Research draft of 22 December 2026, developed with OpenAI Codex. The byline is blank for review. Independent mathematical review and formal verification are pending.

**Project history.** The [December 6 proof guide](../../ordinary-1015/bottom-comparison.txt) already records the range of Theorem 1, the averaged map and the odd-degree vanishing in Theorem 2. This December 22 draft revisits those conclusions with a direct four-slot argument and reproducible checks. The ordinary range is unchanged.

## Result proposed for review

For every $a\ge2$, let $\lambda$ be a partition of $a(a+1)$ with exactly $a$ rows, each containing at least two boxes. [Theorem 1](Four.md#1-statements) gives
$$
            [S^a(S^{a+1}V)]_\lambda
                      \le [S^{a+1}(S^a V)]_\lambda
$$
in characteristic zero. The draft proves injectivity of the averaged one-letter transfer on these components. The result has no size condition on the first rows or on the area of the tail. It includes both parities. The unrestricted ordinary comparison remains open here.

[Theorem 2](Four.md#1-statements) concerns degree-$(d+1)$ equations on forms of degree $d$ having a linear factor. The derivative of an equation at forms with two linear factors determines that equation. At odd $d$ all such equations vanish identically. At even $d$ a determinant gives a genuine kernel, and the proof of Theorem 1 uses [a sign calculation](Four.md#8-the-sign-of-a-compressed-inverse).

## Reproduction

With the sibling directories in place, run this command here using Python 3.10 or newer. Only the standard library is required.

~~~sh
python3 -B replay.py
~~~

This verifies the [manifest](SHA256SUMS) and compares all five fresh calculations with the saved outputs.

| Check | Saved output | Scope |
| --- | --- | --- |
| [Highest polynomials](highest.py) | [Log](highest.txt) | Weyl character specializations and the two directional derivatives on 5,983 highest polynomials through $d=32$ |
| [Four-slot rank](weight.py) | [Log](weight.txt) | The difference in (8) on products of minors, independent of the highest-polynomial formula, at $2\le d\le6$ |
| [Parity control](control.py) | [Log](control.txt) | Differentiate determinant powers through $d=12$, including alternating inputs outside the hypotheses |
| [Mixed determinants](mixed.py) | [Log](mixed.txt) | Compare the two sides of (14) on 137 monomial orbits at $a=3,4$ |
| [Sign](sign.py) | [Log](sign.txt) | Construct the inverse, multiply back and check all 54 Fischer quotients through $d=10$ |

The mixed calculation imports the [monomial routines](../plane-transfer/ranks.py) and [determinant routines](../plane-transfer/average.py). The latter also tests the equal-omission formula (12) as part of the [earlier suite](../plane-transfer/README.md). These are checks of the calculations and of individual steps in the argument.
