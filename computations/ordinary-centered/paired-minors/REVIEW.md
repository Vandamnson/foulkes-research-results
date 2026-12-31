# Internal review of paired minors

31 December 2026. Codex reviewed the construction and the arithmetic separately from the initial derivation. Independent mathematical review and formal verification are pending.

## Construction

* At width $b+2$ with $b$ even, both the parity of the source and the complementary degrees of the target use an even determinant twist. The comparison needs a nonzero target vector only when the source has one copy.
* The bit condition forbids the four possible equal-colour pairs across two different indices of the same block. For a middle column the omission test is used for separation only when $s=m$. With several blocks the smaller columns enforce the colour equalities first.
* The two integral flow problems have different vertex sets. Section 3 checks the prescribed incidences on indices, and Section 4 first fills demands on colours. The remaining single uses of a colour can then be distributed among indices without any repeated colour in a column.
* In an odd tall pair, both determinants depend linearly on the separate private vectors. The lower coordinates at these two sites are independent and occur in no other tall pair. In a middle column these sites are never doubled. Conditioning gives the square of the determinant with the last column replaced by its mean. Nonvanishing for the designated assignment uses a basis of projected columns including that last column.

## Arithmetic

The review checked the cyclic distance construction, both capacity estimates, and the uniform large-parameter estimates. For example the inequality $B\le c\le 12p/11$ gives $F\ge 2p-2-1.1(12p/11)=0.8p-2$ at $q\ge10$. The [finite tests](README.md) use integer arithmetic for the remaining parameter ranges. Most tests certify the sufficient conditions for the construction. Only the four small cubic examples require the plethysm coefficient routine.

No unresolved mathematical defect was identified in the stated range. The earlier results cited in the proof were used as inputs.
