# Internal review

Two separate Codex reviews of the assembled [draft](Proof.md) and [appendix](Lifting.md) found no outstanding gap in this range. This is an internal review of a proposed proof. Independent mathematical review and formal verification are pending.

## Checks on the argument

* The length argument at one site uses the determinant twist on the cokernel. It does not require the full symbol itself to be invariant. At later stages whole equivariant blocks enter the Koszul resolutions, with the shift $lw$ on the first part in odd labels. The strict length bound is used at the final output of the insertion.
* The initial generator equations have distinct satellite sizes for different pairs of level and degree. At fixed satellite count the resolution is finite over the high variables. Its required depth is controlled by that count.
* In the split family the first appended size can be below $T$. The review checked that the proof regroups at fixed $n,w,Q$ before using the finer test. At the other matching only the primary size needs to be fresh.
* Minimum old omissions at the two secondary sizes make every competing secondary omission set a subset of $O\cup S'$. This is used before forcing the satellite list. The padding position then rules out loss of any prescribed secondary core. The maximum on $w$ rules out adding one.
* The character on two positions, the signs in the common direction formula and the degree of the anchor test were checked separately. The draft explicitly keeps the primary letter set fixed as the partition into words varies.

## Reproduction

All three scripts were also rerun by a second worker and the text results agreed. They test arithmetic, small matching graphs, local assignments, exterior signs and direction matrices. They do not check all representations in the theorem.
