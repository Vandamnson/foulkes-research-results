# Research notes

The [dated investigation map](archive/Investigation%20map.pdf) and [ledger](archive/research-ledger.json) describe the earlier exploration. Its [reading guide](archive/START-HERE.txt) refers to files in the full historical bundle. The [release](https://github.com/Vandamnson/foulkes-research-results/releases/tag/v0.1.0) includes that bundle with its original layout, papers and scripts. Some early drafts propose broader conclusions than the later formal work establishes. Use the [theorem guide](../docs/RESULTS.md) for checked statements.

The [bivariate estimate](Bipartite.txt), [parity construction](Parity.txt) and [correction for further rows](FurtherRows.txt) record the thinking behind the later Lean proofs. The [higher-rank construction](HigherNext.txt), its [grid formulation](GridPlan.txt) and the [thin-tail analysis](ThinNext.txt) contain research proposals. Only the portions represented by checked theorems in the formal tree are certified there.

The [experimental Lean files](experimental/) preserve the last marker-construction work separately from the audited source.

## Where the lifting idea led

- The [determinant lift](archive/proofs/bottom-transfer.txt) and [adjacent comparison draft](archive/proofs/bottom-comparison.txt) develop a proposed injection for degrees $(a,a+1)$ on shapes with $\lambda_a\ge2$. The latter note states the hypotheses, describes how the lifted map returns to the original type, and identifies its proof dependencies. This argument has not been formalized here.
- The [balanced projection](archive/proofs/balanced-lift.txt) gives a proposed reduction for larger gaps to injectivity on a smaller space. The injectivity needed in general is still an assumption.
- The [bundle calculation](archive/proofs/bundle-map.txt) records a different polarization whose kernel is already nonzero at $(8,9)$. It is a useful test for proposed replacements. The [binary-divisor note](archive/proofs/many-conductor.txt) develops a related expansion.

These drafts do not assert that the canonical Howe map is injective at $(5,5)$.
