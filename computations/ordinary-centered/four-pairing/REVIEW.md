# Internal review

Self-review of the [interval comparison](Proof.md) and the [equation argument](Equations.md). Independent review and formal verification are pending. Earlier inputs include the signed model, the interval reductions and the interpolation proof. The finite calculations here do not independently validate those inputs.

## Count and representation

The reduction uses the two-short-row result to put all rows through $a-1$ back in the distance sum. The upper offset two and the interval starting at the rectangle exclude a vanishing fourth proportion and a full first proportion. Both exclusions matter. In particular the determinant count eventually left for interpolation is linear only because the fourth proportion stays positive on this subsequence.

After restricting the row polynomial to a two-dimensional covector image in the first factor and an invertible second factor, the relation in the dual quotient has positive degree in the two missing first-factor variables. This is what guarantees surjectivity of the restriction. For independence over the pairing field the restriction is then used on the entire special linear row orbit, on which every pairing stays fixed. The open conditions for solving the equations and for full rank of the cubic coefficients intersect since each is open dense in the same affine space.

The determinant twist in the binary factor is removed on the module generated from the small chosen constituent. The difference between the two polarization degrees can grow sublinearly. It does not need to stay bounded. The residual construction is equivariant on the row and later factors, and using the full core span only after projection gives the required polynomial representation. The core trace and the site count are checked separately. A general core and row homogeneous component in the original algebra can contain several site counts.

## Equations

The normalization is carried out over the commuting field before denominator clearing. The two low vectors and the two pure cubic coefficients give a two-dimensional direct summand and a complement. Their evaluation matrix gives inverses that require only pairing denominators. A determinant of four cubic coefficients alone would have a different ratio of sites to row determinants. The current construction avoids this problem in all five systems.

On the two-form deficit site the normalized first copy has only five free entries. Using the spare top entry and the wedge of the two covectors divided by a pairing supplies the sixth. The top copy reserved for this correction is distinct from the copy for the old top deficit site. Both types are exterior. The correction is used before pullback, so the formula is evaluated on normalized entries. The degree checks include the later deficit letter.

The reserved squares and top entries are pure and are killed by every preliminary derivation. The final product is taken on a space filtered by the total number of pure exterior entries, including the empty site. A contraction hitting a commuting multiplier cannot reduce this order. A contraction hitting a pure input exterior entry leaves too many reserved entries for the chosen coefficient. The extraction uses a fixed core basis only to test independence. Equivariant lifting uses the full order projection at the fixed degrees and count.

## Example

The source lower bound by contractions is used for $v\ge3$. The separate mixed-character computation applies from $v=2$. It counts simple graphs on four vertices with their full weight multiplicities, discards singular Weyl numerators and sums all sorting signs before applying the sign of the relation term. The [full calculation](family.py) checks all relation degrees and all allowed pairing indices through $v=16$, covering the entire finite range before the slope argument. For $v=2$ the [mixed recurrence](characters.py) also gives $(S,T)=(2,11)$. The polynomial ratio estimate has no numerical onset.
