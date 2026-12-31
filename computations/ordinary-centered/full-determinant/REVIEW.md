# Internal review

Reviewed 31 December 2026 with OpenAI Codex. All reviews described here were conducted by AI agents within this investigation. Independent mathematical review and formal verification are pending.

## Projective argument

Two readers checked [the projective calculation](Proof.md), including the transposition of the particular shuffle, the equivariant determinant on the space of lines in the dual, the nonzero normalization by comparison with an exact exterior complex, and the Borel–Weil–Bott convention. In the quotient complex the distinguished factor contributes one copy of $L^*$, essential for the twist $a-2v-1$. Its connecting map covers every summand in the two-degree subcomplex with at least one kernel generator. The total degrees $q-1$ and $q$ give the kernel and cokernel, respectively.

The test of (3) by itself is weak when the last part is at most one. Even a large nonzero bound on the kernel need not detect whether the kernel is nonzero. In particular at $(12,12,6)$ the bound is 210, the source multiplicity is five and direct computation gives kernel dimension one. The alternating formula is exact.

## First rows and cubic vectors

A reader checked the [first-row proof](First-rows.md) from the two rectangular complements through the final cubic families. The obstruction $v=a$ is impossible at $\lambda_1=a+3$. The remaining possibilities follow from $(v-2)(a-v)\le0$. In the exterior case evaluation in length $\ell(\sigma)$ is legitimate since that type survives. In the symmetric case the argument uses multiplicity one, so a separate positive construction suffices. The four ternary seeds and all 76 eligible original shapes through $a=5$ were also checked by direct monomial counting in review.

Two readers checked the [cubic constructions](Cubics.md). In particular the elementary column reductions use products in a polynomial algebra, the initial subspaces are preserved by the upper triangular group, and each bordered determinant transforms with the required squared determinant. The even-height specialization has value $2(-1)^{d/2}d!((d/2)!)^2$ and the odd one has value $24(-1)^t(t+4)!(2t)!t!$. The mixed small pair gives 576.

## Reproduction

The [checks](README.md) include exact rational ranks, 14,536 comparisons on exterior basis inputs, all the small ternary cubic values used in the proof and 4,442 alternating-sum tests. These finite checks do not verify the general proofs formally. The result concerns ordinary multiplicities. There is no claim about injectivity of the canonical Foulkes–Howe map.
