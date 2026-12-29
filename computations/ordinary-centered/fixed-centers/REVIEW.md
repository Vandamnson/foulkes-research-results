# Internal review of the fixed-gap argument

This draft rests on the structural result in [bounded changes](../bounded-changes/Proof.md#2-exact-tests-in-ordinary-rings), the [dual-number constructions](../splitting-direction/Proof.md) and, only for the ordinary comparison at gaps one and two, the [earlier comparison for almost constant partitions](../reverse-growth/Theorem.md#1-statement). None of these inputs is presented as externally certified. The last comparison has its own chain of dependencies. The kernel theorem does not invoke it.

## How the arguments were compared

Separate agent derivations were compared for the column construction, the treatment of overlapping center labels, and the rule for several receivers. An additional review traced the mixed polynomial ring and derivative inputs of the finite test theorem. Other checks focused on the following points in the assembled proof.

* The sequence reduction selects highest vectors only in the kernel of the specified transfer. Laplace expansion of leading minors in the slot span gives detection by unprojected differentials whenever the specified part is large. One does not need a gap to the next part.
* The maximal number of outside centers is taken after maximizing the ordinary dimension. Unchanged determinants with the chosen bases force all these centers simultaneously. An occurrence changed on a shared center spoils at most one factor per derivative. To test a separator or a linear combination, split the tensors across blocks while preserving its internal sum.
* The orbit ideals for saturation fix $C$ pointwise. Products use separate ordinary supports. One untouched block converts an element of the saturation into a member of the original ideal. Removing it preserves the deficit. Any center mark elsewhere strictly increases the remaining deficit. These steps account for center marks even when several colors use the same label.

* The last rows of the inverse frame are insensitive to rescaling any basis column. This fixes the degree at each shared label after clearing denominators. Projection onto the old polynomial at a coordinate basis takes place over the complex field and is transported to transverse bases by the determinant characters.
* A full hit on a probe uses a single polarized copy. On an ordinary input of the extremal polynomial it may contribute two units of cost but must spend at least $g-1$ derivatives. At gap one the original direction stays exact unless there is a full probe hit. At the designated receiver set the projection needs equality on unrestricted old arguments only for clean probes and frame.
* For several receivers the sign can be computed either by exchanges in the omitted and differentiated word or by a kernel matrix for the differential symbols. In the latter calculation order the receivers first. If the old symbol matrix is $X$ and $V$ is a frame for its kernel, the enlarged symbol matrix $(XL,X)$ has kernel frame with block rows $(1,0)$ and $(-L,V)$. The negative signs occur exactly $gK-\sum_{j\in R}d_j$ times. Counting assignments on powers of linear forms verifies the falling factorials and gives no extra weight depending on the marked pairs.
* The two private donors per color leave only the two-receiver case with no designated centers at equality for $g\ge2$. There the unused label permits each of the two commutators. The argument gives a repeated part $b$ specifically. The repeated part $b+1$ can arise in the one-receiver argument at odd residual degree.
* Center transfers are canceled before any cofactor substitution. All remaining donor positions are therefore disjoint from every cofactor's shared basis. This allows simultaneous extraction even for the same donor in multiple colors.

## Correction during review

A fresh agent read both assembled proofs and identified an overly narrow description in Section 6.1. When a contraction hits the extra letter, a term $z_i W_{e-1}$ can remain before projection. The corrected computation includes it. It projects into $U W_{e-1}$, so the cost bound and subsequent inequalities are unchanged. The reviewer checked how the earlier comparison for the two small gaps is used, without independently reproving that earlier result.

## Limitations

The [finite checks](README.md#reproduction) are tests of particular calculations. The proof selects its finite output after passing to a hypothetical sequence. No computable onset, formal verification or proof for unrestricted gap and height follows from these checks.
