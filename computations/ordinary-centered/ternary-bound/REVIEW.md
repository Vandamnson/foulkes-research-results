# Internal review of the fourth-part argument

This proposed proof depends on earlier research drafts. Independent mathematical review and formal verification are pending.

## Inputs and quantifiers

* The starting sequence would have products of orders tending to infinity. The family of finite patterns used in the proof therefore has members of every order. Nonmembership excludes a fixed finite set of patterns and all its relabelings eventually. The proof fixes one sufficiently large finite order before sending $a$ to infinity.
* The linear support estimate uses both the [bounded-degree decomposition](../ternary-tetrahedron/Proof.md) and the [exclusion of repeated balanced products](../ternary-balance/Proof.md). In the case of unbounded degrees, deleting brackets to lower the maximum to three yields a bound on the **number of high labels**. The estimate on support itself is used only for products with bounded degrees.
* The lower bound on the order of the determinant tests when the fourth part from the end diverges also uses the [prior third-part bound](../fixed-labels/Proof.md). The argument inside the transfer calculation takes no isotypic projection.
* The last step with equality on zeros uses the [bounded-exception comparison](../reverse-growth/Theorem.md). Its number of exceptional positions depends on the fixed test order. The singleton case uses the [compression estimate](../singleton-blocks/Proof.md) after concentrating three tail rows.

## Sampling and the coefficient lemma

A designated tensor entry keeps the whole credit for its original label. An extra fragment has degree three by itself, even when retained without that entry. Thus an unexpectedly present label increases all three counts together. The grouping into a single cone of linearity is needed for additivity before the random half-sample. The shift from the homogeneous function to the objective in the proof costs only a bounded additive error.

The full product-rule action on derivative data is important. A sum of derivative weights can vanish while there are still nonzero derivative directions. In that case the ordinary scalar action on data would fail. The new zeros are closed under deletion of cancelling subsets, and all those operations have a mixed exponent at the new label. The order-raising correction is nilpotent on a fixed finite list. At a single positive tangent a missed direction can be returned to the fixed space, requiring differentiation of a lower zero along the fixed space. Two positive tangent actions could reach the full cubic. The proof uses the joint spanning condition in that case.

## Receiver selection

The square sum is minimized at the same order among all maximizers before identifying divergent labels. When one center receives and the new count of high labels could fall, the receiving center is the only one, and the surviving support would have nonpositive excess despite uniformly bounded degrees. This alternative uses the support estimate directly. In the last-singleton case there are at least five singleton positions, allowing three to be used for the tail and leaving at least two for compression.

A separate internal reviewer checked the new argument conditional on the cited results and reproduced all four programs against the recorded outputs. In particular the review checked that the comparison of powers of maximal ideals is made in the ambient module, before taking the quotient by realizable data. No stability of that submodule under the ordinary scalar action is required.

The finite checks test inequalities on relaxed local configurations. The enumeration represents offsets $\tau$ down to $-11$, support offsets down to $-10$, up to four centers, bounded main receiver degrees through nine, and a center representative of degree seventeen. For comparison of square sums the last check takes large center degrees explicitly depending on the representative degree bound. The mixed-derivative test enumerates subset deletions and validates the product rule and filtration on finite arrays. The sampling test uses small assigned pieces and checks exact expectations after identifying labels. These checks leave all limiting and geometric steps to the mathematical argument.
