# Review notes for repeated omissions

30 December 2026. Three Codex reviewers checked the arguments, including the rank-two refinement. Two had developed related parts of the construction. One came from another branch of the investigation. This is internal AI review. Independent expert review and formal verification are pending.

## Points scrutinized

* The common frame quotient must be taken before polarization. Its matrix can mix the old letters with the colors, so one must use equivariance and polarization for probes of the form $Zv$, with $v$ arbitrary. The two linked projections on $u_1$ eliminate an old slot even if it sends one unrestricted old letter.
* Minimum support in Theorem 2 is relative to a class. Its use depends on (3). Counting the markers, terminal probes, main probes and $u_2$ and subtracting up to $g$ full hits gives exactly the stated floor. After this check the main support is bounded by its old degree and the other support by its label count.
* The ordered markers must be assigned strictly before first use. In rank two each partial component uses at most one more vertex than edges. Listing cyclic components first gives the second prefix estimate even for parallel edges. Equality at a block boundary in (5) still assigns each needed marker to an earlier block.
* In the quotient on singleton labels the action permutes the bracket variables. The possible orientation sign in complementary substitution preserves the annihilator. Factoring alternating pairs uses the binary determinant, and the column signs of a polytabloid give the stated bound.
* Splitting a tree preserves all original vertex degrees in both branches. One piece is a strictly smaller tree, and degree-one vertices of the enlarged tree still have singleton neighbors in the full graph. Symmetrization is linear, so only a summand that survives is retained.
* In Section 7 a center may occur many times. Only one of its occurrences may enter the main frame. Limiting each initial group to $g-1$ such positions excludes a group with either one or $g$ full center hits. The remaining case is controlled by (8). Common leaf specialization proves an identity of symmetrized polynomials, which suffices for the choice among tests.

## Correction during review

An initial numerical shortcut claimed $(9G+1)/(G-2)\le10$ already at $G=12$. This fails through $G=20$. The proof now uses the even bound $M\le2G-2$, so $(9G-7)/(G-2)\le10$ for $G\ge13$. It checks $G=12$ separately with $M=12$. The conclusion $C<38G$ is unchanged.

The [reproduction instructions](README.md) describe the checks and their limits. None of these tests resolves the remaining short interval for the support.
