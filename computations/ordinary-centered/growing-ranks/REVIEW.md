# Internal review of the two-scale estimates

This records internal mathematical checks by OpenAI Codex and separate agent passes. It is a report on a draft. Independent human review and formal verification are pending.

## Model and upper bounds

The site variables have positive degree minus negative degree $0$ for the source and $g$ for the target. In each case subtracting the rectangle, dualizing and restricting the determinant twist to permutations gives the same parity $b$. In the upper bound one positive exponent is recoverable at each site. The total site count recovers the one site type with no recorded exponents. For the target, the estimate of the extra factors requires $b\le 2d$. The proof retains that restriction on the upper bound. The small character comparison checks both parity choices directly.

## Lower bounds

The first review checked the packet step $2/e$, the slope above one from the ground invariant, the two admissible orders and the coefficient prescriptions at distinct levels. In the form with one free positive position the two extra central sites are offset by the padding. The actual negative degree increases by one. The ordered free negative positions require a spanning result for nonsymmetric tensor powers. In particular the integration by parts argument must exclude an alternating annihilator. The last radial derivative in Section 5 does so, and the separate finite rank calculations retain the order of the slots.

For the exact residual, the potentially large number of heights is handled by first using the pure rectangle result. The second invocation allows a polynomial number of exceptional columns and does not reuse its own bound recursively. The common degree in Section 8 was chosen at the largest level to keep the same weights under the consecutive first-coordinate pairing. Each pair gives independent choices and the remaining gaps still allow multiplication by a common nonzero harmonic vector.

The zero-shift adaptation had a separate check and a second reading in the assembled proof. In this adaptation the central orders are fixed by the formal degrees, and the residual width may be odd. The source needs a bound on site count in place of the target equalities. The check included the one-letter edge case and the use of the specialization $f_0=1$ to certify independence after padding.

## Scope

The numerical review tracked the two residual thresholds, the number of reserved levels, the exponents in the gap bounds, and the deletion of small letters for odd $b$. The result uses the earlier [disjoint transfer](../disjoint-transfer/Surplus.md) when $d<b/2$. The prior research drafts cited by the proof have not all been independently reverified here. The [reproduction instructions](README.md) cover the finite tests. None of these checks establishes the unrestricted conjecture.
