# Internal review of the one-site argument

18 December 2026. This is a mathematical and computational audit of a proposed proof. Independent review and formal verification remain outstanding.

## Proof checks

1. **Which comparison is proved.** The target minus the source is the sum of the outer increment minus the inner increment at fixed tail. The diagonal first row must be legal for this argument. Section 2 checks $2L\le a^2$. Sections 4, 7.3 and 8 address the cases where that estimate was not imposed. Height greater than $a$ gives zero source. A cap at least $\lambda_2$ is inactive in that type by Pieri.
2. **Order of the cap corrections.** At $n=a+1$ a new positive site and a site beyond the cap can occur together. The extra term is the difference of the centered characters on $a$ and $a-1$ sites. Dropping it would already change 42 of the 238 increment checks. Section 8 retains the double occurrence in the inner count. Marking one degree-$n$ site overcounts it by the exterior square.
3. **The transfer.** In (5) the factor from the last site is already linear in its scale, so changes in the lift or the compensating site do not affect the coefficient. Reordering transfers is legitimate separately on each independent multidegree since distinct inputs have distinct output multidegrees. At the all-quadratic endpoint the vanishing at sum zero is applied only after excluding the other profiles. The determinant argument uses at most $n-2$ letters.
4. **Derivative kernel.** Section 7 concerns the first derivative. A kernel of this derivative need not be the kernel of the full multiplication map. For the high powers one needs directness through degree $D+1$, including the equality $2p-3$. The direction affecting a given other site is used at most twice. In recovering the donor, the dependent-site term must be differentiated by differences that leave that site fixed. The contraction is invertible on $n-2$ letters, where the independent sites span generically. Invariance under permuting all sites then turns a direct sum into one distinguished-site calculation.
5. **Two polarizations.** A block uses $k_i$ donor letters twice. The second transfer sees degree $d_i+k_i$ at the receiving position. The six spare letters are sufficient even on a triple. At positive excess, divide at nonzero scales and use a compensating direction before taking a limit. At zero excess the two-letter factorization argument uses generic balanced scales directly. The image vanishes to order two, so it is disjoint from the image of a complement to the derivative kernel.
6. **Strictness.** The determinant products use every centered site and have even local degrees. Their common nonvanishing can be checked on real inputs with nonnegative summands. The lower bounds hold for each allowed $d$ separately. No independence across different $d$ is assumed.

The supplementary [coefficient restriction](Restriction.md) uses the divided block evaluation from the pairs and triples paper, including its five-site base calculation. Its tests apply to a spanning set in the dual free algebra. The cost of earlier tests is used only to bound the excess in the slot argument in Section 6 of the supplement. The one-site argument does not use this supplementary theorem.

## Reproducible evidence

| Program | Recorded scope |
|---|---|
| [edges.py](edges.py) | [Section 7.3](edges.txt) enumerates 112 tails and 236 legal instances, with 131 equalities and 105 strict inequalities. Newton iteration and permutation-cycle enumeration agree. Also checks three nearby shapes at each of eight sizes. |
| [characters.py](characters.py) | [Character calculations](characters.txt) on 3,430 pairs of a free-algebra shape and a site count, 238 increments in Section 2 and seven examples of the supplementary bounds. |
| [test_cases.py](test_cases.py) | [Ordinary multiplicities](test_cases.txt) of those seven examples from full weights. The last column is compared to the character calculation by the replay script. The column of test numbers refers to the three rows of (1) in the supplement. |
| [limits.py](limits.py) | [Endpoint checks](limits.txt) include 4,758 degree lists, determinant specializations, 22 zero costs at width three, six strict-family gaps and three parity examples. |
| [derivative.py](derivative.py) | [Fourteen highest spaces](derivative.txt) with 87 candidate columns. The ranks add to the predicted 23 dimensions. |
| [two_donors.py](two_donors.py) | [Binary weights](two_donors.txt) for the full derivative kernel and the second map. Ten derivative weights have ranks totaling 2,476 out of 2,488. The double polarization has 300 independent columns in total, including tests of odd generator degrees. Four of the 21 double-polarization weights have zero input since $P_1=0$. |
| [width.py](width.py) | [Width comparison](width.txt) on 99 shapes, including 38 outside (1). Checks (11) separately for the outer and inner increments, and the lower bound from the two images. |
| [residual.py](residual.py) | [Adjacent comparison](residual.txt) for 255 wider shapes. Both increments, the quotient character and the sum of strip costs were computed separately. |

Only the first table in [edges.txt](edges.txt) enters the proof of the three main criteria. It totals all cases left by the stated height, cap and first-row reductions for $a\le5$, $s\le1$ under (1). The two counting routines share the Weyl character formula but use different weight algorithms. The finite-field evaluations use a fixed seed and the prime 1,000,003. An attained modular rank gives a lower bound over the rationals. Rank deficiency in a sample does not prove a characteristic-zero relation. The uniform kernel and injectivity conclusions depend on the written arguments.
