# Internal review

The proof was developed and examined by several AI workers. The review covers the reduction, the way it uses prior project arguments and the local calculations below. There has been no external mathematical review or formal verification.

## Connecting the arguments

* The [Capelli corollary](../capelli-transfer/Proof.md#4-a-consequence-for-determinant-tests-of-arbitrary-rank) is applied to the original symmetric highest vector at even width. The disjoint shears in (5) are precisely the hypothesis there. Five copies have bounded support for fixed rank. Only the single-change family remains, which is treated by the [one-short-row theorem](../even-adjacent/Proof.md). The threshold excludes the additional width-six example.
* A determinant with support in a free set changes the action on that set by a common determinant twist. Complementary minors reduce the verification to the ordinary rectangular representation. The use of the scalar character in Section 3 occurs twice, with different free sets.
* The Noetherian descent, conversion of multiplicity conditions and extraction of splitting lines rely on [RT](../fixed-rank-polynomials/Proof.md). The argument here uses the comparisons through the splitting test and changes the correction step. It does not use an estimate uniform in the gap.

## Local calculations

* In (3) the private sites can be reassigned because they have no residual occurrences in the selected coefficient. After the common strict donations, the commutator argument concerns the vector with the square of a disjoint shear already applied. The even raising length at the other pair uses both the swap sign and the parity of the width.
* In (6) the $A$ vectors may be chosen from the coordinate vectors and their pairwise sums. Their squares form a basis. Every selected cofactor differentiates a donor and omits a separate set on the first pass. For a core, only the new petals have to be separate. Repetition is valid at residual rank zero.
* The correction at the physical line is stationary for squarefree probe perturbations. A full quadratic hit need not be stationary. The half-unit allowance in Section 4.3 accommodates it, using the calculation of the clean first variation after projection along a transversal. In the auxiliary block each occurrence of an input in the old polynomial gets a separate tensor, including when degrees agree.
* In (14) and (17) the number of copies used in the transfer test is fixed before the reserve for cofactor extractions is computed. The short-list argument uses only finitely many identified generators and boundedly many slots in the expressions that are polarized back. No bound uniform over ranks is obtained.

## Shared omissions

A second-center mark loses a row of the second star and increases the spectator weight by one. The decrease of $t_p$ provides the required remaining rows, even if the other center is marked too. The last two common donations come from degrees at least $D+2$. Every other common donation ends at receiver degree at most $D$.

The falling factorial at a single common label differentiates only the first $a-r$ rows. It stays nonzero because the lower letter rows have bounded total weight by the induction on rank. Once the replacement labels are made distinct, each label is present in at most two of the retained edges. A replacement label may also lie in one of the unchanged petals, which accounts for the spare petal in the proof.

The finite scripts and their recorded outputs are described in the [reproduction notes](README.md). They test particular algebraic identities and examples. The global inference depends on the proofs in this draft and the linked drafts.
