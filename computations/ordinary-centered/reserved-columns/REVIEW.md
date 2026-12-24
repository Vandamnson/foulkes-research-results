# Internal review of Reserving factors for an unmatched column

This is a self-review of [the draft](Reserve.md). It has no independent referee report or formal verification. The unrestricted conjecture remains open in this work.

## Dependency and scope

The [long-column draft](../even-columns/Even.md) supplies the positive reference count, the small-diagram estimate (5), the scalar reservation for individual rows and the passage to the ordinary comparison. Its [review](../even-columns/REVIEW.md) describes dependencies in earlier papers. This review checks the modifications, without recertifying those dependencies.

The two height alternatives in that draft served to give $h\le(1-\epsilon)a$ and a positive margin in the pairing inequality when the column area was large. Here the height bound is retained explicitly. The new proof replaces the part requiring the pairing margin. The bound $v_l\le(2-\epsilon)a$ is still needed in the complementary range addressed by the earlier proof. The fixed $\delta$ is the same in both drafts.

The column threshold in Section 2 includes $r$. Consequently $s$ is exactly the number of columns counted in the earlier proof after removing the $r$ initial rows. Their full area exceeds the previous area by $rs=o(a)$. The remaining diagram now has height at most $a/Y+r$. The character estimates only need $2a/Y$. The average controlling the two lists in (5) is over full row and column lengths.

## Rank estimates

1. In Lemma 3 a column is evaluated on basis indices from one to its height. The surviving weights have height at most $b_s$. This is what makes the output highest. Joint detection uses the span of all permutations of a column tensor. An individual contraction is allowed to have a kernel.
2. The alternating covectors impose one sign for every column shared by a pair of exchanged blocks. For identical one-element subsets this gives an exterior power, including its vanishing when too many copies are forced into a one-dimensional space.
3. Condition (7) is imposed by passing to a kernel of a projection in the original monomial basis. Only uncontracted blocks are counted in the application of that condition. Lemma 4 estimates a subspace by its leading components on the untouched factor. It does not claim that projecting onto a Schur type preserves the monomial restriction. The tuple of maps acts on $D$ alone, which is needed for the bound in terms of the original $D$ multiplicities.
4. In (10), taking the initial rows of $\gamma$ rather than those of $\nu$ cannot increase the row cost in (5). Empty subsets with a letter beyond $r$ keep a letter beyond $r_\gamma$. One-element subsets instead use the exterior cap on repetitions of a pure prefix monomial. The factor $e^{(\delta/8)a\log Y}$ in (9) and the cost $e^{Ca\log M}$ in (11) both fit inside the saving in (10).
5. The displaced rows in Section 5 may enlarge a diagram having long initial rows. Removing the same number of rows in both diagrams gives the skew-tableau bound used there. The multiplicity comparison pays only for recording addresses of the added moves, with log cost at most $t_0\log(1+r_\gamma)=o(a\log Y)$.

## Reservation and restoration

The excess $g$ is supplied by column-one blocks before allowing the exchange. There can be $O(\sqrt B)$ missing retained blocks due to singleton or further rows. Inequality (15) counts at least $56\delta a$ additional small blocks with one column name even after the reservation. Their labels can differ. In the saturated case it is necessary to estimate their cost before releasing any blocks. The two thresholds for the multiplicity of a group give smaller-group costs $o(a)$ using $R^{o(1)}$ types. Partial selection is permitted by exterior coproducts. Keeping the two selected parts of a split group on distinct levels avoids assuming that symmetrization preserves a tensor-product multiplicity.

Equation (17) requires the exterior sign in the residual power. The initial unsigned control failed and was retained as a negative test in [attach.py](attach.py). In (18) the first rows add exactly. Deletion translates the remaining skew diagram, so the residual coefficient is preserved even when larger than one. The condition $s\ge2$ follows from (6) and $h\le(1-\epsilon)a$. Thus the column list after subtraction still ends at $b_s$, which justifies concatenation with $\gamma'$.

Only a bound on an individual summand of (16) is needed from (19). The total number of partition pairs is subexponential in $a$, and all profile and input costs are included separately. The factor count is controlled by $\max(h,V/2)$ in (6) and by the positive fixed margins in the other ranges. This proof has no such margin uniformly up to height $a$ or measured column area $2a$.

## Reproducibility

See [the exact checks](README.md#checks-and-controls). The signed contractions and filtered dimensions use rational ranks. The ordinary calculations use exact integers. The synthetic exchange inputs allow large values of $R$ without requiring the entire asymptotic regime. These finite checks are diagnostics and do not prove the asymptotic claims.
