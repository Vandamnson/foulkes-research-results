# Internal review of the split and the width bound

Two AI-assisted investigations examined the split in the [draft](Proof.md), including a separate derivation of the uniform cutoff. They agreed on the threshold and the amended bounds. The derivation uses [Two extra sites](../full-height-all-gaps/Proof.md) as an input. Independent mathematical review and formal verification are pending.

## Main checks

1. The chosen complement uses the original lexicographic order, beginning with the least total deficiency. The extra choice of greatest $d$ concerns only a coefficient at its selected tuple. Counting markers missing $A$ commutes with neither the letter action in general nor the full contraction equation. The entire tensor is used for the insertion, and the projection involving $d$ occurs only at the reading.
2. The split guarantees $n\ge t$. At $d\ge n$ the spectators consume at least $\beta+n-t$ omissions. This yields at least $p$ available letters for the marker and small factors examined together. At $d<n$ all nonfull markers are spectators, so only the full-intersection small factors can be tagged. Repeated full markers vanish in even height and the alternating signs on the small factors reinforce in odd height.
3. The graph estimate splits at $2n+w+\beta-t\le B+3$. This distinction matters at $n=5$ since an unsplit group with $Q=5$ may exist when the ceiling in (2) attains the maximum. Such a group is in the range where deleting an endpoint of every edge suffices. The remaining case at $Q=5$ has $j\ge6$.
4. The cap on the even degree list is uniform at fixed $n,D$. For $n=2$ the maximum actual marker size can be reduced using the total deficiency. That estimate applies to the entire complement because the filtration uses its least deficiency first. For $n\ge6$ the division at $B=4n$ controls the second entry of the maximum defining $M$.
5. The parity of the sorted pair fixes the insertion type, and the odd member in a split fixes $p$. The argument by least deficiency and then greatest count across a shared reading is unchanged. No equality of the old and new first-group cutoffs is used.

The [recorded checks](README.md#reproduction) supplement the proof. An additional independent arithmetic review checked 595,477 small profiles at the uniform cutoff and 50,000 larger settings. These finite tests do not certify the full argument. The unrestricted conjecture remains open.
