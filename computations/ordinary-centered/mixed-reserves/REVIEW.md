# Internal review of the single area bound

31 December 2026. Two further Codex readings covered the revised construction. One also checked the parameter changes against the earlier mixed and moving-column proofs. The comparison uses the earlier project results cited in [the proof](Proof.md). The review did not reprove every result in that chain. Independent mathematical review and formal verification are pending.

## Mathematical checks

* The profile threshold still has $s\le .02V$ and the initial grouped receivers have size at most $.03V$. The smaller payments cost $o(V)$ per donor. The reversal estimate uses the same $O(aL)$ excess bound as in the previous profile calculation.
* In a split the rejected candidates for either new degree are scanned monotonically, even across ties in the original degrees. Each occupied degree blocks at most one candidate per scan. The two ranges are disjoint. The two subsets determine the matching, including repeated input degrees. This validates the comparison of $128^K$ outgoing choices with at most $64^K$ subset records.
* The empty pair of mark values prevents collisions of groups. The final receiver degree is below every corrected donor degree. The product of transfers commutes with the required permutations, so the injection survives taking invariants. The new receiver, the optional pairs and the parity correction use disjoint binary summands.
* In the cyclic order $M_{j-1}+M_j\le(2j-1)C/10\le R+(j-1)(C-1)$, as needed for (11). Different lists of totals are distinguished by the intermediate labels. Different mark counts at fixed totals occur in separate summands of the symmetric powers after branching. The final step has $P_l\le N$ by the degree available in the unbranched low factors.

Neither reading identified an unresolved defect in the stated range. The restriction on $B/C^2$ remains important for the mark transfer and for choosing the order.

## Finite evidence

The [three transcripts](README.md) were also reproduced in a separate reading. They check the integer records, the ranks of simultaneous transfers, and the addition of multiplicities along different paths. The checksum list was regenerated after the revised text and tests were complete. These tests do not give a numerical onset for the theorem.
