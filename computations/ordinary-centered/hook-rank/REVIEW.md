# Internal review of the hook argument

This self-review covers [the determinant proof](Proof.md). The proof and its inputs have not received independent mathematical review or formal verification.

## The limiting expression at finite width

* The hook length is the maximal length allowed by the one-letter calculation. Every factor meets the first positive column and carries a single extra positive letter precisely in the negative-degree-one group. The sign occurs separately in each set of identical bidegrees, leading to the two exterior powers. Formula (2) includes the case $p=0$.
* In the source the first row of the augmented determinant is indexed by $u$. Subtracting its multiples in the localization replaces every row input by its barred version. The second position of each low column is barred separately by the displayed subtraction in (4). Contractions act inside the bracket and kill the coefficients of the substitution. The alternating determinant and the repeated first letter give the label in (1).
* Columns with a correction depend linearly on the $r$ negative directions with scalar coefficients in a commutative polynomial ring. All minors with more than $r$ such columns vanish. The first column is retained throughout. Factoring out a common power of $G$ preserves the equations because the bracket algebra is a domain. It need not be the largest power that divides the determinant. The [tests](source.txt) include a specialization with a larger power.
* The [character calculations](characters.txt) include minimum row counts. They use the mixed formula before applying the one-letter bound, with three additional direct calculations in the original orientation and its reverse.

## The target

* The correction columns use the same $F$ before polarization. Their common span is essential to division in (5). After dropping the zero terms the expression is an honest polynomial of degrees $R,m,m$, even when $R<2m$. Polarization takes place only at this point.
* The common frame $F$ participates in the pencil and in the additional ground invariant. The pairing in (7) therefore divides by both binomial coefficients, including $\binom Ri$. In particular replacing $R$ by $m$ in that denominator would give the wrong multiplier. The [factorial pairing](target.txt) verifies the exchange sum directly.
* The negative degree required on the $2m$ marked sites is at least $3m$ after recovery. The first $m$ require one $w$ each and there are none left for the other $m$. Consequently every negative letter is used there. All positive-order derivatives from the dual correction have removed at least one negative letter from this set, so they vanish. The zeroth terms preserve the formal products. This argument uses the degree of $w$ before its final identification with $z_1$.
* The leftover group uses the entire auxiliary degree $e$. The even and odd exponent estimates retain $-e$ from the remaining number of factors. The [width tests](widths.txt) check these two costs, including the empty remainder and the case when no group can be removed.
* Recovery uses the same scalar on every split of the alternating positions. The specialization is compatible with the smaller letter groups. It recovers the original exterior product, which supplies the full multiplicity even when that multiplicity is larger than one.

## Scope

The example approaching $4/3$ uses both the prescribed hook and a particular excess label. The argument does not give this bound for arbitrary labels or a conclusion about the rank of the canonical map. The full ordinary conjecture remains open in this work.
