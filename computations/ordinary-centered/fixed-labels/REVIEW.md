# Internal review

29 December 2026. This is a check of the argument and calculations in this directory. Independent mathematical review and formal verification, including of the earlier inputs, are pending.

## Scope

The proposed conclusion concerns ordinary characteristic-zero multiplicities for $b=a+1$ with two simultaneous lower thresholds on $a$ and $\lambda_{a-2}$. Failure supplies a kernel vector. Every use of the output identity starts on the original vector. The proof does not deduce injectivity on every isotypic component in this range.

## Checks of the argument

* **Uniformity.** The contradiction uses a single sequence and persistence under every fixed number of extra pairs. All maxima are over finite types up to relabeling after bounding their size. The bound for the number of edges at fixed labels can depend on the sequence. It is fixed before choosing the final reserve.
* **Block hits.** At an outside receiver the internal marks exhaust a private block. At an inside receiver first fix the internal marks and use the replacement calculation with disjoint spare pairs. The extra use of the label shared with the test does not invalidate an identity among internal products. A short replacement on an attachment can be extended on separate labels when needed.
* **Six doubled edges.** An inside receiver other than the center can free at most one mark at the center. Two of three intact groups still require the same new mark. At the center itself the new argument has old bracket degree three. At the desired receiver there are $D+5$ zero positions, leaving $D+2$ donors after three marks. The even parity is used on equal-degree pairs only after accounting for the sign of all $k$ cofactors.
* **Seven-triple coefficient.** The construction was first solved by straightening binary brackets with Plücker relations and rational elimination. The certificate instead uses polynomial coefficients in a binary chart and cyclic expansion of triples. It checks ten receiver possibilities. The only pairing and triangle relations use labels away from $0$. The three lists for an outside receiver with $0$ unmarked have no square relation at $0$ and no extra multiplier. All other lists requiring reduction include one passive leaf. The extra square relation is used with at least $\ell-4$ remaining simple leaves, after the doubled neighbors are supplied. Both computations give the coefficient $288$ with the displayed normalization.
* **Commutation.** The schedule in (5) takes $D-1$ zero positions and two leaves strictly, then one leaf at equality. The transfer from either of two unused leaves vanishes with the very same strict prefix. Off-diagonal operators on the two unused leaves commute with this prefix. The two permutation characters disagree for even $b$.
* **Saturation.** Maximality only rules out further minors missing a member of $C$. Equation (7) makes this sufficient by consuming one more cofactor, chosen on a fresh pair. If an omitted slot is in the padding matching one can spare its pair before reapplying it. At $s=0$ the short-column conclusion follows from the row dimension.
* **Weights.** The bound on first parts is applied to $BQF$ before the final $l+1$ cofactors. On the restricted slot group each such cofactor costs at most two polynomial boxes after the inverse determinant is removed. The rank restriction is applied to the top letter rows alone. The remaining two rows add at most nineteen boxes. The count $2d-2c=2(K-s-3)$ uses $b=a+1$ and the final twist by all $K$ cofactors restores $b+2$.

## Remaining dependencies

The proof uses the preceding [isolated edge argument](../isolated-edges/Proof.md), the [bound for trees on cycles](../rooted-trees/Proof.md) and their local inputs, including the [comparison with bounded exceptions](../reverse-growth/Theorem.md). The executable checks address the new identities in this directory. They do not check all earlier drafts or give a finite cutoff.
