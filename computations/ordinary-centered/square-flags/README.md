# Fixed derivatives and the ordinary Foulkes comparison

[Research note](Operators.md) · [Review notes](REVIEW.md) · [Eight exact determinant tests](detectors.txt)

22 December 2026. Developed with OpenAI Codex. The argument has undergone internal checks and awaits independent review. There is no formal verification or claim to have proved the unrestricted conjecture.

The [two operators](Operators.md#2-two-fixed-operators) detect every highest-vector class of equations of split forms at a fixed positive order of vanishing. Each operator alone gives an injection into the preceding order at a shifted **weight**. In particular one can test an entire first-order class by applying the weighted derivative once and then evaluating on split forms. The [remaining comparison](Operators.md#3-pairing-the-two-detected-spaces) concerns the relative position of the two detected subspaces on opposite sides of a bilinear pairing.

The [parameter calculation](Operators.md#4-a-deformation-and-its-leading-terms) interpolates the canonical pairing and positive kernels. At the square of order five, both fixed operators and the parameter derivative recover all eight missing copies in [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6(b)](https://arxiv.org/pdf/1509.03944#page=3). This checks the new operators in a singular example. Equality of ordinary multiplicities at every square is immediate.

## Checks

Keep the sibling folders in the repository. Run the following here with Python 3.10 or newer and assertions enabled. All computations use the standard library. The saved run used Python 3.13.

~~~sh
python3 -B replay.py
~~~

| Script | Record | Question |
| --- | --- | --- |
| [Divided generators](operators.py) | [Output](operators.txt) | Do the commutators hold on the boundary of the exponent sets? |
| [Exact determinant coefficients](jets.py) | [Output](detectors.txt) | Do the four perturbations each have nonzero coefficient at every singular type of order five? |
| [Direct transfer](routing.py) | [Output](routing.txt) | Do the ratios of those coefficients on the first null line agree with explicit column transfers? |
| [Generating function](deform.py) | [Output](deform.txt) | How do the ranks change in selected examples? |
| [Independent comparison of increments](increments.py) | [Output](increments.txt) | Is there a small counterexample to comparing mixed increments beyond the [previous bound](../polarized-quotient/Comparison.md#1-two-increasing-bounds)? |

The programs import the [character routines](../sum-bound/characters.py), [full alternant](../polarized-quotient/mixed.py), [square transfers](../tangent-transfer/square.py) and [integer elimination](../averaged-pairs/flags.py). The transcript of the transfer check uses the determinant record as input for its final ratio assertions. It computes the null line and all transfer values separately.
