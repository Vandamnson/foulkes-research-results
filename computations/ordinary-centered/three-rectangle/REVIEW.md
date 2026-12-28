# Internal review of the marked-partition comparison

This is an internal check of a research draft. The earlier mathematical inputs, including the rectangular interaction formula, are research drafts themselves.

## Scope

* The proposed ordinary comparison uses the sign of the occupied difference at even gaps. The comparison at arbitrary gaps in this note is for the four corrections. These statements are distinguished in [Theorem 1 and Theorem 2](Proof.md#1-result).
* In the marked formula the summands through the smaller bound are split by exact height, and the common square cancels. The final $K$ summands in each orientation use the original maximum formula. The second list carries a shift by the gap. The two shifts in the resulting Weyl difference are $\epsilon d$ and $E+(s+h-\epsilon)d$.
* Recomputing the length bounds identified that a first draft gave first differences as the linear coefficients of two quadratics. The corrected lists are $(5,6,12,11)$ and $(3,3,6,5)$. The signs and the checks using the unexpanded formulas are unchanged. The expressions have degree at most two and [the check](identities.py) compares them at $r=3,4,5$.

## Logical checks

* On rational factors the proof assigns a value to a specified outer length and base. This is a telescoping rule. Taking absolute values of the near indices is justified at the polynomial ends, and no symmetry of formal coefficients across the midpoint is assumed in between. The formal inequalities cover the extra indices visited by the interval comparisons.
* In the one-prefix case the first coefficient difference can fail. The exchange argument isolates the possible singleton matches. The top order of the subtracted polynomial excludes the case with no extra shift. For the shifted case the possible centers lie below the exceptional coefficient.
* The contour argument uses an inner circle away from zero angle. The initial arc has no poles, using cancellation of the distinct large extra indices when the arc is extended. The second comparison uses $b\le2N$. In particular its central sinc parameter after rescaling is at most $0.62$, and the joining and vertical segments use the corresponding larger range of $b$.
* The finite word bounds concern the final signed differences. Polynomial recurrences and intermediate modular arithmetic preserve these residues. In the unbounded tests the errors for nonprincipal roots, negative partial-fraction arguments and reflection across the midpoint are included separately. The initial one-prefix series needs the exclusion at coefficient one. The two alternative lower endpoints in the scaled estimate both overlap the proved initial range.

## Checks and limitations

[Reproduction instructions](README.md#reproduction) distinguish a count and sample replay from the complete checks. The unbounded tests are sufficient inequalities on whole intervals. The character comparisons at small orders are additional tests of the identities, and would not by themselves prove the result. Independent review of the spectral sequences and analytic estimates in the dependency chain would be valuable.
