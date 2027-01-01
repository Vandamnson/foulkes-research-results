# Internal review

Separate internal review checked the graded restriction, deletion, scalar estimates and propagation. These checks are part of the same research effort. External review and formal verification remain pending.

## Places where the parameters matter

* A start at $d=3$ would require $2K+3\le 2(N+1)$ when $u=0$. Here $K$ can exceed $N$. Starting at four gives the required string length and permits full scalar spaces at $u+e\le3$.
* In [the small-support estimate](Scalar.md) one must charge the extra exclusions as well as the baseline when the inequality is omitted. At $c=e=2$ there are three and six lower partitions at the two omitted degrees. At $e=3$ there are at most four. This point was corrected during review. All fit in the $9(K+1)$ term. At $c=0,1$ the proof uses a separate encoding to avoid interpreting $1-z$ as a positive counting series.
* For [deletion](Deletion.md), a union of exactly $e+q$ misses a label even at $e+q=N$, since it starts on $N+1$ labels. In the matching argument the temporary mark is recoverable from the incoming data. The output can have more distinguished labels than the input. The direction of containment of stabilizers gives an injection by summing over fibers.
* The interpolation step needs $l+H+2\le N$. Larger heights are handled first by the three-row estimate. While propagating, $K-D$ stays fixed and the sign interpolation comparison covers the transition at $q>2D'$.

## Numerical checks

* The [exact rank tests](ranks.txt) cover 19 deletion maps of total quotient dimension 887 and 17 graded substitution tests. The computations use products of minors and integer elimination.
* The [matching tests](hall.txt) check 7,170 degree endpoints, reverse 220 sampled edges and check the propagation and corollary arithmetic.
* The [tableau tests](tableaux.txt) cover 6,385 scalar comparisons at $K=10D$ for $2\le D\le10$, varying $q$ through $2,D,2D$. All 87 deficits are columns. The 201 companion checks pass. The exact-support characters are also tested at widths two through six.
* The [encoding tests](codes.txt) exercise recovery for the three constructions, including the first allowed $K$, both jumps in the list of reserved parts and the extreme large tails.

The finite calculations test the proof mechanisms. They do not establish the all-parameter statements on their own.
