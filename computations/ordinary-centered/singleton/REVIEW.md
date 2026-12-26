# Internal review

Self-review of [the theorem](Proof.md) and [the root count](Roots.md). Independent mathematical review and formal verification remain pending. The interval reductions, signed model, moment correspondence, transverse criterion, equation construction and interpolation are earlier project inputs.

## Choice of basis

The line of the singleton need not be an eigenline of the whole row moment. The proof uses the compression to the orthogonal complement. All root matrices and their adjoints have zero row and column on the singleton, so only that compression enters the commutator. Strict variation follows from the matrix inequalities on the original moment in every basis. No step requires the list of diagonal entries in the new basis to equal the original eigenvalue list.

The low and high terms have one row vector each per size, with a common core vector for all subsets of that size. This is needed for the rank obstruction when every high subset is a triple containing a common pair. The corresponding three-vector is decomposable even when its coordinate support contains many triples. Dropping the rank obstruction would allow spurious examples.

The singleton can serve as the omitting set when deleting pairs from a containing set of size at least five. Coincidence of outcomes from addition and deletion requires a four-member class and identical sets outside it. In that configuration changing one support avoids the coincidence. In the strictness argument the possible three-member class is treated separately, since internal additions of two positions can retain all but one member. Such a triple would require a detecting entry inserting the singleton.

## Lifting and interpolation

The two-letter core has one free coordinate in size one. The inequality giving regularity uses three per triple and one per singleton. The finite-order loss bound with nonscalar core includes the linear term, since the cubic contribution alone is only twenty at dimension five. For scalar core and nonscalar row the linear sector is again retained to make the bound strict.

The determinant twist is present on every target site, including residual sites. The twisted core degree minus the initial row degree is twice the count plus the later excess minus the later deficit. This is what ensures the prescribed number of sites after interpolation. The parity adjustment can omit one exterior entry of size four outside the last minor while keeping all size-two entries. The copy budgets refer to fixed initial degree and later indices. The residual embedding may use fixed bases before taking the equivariant span.

## Checks and scope

The [root test](roots.py) fixes the singleton as position zero and sorts the other values. It exhausts eligible families for $k=5$ with integer values from $-4$ through $4$, and for $k=6$ from $-1$ through $1$. Counts refer to assignments together with supports, including some formal supports that may be unrealizable. Families with only decomposable triples forced by two common factors are excluded. Higher ranges are sampled. For supports with no one-swap neighbors of equal size it also computes a rational rank using all coefficients one. The kernel requires both the negative matrix and its adjoint to kill the vector. There is no inference from the sample to arbitrary real directions.

The [family checks](counts.py) count rows in groups and independently sum all initial exterior core degrees before subtracting the contractions. The [ordinary checks](characters.py) compare the mixed identity in both orientations to direct multiset characters at $(5,6)$. Those small shapes are separate from the infinite families. No effective onset is established.
