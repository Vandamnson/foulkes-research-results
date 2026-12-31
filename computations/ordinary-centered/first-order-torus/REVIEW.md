# Internal review

This is a proposed argument developed and checked with OpenAI Codex. The initial character argument and its later fourth-power estimate were reviewed in separate passes. Independent mathematical review and formal verification are pending.

## Scope

The parameter $s$ in the [proof](Proof.md) is the first row minus $a$. The common tail is the part of the complementary partition below its first $s$ rows in the target. The bound on this tail implies a tie of the original first and second rows. In particular the result supplies an initial comparison, where an argument comparing consecutive legal orders cannot by itself prove positivity. The proof does not require a bound on the rate at which an unspecified asymptotic result takes effect.

## Checks of the proof

* Dualizing the constant weight spaces requires the same sign twist on both sides. The exterior case uses $S>0$ to guarantee room for the Bernoulli parameter. The symmetric and exterior formulas for the characteristic function have different signs in their logarithms.
* The signed branching identity extracts the highest weight on each block after including the cross factor in the Weyl denominator. In bounding this factor, inserting $k$ labelled copies of the transverse space uses $k$ different empty degree-one positions. On reversal only occupied positions can be marked.
* The power angle selects the outer degree before removing the simultaneous rotation. Once the scalar weights match the remaining real phase contains the **difference** of the two character weights.
* In the estimate for the third moment the vector field is tangent to the traceless hyperplane and has zero divergence on it. It differentiates the squared Vandermonde to zero. The radial flux in the integration by parts is nonnegative, so the resulting estimate is an upper bound on the expected square of the cubic power sum.
* For the character variances one may keep the different head multiplicity spaces as independent linear groups before restriction. The tensor-product variances add on traceless diagonals. Direct sums average with dimension weights.
* The integrals on all three outer regions are bounded relative to the same central absolute mass. In the last region pairings count an index at most twice. Taking only the absolute value there avoids assumptions on the signs of the characters outside the central region.
* The final gain uses the exact ratio between consecutive central binomial coefficients with the factor one half in $m$. The original multiplicity can be positive in both the symmetric and exterior cases, as shown in §9.

## Computations

See the [reproduction instructions](README.md). The checks of the branching formulas include 14 complement pairs, 144 character extractions and 92 insertion bounds. The moment calculations include 214 Schur variance identities and 65 identities after composition. They also test numerical constants and the parameters of the nonvanishing examples, including 168 symmetric examples. The checks do not perform numerical quadrature or certify the infinite families. The unrestricted ordinary conjecture remains open.
