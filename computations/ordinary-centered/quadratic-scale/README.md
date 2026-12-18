# A restriction on the scales of any failure

Local research draft prepared with OpenAI Codex on 16 December 2026. Independent review and formal verification remain outstanding. This is a sufficient range for ordinary Foulkes in characteristic zero.

[The reduction](Theorem.md) shows that if $S>T$ along a sequence with $a\to\infty$ and height $a^{o(1)}$, then
\[
  b=a^{1+o(1)},\qquad \lambda_2=a^{2+o(1)},\qquad
           \lambda_3=a^{1+o(1)},\qquad 1-z\le a^{-\eta}
\]
for some $\eta>0$ along the sequence. Here $z$ is the normalized count radius of the homogeneous target product. The result still allows growing-height failures in these ranges and says nothing about a bounded number of exceptions.

* [Homogeneous](Homogeneous.md) uses truncated geometric variables on pairs of indices. Check the dependence on dimension, the upper bound in (2) without the count hypothesis, and the third-derivative estimate.
* [Coefficient](Coefficient.md) extends [the complex division argument](../growing-height/Alternation.md) to a homogeneous product. The common phase is redundant. The symmetric section of the phase integral includes ties with the first letter. After extraction of the small exponents, only the product restricted to main letters has the null direction used in the lower Hessian bound.
* [Comparison](Comparison.md) uses the effective number of letters with geometric means at least $\sqrt a$ to control additional layers. [Interval](Interval.md) tracks a positive contribution to the derivative when the remaining alphabet varies.

## Checks

Run `python3 -B reproduce.py` here after extraction. Python 3.10 or newer and the standard library suffice for this stage. Byte comparison checks the numerical outputs as printed. Rounding of floating-point results can vary across platforms. The optional inherited replay takes longer. `python3 -B package.py` rebuilds the archive after checking the preceding manifest.

[Levels](levels.txt) records exact tests on degree increments and rectangle removal, plus numerical checks of the interval lower bound. A reflection identity for the dilogarithm is used to avoid truncating a slowly convergent series near one.

[Homogeneous saddles](saddle.txt) compares the real saddle estimates to ten exact ordinary pairs with equal first two rows. For a last row of length one the target estimate extracts its linear coefficient first. The section determinant tests compare the Gaussian covariance determinants from two coordinate systems, including additional rectangular shapes. The leading ratio can exceed one at small inputs even when $S<T$. At $a=8$ this happens for both shapes tested. The proof has no explicit numerical onset.

The tests are consistency checks. The analytic estimates require review beyond the listed finite computations.

