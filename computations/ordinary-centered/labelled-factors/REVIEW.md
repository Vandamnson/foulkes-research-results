# Internal review

This is a research draft developed and checked with OpenAI Codex. The checks below include separate proof passes within the same system. They are not independent expert review or formal verification.

## Two extractions

* The base case uses the injectivity of the first extraction on the full space and the second on the symmetric residual space. The latter fails on the alternating residual space.
* In the deletion step, at $h_j$ the omitted donor and the two unused receivers all have degree $r$. The shear between any two of these follows by a commutator through the omitted donor. The two operations to cancel in the triple commutator transfer out of degrees $r+2$ and $r+1$ to receivers of degree $r$.
* Induction cancels the last two partial extractions only with an available symmetric pair. The move in the spectator variables $x,w$ commutes with both of them. The sign projection enters after this cancellation.
* The two coordinate functionals on the sign twist of the standard module are independent even at $m=3$. The forcing argument uses the projection onto a full block isotypic component **before** the partial transfer. Complementation changes the donor weight from $m$ to one and leaves the sign action unchanged for odd $m$.
* In the graph argument, the inverse column has zero sum on the chosen chart. Its update by a rank-one matrix gives the degree $m+p$ term. Coefficient positivity is applied after restriction to symmetric tensors. An edge with both endpoints repeated can be split using one new label. The case of $p=m-1$ still leaves one extra exponent for the marked label.
* On binary inputs the alternating space in the square has dimension $m+1$, and its residual target is zero. The theorem gives containment of the kernel in the alternating space, with no equality claim for general letter rank.

## One receiver

* Evaluation at the first coordinate vector is used only as a sufficient detection test. In the prescribed range, $\mu_1\le b$ bounds every site degree by $b$ automatically. Individual site scalings are used in the surrounding space, before passing to the sum-zero hyperplane.
* Projection of the coordinate tests onto exterior powers preserves the identity used for the exchange. A zero-height column has a complement equal to the whole label set. It is never chosen for insertion of an absent label.
* When at least $m-1$ positions omit $z$, the contrary private-label count exhausts all labels except $z$. It forces every complement to be a singleton, precisely the excluded case. This step uses the nonrectangle hypothesis.
* The argument works for arbitrary labelled tensors in the stated letter range. No higher second part is inferred from the examples.

## Reproduction

See [the commands](README.md#reproduction). Full column rank over the prime field implies full rank in characteristic zero. In the direct checks of the prescribed transfer a rank deficit of one at the rectangular weight is also forced in characteristic zero by the determinant power. All other reported ranks are full on their tested domains or spans.
