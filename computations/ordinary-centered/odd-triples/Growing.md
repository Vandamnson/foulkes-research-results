# Three families of final contractions

Companion to [the comparison](Proof.md). Use its notation with $d\to\infty$, $s=d-1$ and $k=2,3$. Write $u_i(f)=[f\,;\,y_i]$ for the pure singles and $q_{ij}(f)=[f\,;\,y_i\wedge y_j]$ for the pure pairs. Put $h_0=H$ at $k=2$ and $h_0=0$ at $k=3$. In the two-row case we use $y_3$ as a separate later letter until the last row additions. In both cases all three families of core contractions will act at the end.

## 1. The required space

We claim that on the leading components at an indicated number of empty sites there are $N$ independent vectors over the fraction field of $R$, in an equivariant torsion-free $R$-module lifting to the solutions of [Section 4](Proof.md#4-the-degrees-to-be-filled). The auxiliary is $\xi$. After removing $\det_U^m$ the vectors lie in a polynomial representation on $U$ of one degree $x_0=o(a)$, and their core spread is $o(a)$. The spread bound means every irreducible in their span under the core and row groups satisfies it. The constants may depend on $r$.

Use the [growing construction on single sites](../wide-sites/Lift.md) with the [shift to degree $s$](../odd-bottom/Proof.md#6-growing-dimension). We give the changes and justify the output projections. Let $\mathcal B$ be the product of all $3d$ core contractions on rows $1,2,3$ in any fixed order. Before it impose the equations $A,C,D,B_V$. Here $C$ uses **all** rows, and $B_V$ uses just rows from the fourth on. After it all equations hold. Indeed the odd contractions anticommute, and the commutators with $A$ give $C$. Commuting a row addition through the product either gives a $B_V$ term or replaces one contraction by another already in the product, giving zero. The product has row character $\det_U^{-d}$ and, for $k=2$, third weight $-d$. It has core determinant character of exponent $-3$.

Work on products with at least $t_\theta$ pure empty sites, apply $\mathcal B$, and keep the component with exactly $t_\theta$ empty sites. This gives the module as in [the leading-component argument](../wide-sites/Lift.md#2-one-last-family-of-contractions), fixing final defect $J-b$, $V,W$ types and at $k=2$ third weight $m+L$. The action of $R$ passes through the product on these components since differentiating a pure single gives an additional empty site. The ambient leading space is free over $R$ and equivariant lifts of the image exist in each degree by complete reducibility. We only need the polynomial assertion after removing $\det_U^m$ on the constructed subrepresentation, not on the entire module.

## 2. Exterior products

Use a basis $z_1,\ldots,z_d$. At $k=3$ take the list of all
$$
       q_{ij}(z_h^s z_l),\qquad 1\le i<j\le 3,\qquad 1\le h,l\le d .
$$
At $k=2$ use instead
$$
       q_{12}(z_h^s z_l)\quad(1\le h,l\le d),
       \qquad q_{13}(z_h^{s+1})\quad(1\le h\le d).                  \tag{G1}
$$
Denote the size by $Q$, equal to $3d^2$ or $d^2+d$ respectively. Take
$$
                         t_\theta=Q-3d+g+p                          \tag{G2}
$$
empty variables of degree $s-1$, including all pure powers and otherwise using monomials of support at most two. This is possible for large $d$ by the $d+\binom d2(s-2)$ available choices. Write $\Omega_q,\Omega_\theta$ for the exterior products of the lists.

The two lists generate an ideal stable under $A,C,D,B_V$. At $k=2$, $y_3\to U$ can send a $13$ variable to a $12$ variable already on the list, so the product itself is killed. All other required actions kill each listed entry. Thus one can work modulo the ideal and multiply representatives by the products. The change in defect including $\mathcal B$ is $-g-p$. At $k=2$ the $d$ extra factors in (G1) supply exactly the $d$ third letters taken away by $\mathcal B$.

Evaluate $u$ on an initial fixed basis $x_1,\ldots,x_d$ at
$$
      u_i(x_h^s)=p_{hi},\qquad p_h=(1,h/d,\ldots,(h/d)^{k-1}),
      \qquad u_i(\text{mixed monomial})=0 .                        \tag{G3}
$$
At $z=x$ the derivative matrix on the full $U$ pairs has rank $kd$. At column $h,l,i,j$ the value on a tuple of directions $a$ is
$$
             (1+s{\bf1}_{h=l})(a_{il}p_{hj}-a_{jl}p_{hi}).
$$
For each $l$ use pairs $(1,j)$ at $h=1$ and $(1,2)$ at $h=2$. In the two-row case the $B_3$ rows are zero on the $12$ columns. On the extra $13$ columns they give a diagonal matrix with entries $-(s+1)$, so the total rank is $3d$ there as well. In the corresponding determinant the $B_1$ entries involving the third singles do not matter, by triangularity.

## 3. Equations before the product

Embed the $N$ residual inputs by multiplying each core monomial inside a site by $P_*=x_{r+1}\cdots x_d$. Use the original $r$ core letters on the first $r$ coordinates. At $k=2$ let the temporary later alphabet be $\langle y_3\rangle\oplus V$, and at $k=3$ let it be $V$. The $H+L$ temporary later positions and $E$ deficit positions are polarized as in [the growing lift](../wide-sites/Lift.md#3-reserving-exterior-factors). We recall the steps to specify which equations have been imposed.

* Use [the directional corrections (L3)–(L4)](../wide-sites/Lift.md#4-later-letters-and-row-replacements) for every temporary later name, with powers $s+1,s,s-1$ and derivative coefficients $s+1,s$. These impose the temporary later core and deficit contractions. Subtract initial rows at $k$ cyclic columns of pure powers for each such name. The subtractions preserve the contractions modulo the pure empty powers and give the additions to $U$. The clearings in the singles add $2+k$ initial letters per name.
* Use [the determinant blocks and (L5)](../wide-sites/Lift.md#5-deficit-letters) for the deficit replacements and remaining deficit contractions. The paired blocks have $s$ columns each, with $\lceil\log_2 d\rceil$ exchanged columns and at most $\lfloor d/32\rfloor$ marked columns. The block count in **sites** is $m_A=2d\lceil E/(2\lfloor d/32\rfloor)\rceil$. The contraction pivots are $[z_l^s w\,;\,y_i\wedge y_j]$ on $U$. Their replacements are among the reserved $U$ pairs. This step adds $m_A+kE$ initial letters. All these steps preserve defect.
* Up to this point use only the ideal of the empty list and the $U$ pairs. In particular at $k=2$ we may impose the temporary $B_3$ equations in these operations. We now keep just $B_V$ from the later core contractions and allow the full reserved ideal. Evaluate the named positions back in their alphabets, using the symmetrization of [the growing lift](../wide-sites/Lift.md#3-reserving-exterior-factors). This preserves the $V,W$ types and the designated third weight. The remaining $V$ positions can again be polarized for the next step.

At $k=2$ impose the additional additions $V\to y_3$. For every formal $v$ of $V$ choose $z_h$ cyclically and, in the entire expression, replace that letter by
$$
         v-\frac{[z_h^{s+2}\,;\,12v]}{T(z_h^{s+2})}y_3 .
                                                                    \tag{G4}
$$
Clear by one $T(z_h^{s+2})$ per name. This imposes the equation because adding $y_3$ changes the ratio by exactly the added coefficient. The numerator and denominator are killed by $A,C$, the earlier additions into $U$ and, modulo the reserved $12$ powers, $B_V$. Indeed a $B_V$ on the numerator produces just a multiple of $q_{12}(z_h^{s+1})$. Holding the ratios constant, the substitution preserves the other equations by the chain rule. Differentiating in $y_3$ can introduce a contraction or addition in $V$, which already vanishes, and those equations use just the unchanged $V$ directions. The ideal itself is unchanged by the substitution. Thus the calculation is valid in the quotient. Equivalently, by multilinearity one can write the cleared substitution as the difference of the original times the denominator and the expression with $v$ replaced by $y_3$ times the numerator. This also proves the identities without any localization issue. Symmetrize and evaluate on $V$. The cleared operation adds $2H$ to defect, $H$ to third weight and $2H$ to initial degree.

In both ranks now multiply by $P_{m-h_0}$ of [equation (9)](Proof.md#4-the-degrees-to-be-filled). It is killed by all the required operators before $\mathcal B$. This restores the full $2m$ of triple defect together with (G4). Multiply by the reserved products, apply $\mathcal B$ and take the leading component as above. At $k=2$ the final third weight is $L+m$. All conclusions on defect and equations follow.

## 4. Testing the output

As in [the frame argument](../wide-sites/Lift.md#7-a-scalar-on-the-output), use a variable frame $z_h=\sum_i Z_{ih}x_i$, a separate variable form $P$ of degree $g$ in the extra letters instead of $P_*$ in the embedding, and before $\mathcal B$ insert
$$
                   \prod_{h=1}^d u_1(z_h^{s-1}x_h)^{L'},
              \qquad L'=K(\lceil M/d\rceil+d^K)
$$
for a sufficiently large constant $K$. This adds $dL'$ to the initial degree. The equations hold for general frame columns by clearing and density. For testing, keep (G3) fixed and let $Z$ be block diagonal on ten blocks of sizes differing by at most one.

Keep precisely the original empty list at $z=x$. Among small-support pure pairs on the first three letters keep exactly the $Q-3d$ coordinates complementary to the $3d$ independent columns specified in Section 2. Small support means at most $d/4$ distinct core letters. Every entry of the variable reserved pair list uses at most two blocks and thus has small support. This forces all $3d$ contractions to hit the reserved list. Indeed each removes at most one such pair and $Q$ were inserted, with any identically zero exterior products harmless. At $k=2$ all $d$ third contractions must use the $13$ columns. None of the first contractions can use those columns. Thus the derivative determinant is independent of the third singles even at variable frame.

It follows that $P_{m-h_0}$ is a common ordinary factor in the extracted coefficients. Cancel it **before** specifying triple coordinates. The entries $T(f)$ are polynomial variables independent of the evaluated singles and extracted pairs and empties, so this cancellation is injective on the divisible subspace. The factor need not be nonzero at the evaluation below. On the remaining expression use
$$
 T(x_i^{s+2})=1,\qquad T(\text{mixed monomial})=0 .
$$
Apart from the variables already handled, keep only residual coordinates with extra-letter monomial exactly $P_*$ and all other core letters old.

Here are the surviving terms, in reverse order of the operations. At $k=2$ every nonidentity term of (G4) has a $12v$ variable of small support with $v$ still in $V$. Other substitutions concern different formal names and cannot remove that factor. The identity term contributes the product of $\sum_i Z_{ih}^{s+2}$ over the $H$ cyclic choices. In the earlier corrections, a nonidentity deficit contraction term has a marked pair on $U$ with small support. A deficit moved to a new determinant site gives a marked single with support at most $2\lfloor d/32\rfloor+\lceil\log_2 d\rceil\le d/4$ by the [local column test](../wide-sites/Lift.md#5-deficit-letters). The unchanged block tensors give one under the same normalization as there. Nonidentity row subtractions contain a pure temporary later single of small support, and the remaining directional corrections contain a small-support pair with a temporary later letter. All these terms vanish. In the last test at $k=2$ a pair involving $y_3$ cannot be kept in place of a reserved pair because all the allowed small-support positions are already needed by the reserved list. These tests use no restriction on $T$ to discard the corrections.

The surviving original residual factors never use a pure $123$ site or a pure single on $U$. Consequently the output on the entire old space is the original embedding times the common scalar
$$
   ([P_*]P)^n\,\Phi(Z),\qquad
   \Phi(Z)=B(Z)C(Z)\prod_h Z_{hh}^{(s-1)L'}.                         \tag{G5}
$$
Here $B$ is the product of the two reserved determinants and $C$ the product of all clearings including those in (G4), normalized to one at the identity. This formula pertains to the output test including cancellation. In particular external symmetrizations preserve the identity on the old space because the scalar uses all the formal names once and is independent of their assignment.

## 5. Spread and polynomial row degree

The [frame norm estimate](../wide-sites/Lift.md#8-a-norm-estimate-for-the-frame) applies with two exponents in the clearings. To detail this point, let $b_h$ be the column degrees in $B$ and write those of $C$ as $s e_h+(s+2)j_h$. Here $j_h$ counts the choices in (G4). By the cyclic assignments,
$$
 \sum b_h=O(d^3),\qquad e_h+j_h=O(1+M/d),\qquad
      \max_{h,l}(|e_h-e_l|+|j_h-j_l|)=O(1).
$$
The extra $13$ derivative block is diagonal at the identity and the $12$ derivative minors there have polynomially bounded inverses. The determinant coefficient bound for $B$ thus still gives $d^{c\sum a_h}$ in off-diagonal degrees $a_h$, setting the diagonal entries to one. Each clearing in $C$ selects entries of powers $s$ or $s+2$. For $v_h$ off-diagonal choices in total in column $h$, the same absolute coefficient bound is
$$
                    \prod_h d^{c v_h}\binom{e_h+j_h}{v_h}.
$$
Indeed the new factors have constant coefficient one and at most $d$ terms. The old bounded-size normalized determinants use the Vandermonde choices in (G3), with polynomial inverse bounds.

Put $m_h'=(s-1)L'+b_h+s e_h+(s+2)j_h$. For the tensor norm on the dual of the column symmetric powers the contribution of off-diagonal degree $a_h+t_h$ in a monomial is bounded by
$$
        (2a_h/m_h')^{a_h/2}(2t_h/m_h')^{t_h/2},
               \qquad s v_h\le t_h\le(s+2)v_h,
$$
by the reciprocal multinomial and the two-summand entropy bound, with zero powers one. Take $K$ large so that
$$
 d^c (2b_h/m_h')^{1/2}\le d^{-4},\qquad
                        m_h'\ge 8(s+2)(e_h+j_h).
$$
When $v_h>0$ the second norm factor is at most $(v_h/(4(e_h+j_h)))^{s v_h/2}$. With the binomial bound the cost is at most $(d^c\mathrm e\,4^{-s/2})^{v_h}\le d^{-4v_h}$. Thus the norm difference of $\Phi$ from $\prod Z_{hh}^{m_h'}$ is at most $(1-d^{-4})^{-2d}-1=o(1)$.

Now apply [the two input projections](../wide-sites/Lift.md#9-projection-with-controlled-output). On the unit vector $\bigotimes_h x_h^{m_h'}$ the block Casimir expectation is the sum of the within-block centered squares of the column degrees and the terms $(\text{block size}-1)m_h'$. This is $O((M+d^{K+4})^2)$ by the bounds above. Project onto block spreads at most a sufficiently large constant times $M+d^{K+4}$. The diagonal monomial has value at least $3/4$ there by the Casimir inequality, and $\Phi$ still has nonzero value. The block means have the same order bound. On the repeated $P_*$ input the expectation for the extra letters is $2g(g-1)n$. Its corresponding projection retains a nonzero value of $([P_*]P)^n$. Both operations apply to the polarized identity (G5).

These column and extra-letter inputs therefore have full core largest parts $O(M+d^{K+4})$ by the block restriction bound of the cited argument. The other core inputs are old letters, the $dL'$ separate letters from the frame multiplier, the auxiliary of polynomially bounded size, and the remainder in (9) of core degree at most $(s+2)w_*$. The large invariant power in (9), the alternating columns and the final contractions contribute only determinant twists. The construction before testing is equivariant on these tensor inputs, by the same paired directions and duals as in [the frame argument](../wide-sites/Lift.md#7-a-scalar-on-the-output). Formula (G4) only uses a symmetric power of a frame column in either term. Thus, increasing a fixed exponent if necessary, the projected outputs have core spread $O(M+d^{C_0})=o(a)$. Their tested independence gives a nonzero coefficient minor over $R$.

Finally, (9) supplies the row character $\det_U^{m-h_0}$, and the two terms for each name in (G4) have the common factor $\det_U$ in the $12$ entry. At $k=3$ the reserved pairs supply $\det_U^{2d^2}$ and at $k=2$ the $12$ pairs supply $\det_U^{d^2}$ with the other pairs in a polynomial representation. These factors more than absorb the $\det_U^{-d}$ of the contraction product. All other row inputs are polynomial after clearing. More explicitly the terms at $k=3$ or before (G4) expand in site monomials with ordinary $U$ entries. At $k=2$ the substitution in (G4) commutes with $U$ apart from its determinant factor per name. On taking the $U$ span one can therefore remove $\det_U^m$ and retain polynomial types. The degree $x_0$ left is the original residual $U$ degree plus
$$
             (k+2)(H+L)+m_A+kE+dL'+2Q-3d .
$$
At $k=2$ the third weight of the extra pairs cancels the third contraction loss and does not enter this formula. Hence $x_0=o(a)$. The established spread bound persists on the joint span under the commuting core and row actions. This proves the claim in Section 1. $\square$
