# Lifting with a growing core

Companion to the [ordinary comparison](Proof.md). This is a proposed argument in characteristic zero. We assume $r,k\ge2$ fixed and $d=r+g$ sufficiently large. All constants may depend on $r,k$. The estimates are independent of the dimensions of the two remaining alphabets.

## 1. The algebra and the assertion

Use the [transposed site model](../linear-sites/Proof.md#2-the-transposed-model). In core dimension $d$ put $F=\mathbb C^d$ and $Y=U\oplus V$ with $\dim U=k$. Write $W$ for the deficit alphabet. The generators
$$
       [f\,;\,\xi]\in
         \operatorname{Sym}^{d-1+i-j} F\otimes
         \operatorname{Sym}^j W\otimes\bigwedge^i Y
$$
have parity $i+1$ modulo two and defect $i-1$. In particular $f$ is a symmetric product of core and $W$ letters, and $\xi$ is an exterior product. Multiply generators in the free supercommutative algebra, with the sign rule for odd factors. Also tensor with an untouched $\mathbb S_\delta F$. We refer to the pure (no $W$) degree-zero generators as $\theta$, to the pure linear ones on $U$ as $u$ and to the pure quadratic ones on $U$ as $q$. Here degree refers to $i$. In the basis $y_1,\ldots,y_k$ of $U$ write
$$
      u_i(f)=[f\,;\,y_i],\qquad q_{ij}(f)=[f\,;\,y_i\wedge y_j].
$$
Let $R$ be the polynomial ring in the $u$ entries. We impose the following derivations, acting trivially on the auxiliary tensor.

* $A$ replaces $W$ by core letters, and $D$ replaces $V$ by $U$ letters.
* $B_U,B_V$ contract a core letter with the indicated kind of row letter.
* $C_U,C_V$ contract a $W$ letter with the indicated kind of row letter.

A contraction is differentiation times interior product on a generator and an odd derivation on products. The odd operators pairwise anticommute. Bracketing a core contraction with $A$ gives a $W$ contraction, and bracketing a first-row contraction with $D$ gives a later-row contraction, with signs depending on order. These follow on generators and hence on the algebra.

In the source dimension $r$ let the residual generators be all generators except $\theta,u$, as in [the source estimate](../linear-sites/Proof.md#3-a-source-estimate-keeping-the-smaller-factors). Let $N_0$ be the dimension of a space of residual products including $\mathbb S_\delta\mathbb C^r$, with fixed number $n_0$ of sites, fixed defect $J-a+p$, later and deficit highest types $\sigma,\beta$, and no other equations. Here $0\le p\le\binom{2r-2}{r-1}$. Write $H=|\sigma|$, $E=|\beta|$. Assume the number of sites plus total row and core degrees, including the auxiliary degree, plus $E$ is at most $M$. In particular the total first-row degree is fixed. Put $b=a+g$.

**Lifting lemma.** For a suitable integer $t_\theta=O(d^2)$ the space of target solutions of defect $J-b$, with those later and deficit types, has a space of leading components at exactly $t_\theta$ pure degree-zero sites with the following properties.

1. The space of components, allowing all first-row degrees, is a torsion-free $R$-module. In any fixed degree the components lift to solutions respecting the actions of both general linear groups on $F,U$.
2. It contains $N_0$ vectors independent over the fraction field of $R$, in one first-row degree $m_0=O(M+d^{C_0})$.
3. We may take these vectors inside a module for the two general linear groups whose irreducible core types have spread at most $C(M+d^{C_0})$.

In the bounds we allow $M\ge1$. The first-row highest type and core invariance will be imposed in the [main proof](Proof.md#4-imposing-the-two-remaining-types). Here $C,C_0$ are independent of $d$ and $M$.

## 2. One last family of contractions

Fix the number $t_\theta$ below. The subspace with at least $t_\theta$ factors $\theta$ is preserved by all operators. Take solutions of **all** the equations there and keep their component with exactly $t_\theta$ such factors. For our module take the possibly smaller image obtained as follows. Start with the equations for $A,D,B_V,C_U,C_V$ and use defect $J-b+kd$. Apply the product $\mathcal B$ of the $kd$ different $B_U$ derivations in a fixed basis, then take the indicated component.

The full product gives actual solutions. Indeed it kills a further $B_U$ by anticommutation. Commuting $A,D$ past it produces only contractions already imposed that anticommute past the remaining factors. Each $B_U$ decreases defect by one. The product transforms by a one-dimensional character of the general linear groups, so its image is stable. Projection to the component commutes with these groups. In each fixed first-row degree the solution space mapping to the component is finite dimensional since all row degrees and defect fix the site count. Complete reducibility lifts the image with its types.

Multiplication by $R$ preserves the conditions before applying $\mathcal B$. A $B_U$ hitting an entry of $u$ produces a new $\theta$, so multiplication passes through $\mathcal B$ after projection to exactly $t_\theta$. This gives the asserted module structure. The ambient space is free over $R$ by its monomial basis, hence the image is torsion-free. No assertion that the $u$ entries themselves satisfy $B_U=0$ is needed.

## 3. Reserving exterior factors

Let $z_1,\ldots,z_d$ be a basis of the core. Use the following $Q$ distinct exterior variables,
$$
 \mathcal Q=\{q_{ij}(z_h^d z_l):i<j,\ 1\le h,l\le d\},
                  \qquad Q=\binom{k}2 d^2 .
$$
Take
$$
                       t_\theta=Q-kd+g+p .                          \tag{L1}
$$
Choose that many distinct $\theta$ basis monomials including all $[z_h^{d-1}\,;\,1]$. This is possible for large $d$ since $\binom{2d-2}{d-1}$ grows exponentially and $t_\theta\ge d$. Denote the products of the two lists by $\Omega_q,\Omega_\theta$.

Until applying $\mathcal B$, we may work modulo the ideal generated by the two lists, then multiply representatives by $\Omega_\theta\Omega_q$. Indeed all operators except $B_U$ kill the lists. Any resulting error in the ideal disappears by exterior multiplication. All intermediate operations below preserve defect. Multiplying the lists and applying $\mathcal B$ changes it by $Q-t_\theta-kd=-g-p$, as required.

In the source products keep the old core letters in the first $r$ positions and include the auxiliary tensor by the same inclusion. Multiply the symmetric core monomial **inside every site** by
$$
                            z_{r+1}\cdots z_d .
$$
This is an injection of the free residual algebras, equivariant on $V,W$. At the standard basis every such site has core support at least $g=d-r$, so none uses a reserved coordinate for large $d$.

Polarize the $H$ later positions and the $E$ deficit positions, so each has a different formal name, used once. All formulas are linear in these named positions after clearing denominators. More precisely one can use ordered tensor positions for their alphabets, symmetrize over assignments to positions and evaluate back in $V,W$. This is equivariant for both alphabets. A vector killed by every contraction or replacement in the named positions is still killed after evaluation by the chain rule. We verify below that on a common restriction the effect after clearing denominators is the same nonzero scalar times the input for every assignment, up to the fixed exterior factors. Thus averaging over assignments preserves the dimension. In a presentation by ordered products one may first split each symmetric or exterior tensor by the signed or unsigned averaging idempotent, including the signs on interchanging odd sites.

Use the standard basis for the following specialization of $u$,
$$
                 u_i(z_h^d)=p_{hi},\qquad
                 u_i(\text{mixed monomial})=0,                     \tag{L2}
$$
where the rows $p_h$ have first entry one, distinct second entries, and any $k$ are independent. We will clear only denominators nonzero there.

## 4. Later letters and row replacements

Assign to each formal later letter $v$ a direction $z=z_h$, cycling through the $d$ choices. Use $R_z=u_1(z^d)$ and define odd elements
$$
 \begin{aligned}
   P_v(z)&=\frac{[z^{d+1}\,;\,v\wedge y_1]}{(d+1)R_z},\\
   L_v(z;x)&=\frac{[z^d x\,;\,v\wedge y_1]}{R_z}
                         -\frac{d\,u_1(z^{d-1}x)}{R_z}P_v(z),\\
   I_v(z;w)&=\frac{[z^d w\,;\,v\wedge y_1]
                            -d\,u_1(z^{d-1}w)P_v(z)}{R_z} .
 \end{aligned}                                                       \tag{L3}
$$
Here $x$ is a core letter and $w$ a formal deficit letter. The expression $L_v$ is the directional derivative of $P_v$ in $z$. Contracting $P_v$ in the later letter and core direction $\phi\in F^*$ gives $\phi(z)$. Hence $L_v(z;x)$ gives $\phi(x)$ and $I_v(z;w)$ gives zero. Contracting $I_v$ in $v$ and the deficit variable gives evaluation on $w$, while $L_v$ gives zero. These are the [directional identities](../fermat-lifts/Fermat.md#51-contractions) with the later exterior letter placed first.

On an expression $f$ multilinear in the formal names use
$$
    f-\sum_x L_v(z;x) B_{x^*,v} f-\sum_w I_v(z;w) C_{w^*,v} f ,      \tag{L4}
$$
summing over bases with their duals. Since a second contraction using the same $v$ is zero on $f$, this is killed by the indicated later contractions. For a different later name, the odd coefficients are killed and the two minus signs from the odd product rule and anticommutation cancel. Thus we impose $B_V,C_V$ for every name. Each step preserves multilinearity and defect. Multiply by $R_z^2$ per name, which clears the denominators.

Now replace each $v$ by
$$
                v-\sum_{i=1}^k a_i y_i
$$
where the $a_i$ express the entries of the pure linear row of $v$ on $z_h^d,\ldots,z_{h+k-1}^d$ as a combination of the first rows on those columns. Indices on the basis cycle modulo $d$. Clear the row determinant for that name. This imposes $D=0$ since adding a first row to the later row is subtracted back. It preserves the later contractions. Indeed the only additional differentiations could hit a coefficient entry $[z_l^d\,;\,v]$, giving a multiple of the reserved $[z_l^{d-1}\,;\,1]$ or zero. In the remaining terms, differentiation in a later letter commutes through the replacement with the coefficients held constant. The determinant is nonzero by (L2). These operations add $2+k$ sites per later letter after accounting for the denominators, all of net defect zero. In counting sites one can also count the added $Y$ degree, which is the same by defect preservation.

## 5. Deficit letters

### The even replacements

Use the [determinant construction for replacements](../fermat-lifts/Fermat.md#52-shears) with the added sites all carrying row $y_1$. Here are the details. Set $f_0=\lfloor d/32\rfloor$ and take
$$
              m_A=2d\left\lceil E/(2f_0)\right\rceil=O(E+d)
$$
new sites, zero when $E=0$. Make pairs of blocks of $d$ sites. In each block group the core positions into $d$ columns, one position at each site per column. Insert the alternating tensor of all $d$ basis vectors in each column. In the paired blocks exchange positions at the indices with a one in a given binary digit, using a separate column for each of $\ell=\lceil\log_2 d\rceil$ digits. All other columns are local. At (L2) with no deficit letters inserted, the local determinants force each block's pure powers into a permutation. The exchanged determinants force the same permutation in the two blocks. Each matching choice has sign $+1$ because of the pairing. The value is $d!$ per pair for unnormalized alternation, and we divide by this factor.

Designate one local column per formal deficit letter $w$, with at most $f_0$ designated columns per block. Extend the alternating tensor for that column by one position, using the wedge of the core basis and $w$, with the last position going into the old slot of $w$. Normalize so that leaving $w$ there has coefficient one relative to the old tensor. This is applied to the **entire** multilinear expression from Section 4. It imposes $A=0$ since replacing $w$ by any core letter in this wedge gives zero. The old expressions in the other terms are evaluated with some deficit letters changed to core letters. Both later contraction families still vanish by the chain rule, since both core and deficit contractions were imposed. The new sites have no later row letters and the reserved ideal involves no deficit letters. The operation commutes with $D$. As a function of the core basis each column contributes a determinant character even in the extended tensor.

For later use, if any deficit moves to a new site, call the affected sites marked. At (L2) each unmarked site in the block must be pure, using a single letter. At most $f_0$ sites are marked. One unchanged local column forces the unmarked letters to be distinct. In every unchanged local column the marked sites must then use the remaining at most $f_0$ letters. Each marked site has core support at most
$$
                        f_0+\ell+f_0\le d/4
$$
for large $d$. Thus killing mixed linear sites with $W$ and core support at most $d/4$ leaves only the term with all deficit letters in their original slots.

### The first-row deficit contractions

For each formal $w$ choose $h$ cyclically through $1,\ldots,d$. Use the odd variables
$$
       [z_l^d w\,;\, y_i\wedge y_j]\qquad
              (i<j,\quad l=h,h+1).
$$
Their images under the $k$ contractions using $w$ and first rows form a matrix with rows of the shape $s_i u_j(z_l^d)-s_j u_i(z_l^d)$ as functions of $s\in\mathbb C^k$. It has rank $k$ at (L2), since the two coefficient vectors are independent and the kernel for one is its span. Choose $k$ rows with nonsingular matrix. For definiteness one can use the $k-1$ pairs $(1,j)$ at $h$ and $(1,2)$ at $h+1$, choosing the second entries of all $p_h$ distinct. Form odd linear combinations $T_i$ by matrix inversion so that
$$
                         C_{w^*,y_j^*} T_i=\delta_{ij}.
$$
The $T_i$ are killed by $A$ modulo the reserved ideal, since a replacement produces only $q_{ij}(z_l^d x)$ from the numerators. They are killed by $D,B_V,C_V$ and the other deficit contractions. Apply
$$
                         f-\sum_i T_i C_{w^*,y_i^*} f               \tag{L5}
$$
for each $w$ and clear its determinant. As before multilinearity makes the second contraction zero. The preservation of $D$ also uses that its commutator with $C_U$ is a later contraction already imposed. All first-row deficit contractions now vanish. Each step adds $k$ sites after clearing, and preserves defect. This finishes the equations required before inserting the exterior products.

All rational identities above are legitimate after inverting the specified polynomials in $u$. They involve only the operators other than $B_U$, which kill $u$. After clearing, membership in the reserved ideal holds already in the polynomial algebra because its quotient is free over $R$ with the nonreserved monomial basis.

## 6. Detecting independent outputs

Multiply by $\Omega_\theta\Omega_q$, apply $\mathcal B$ and retain exactly $t_\theta$ factors $\theta$ as in Section 2. The first-row degree is the original first-row degree plus
$$
                  (k+2)H+m_A+kE+2Q-kd .                            \tag{L6}
$$
To see independence use (L2) and retain the terms having exactly $Q-kd$ of the specified $q$ variables. Every surviving term must have used all $kd$ contractions on $\Omega_q$. Indeed before differentiation we may drop all terms already using a reserved variable, since the exterior product annihilates them. A single contraction removes at most one reserved variable. On $\Omega_q$ these contractions give a nonzero exterior vector at (L2). In fact their translation matrix on a pair $i,j$ and the monomial $z_h^d z_l$ has values
$$
         (1+d\,{\bf1}_{h=l})(s_{il}p_{hj}-s_{jl}p_{hi})
$$
on a tuple of core covectors with entries $s_{il}$. For each $l$, vanishing would place the column $(s_{il})_i$ in every line spanned by $p_h$, hence force zero. Thus the matrix has rank $kd$. The exterior vector is the contraction of a full volume element by those independent rows. It depends only on the chosen tuple, independently of the source.

On the remaining factors set to zero **all residual site coordinates with core support at most $d/4$**, keeping the already separated exterior factors and the specialized $u$. This keeps the embedded original residual products by $g=d-r>d/4$. Here is the effect on the construction, read back in reverse order.

* The nonidentity terms of (L5) contain a first-pair quadratic with one $W$ letter and a pure core power. Later corrections for other formal names cannot differentiate that factor. These terms vanish.
* A deficit moved to a new determinant site vanishes by the marked-site argument of Section 5. The untouched blocks contribute one after normalization.
* The row subtractions use pure later linear pivot entries of support one. These vanish. Only the terms leaving the later names unchanged survive.
* The corrections in (L4) contain a mixed first and later quadratic with core support at most two. These vanish as well.

The clearing factors have fixed nonzero values. Their product is independent of the assignment of formal names since every name occurs once. The restriction therefore gives an injective image of the source times a fixed nonzero tensor. Equivalently, after expanding in all nonground variables and auxiliary coordinates, a coefficient minor of size $N_0$ in $R$ is nonzero by specialization. This is independence over the fraction field.

## 7. A scalar on the output

A degree bound alone would allow core spread of order $dM$, which is too large. Projecting a small-spread part of the input could also destroy the rank in Section 6. We will vary two sets of inputs and exhibit a common scalar on the **output** after restriction. We then project these inputs so that the scalar stays nonzero.

Fix the standard basis $x_1,\ldots,x_d$. In (L2) use that basis and $p_h=(1,h/d,\ldots,(h/d)^{k-1})$, and fix that evaluation of $u$ throughout. Partition the core coordinates into ten blocks of sizes differing by at most one. Let $Z=(Z_{ih})$ be block diagonal, with columns $z_h=\sum_i Z_{ih}x_i$. Use the same monomial indices for the reserved lists whether the frame varies or is fixed. In the formulas of Sections 3–5 use these columns for the reserved lists, the directions and all clearing factors. The alternating tensors in Section 5 may always be taken in the standard basis. Make two further changes.

1. In the embedding of the old residual sites use a separate input $P$ of degree $g$ in the extra letters $x_{r+1},\ldots,x_d$ in place of the product $z_{r+1}\cdots z_d$. Use the same $P$ on every site. Write $P_*=x_{r+1}\cdots x_d$.
2. Before applying $\mathcal B$, multiply the expression by the following pure first-row polynomial, where $L$ will be chosen in Section 8.
$$
                      \prod_{h=1}^d u_1(z_h^{d-1}x_h)^L .           \tag{L7}
$$
This adds $dL$ to (L6). At the chosen evaluation this factor is exactly $\prod_h Z_{hh}^{(d-1)L}$. In the core action the extra $x_h$ in each occurrence will be carried as a separate tensor input.

The polynomial identities for the equations remain valid with variable $P$ and variable frame, since the old embedding needs no independence to impose the equations. For unrestricted frame vectors we have the identities first for a basis and invertible denominators, then everywhere by clearing and density. All occurrences of core vectors can be treated tensorially. In particular the sum of core directions paired with their duals in (L4) is canonical. More explicitly, under a simultaneous core change $G$, the $m_A$ alternating columns of degree $d$ give the character $\det(G)^{m_A}$, and the final product of contractions has the character $\det(G)^{-k}$. After polarization one has an equivariant linear map from the following core inputs, with the other alphabets serving as multiplicity spaces,
$$
   \det_F^{m_A-k}\otimes
   \left(\bigotimes_h\operatorname{Sym}^{m_h}F\right)
     \otimes\operatorname{Sym}^{n_0}(\operatorname{Sym}^g F)
     \otimes F^{\otimes dL}\otimes L_{\rm old}.
$$
Here the $m_h$ defined in (L10) count the variable columns, $F^{\otimes dL}$ carries the separate letters of (L7), and $L_{\rm old}$ is built from the original symmetric core inputs and the auxiliary factor in the enlarged core. Their degrees still sum to at most $M$. One may take a direct sum over the ordered presentations of the old sites. Only the determinant factors above can have negative powers. Determinant twists do not affect spread.

Use a fixed output restriction, always in the standard basis.

* Keep the original list of $t_\theta$ pure degree-zero factors at $Z=1_d$. Among small-support pure first-row quadratics keep exactly a specified list of $Q-kd$ coordinates from the original reserved list. Choose these to be the complement of independent columns in the derivative matrix of Section 6. Here small support means at most $d/4$ distinct letters.
* For **every** remaining residual coordinate allow only the extra-letter monomial $P_*$, with arbitrary old letters. Keep the auxiliary tensor. The $u$ coordinates have already been evaluated.

For block diagonal $Z$ every variable in $\mathcal Q$ is supported in at most two blocks, with total size at most $d/4$ for large $d$. Thus we still need all $kd$ final derivatives on $\Omega_q$. Each correction in Section 6 is still killed. The directional quadratics and row coefficients use at most one block and one additional letter, and the moved deficit test uses the standard-basis determinants. Every surviving residual factor uses the monomial $P_*$ and all its other core letters are old. Consequently on the old space the restricted map is the original embedding, up to fixed ordering signs, times the common scalar
$$
             ([P_*]P)^{n_0}\ \Phi(Z),\qquad
 \Phi(Z)=B(Z)\,C(Z)\prod_h Z_{hh}^{(d-1)L}.                         \tag{L8}
$$
We normalize to one at $P=P_*,Z=1_d$. Here $C$ is the product of all clearing factors normalized at the identity. The polynomial $B$ is the normalized coefficient from the two reserved products after taking the derivative and output lists. Both are homogeneous separately in every column. This assertion about the output holds as an identity of linear maps on the old input, also after passing to the later and deficit highest spaces.

## 8. A norm estimate for the frame

Write $b_h$ for the column degree of $B$ and $d e_h$ for that of $C$. The degree counts are
$$
        \sum b_h=O_k(d^3),\qquad
        e_h=O_k(1+M/d),\qquad
        \max e_h-\min e_h=O_k(1).                                  \tag{L9}
$$
Indeed both reserved lists together use $O_k(d^3)$ core positions. Each later name uses two clearings in its direction and one in each of $k$ cyclic directions. Each deficit name uses $k-1$ in its direction and one in the next direction by Cramer's rule, with the explicit rows of Section 5. Thus the last estimate follows by cycling.

We give coefficient estimates with constants depending only on $k$. Set all diagonal entries to one when counting off-diagonal powers. The constant terms are one. For nonnegative vectors $a,j$ the following bounds hold for some fixed $c_0$.

* The sum of absolute coefficients of $B$ with $a_h$ off-diagonal letters in column $h$ is at most $d^{c_0\sum a_h}$.
* For $C$ the numbers of off-diagonal letters are $d j_h$, and the sum at these counts is at most
$$
                     d^{c_0\sum j_h}\prod_h\binom{e_h}{j_h}.
$$

For the first estimate $B$ is the product of two normalized determinants. One extracts the reserved $\theta$ monomials. The other has one column per reserved quadratic, with $kd$ rows of evaluated derivatives and $Q-kd$ rows extracting the required remaining monomials. This follows by exterior expansion. At the identity the first matrix is the identity. For the second choose the independent derivative columns for each $l$ in Section 6 by using $(1,j)$ at $h=1$ and $(1,2)$ at $h=2$. For each $l$ the resulting $k$ by $k$ matrix has inverse with polynomially bounded entries, since the second entries of $p_1,p_2$ differ by $1/d$ and the factors $1+d{\bf1}_{h=l}$ are nonzero. The remaining coefficient rows are coordinate rows. Thus both full inverse matrices have entries bounded by a power of $d$. Each entry of positive off-diagonal degree $s$ has sum of absolute coefficients at that degree at most $d^{O_k(s)}$, by expansion of at most $d+1$ letters and, if present, one derivative. Multiply by the constant inverse, then expand the determinant of the identity plus the positive-degree part. In total degree $s$ at most $s$ nonconstant entries occur. Choosing their positions in matrices of polynomial size and distributing their degrees costs $d^{O_k(s)}$. This proves the first estimate.

For the second estimate each clearing factor is a product or determinant of bounded size in the entries
$$
                         u_i(z_h^d)=\sum_l p_{li} Z_{lh}^d .
$$
The nonzero initial values of the determinants are bounded below in absolute value by $d^{-O_k(1)}$ by the Vandermonde formula and the two-row choices of Section 5. Select $j_h$ of the $e_h$ occurrences in column $h$ to use off-diagonal entries. An untouched normalized factor gives one, and each touched factor costs at most a power of $d$ per selected occurrence. This proves the second estimate.

Choose
$$
          L=K\big(\lceil M/d\rceil+d^K\big),\qquad
          m_h=(d-1)L+b_h+d e_h                                    \tag{L10}
$$
with $K$ a sufficiently large fixed integer depending on $k$. The column degrees of $\Phi$ are $m_h$. Use the Hermitian tensor metrics, so that a monomial of multi-index $\alpha$ and degree $m$ has squared dual norm $\binom m\alpha^{-1}$ in the polynomial evaluated on $z^{\otimes m}$. We claim that as a functional on the product of column symmetric powers,
$$
                 \left\|\Phi-\prod_h Z_{hh}^{m_h}\right\|=o(1)       \tag{L11}
$$
as $d$ grows, uniformly in $M$.

Indeed in column $h$ write $s=a_h+d j_h$. The norm factor for the resulting monomial is at most
$$
       \binom{m_h}s^{-1/2}
       \ \le\ (s/m_h)^{s/2}
       \ \le\ (2a_h/m_h)^{a_h/2}(2d j_h/m_h)^{d j_h/2}.
$$
Use the entropy bound for two summands in the last step and take zero powers as one. By (L9) and (L10) one can ensure
$$
  d^{c_0}(2 b_h/m_h)^{1/2}\le d^{-4},\qquad m_h\ge8d e_h .
$$
For $1\le j\le e_h$ we then have
$$
 d^{c_0}\frac{\mathrm e e_h}{j}(2dj/m_h)^{d/2}
             \le d^{c_0}\mathrm e\,4^{-d/2}\le d^{-4}.
$$
Using the coefficient estimates, the triangle inequality and $\binom{e_h}j\le(\mathrm e e_h/j)^j$ bounds the norm of all other terms by $(1-d^{-4})^{-2d}-1$. This proves (L11).

## 9. Projection with controlled output

We explain how (L11) bounds the spread of independent solutions. Polarize the variable frame separately in its columns and polarize the repeated input $P$. The two input spaces here are the tensor product of the column symmetric powers and the symmetric power of order $n_0$ of the extra-letter forms. Use first the block spaces for the columns and the $g$ extra letters for $P$. The resulting map is the restriction of the core-equivariant map described in Section 7, with all its other inputs held fixed.

For a block of size $s$ use the quadratic Casimir for the traceless action and the trace metric. For a type $\gamma$ its eigenvalue is
$$
    \sum_i(\gamma_i-\bar\gamma)^2+\sum_{i<j}(\gamma_i-\gamma_j)
               \ \ge\ (\gamma_1-\gamma_s)^2/2 .                     \tag{L12}
$$
On the unit vector $z_*=\bigotimes_h x_h^{m_h}$ the expectation of the sum of the ten block Casimirs is
$$
             \sum_{\text{blocks}}\left(
                  \sum_{h\text{ in block}}(m_h-\bar m_{\rm block})^2+
                        (s-1)\sum_{h\text{ in block}}m_h\right).
$$
The diagonal generators give the centered squares. Each off-diagonal matrix unit $E_{ih}$ within a block has squared action norm $m_h$, by the symmetric tensor metric. This proves the formula. By (L9) and (L10) it is at most $C_1(M+d^{C_0})^2$ for fixed constants. In detail the centered norm is $O_k(d^3)$ since the common $(d-1)L$ cancels, and the second sum is $O_k(d^2M+d^{K+3})$. We may take $C_0=K+4$ after increasing $K$ as necessary.

In each block keep the types of spread at most $C_2(M+d^{C_0})$. For sufficiently large $C_2$, the common orthogonal projection $\Pi$ has $\|\Pi z_*\|^2\ge3/4$ by (L12). The monomial functional in (L11) is the dual of $z_*$. Hence
$$
                           \Phi(\Pi z_*)\ne0 ,
$$
since it differs from $\|\Pi z_*\|^2$ by $o(1)$. This notation means the polarized functional. The mean part in every block is $O_k(M+d^{C_0})$ by (L10), so the retained block types have largest part of that same order.

For the second input take the unit vector in the direction $P_*^{\otimes n_0}$. On a single normalized monomial $P_*$ the traceless diagonal action in the extra letters is zero. Each off-diagonal matrix unit has squared norm two and has image orthogonal to the original monomial. Thus the Casimir expectation for the repeated vector is $2g(g-1)n_0$ by orthogonality across tensor positions. The projection to extra-letter types of spread at most $C_2(M+d^{C_0})$ is again nonzero on this vector. The functional of $P$ in (L8), namely $([P_*]P)^{n_0}$, is a nonzero multiple of its dual. Its value on the projection stays nonzero. The mean part here is $n_0\le M$.

These bounds on the smaller groups give the required bounds on full core types. Under restriction to block general linear groups, if the tuple of types $\mu^{(i)}$ occurs in type $\lambda$, then
$$
                           \lambda_1\le\sum_i\mu^{(i)}_1 .
$$
Indeed the same multiplicity occurs in the tensor product of the corresponding Schur representations by the Littlewood–Richardson rule, and the first weight entry there has this upper bound. Apply this to the frame input with ten blocks. For the second input apply it to the old and extra letters, with zero old degree. Thus both projected inputs lie entirely in full core types of largest part $O_{r,k}(M+d^{C_0})$. The remaining input letters are the original core tensors including the auxiliary factor, of total degree at most $M$, and the separate last letters of (L7), of total degree $dL=O_k(M+d^{C_0})$. Determinant factors leave spread unchanged. The spread bound on the full tensor product follows by adding weight bounds, and passes to its equivariant image.

Finally (L8) is an equality on outputs for **all** the restricted inputs, hence also on their separately polarized tensor spaces. The two projections change the common scalar to another nonzero number. The coefficient minor argument of Section 6 therefore still gives $N_0$ independent vectors over the field of $R$. Their span under the core and first-row groups retains the same core spread bound since the actions commute. This proves the lifting lemma. $\square$
