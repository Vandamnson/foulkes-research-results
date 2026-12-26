# Imposing the equations with a growing core

Companion to [the comparison](Proof.md). Use (6) there at $t=f=d-e$, $s=d-1$, where $e=0$ or $1$, $k\ge3$, $h\ge0$ fixed. The earlier argument on [one initial matrix](../wide-sites/Lift.md) will be used for the directional corrections, the paired determinants and the bound on core spread. We give the details specific to the two matrices and the nonzero bracket.

## 1. The module

We will construct a leading space over $R\otimes P$ in defect $I+D-b$, of types $\sigma,\omega$ on $V,W$, with the full equations of [Section 3](Proof.md#3-two-transpositions). Before the last step require
$$
              A_W,\quad B_V,\quad C_{Z,Y},\quad C_{W,Y},
                                   \quad D_V,\quad D_W .           \tag{G1}
$$
Apply the product $\mathcal B$ of all $kf$ odd $A_Z$ and $hf$ odd $B_U$ in a fixed order. On the common kernel of the $C$ operators these last operators anticommute. They preserve that kernel, so the product kills every further such operator. The commutators with $A_W,B_V$ also give only $C$ operators. Commuting the two additions through the product gives $A_W$ or $B_V$ terms already imposed, which can be brought to the input modulo the $C$ equations. Thus the result solves the full system. The product transforms by a character on this domain, since it is a top exterior product there.

Call the pure empty entries $\theta$, and pairs using only $U,Z$ pure pairs. For $Q,t_\theta$ below start with inputs to $\mathcal B$ having at least $Q$ pure pairs and $t_\theta$ empty sites. Keep the component with exactly $Q-(k+h)f$ pure pairs and $t_\theta$ empty sites. As in [the leading module argument](../odd-interval/Module.md#1-the-module-for-the-interior), each last operator can remove at most one pure pair, so every surviving term uses every last operator on one. Both matrix rings are killed by (G1). Their multiplication therefore passes through this product after projection, giving a module torsion-free by the ambient monomial basis. These projections are core and initial group equivariant. In finite degrees the projected solutions lift equivariantly by complete reducibility. We will obtain $N$ vectors independent over the joint field inside a subrepresentation of core spread and both initial degrees $o(a)$.

## 2. Reserved exterior products and the frames

Use core letters $x_1,\ldots,x_f$, with a variable frame $z_1,\ldots,z_f$ initially equal to them. Denote the ordered bases of $Z$ and $U$ by $\zeta_i,y_i$ respectively. Write $u_i(m)=[m\,;\,\zeta_i]$ and $v_i(m)=[m\,;\,y_i]$ for the two matrices. Put $q_{ij}(m)=[m\,;\,\zeta_i\wedge\zeta_j]$ and $q^+_{ij}(m)=[m\,;\,y_i\wedge\zeta_j]$. Use the following $Q$ pure pairs for large $f$.
$$
 \begin{array}{ll}
 q_{ij}(z_l^{s-1}) & i<j,\ \text{all }l,\\
 q_{12}(z_l^{s-1-j}z_m^j)&j=1,2,3,\quad l\ne m,\\
 q^+_{ij}(z_l^s z_m)&1\le i\le h,\quad 1\le j\le k,\quad\text{all }l,m .
 \end{array}                                                       \tag{G2}
$$
Their size is $\binom k2 f+3f(f-1)+hk f^2$. Take
$$
                       t_\theta=Q-(k+h)f+g+p_0-p_2                 \tag{G3}
$$
empty entries of core degree $s+1$, including all $[z_l^s z_m\,;\,1]$. Complete the list on monomials of support at most two. This is possible since $p_0,p_2$ are bounded and the available count grows cubically in $f$. Every operator in (G1) kills the empties and $ZZ$ entries. The only possibly nonzero action on the reserved $UZ$ entries is $C_{Z,U}$, which sends each to a scalar times the corresponding reserved empty $[z_l^s z_m\,;\,1]$. Hence the list ideal is stable and the **joint** exterior product $\Omega_q\Omega_\theta$ is killed by (G1), since a repeated empty factor vanishes. We can work modulo the list ideal for these equations, then multiply representatives by the joint product. Together with $\mathcal B$ they change defect by $-g-p_0+p_2$ as required.

Partition the standard core letters into ten blocks as equal in size as possible. Choose $\pi(l)$ by adding $\lfloor f/2\rfloor$ to $l$ cyclically, so $l$ and $\pi(l)$ are in different blocks, taking consecutive blocks. On pure powers take the evaluations
$$
      u_i(x_l^s)=(l/f)^{i-1},\qquad
      v_i(x_l^{s+2})=(l/f)^{i-1}.
$$
Use zero on mixed monomials except
$$
                          u_2(x_l^{s-2}x_{\pi(l)}^2)=1 .          \tag{G4}
$$
In particular $u_1$ is a Fermat evaluation. The mixed terms in (G4) never enter a single power of a vector in one block.

**Derivative rank.** The $(k+h)f$ translations on (G2) have full rank at the standard frame, with a minor whose inverse has polynomially bounded entries. For $A_Z$ choose the $q_{1j}(x_l^{s-1})$ for $j>1$ and $q_{12}(x_l^{s-3}x_{\pi(l)}^2)$ for each $l$. The first equations on directions $(a_{il})$ have values $a_{1l}(l/f)^{j-1}-a_{jl}$ since a single mixed letter cannot contribute (G4). The extra equation gives $a_{1l}$ from (G4), with the $u_1$ term zero. There are no $B_U$ derivatives on these columns. For $B_U$ use $q^+_{i1}(x_l^s x_m)$ with one $l\ne m$ for each $i,m$. Only differentiation in direction $m$ contributes on $u_1$, with value one for the appropriate row. An $A_Z$ on those columns gives mixed monomials on the other matrix and hence zero. This proves both assertions. In particular the rank argument also covers $h=0$.

## 3. Solving the preliminary equations

Embed the residual products by keeping the $t_0$ old letters and multiplying inside every core monomial by
$$
                         P_*=x_{t_0+1}\cdots x_f.
$$
There are $g=f-t_0$ extra letters. Polarize occurrences of $V,W$ into distinct formal names and similarly polarize the initial $U$ occurrences for the indicated steps. Use the [multilinear convention](../wide-sites/Lift.md#3-reserving-exterior-factors) of symmetrizing assignments then evaluating back, keeping the signed tensor projections within exterior factors and on odd products. All operations will be multilinear in the names and the final coefficient test will give the same nonzero scalar for every assignment. Thus internal highest types on $V,W$ are preserved. The number of occurrences in each alphabet is fixed for the chosen input. Indices in cyclic assignments start at one separately in each operation.

### Later core contractions

For each $V$ name $v$ use a cyclic direction $z=z_l$ and $R_z=u_1(z^s)$. As in [the directional calculation](../wide-sites/Lift.md#4-later-letters-and-row-replacements), put
$$
 \begin{aligned}
  P_v &= [z^{s+1}\,;\,v\wedge\zeta_1]/((s+1)R_z),\\
  L_v(x)&=[z^s x\,;\,v\wedge\zeta_1]/R_z
                         -s\,u_1(z^{s-1}x)P_v/R_z,\\
  I_v(w)&=[z^s w\,;\,v\wedge\zeta_1]/R_z
                         -s\,u_1(z^{s-1}w)P_v/R_z .
 \end{aligned}
$$
Here $x$ is a core letter and $w$ a $W$ name. In $u_1(z^{s-1}w)$ the last letter is a deficit. These are odd coefficients. The $B_v$ derivatives on $L_v(x)$ return the core coordinates of $x$, and on $I_v(w)$ vanish. The $C_{W,v}$ derivatives return the corresponding coordinates of $w$ on $I_v(w)$ and zero on $L_v(x)$. This follows by differentiating the core products and using $v$ first in the wedge.

On an input $F_0$ subtract
$$
      \sum_x L_v(x) B_{x^*,v} F_0+\sum_w I_v(w) C_{w^*,v} F_0
$$
using bases and duals. A second contraction at that same name on $F_0$ vanishes. The other names' contractions commute through this even operation by the odd product sign and anticommutation. This imposes $B_V,C_{W,V}$. Clear by $R_z^2$ per name.

### Later replacements and the other odd contractions

Impose $A_W$ by the [paired alternating blocks](../wide-sites/Lift.md#5-deficit-letters) on $u_1$ entries. Here the core dimension is $f$, the number of slots in a new block column is $f$ and there are $s$ columns per block. Explicitly use $2f\lceil L/(2\lfloor f/32\rfloor)\rceil$ new sites in paired blocks. In each column alternate all core letters, exchanging positions across paired blocks according to the binary digits of the site index in $\lceil\log_2 f\rceil$ columns. In a separate local column per $W$ name, at most $\lfloor f/32\rfloor$ per block, extend the alternation by that name with its old position as the additional slot. This kills its replacement by a core letter. Apply the operation to the entire previous expression. New sites have no $Y$, and the chain rule on the old positions preserves $B_V,C_{W,V}$ because both core and $W$ contractions there are zero. At the Fermat evaluation of $u_1$, unchanged blocks give $f!$ per pair by the matching permutations, which we divide out. If a deficit moves to a new site, some such marked single has core support at most $2\lfloor f/32\rfloor+\lceil\log_2 f\rceil\le f/4$. Unmarked sites use distinct pure letters by an unchanged local column and those letters are excluded at marked sites in each unchanged local column.

For each $W$ name $w$ choose $z=z_l$ cyclically. The odd pivots
$$
                        [z^s w\,;\,y\wedge\zeta_1]/R_z
$$
for the initial $U$ names $y$ give the identity matrix under $C_{W,U}$ for that $w$. Every $A_W$ on them produces only a reserved $q^+$ modulo denominators. They are killed by $B_V,C_{W,V}$. Subtract the sum of these pivots times the corresponding $C_{w^*,y}$ on the current expression. As before the second contraction at $w$ vanishes by multilinearity. This imposes $C_{W,U}$ and preserves the earlier equations modulo the list ideal. Clear by $R_z$ per name when $h>0$.

### The central even contractions

For **every** $Y$ name $y$, including the initial ones, choose $l$ cyclically. Use the commuting coordinates
$$
        [z_l^s\,;\,y\wedge\zeta_1\wedge\zeta_j]\ (j=2,\ldots,k),
       \qquad [z_{l+1}^s\,;\,y\wedge\zeta_1\wedge\zeta_2].
$$
The $k$ operators $C_{Z,y}$ at that name give rows of the form $a_1 u_j-a_j u_1$ on the specified powers. Their matrix is invertible at the chosen evaluation since the second entries in consecutive directions differ. Use its inverse to obtain commuting coefficients $T_i$ with $C_{\zeta_j^*,y} T_i=\delta_{ij}$. Their $B_V$ derivatives are zero modulo the reserved $ZZ$ powers in (G2). They are killed by $A_W,C_{W,Y}$ and the other names' central operators.

Use
$$
                      F_0-\sum_i T_i C_{\zeta_i^*,y}F_0 .
$$
The second derivative on $F_0$ at the same name vanishes by multilinearity, also for these even operators. The earlier equations commute through the subtraction modulo the ideal. Clear its determinant separately for each name. The total number of names here is the original $Y$ degree of the residual product, bounded by $M$. Now evaluate the initial names back in $U$. The equations there hold by the chain rule. All the cleared identities in these three steps preserve defect, since a contraction removing two letters uses a pivot of defect two, one removing one uses a pivot of defect one, and matrix singles have defect zero.

### Row additions

For each remaining $V$ name $v$, provided $h>0$, use the entries $[z_l^{s+2}\,;\,v]$ on $h$ cyclically consecutive columns to subtract the matching combination of $U$ rows. Use the determinant of the $v_i$ rows on those columns to clear. For each $W$ name $w$ take the odd entries $[z_l^s w\,;\,1]$ on $k$ cyclically consecutive columns and solve for coefficients $a_i$ expressing these entries in the $u_i$ rows there. Subtract $\sum_i a_i D_{w,\zeta_i}F_0$ from $F_0$, clearing by the corresponding determinant. This is the substitution by an even letter minus a combination of odd letters with odd coefficients. In fact $D_{w,\zeta_j}a_i=\delta_{ij}$, and a second replacement on the original input at $w$ vanishes. Hence the additions have been imposed. Both matrices are nonsingular by Vandermonde at the specified evaluations.

The only earlier operators acting on these pivot singles are $B_V$ or $A_W$, which give reserved empty variables, since all $z_l^s x$ were included in their span. Commuting the additions with contractions gives only the already imposed contractions. Thus (G1) holds modulo the reserved ideal. The quotient by the list ideal is free over the two matrix rings for a basis frame. The denominators used above are nonzero there, so the cleared identities hold in that quotient. The determinant clearings have defect zero. All operations so far add $O_{r,k,h}(M+f)$ matrix letters after clearing. Finally evaluate the remaining names on their alphabets by the multilinear convention.

## 4. Projection with the mixed evaluations

Multiply by the exterior products and apply $\mathcal B$ and the projection of Section 1. As in [the block argument](../wide-sites/Lift.md#7-a-scalar-on-the-output), for controlling spread we use variable inputs. Replace $P_*$ in the embedding by a common degree $g$ form $P'$ in the extra letters. Vary the frame by $z_l=\sum_i X_{il} x_i$ and insert before the exterior products the multiplier
$$
                  \prod_{l=1}^f u_1(z_l^{s-1}x_l)^{L'},
          \qquad L'=K(\lceil M/f\rceil+f^K)
$$
for a sufficiently large fixed $K$. All equations hold on a dense open set of frames and hence polynomially after clearing and multiplying by the exterior products. The old alternating columns can use the standard basis. The core changes are tensorial. In particular the direction sums use paired dual bases, the alternating columns give determinant factors and the final product has core character $\det_F^{k-h}$. There are $fL'$ separate last letters in the added multiplier.

Test on block diagonal $X$ for the ten blocks of Section 2. Evaluate both matrices at the chosen pure powers and (G4), and keep precisely the original empty list together with just the pure pair columns complementary to the rank minor in Section 2. Since each reserved pair uses at most two blocks, every surviving derivative must hit the list. The remaining pair factors are the specified ones in the standard basis. For other residual sites require the extra-letter monomial $P_*$ with all other core letters old. No original residual is a pure pair or a matrix entry.

Read the construction backwards. A nonidentity later row substitution has a later single of small support, and a central correction has a $YZZ$ site with one block of core support. Terms involving a later deficit contraction on an initial $Y$ have a $YZ$ site with a $W$ letter and small support. A marked determinant site has support at most $f/4$ by Section 3. In the remaining directional corrections a mixed $VZ$ variable has at most one block and one additional core letter. Such terms cannot survive since all remaining residual sites require at least $g>f/4$ letters in their support. In this reverse test, additions involving a new formal name do not differentiate the pivot at a previous name in the same step. The unchanged paired blocks evaluate to one after normalization. Consequently on the whole old input the output test gives the original embedding times a common scalar
$$
         ([P_*]P')^n\Phi(X),\qquad
       \Phi(X)=B(X)C(X)\prod_l X_{ll}^{(s-1)L'} ,                    \tag{G5}
$$
normalizing the scalar at the identity. Here $B$ consists of the empty and derivative determinants, and $C$ is the product of clearings. This equality also holds after evaluation of the named positions, since each appears exactly once and the scalar is independent of the assignment.

For the norm estimate use the [two-exponent calculation](../odd-triples/Growing.md#5-spread-and-polynomial-row-degree) with dimension $f$ and $s/f\to1$. We verify its hypotheses at (G4).

* All entries of the reserved determinants have polynomial expansion cost $f^{O(v)}$ in positive off-diagonal degree $v$, by expanding core products of length at most $s+2$ and then, where required, inserting or differentiating a single letter. The mixed entries have coefficient one and lie among those same terms. At the identity both inverse matrices are polynomially bounded by the explicit pivots of Section 2 and the complementary coordinate rows. There are $O(f^2)$ rows. The determinant expansion about its constant matrix therefore costs $f^{O(\sum v_l)}$ in column off-diagonal counts $v_l$ as in [the determinant estimate](../wide-sites/Lift.md#8-a-norm-estimate-for-the-frame). If $b_l$ denotes column degree of $B$, then $\sum_l b_l=O(f^3)$.
* In the clearing factors on single powers of one block, the mixed entries (G4) are never used. The powers have exponents $s,s+2$ and all constant determinants have polynomially bounded inverses by Vandermonde and the two-direction minor for $C_{Z,Y}$. If $e_l,j_l$ are their column counts, both have variation $O_{k,h}(1)$ over $l$ and size $O_{k,h}(1+M/f)$ by cyclic assignment. This includes the $k-1$ plus one choices at a central correction and the full consecutive lists at row replacements. The absolute coefficient cost for $v_l$ off-diagonal selections is bounded by $\prod_l f^{C v_l}\binom{e_l+j_l}{v_l}$ for a fixed $C$, since each touched determinant has bounded size.

Thus at column degrees $m_l=(s-1)L'+b_l+s e_l+(s+2)j_l$ the norm difference of $\Phi$ and $\prod_l X_{ll}^{m_l}$ on the column symmetric powers is $o(1)$ for sufficiently large $K$. Explicitly choose $K$ so the determinant cost per off-diagonal letter times $(2b_l/m_l)^{1/2}$ is at most $f^{-4}$ and $m_l\ge8(s+2)(e_l+j_l)$. The clearing contribution per positive selection is then bounded by $f^C\mathrm e\,4^{-s/2}\le f^{-4}$ by the reciprocal multinomial estimate in the cited calculation. The total error is at most $(1-f^{-4})^{-2f}-1$.

Apply the [two Casimir projections](../wide-sites/Lift.md#9-projection-with-controlled-output) to the polarized identity (G5). The block expectation at $\bigotimes x_l^{m_l}$ is bounded by the sum of centered column squares within blocks plus $f\sum m_l$, of order $O((M+f^{K+4})^2)$ by the degree bounds above. The block projection to spreads at most a large constant times $M+f^{K+4}$ retains at least $3/4$ of the diagonal monomial value and hence a nonzero value of $\Phi$. The extra-letter expectation on the repeated $P_*$ input is $2g(g-1)n$, and its corresponding projection also retains a nonzero value. The block means and extra-letter mean have the same upper bound $O(M+f^{K+4})$ as the spread cutoff. By the block restriction inequality in that proof the full core largest parts on both retained inputs have that order. Other core inputs, apart from determinant factors, have total degree at most $M+fL'$. Thus the output belongs to core types of spread $O_{r,k,h}(M+f^{K+4})=o(a)$, and its two row degrees are $o(a)$ by the counts of clearings, lists and extra singles.

The common nonzero test in (G5) proves independence over the joint field by a coefficient minor at the indicated evaluations. The spread bound persists on taking the span under all three groups. This proves the module assertion of Section 1. $\square$
