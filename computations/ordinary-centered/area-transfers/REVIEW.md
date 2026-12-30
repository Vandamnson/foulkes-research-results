# Internal review of the area bound

One Codex worker developed the initial argument and another checked it. The assembled draft includes a further corollary using the earlier pairs and triples bound. Independent mathematical review and formal verification remain pending.

## Main checks

* The low cap $c$ may be much smaller than $\lfloor L/4\rfloor$. The threshold count in the large cases is still $\lfloor L/4\rfloor$. Negative $\ell+\delta$ in case C requires the relaxed lower estimates given in Section 1 of the [draft](Proof.md).
* The ordinary single transfer is applied to the actual low kernel before taking its linear grade. The enlarged low spaces in the exceptional cases require a separate lifting argument. The degree left after removing the resolution term is bounded by $Bc+2p$, even if the entire tail is much larger.
* The two transfers use different first-row allowances. The second allowance is $H+r_1$. This is smaller than $r_2$, which separates the last placements from all single transfers. The first allowance is $H<r_1$. It separates the remaining placements, even for equal old entries.
* At fixed output, $p$ has at most $B$ possibilities. For the branch with an old donor the level $y$ has at most $B+1$ possibilities. The argument sums dimension inequalities over groups. It only uses independence within a group and against the single transfers in that grade.

## Reproduction and limits

The [checks](README.md) give 35 independent labelled columns and rank 29 out of 29 after taking symmetries in six examples. A negative control loses one labelled dimension while retaining full averaged rank. The arithmetic checks cover 776 parameter sets, including eight at equality in the area inequality. They also test estimates on enlarged input spaces. They do not calculate complete plethysm multiplicities at the displayed thresholds.
