# Internal mathematical review

These are checks of the [manuscript](Pairs.md) and instructions for independent scrutiny. The results are provisional.

## Recovery and its scope

* With the Fischer product the adjoint to multiplication by the marked variable is the full gradient. The normalization $1/c$ in $P$ is necessary. In (3) the eigenvalue pertains to the two-slot space of degrees $(c,c-1)$, while the harmonic operator acts on two equal slots of degree $c-1$. The extra degree is in the separate mark.
* A two-row type of second row $r$ can arise from second row $r$ or $r-1$ before inserting the marked letter. Their swap signs differ. For $r=0$ the auxiliary term $\eta_{d+1}$ in (5) cancels. Three-row types can occur in the larger marked space. They disappear at $P$ on the two slots in question.
* The derivative in $s_i\nabla A_i^{-1}G$ becomes a derivative at $v_i$ after swapping. This is why the product rule in (7) uses $E_i^{-1}G$. For several receivers we can process any chosen receiver last. The projections at the other receivers commute with its recovery operator. We do not require two recovery operators to commute everywhere.
* In the converse, for each $i$ separately the inverse on degrees $(a+1,a)$ is applied to a polynomial divisible by the marked letter in $u$. Divisibility of its preimage is not automatic. On the exceptional pair type the marked letter migrates to $v_i$. This gives the coefficient $a+\dim V$ in the trace. Orthogonal projections with zero sum on a vector each kill that vector.
* For two donors the argument after (9) uses $E_1 R_2 f_1=v_2\cdot E_1\partial_u f_1$ where the derivative acts first. The $v_2$ coefficients are untouched by $E_1$. For larger counts the trace tests suffice for the individual preimages and one gradient identity. No general simultaneous lifting theorem is used.
* The uniqueness proof uses only symmetric inputs, including a sum over choices of the exceptional donor. For $r>1$ the complementary highest vector has a term carrying $r-1$ letters $y$ at that donor. The other choices cannot generate this term. At $r=1$ the linear mark is changed and the equal contributions add with the same sign.

## Averaging and the commutator

* In (12) each input first has $h$ retained blocks per donor. This is the single-receiver construction for $b=ha+1$. It agrees with the marking of (1) at $h=1$. For $h>1$ the original extraction (1) would have more receivers.
* The input highest vector pairs nontrivially with the centered power sum because $(a-1)^b+(a-1)(-1)^b$ is positive. The vanishing at the old output profile uses both symmetry and the cap. The functional kills the entire old image by self-adjointness of $C^*M$, proved on labeled partitions. Normalizing both maps by averaging changes only overall scalars.
* Formula (14) uses the norm for symmetric tensor monomials. The binomial factors in the highest projection cancel those norms. Formula (15) counts exchanges of two unordered subsets, without matching their letters. The two possibilities for keeping or moving the original $y$ give different adjacent coefficients. Adding them before the binomial sum proves (16) even when different exponents describe the same unmarked profile.
* The two-row witness behaves differently from a test of the whole map. It certifies a rank increase for a generic pencil by mapping from the old kernel to the quotient by the old image. It does not certify the final rank of any full injection.
* The specialization $c=a$ in (17) and (18) uses the [earlier determinant reduction](../exterior-transfer/Exterior.md#2-removing-a-determinant). Here the empty receiver reaches degree $a$, whereas in the recovery theorem one starts with one extra letter to reach $a+1$. The commutator has orthogonal components from $P\mathcal H(I-P)$ and $(I-P)\mathcal H P$. It is sufficient to prove injectivity on $J$, but the exact obstruction also requires $jT\in DX$.

## Numerical certificates

[Local calculations](harmonic.py) use rational arithmetic. The two implementations of $H$ use the Newton coefficients and interpolation from the eigenvalues $t(t+1)$ respectively. The transfer inverse in the earlier draft is independently checked by forward composition. [Recovery tests](markers.py) include every ordered binary monomial input and both recovery orders for $(a,k)=(2,2)$, with further examples at other parameters. The coefficient systems use rational elimination.

[Trace tests](trace_test.py) use complete labeled weight blocks. The test first compares rational columns to the trace formula. Modular elimination at 10009 gives an upper bound on the dimension in characteristic zero of the simultaneous solution space. In the tested weights this bound equals the dimension of the known injected image, counted from the input. The coincidence is evidence only at those weights.

[The averaging check](averaging.py) uses the divided powers, both kinds of retained slots and rational coefficient extraction in (14). [The commutator check](combined.py) uses alternating determinants and compares $2a[P,\mathcal H]$ to the difference in (18) on all indicated columns. It uses the modular pivots and integer verification of any missing rank from [the earlier code](../exterior-transfer/reverse.py). At $a=3$ the example has a nonzero commutator coefficient of absolute value one after undoing the integer scale of six.
