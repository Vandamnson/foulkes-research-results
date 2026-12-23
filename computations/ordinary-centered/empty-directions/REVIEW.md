# Internal review of the binary direction argument

This review records checks of the argument and its scope. Independent review and formal verification are pending.

## What the result changes

* The one-column problem here requires exactly $a$ rows with $\lambda_a=1$. The [earlier two-column problem](../four-slot-transfer/Four.md) starts at $\lambda_a=2$. The construction uses the quotient from [Section 4 of the determinant reduction](../alternating-recovery/Recovery.md#4-returning-to-the-ordinary-multiplicities). It gives an ordinary comparison. It makes no rank claim about the canonical Foulkes–Howe map.
* The new bound concerns a single derivative and is explicit in both parities. A first family in Section 1 already satisfies an earlier area test. A second family has a nonzero highest vector and lies outside both numerical tests of [Matchings](../alternating-recovery/Matchings.md#1-the-comparison) and outside the previous binary thresholds. The comparison for all sufficiently large $a$ in this region follows from prior drafts as explained in Section 1. There is no claim of priority in the literature.

## Binary reduction and simultaneous tests

* In the binary inverse the receiver has initial degree $m$ after the active transfers. Immediately before the final binary derivative it has degree $a-1$, strictly below the donor degree $a$. The exterior complement uses evaluation on the kernel power of that derivative. Its normalization can change the tensor on the relation side by an overall nonzero scalar, which has no effect on (5) or (6).
* In Lemma 2 the two lists of jets are disjoint because $2k\le a+1$. At odd list size the additional direction is needed. At odd degree the matrix is alternating, so only even list sizes are used.
* In Lemma 3 the remaining $e-1$ directions are independent variables before applying (3). For fixed $s$ one may lose information at the first transfer into $s$. Only the later transfers are canceled. Even degree uses $k=m$, $e=m+2$ and minimum active degree $2m+1$ or more. Odd degree uses $k=m-1$, $e\le m+2$ and minimum active degree $2m$ or more.
* In Section 4 the endomorphisms act by derivations. Their commutators give all infinitesimal rotations on the nonsingular summand and kill its complement. There are two invariant exterior degrees there. The choice $e=m+2$ excludes the top one. Finally the kernels of transfers at distinct points must be handled simultaneously by a common basis at each active position.

## Substitution and the odd identities

* Minimize outside degree for the fixed $a$ over all alphabets. Polarization and replacing letters commute with both maps. Then maximize block count. Section 5 uses simultaneous induction on disappearing block size across all maximal profiles, so it also covers blocks distributed in part among the surviving factors.
* In Lemma 4 the tested tensor has at most one factor in $R_E$, since contraction at two different points would lie in two distinct lines in the same active position. Wedging the moved factor adds at most one. Iteration first kills components of degrees one and two in $R_E$. The higher ones are then killed by injectivity of the full symplectic multiplication. The argument needs the smallest even $e\ge h+2$.
* For (9), all words left after applying the first identities of (8) contain at least two of the indicated powers at fixed $s$. Polynomial division is justified by primitivity in the active variables. As the number of transfers drops the available degree decreases while the required degree increases. In (10) the second identity of (8) removes the term with an explicit $\omega$ factor. Projecting modulo $\omega$ alone would not give the stated polynomial ideal.

## Inversion and the last position

* In (12) the other transfers act only on the coefficient after the selected power has been pulled out. In Section 7 the common factor $[x,s]$ is removed before applying uniqueness over $\mathbb C(s)$ and retained after dividing out $Q_i$. The two factors are relatively prime. All remaining active exponents are $d_l-1$ at that point.
* In (13) the factorial is obtained by contracting a bracket power against each of $b+1$ derivatives in $s$. The image test uses the dimension difference and surjectivity. When undoing the first transfer the factor $[x,s]$ is essential. At later steps $b\le r_i+k-2$, so $a\ge r_i+r_j+r_l+2k$ suffices. The right hand side can equal $2p+1$ with singleton blocks. The induction retains the original $m,p$, even when only a proper subset remains.
* In (15) each wrong permutation places some assigned index later than in the selected ordering. The derivative to that later position kills its bracket. Truncation is applied only after taking these derivatives. In the affine chart the active factors are units over a rational function field and the remaining degree in each variable is strictly below the relevant truncation degree.
* The obstruction in Section 9 concerns only (5). Substitution into the actual map rules out the displayed single profile. The argument leaves open cancellation with other profiles at equality.

## Reproducibility

[Bounds](bounds.txt) checks the arithmetic at the two parity thresholds and extremal block sizes. It checks the second family through $q=500$ and expands the monomial sets through $q=12$. [Directions](directions.txt) includes exact Gram and rotation ranks, and finite-field multiplication ranks up to 18,536 columns. [Direct tests](collision.txt) expand the entire binary polynomial (5) on selected weights. In the two examples at equality the rank is computed over $\mathbb Q$.

[Inversion](undo.txt) compares iterated differentiation with the closed formula, verifies the image and tests each monomial coefficient in (13). [Assignments](assignments.txt) intersects two labelled decomposition spaces on selected weights. At $a=9$ with four singleton blocks the single maps each have 4,200 independent columns, the combined rank is at least 7,992 and there are 408 independent common columns. The common columns force the complementary upper bound over $\mathbb Q$. The separate truncated checks retain all assignments to the nonfree slots at one value of the free variable. They check the last coefficient test, without inferring a polynomial identity from one evaluation.
