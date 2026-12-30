# Internal review

The authoring and reviewing processes were AI-assisted. Independent mathematical review and formal verification are pending.

* A separate Codex reviewer checked the variation of the dual columns, the mixed derivatives for both positions of the exchanged slot, the nonvanishing specialization and the fourfold-triangle argument. It checked that the equations invoked from the [planar kernel draft](../planar-kernel/Proof.md) use the stated triangles and reran the small-size determinants. No substantive objection was reported.
* The authoring process checked the exchange directly using the unscaled complementary minors, including inputs with zero first entries. A graph expansion tests the symmetry argument without invoking the planar kernel theorem. The earlier certificate is rerun for exactly the degrees where its fourfold-triangle rows suffice.
* The integer parameter estimate was added after the separate review. The norm counts the whole pencil in the original coordinates. Every elementary transfer preserves total degree and has column sum bounded by that degree in the ordinary monomial basis. The estimate is intentionally crude.
* The determinant computation uses exact arithmetic. Section 3 also relies on the prior proof in arbitrary degree. The tests do not establish that proof on their own. No conclusion about other kernels of the pencil is asserted.
