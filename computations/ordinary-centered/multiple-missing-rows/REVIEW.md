# Internal review of the missing-row comparison

The [draft](Proof.md) combines a two-stage matching with a separate one-marker map. The two parts received separate AI-assisted mathematical reviews, including a check that their output spaces separate. No unresolved gap was identified in those reviews. Independent mathematical review and formal verification remain pending.

## Upper bound and matchings

* The source and target length tests in [OE](../one-over/Proof.md) allow the zeros padded at the bottom of the partition. They contribute exactly $m$ copies of $u$. The leading equations use all marker degrees jointly, so no estimate on active surplus is required. Full-site powers on old factors are retained.
* At the separate insertion the maximum size $q-p$ forces all its original markers to have size $H$. The other positions cannot reach that size. Missing the maximum can add several smaller sizes carrying $u$, but the resulting sorted list is strictly smaller. This uses the entire multiset above $s$. At the higher cutoff $T$ equality only requires equality of the truncated multiset.
* The first matching avoids existing occurrences of $q-p$. Its output records the new size together with the second-group count. The second matching includes that new size among its input entries whenever it meets the higher cutoff. Every new size added there has full multiplicity $m$ or $m+1$, hence determines the family. At $m=1$ the right-degree estimate is three. The lower bound on the number of available sizes still suffices.
* At fixed maximum high list one can read all mixed terms at the second insertion before passing to the first matching. The actual old letters may contain $u$ on either kind of factor. The chosen words lie in $V$, so an edge incident to $u$ is automatically avoided. The letter omissions on $A_0$ are unchanged when one determinant and one site are added. This keeps the graph exclusions within budget. After direct recovery, taking the greatest remaining full multiset at fixed group count recovers the first matching.

## The one-marker map

1. The single-marker operation in [DB, Section 3](../ordered-blocks/Direct-blocks.md#3-a-list-of-generators) has the requisite normalization through level $2m+1$. The convolution in (6) uses ordinary derivatives on the active factors. The constant term multiplies the zero operation $Q_0$.
2. The two maximal counts in Section 6 are taken on the entire single-marker input. Replacing the last letter by an earlier one increases neither count. At the selected component the marker can therefore be chosen without that letter. At the maximum output count, every competing term must have started at the same high count and have derivative index at most $r$.
3. The disjoint new omissions can avoid both the high omissions and containment in any one smaller factor. The estimate by $48R^2/12^R$ includes $R=3$. There are more prescribed high sites than there can be old occurrences of $u$. One shared site forces the companion. Displacing any other prescribed site would put all its omissions in the original marker, exceeding its size bound.
4. The one-marker reading has strictly more than $m$ high sites. Every output from the other positive counts has at most $m$. All are in the same derivative kernel, whose quotient supplies the zero-marker contribution.

The [finite checks](README.md#reproduction) are reproducible tests of the stated components. They do not check every earlier lemma or resolve the unrestricted conjecture.
