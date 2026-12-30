# Proof review and checks

This is a proposed proof built on earlier ordinary Foulkes research drafts. Following the initial construction, three further Codex reviewers separately checked the general pair construction, the even case and the interfaces and thresholds. Independent mathematical review and formal verification remain pending.

## Checks on the argument

* In [the pair construction](Proof.md), the resolution in Section 2 uses the opposite site symmetry on the removed factors. The homological index $l$ raises the cohomology required to $p+l$. Above the length of the label vertical Pieri gives zero. Below it the full capped factors give a positive Laplacian. The count of sites removed by the high profile cancels against its degree. This supplies equality on the target. Only upper bounds are used on the source.
* The odd case uses the exterior doubleton lemma with the actual old doubleton degree and the number promoted. At even width the generic skew map is used over the fraction field only to check injectivity of polynomial operations. In both cases the operations multiply by doubletons on the full low kernel.
* The four new high positions at gap two are ordered for the count. In reversing a choice, the two pair sums recover the number of markers up to at most 30 choices. Repeated old levels shift together. A forbidden level prevents a merger and the cut is retained when counting preimages.
* In [the even case](Two-letters.md) a single marker at gap two uses the one-pair count independently of the lower bound on the number of nonmarkers. In Section 2 the extra receiver raises the high count to $\ell(\alpha)+g+1$ and reduces the low count to $b-\ell(\alpha)-g-1$. Both counts have been corrected in the draft. The sums of degrees and counts are checked directly.
* The no-full-symbol part is preserved at the lower cutoff. At fixed refined high profile the two skew diagrams in (3) coincide up to translation. The upper bound on binary weights is applied before cancellation in the signed cochain character. The allocation in Section 6 uses distinct summands even at the cutoff. The three summands used to fill the remaining degree have not been assigned earlier. Reflection averages give four invariant copies at different multidegrees.

## Finite verification

[The pair counts](counts.py) check 1,054,690 small splits and 12,000 large splits, plus 7,712 samples of the cut and shift rules. The maximum reverse ambiguity on the small splits is 11. The proof uses the uniform upper bound 30. Numerical onset margins are checked by rational inequalities.

[The derivative complexes](complexes.py) test the local vanishing in ranks two and three, using both symmetric and alternating sites. On a weight space, combining the simple raising equations and the cochain differential gives the space of highest cocycles as a kernel. Its dimension over the prime field of order 1,000,003 is an upper bound on the complex dimension. If the upper bounds in degrees $p-1,p$ sum to the dimension of the highest cochain space at $p-1$, the cohomology at $p$ vanishes by the complex identity. The cochain dimensions are computed separately by the Weyl character formula. All the tested equalities hold, over 382 matrices with 7,509 columns in total.

[The even case](even.py) checks the thresholds in Section 8 by cubing the bounds involving $n$. It also verifies 14,400 transfers including repeated maxima, the extra receiver, both site counts, and recovery from the cut and ordered output entries. The samples test the rules, including some data that need not occur in an actual Schur coefficient.

[The binary character check](binary.py) compares 1,326 extractions with one remaining ordinary letter, using a direct three-letter Weyl alternant on one side and torus weights plus reflection on the other. It tests 91,523 individual generator assignments across both gaps and 10,244 cases of the filling step. These finite checks leave the general representation-theoretic deductions to the proofs.
