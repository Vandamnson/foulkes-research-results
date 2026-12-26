# Lifting with control of the spread at fixed offsets

Companion to [the linear allowance](Uniform.md). We give the changes of degree, positions and rank tests to earlier growing-dimension constructions. This proof uses the earlier projection arguments as inputs. It can be read independently of the polynomial cost estimate in [the first lift](Lift.md).

## 1. The lifting statement

Use [the free input choices](Lift.md#1-free-inputs), with $M\ge1$ bounding their total cost in sites, noncore letters and **old** core degree. No bottom tensor is included. Let $f=t+g$ grow with $t,m,k$ fixed. In the even and odd models the degrees at the retained sectors all have the form $f+c$ with fixed $c$. Work on each subsequence with fixed row dimensions and case.

**Lemma.** There is a torsion-free leading module over the retained polynomial ring as specified in [the classification](Proof.md#3-classification-of-the-retained-columns), with equivariant lifts in each homogeneous degree. For some fixed $C$ it has a homogeneous subrepresentation containing $N$ vectors independent over the retained polynomial field with
$$
   \text{site count}+\text{initial degrees}+\text{core spread}
                             \ \le\ C(M+f^C).                             \tag{B1}
$$
Here spread means the maximum of largest minus smallest part over all irreducible core types, padding to $f$. The required later types, scalar identities and parity choices in [the exact counts](Lift.md#4-exact-counts) hold.

The proofs use common principles. Add an input $P'$ of degree $g$ inside each old site, multiplying the core monomial. On the old and extra core blocks use
$$
                       P_*=x_{t+1}\cdots x_f .
$$
At $P'=P_*$ this embeds the free product, including its alternating factors. Split the indicated letters into distinct formal names in ordered positions, averaging back with all tensor symmetries as in [the polarization convention](../wide-sites/Lift.md#3-reserving-exterior-factors). The coefficient tests below act by the same scalar on all these presentations. Every identity is multilinear in names before evaluation, ensuring the later actions and equations survive evaluation. Old inputs may have different monomials and site types, but have fixed numbers of sites and letters of each group used for the choices. For the case with normalization of individual $Z$ rows use their fixed individual counts in the free bound.

We use [paired alternating blocks](../wide-sites/Lift.md#the-even-replacements) to kill replacements from a deficit alphabet. For $l$ named deficit positions add $2f\lceil l/(2\lfloor f/32\rfloor)\rceil$ sites, in blocks of $f$, using $q=f+O(1)$ core columns per block on the distinguished commuting sector. Insert a determinant in each column, exchanging the binary digit subsets between paired blocks in $\lceil\log_2 f\rceil$ columns. Extend a separate local determinant for each name with its old slot and the name, at most $\lfloor f/32\rfloor$ per block. The alternating tensor kills replacements. Both core and deficit contractions previously imposed on the affected old letters persist by linear substitution, as the new sites have none of the contracted row names. A distinguished evaluation equal to one on pure powers and zero on mixed monomials gives $f!$ per untouched pair, divided out. In moved terms some new site has a deficit letter and core support at most $2\lfloor f/32\rfloor+\lceil\log_2 f\rceil\le f/4$. Indeed an unchanged local column makes all unmarked letters distinct, restricting the marked entries to the remaining letters on each unchanged local column. These arguments require only $q\ge1+\lfloor f/32\rfloor+\lceil\log_2 f\rceil$. All determinant columns, including extended ones, contribute only determinant characters on the core.

## 2. Even width

Use the order in the exterior single variables $\theta$ on the initial rows, and the subspace of leading components on which every retained multiplier still gives a leading component, as in [the two-family module](../uniform-pairs/Lift.md#1-the-assertion). It is torsion-free since the ambient monomials off the retained variables form a free basis. The order projections on solutions split equivariantly in each degree. Take order zero with no initial rows, order zero or one as required in the interior, and the recorded order at $j=1$.

### Contractions and harmonic coefficients

Write $p_0$ for the commuting empty variables of core degree $s$ in this section. Use [the single-position operators](../uniform-pairs/Lift.md#2-correcting-a-single-row-position) at empty degree $s$ in place of $d-1$, with $f$ directions. For a formal row $v$ and direction $z$, one uses
$$
 \begin{aligned}
    R&=p_0(z^s),\qquad P_v=[z^{s+1}\,;\,v]/((s+1)R),\\
    L_v(x)&=\big([z^s x\,;\,v]-s p_0(z^{s-1}x)P_v\big)/R,\\
    I_v(w)&=\big([z^s w\,;\,v]-s[z^{s-1}w\,;\,1]P_v\big)/R .
 \end{aligned}
$$
The contraction table is unchanged. On core and deficit covectors respectively $L_v(x)$ returns the evaluation on $x$ and zero, $I_v(w)$ returns zero and the evaluation on $w$. Subtract the sums against the corresponding contractions of the current expression as in (4) of that argument. A second contraction on the old expression at the same name vanishes. Cycle through the $f$ directions $z_i$ on all row names and clear $R^2$ per name. Now impose the replacements by Section 1 with $q=s$ on empties. The resulting expression is harmonic, meaning killed by all three contraction and replacement families. Any recorded pure initial single still gives at least one pure initial single. In the interior, to arrange order one when needed, include a separate initial single at the outset with an old core monomial of degree $m+1$ and the same insertion $P'$. This costs $O(1)$ in the old count, and the residual inputs have no such variables.

For the row equations correct each needed pure pair in both positions at a common additional direction $z_*=x_1$, using the same formulas and alternating the two names. The result is harmonic and transforms as a pair. Its corrections have two pure singles with at least one from $[z_*^s F\,;\,\text{its row}]$. This is [the corrected pair calculation](../uniform-pairs/Lift.md#3-deficit-replacements-and-corrected-pairs). For a pair involving a later letter we only use core arguments $z_i^{s+2}$. When just the later letter was corrected, the initial single left by contraction is on $z_i^{s+1}$. Hence every correction to a chart entry uses an odd factor from
$$
                [z_*^s F\,;\,U]+\sum_i[z_i^{s+1}\,;\,U],
$$
of dimension at most $2kf$. In the interior we also require arbitrary multipliers on the higher even pure entries. Correct every position of such an entry in the common direction $z_*$. This operation is alternating in the row positions after antisymmetrization and is equivariant under row changes. Every correction contains a single from $[z_*^s F\,;\,U]$ since only core contractions act, and a coefficient at a corrected position is untouched by the other names. It has order at least one in $\theta$. With at most $k$ positions the denominator per entry divides $p_0(z_*^s)^{2k}$, or use exponent $2(k+2)$ also for pairs. Thus a **single** reserve of exponent $4(k+2)kf$ clears the corrections of any polynomial product of all these entries, by nilpotence on the indicated odd space. This reserve costs $O_k(f^2)$ core degree. With no initial rows use just the original empty multipliers.

### The row equations

At $j=1$ use [the row normalizations](../uniform-pairs/Lift.md#4-using-different-row-charts) with $l=k-1$ and pair degree $s+2$ in place of $d+1$. On each disjoint list of $l$ columns the pivot on $yZ$ is inverted when $l\ge2$, the internal additions use two columns and the later additions use the same normalized columns. At $l=1$ the full two-row action is preserved. Use six powers of the determinant per position as there. All formulas are in the harmonic coefficients. They have the same site and row transformation rules regardless of the core degree. In particular the difference of $y,Z$ degrees is unchanged. On a list used $n$ times the column multiplicities are $6n$ less the uses of its individual $Z$ row at $l\ge2$, and $6n$ for $l=1$. These are nonnegative. Use cyclic lists within each fixed group of positions. The multiplicities are $O_k(1+M/f)$.

In the interior only additions from the $k$ initial rows to later rows are required. For each initial index $i$ pick $i'\ne i$. Make disjoint lists of $k$ columns with labels $i=1,\ldots,k$. At column $i$ evaluate the alternating pair on pure powers as the signed coordinate $i\wedge i'$ with value one in that order and zero on the other basis pairs. This means that the coefficient of the pure power of the core basis letter for that column is the stated alternating form. Set mixed monomials to zero. Repetition of the same pair at different columns is allowed. At the standard directions, the $k$ entries pairing a given later row with $i'$ in column $i$ therefore translate by the identity matrix under additions. For each formal later position subtract the unique combination of initial letters killing these entries in that list. A prior addition to the later row disappears by uniqueness. The coefficients are harmonic, and this is a multilinear combination of evaluations on constant letters with harmonic coefficients. Cycle lists over the later positions, clearing one pivot determinant per position. Each column in a used list contributes one power of degree $s+2$ per use. No additions are needed at $k=0$.

Clearing the row determinants and then the common reserve gives polynomial solutions. This follows as in [the row normalization proof](../uniform-pairs/Lift.md#4-using-different-row-charts), first on invertible pivots, then by polynomiality. All inverted even entries have nonzero ordinary part. On the chosen order, extra harmonic multipliers give precisely multiplication by the original commuting entries. They preserve the required additions. Thus these leading components belong to the indicated module. At the interior all clearing contributions to initial degree are even, giving the chosen parity.

### Scalar restriction in the even case

Use [the fixed output restriction](../uniform-pairs/Lift.md#5-an-identity-on-the-restricted-output). The empty evaluation is the sum of pure powers of degree $s$. At $j=1$ prescribe the pair row of label $i$ on columns of that label as there. In the interior use the preceding alternating evaluations, setting all retained higher entries to zero. Partition each column label class into ten nearly equal blocks, assigning unused columns any label, and vary $z_i=\sum_l X_{li}x_l$ within these blocks. Use ten blocks when $k=0$. In residual coordinates keep only core monomials with extra part $P_*$, the remaining core letters old. Restrict $P'$ to the extra letters.

Every correction in the harmonic pairs is deleted by the fixed $z_*$ test. At a mixed pivot involving a later row, even if the $z_*$ single has the later row, its small support kills it. The row pivots are now diagonal, with value $\sum_l X_{li}^{s+2}$ in column $i$, and the internal and later subtraction entries are zero. Thus only inverse scaling on the $Z$ rows at $j=1,l\ge2$ remains. A moved name in the determinant step is excluded by the marked-site test. Every surviving nonidentity single-position correction would have a pure or deficit single on at most one block and one extra letter, also excluded. These supports are strictly smaller than $g$ eventually. The original embedded residuals are recovered at exactly the recorded order. When an extra single was used, it is recovered in its own factor, disjoint from all residuals.

Let $e_i$ be the pair multiplicities after inverse scaling as above and $b_i$ the powers of the empty clearings at $z_i$. Both are $O_k(1+M/f)$. Multiply also by $\prod_i p_0(z_i^{s-1}x_i)^{L_i}$. The scalar on the fixed restriction, with $n$ the number of embedded sites, is
$$
   ([P_*]P')^n\Phi(X),\qquad
   \Phi(X)=\prod_i
        \left(\sum_l X_{li}^s\right)^{b_i}
        \left(\sum_l X_{li}^{s+2}\right)^{e_i}X_{ii}^{(s-1)L_i}.
$$
Each direction is separately homogeneous even before restriction. The single-position corrections are degree zero in their direction, and scaling a pair column cancels from the normalized additions. At the internal normalization only the indicated inverse scaling remains. Take $K_0=\max_i(b_i+e_i)$ and choose $L_i$ minimally so that the column degrees $m_i=sb_i+(s+2)e_i+(s-1)L_i$ reach $8(s+2)(1+K_0)$. Then $L_i=O_k(1+M/f)$, $m_i=O_k(M+f)$, and their variation is at most $s$.

In the dual symmetric power norm the difference of $\Phi$ from $\prod X_{ii}^{m_i}$ is $o(1)$. Indeed if $h$ of $N_i=b_i+e_i>0$ factors use an off-diagonal term, its degree $l$ off the diagonal satisfies $sh\le l\le(s+2)h$. The reciprocal square root of the multinomial is at most $(l/m_i)^{l/2}\le(h/(8N_i))^{sh/2}$. Summing $\binom{N_i}h f^h$ terms costs at most $f^{-4h}$ for large $f$, as in [the two degree estimate](../uniform-pairs/Lift.md#6-bounding-the-core-types). Taking the product of these bounds with the diagonal terms proves the assertion. Section 4 below now gives (B1) in the even case.

## 3. Odd width, including the shifted model

Take the leading module described under [last operators](Lift.md#last-operators). The cutoff uses **all** pure initial pairs, as in [the interior module](../odd-interval/Module.md#1-the-module-for-the-interior). No input residual here contains a pure initial pair. We change the sizes of the lists used by the preliminary argument, using paired determinants and one direction at a time. We give precise parameters for the two earlier lifting arguments that implement this change.

### Excess letters only

Put $q=s+1=f+(m+1-t)$. Use [the growing single-matrix lift](../wide-sites/Lift.md#3-reserving-exterior-factors) in core dimension $f$ and with singles of degree $q$, as in [the shifted construction](../odd-bottom/Proof.md#6-growing-dimension). Take
$$
   Q=\binom k2 f^2,\qquad
   T_0=\begin{cases}
           Q-kf+\epsilon_0 &\text{in the interior},\\
           Q-kf+g+p_0-p_2 &\text{at }j=0 ,
         \end{cases}
$$
where $\epsilon_0\in\{0,1\}$ prescribes the required parity. Reserve the pairs on $z_l^q z_i$ for all $l,i$ and all row pairs. Take $T_0$ distinct empties of degree $q-1$ of support at most two, including every pure power. Their capacity grows cubically. The $p_0,p_2$ here are the bounded exterior counts removed from the source. The defect change is $Q-kf-T_0$.

On the singles use only pure-power values $(1,l/f,\ldots,(l/f)^{k-1})$ at $x_l^q$. In the [later contractions and additions](../wide-sites/Lift.md#4-later-letters-and-row-replacements) replace powers $d+1,d,d-1$ by $q+1,q,q-1$ and derivative coefficients $d+1,d$ by $q+1,q$. Use $f$ directions cyclically. The directional contraction table follows as in Section 2 with the fixed first row appended, giving the same clearings of degree two in singles per later name. The additions use $k$ consecutive columns. A contraction of their later pivot produces a reserved empty. Use Section 1 with $q$ columns on the first single row. For the [remaining deficit contractions](../wide-sites/Lift.md#the-first-row-deficit-contractions) take pairs with one deficit on $z_l^q$ and $z_{l+1}^q$. Their replacements give reserved pairs, and the two columns separate all $k$ scalar directions by the distinct second entries, also when $k=2$. The preliminary identities preserve defect, and clearing uses boundedly many single factors per name. All of this works modulo the list ideal, killed by the joint exterior product.

At the final product the derivative matrix on the pair list has entries
$$
             (1+q{\bf1}_{l=i})(a_{\alpha i}p_{l\beta}
                                -a_{\beta i}p_{l\alpha})
$$
for pair $\alpha,\beta$, pure-power values $p_{l\alpha}$ and contraction directions $a_{\alpha i}$. It has rank $kf$, with inverse on a minor polynomially bounded in $f$ by taking rows $(1,\beta)$ at $l=1$ and $(1,2)$ at $l=2$ for each $i$. Project to exactly $T_0$ empties and $Q-kf$ pairs. Every derivative must hit a pair. Thus the projection commutes with all retained multipliers, including higher odd sizes in the interior. The same test as [the interior lift](../odd-interval/Module.md#2-the-independent-vectors) gives a common coefficient at the indicated frames. In the interior specialize all higher commuting initial entries to zero, since every residual has later letters. At $j=0$ they remain residual coordinates, subject to the extra-letter test.

### Two initial alphabets

Use [the two-matrix growing lift](../odd-dual/Growing.md#1-the-module) with $j$ deficit letters and $h=k-j$ excess letters. Put
$$
                 q=s+j-1=f+(m+j-1-t).
$$
The two single degrees are $q,q+2$, with the second omitted at $h=0$. Throughout that lift use $q$ for its smaller degree $s$ and $f$ for the number of directions. Here are the checks of the offset and the ranks, including $j=2$.

* Use the lists (G2) there. They consist of deficit pairs on $z_l^{q-1}$, the first two deficit rows paired on $z_l^{q-1-u}z_i^u$ for $l\ne i$, $1\le u\le3$, and all mixed pairs on $z_l^q z_i$. Thus $Q=\binom j2 f+3f(f-1)+hj f^2$ and $T_0=Q-kf+g+p_0-p_2$. Include all $z_l^q z_i$ empties and complete on support at most two. The central contractions on mixed pairs give those empties, so the **joint** exterior product annihilates the error ideal and is killed by the preliminary operators.
* Use (G4) there, with both pure-power matrices Vandermonde and the second deficit row also equal to one on $x_l^{q-2}x_{\pi(l)}^2$ for the half-cycle shift $\pi$. On the pairs in the first deficit row the final replacements read the directions relative to the first, then the entries on $x_l^{q-3}x_{\pi(l)}^2$ read that first direction. On the mixed pair with the first deficit row, $x_l^q x_i$ for $l\ne i$ reads the remaining excess-core contraction direction at $i$. This gives rank $kf$ and a polynomial inverse bound. The calculation uses $j\ge2$ and $q$ sufficiently large.
* In [the later and central equations](../odd-dual/Growing.md#3-solving-the-preliminary-equations) the directional powers are $q+1,q,q-1$, with coefficients $q+1,q$. The replacements use Section 1 with $q$ columns on the first deficit single. Its mixed values are zero. The odd contractions at an initial excess letter and later deficit use $z_l^q$ with that deficit and a mixed pair, giving reserved mixed pairs under replacement. The even central contractions use two consecutive powers $z_l^q,z_{l+1}^q$ on triples with two deficit letters, giving the same two-column rank $j$, and the later core contractions there yield reserved deficit pairs. The later additions use consecutive pure-power columns of degrees $q,q+2$. Their earlier translation errors are the reserved empties. All nonzero pivots and determinants of bounded size have inverse polynomial bounds by the indicated Vandermonde values.

This uses exactly the preliminary operators and brackets of the cited proof. Its changes to site count and row degrees are $O_{j,h}(M+f^2)$ before the extra scalar factors below. Its defect change is again $Q-kf-T_0$, and in either odd model the lists give [the required counts](Lift.md#4-exact-counts).

### Scalar restriction in both odd cases

Use ten nearly equal consecutive blocks and the variable columns $z_i=\sum_l X_{li}x_l$ with $X$ block diagonal. In the shifted case $\pi(l)$ belongs to a different block from $l$. Use the [single-matrix restriction](../wide-sites/Lift.md#7-a-scalar-on-the-output) or the [two-matrix restriction](../odd-dual/Growing.md#4-projection-with-the-mixed-evaluations). In the distinguished first row of degree $q$ include extra factors
$$
               \prod_i u_1(z_i^{q-1}x_i)^{L},\qquad
                         L=K_0(\lceil M/f\rceil+f^{K_0})
$$
for a sufficiently large fixed integer $K_0$. This adds only defect-zero sites.

Extract the original empty list at the identity and the original pair list minus the independent derivative columns. Retain the extra part $P_*$ in every other residual coordinate. The pair projection requires all final derivatives on the reserved product, since its pair count is $Q$ even on expanding the variable columns. Read the remaining corrections backwards as in the cited restrictions. In the shifted model a later addition has a later single of small support, a central correction has a triple of small support and a deficit correction has a mixed pair with a deficit of small support. In the excess-only model the deficit correction has an initial pair with a deficit of small support. In either case marked sites are excluded by Section 1. The remaining nonidentity row corrections and directional contractions use at most one block and one additional letter in some residual coordinate. None can survive there. Every extra pure pair or empty would violate the selected count. Thus on every ordered input the same original embedding is obtained times
$$
         ([P_*]P')^n\Phi(X),\qquad
           \Phi(X)=B(X)C(X)\prod_i X_{ii}^{(q-1)L}.
$$
Here $n$ is the number of embedded sites. Normalize the two reserved determinants $B$ and the product of clearings $C$ at the identity. Each is separately homogeneous in the columns. We recall the norm bounds to make the dependence on the form degree explicit.

* For $B$ the sum of the column degrees $b_i$ is $O_k(f^3)$ by the list lengths. The two matrices extract the empty list and the pair list with $kf$ rows replaced by derivatives. Their inverses at the identity are polynomially bounded by the rank tests. At positive off-diagonal degree $v$ an entry has absolute coefficient sum at most $f^{O_k(v)}$, by expanding at most $q+2$ positions with at most one differentiation. After multiplication by the constant inverse and expansion of the determinant about identity, there are at most $v$ nonconstant entries per term, and choosing positions and degrees costs $f^{O_k(v)}$. Thus off-diagonal counts $a_i$ cost at most $f^{C_0\sum a_i}$.
* For $C$ let $e_i$ count occurrences in column $i$ of powers of degree $q$ or $q+2$. Each of the two counts is $O_k(1+M/f)$ with variation $O_k(1)$ by cycling, including the consecutive columns in the addition determinants and the two columns of a central pivot. Mixed terms in the second deficit row vanish on pure powers within one block. All remaining determinants have bounded size and polynomially bounded inverse at the identity. Selecting $v_i$ off-diagonal occurrences per column thus costs at most $f^{C_0\sum v_i}\prod_i\binom{e_i}{v_i}$ after enlarging $C_0$. The off-diagonal degree there lies between $qv_i$ and $(q+2)v_i$.

Write $m_i$ for the total column degree of $\Phi$. It is $(q-1)L+b_i$ plus the degrees of these $e_i$ occurrences. For $K_0$ sufficiently large, $m_i\ge8(q+2)e_i$ and $f^{C_0}\sqrt{2b_i/m_i}\le f^{-4}$. The reciprocal square root of the multinomial at off-diagonal degree $a_i+w_i$, $qv_i\le w_i\le(q+2)v_i$, is at most
$$
       (2a_i/m_i)^{a_i/2}(2w_i/m_i)^{w_i/2}.
$$
This follows from the binomial bound and the two-term entropy inequality, taking zero powers as one. As in [the frame estimate](../wide-sites/Lift.md#8-a-norm-estimate-for-the-frame), the first factor with its coefficient cost is at most $f^{-4a_i}$. The second with the selection cost is at most $f^{-4v_i}$ since for $v_i>0$ one has
$$
       f^{C_0}\frac{\mathrm e e_i}{v_i}
                   \left(\frac{v_i}{4e_i}\right)^{q/2}
             \le f^{C_0}\mathrm e\,4^{-q/2}\le f^{-4}.
$$
Thus $\|\Phi-\prod X_{ii}^{m_i}\|\le(1-f^{-4})^{-2f}-1=o(1)$.

## 4. Keeping the coefficient after projection

We include this common last step to clarify the uniform estimate. Polarize the column inputs and the repeated $P'$ as in [the projection argument](../wide-sites/Lift.md#9-projection-with-controlled-output). The formulas after clearing are polynomial for arbitrary inputs, since identities proved on the open set of invertible frames and pivots extend by density. The sums pairing directions and duals are canonical, and the determinant columns and last operator products transform by characters. Thus these are core-equivariant maps with the separate fixed letters also treated as tensor inputs. For any chosen multiplier the lifted polynomial identities hold on all inputs and their linear combinations, so polarization preserves membership in the leading modules.

On the indicated block subgroups take the unit vector $z_0=\bigotimes_i x_i^{m_i}$ on the column input. Its dual is the diagonal monomial. For the sum of the traceless quadratic Casimirs the expectation is
$$
          \sum_{\text{blocks }I}
             \left(\sum_{i\in I}(m_i-\bar m_I)^2+
                                  (|I|-1)\sum_{i\in I}m_i\right).
$$
Each off-diagonal matrix unit moving an $x_i$ has squared norm $m_i$ on this vector. This expectation is $O((M+f^{C_1})^2)$ for fixed $C_1$. Indeed the common part cancels in the centered degrees, leaving variation $O(f)$ in the even case and $O_k(f^3)$ in the odd cases. In both cases the maximum is $O(M+f^{C_1-2})$ for large enough $C_1$.

The eigenvalue on a type of spread $D$ is at least $D^2/2$ by the [Casimir formula](../wide-sites/Lift.md#9-projection-with-controlled-output). Project to block types of spread at most $C_2(M+f^{C_1})$ with sufficiently large fixed $C_2$. The squared norm retained is at least $3/4$, so the value of $\Phi$ on this projection is nonzero by its norm estimate. On the repeated degree-$g$ input the unit vector in the direction $P_*^{\otimes n}$ has expectation $2g(g-1)n$ on the extra letters. The weight is uniform and each off-diagonal action has squared norm two on one normalized squarefree factor, with orthogonal images on different hit positions. The same cutoff preserves a nonzero value of its dual, proportional to the functional $([P_*]P')^n$. Degree zero uses the identity.

Each retained block has largest part $O(M+f^{C_1})$ by also bounding the mean. The full core largest part on either projected input is at most the sum of its block largest parts by Littlewood–Richardson restriction, with boundedly many blocks. The other inputs have total degree $O(M+f^{C_1})$ apart from determinant characters. They are the old letters, the additional last letters in the scalar factors and, at even width, the separate direction $z_*$ of degree $O_k(f^2)$. Determinant twists do not affect spread. This proves the stated spread bound on the image, and the site and initial bounds follow from the displayed clearing and list counts. The fixed output restriction on these projected inputs is still the original embedding times a common nonzero scalar. A coefficient minor over the retained ring is therefore nonzero. Taking the group span in the given degrees preserves the bounds and supplies the required subrepresentation. $\square$
