# Internal review

Research draft developed with OpenAI Codex. Several internal passes, including separate agent reviews, covered the general calculation, the binary comparisons and the boundary moment argument. Independent mathematical review is pending. The proof relies on earlier research notes and their finite checks. This review did not rederive every earlier result.

## Points checked

* [GeneralRow](GeneralRow.md) distinguishes the full shear kernel from its image after requiring every site to use a transverse letter. The surviving centered increments can be taken at their actual first cap because an omitted site of degree above that cap would require at least $M+c$ letters. At the Weyl wall the two equal exponents give zero.
* In the second Koszul calculation a putative differential between positive cohomology rows goes in the direction of **increasing** $J=s-M$. The two possible internal degrees require a strictly positive quantity at its start and a strictly negative one at its end. The generators at $M=r+1$ are accounted for separately. For $r=1$ the displayed first coefficient includes an additional contribution and the endpoint at a single-row $\rho$ is checked by a separate quotient.
* [GeneralPair](GeneralPair.md) uses the entire signed sum for each starting degree. The finite ranges include the parity choices and the additional products at the second site. The positive-twist argument uses the earlier neighboring directories.
* [EqualMean](EqualMean.md) treats $m=q-1$ separately at $s=m+2$. The determinant changes the permutation character to alternating. The reduction to an earlier theorem when $N\le9$ uses $w>e$, so the [mixed result](FreeMixed.md) is never invoked in the proof of the ordinary comparison.
* In the [infinite bound](EqualMoment.md) the small-alphabet estimates count skew rows after removing the subdiagram. The remaining free moments are obtained by subtracting the truncated relations. The interval variable is $1/m$, unrelated to the binary character variable. The smallest certified margin across the five lists is greater than $23/100$.
* In the mixed argument the ordinary theorem handles a single legal corner, and a reflected weight is used only on the part of the expression compared by formal characters. The previous extra restrictions for the ordinary comparison in the free families can be dropped here by the width-four and mean-two results. No mixed conclusion for arbitrary $\nu$ of mean at most two is claimed.

## Scope of the calculations

The [reproduction guide](README.md) distinguishes finite steps in the proof from supplementary checks. The shift test checked 274 identities across 23 choices of $\rho$, of which 12 have several positive increments. The direct mixed test checked 1,828 labels across six tails, with 1,344 strictly positive mixed differences. Neither test proves a universal statement by itself. No formal proof of this draft is included.
