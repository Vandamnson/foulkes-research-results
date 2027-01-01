# Internal review of the adjacent argument

Reviewed 1 January 2027 in the same computational research project. Separate agent reviews and the checks here are internal. The argument still needs independent mathematical review. It also depends on previous research drafts, whose entire dependency chains have not been independently certified.

## The logical split

* The source event in (5) of [the main argument](Proof.md) need not be invariant under the row equations. Its compressed projector is used for a spectral split within a space satisfying those equations. On the lower spectral space a union bound suffices. On the upper space the larger count and strict threshold imply the weaker count and closed threshold of the receiver argument. Both spectral spaces have the original permutation condition outside the ordered sites.
* For gap one, the fixed-distance input is required only at fixed gap and distance. The [fixed-gap result](../fixed-centers/Proof.md#1-result) gives this directly. The earlier paper for larger gaps uses a polynomial bound in the gap. The strong ratio in the local assertion needs both shape cuts.

## Few exceptional sites

* The two-mode compression must be computed before reading the records. The sine and cosine multipliers have a combined error quadratic in the change of angle. The $z$ compression has the same leading coefficient on both branches. The geometric tail estimate is uniform up to the stated occupation cutoff because $.525-.44<.10$.
* The earlier excess raises need a separate row and column sum bound. Keeping the angle zero beyond the lower threshold ensures sparsity at both ends of every changed transition. After applying the labels one retains the contraction estimate, which ensures a gap remains for the matching removals. The bound for the earlier overshoot uses $1.044-.558=.486<.487$.
* The prescribed removals project before counting ranks. On the symmetric tensor component, restriction of the Specht identity to each removable predecessor has a nonzero block. With derivative row indices included, the resulting highest-line count is one per predecessor copy by Pieri. The rational site root between two affected sites restores signed degree and is injective there.

## Many exceptional sites

* For the activation step test the pure auxiliary power before applying any projection to row types. The good row projections commute with the projection off the kernel of the common-direction derivative. Their two norm estimates therefore suffice. A rank-one substitution increases the bound on contraction rank by at most one. This applies twice, first at activation and later in the excess transfer.
* The positive-transfer estimate uses the squared norm of a column of derivatives and its inner product with the receiver column. This gives the term $U^2/\ell$, including the convention at $\ell=0$. At each step joint injectivity is proved on the ambient space with fixed aggregate donor degree and fixed receiver degrees. One then restricts to the individual signed grades. The coefficient count uses one common matrix per group, shared across all receivers.
* Two issues arose in review. A bound on the total $z$ degree was insufficient for the last row estimates. The Poisson output now has a per-site cutoff $a^{.075}$ above the mean scale $a^{.07+o(1)}$. Also, minimizing only the sum of squares would leave possible contributions from negative-letter transfers. The revised selection maximizes the original aggregate excess degree on the ordinary sites first. At the same maximum a different placement would strictly decrease the original sum of squares. The interval test is used only for injectivity and commutes with the final deficit projections.
* The actual output is projected to whole allowed types. The equations on minors are preserved. The final contraction multiplicity is counted by the lengths of the Cauchy factors in the contraction slots. The logarithmic costs are below the exponent $.525$ of the gain, and the final spaces meet the [restoration requirements](../sparse-excess-channel/Restoration.md#1-hypotheses).

The checks in [the reproduction guide](README.md) test specific calculations and finite models. They do not determine when the asymptotic inequalities begin.
