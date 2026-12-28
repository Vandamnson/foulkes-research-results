# Detecting generators by determinants on the binary line

This note supplies a lower bound in the one degree where a connecting map can affect the calculation in [the comparison](Proof.md). We construct classes *modulo* the multilinear binary coefficients. Linear independence before taking this quotient would be insufficient.

## 1. The bound

Use $v=r-1$, $\nu=(3^v)$, $n=r+J$. Use the occupied module $P_{n,c}$ in the main proof, and put
$$
           T_r=P_{n,r}/U_n P_{n,r-1},\qquad
           a_0=J^2-2r+2.
$$
The subscript on $T$ records the binary degree. Write $G(i,j)=\operatorname{Sym}^j U_i$ for the binary character, $U_i=\operatorname{Sym}^i\mathbb C^2$.

**Proposition.** Suppose $J\ge4$, $r>J$ and $1\le a_0\le J+3$. Then
$$
                        T_r\succeq [a_0]G(J,r-J).                             \tag{1}
$$
For $J\ge9$ we first prove a more structural statement. Use the following parameters.

| $J$ | $q$ | $m_1$ | $m_2$ | $k$ | $e$ |
|---|---|---|---|---|---|
| $2q-1$ | $(J+1)/2$ | $3q$ | $0$ | $r-q-1$ | $3q-4$ |
| $2q$ | $J/2$ | $3q$ | $3$ | $r-q-3$ | $3(J+1)$ |

Here $k\ge0$, $m_1+m_2+k=n$, $m_1+2m_2+3k=3v$ and $q\ge5$. Our construction gives
$$
                         T_r\succeq U_{e'}\,G(J+2,k).                            \tag{2}
$$

Here $e'=e$ for odd $J$, and for even $J$ we have some $e'\equiv e\bmod 2$ with $e\le e'\le e+12(q-2)$.

## 2. The quotient at fixed site degrees

Use labeled sites first. For a list $d=(d_i)_{i=1}^n$ of ones, twos and threes consider binary sections of degrees $c-d_i$ at the sites. Write $Q_d$ for these sections at $c=r$ modulo products of symmetric multilinear binary coefficients with the sections at $r-1$. The coefficients form $U_n$ by restriction to the diagonal.

We need two lists, specified by their counts of ones, twos and threes.
$$
             d:(m_1,m_2,k),\qquad f:(m_1-6,m_2+6,k).
$$
For either list the quotient has a natural description. Use multihomogeneous polynomials of degree $J+d_i-1$ in the binary variables at site $i$, each regarded by polarization as linear functions on forms of degree $J+d_i-1$. Take the kernel of simultaneous restriction to forms with a common linear factor. Also tensor by the sign of the permutation of the sites. This gives $Q_d$, and likewise with $f$ in place of $d$.

Here is a proof including the vanishing needed for this description. On the product of $n$ projective lines use the base-point-free Koszul complex of the symmetric multilinears, with the term of exterior index $l$ twisted by $(r-d_i-l)_i$ in column $-l$. Its total cohomology is zero. The two rows of section and top cohomology give the identification
$$
 Q_d=\ker\left(
  \bigwedge^{n+1}U_n\ H^n((r-d_i-n-1)_i)
     \longrightarrow \bigwedge^n U_n\ H^n((r-d_i-n)_i)\right) .
$$
In this display we write $H^j$ of a degree list for cohomology of the corresponding line bundle. With all $d_i$ between one and three the only possible intermediate row requires $r-l=1$, no twos, and has height $k$ from the threes. Its total degree is $k-r+1=-q$ for the list with no twos. Thus it can neither interfere with the displayed kernel in degree $-1$ nor reach column zero in total degree zero. The displayed isomorphism is the transgression of length $n+1$. The same calculation works for $f$.

**Dual convention.** The displayed map on top cohomology, dualized, multiplies by multilinears. Equivalently, using binary self-duality, the *kernel on top cohomology itself* consists of tensors annihilated by every simultaneous contraction by a pure linear form. By polarization this is the vanishing on tuples of forms with a common factor stated above. We use this model for $Q_d$, taking account of the permutation sign in top cohomology. Maps induced by multiplication at a site act in it by contraction at that site. Their transposes act by multiplication. All binary representations occurring here are self-dual, but the direction of these maps matters.

## 3. Transverse slots and the six contractions

Here we relate the ambient quotients to the actual occupied module. Take an auxiliary three-dimensional color space with exterior symbols $t_{ik}$, one for site $i$ and color $k=1,2,3$. At a site of degree $d_i$ take exactly $d_i$ distinct colors in exterior order. Allow the binary coefficients considered in Section 2 and take site invariants, permuting the exterior symbols with their usual signs.

For a transverse matrix $Z$ on $v$ rows replace $t_{ik}$ by $\sum_{j=1}^v Z_{ji}\theta_{jk}$, using exterior symbols on the rows. Take the coefficient of the product of all $3v$ symbols. This identifies the color determinant type $\det^v$ with the space of transverse determinant polynomials of degree three in the rows, before binary coefficients are included. Indeed the exterior Cauchy decomposition on site space times color space has just the summand of site type $(3^v)$ at that color type. The stated map is nonzero by using the same $v$ sites in each color. On the target, ordinary Cauchy gives that same site type with multiplicity one on taking determinant type in the rows. The identification respects separate site degrees, by the site torus, and annihilates other color types. Thus this describes also the ambient space with pattern $d$ and its quotient by the symmetric multilinears. We refer to the sum over all permutations of a pattern when taking site invariants.

Start instead with $3(v+2)$ exterior symbols and include the two binary rows in the substitution. This gives products of three full determinants times arbitrary binary factors, hence shear invariants of the desired transverse type. Symmetrize the sites, retain occupied terms and project further to pattern $d$. Before taking the transverse coefficient this map removes one symbol of each color for each of the two binary rows, multiplying by the corresponding binary entry. This follows by expanding in the six additional row symbols. We can first use arbitrary input colors provided that we project the resulting color tensors onto the required determinant summand. In fact the output map to the transverse polynomials annihilates all other types. Equivalently, since the degrees in color are fixed, take invariants of the special linear group in color by averaging over its compact form. This projection commutes with the binary action.

Use pattern $f$ for the input. To reach $d$, all six removals must be from different double sites, one at each. No triple is changed, since the number of triples stays fixed, and no single can disappear. As the maps commute with symmetric multilinears, they give a map on the Section 2 quotients, factoring through $T_r$ by the construction with full determinants. It therefore suffices to bound its rank in each binary type. Naturality of the Koszul transgression identifies this map with the six contractions on top cohomology. In particular it is enough to find inputs in the *kernel* described there.

Write the model on top cohomology as polynomials in the following forms. The meaning of a linear function on one of these forms is the dual of the corresponding binary section space, by line duality.
$$
 \begin{array}{c|c|c}
   \text{colors at one site}&\text{variables}&\text{degree of form}\\ \hline
   i&A_i&J\\
   \text{two colors, missing }k&B_k&J+1\\
   \text{all three}&F&J+2
 \end{array}
$$
Use cyclic order for the pair missing $k$. The coordinates of $A_i,F$ commute and those of $B_k$ anticommute. Indeed interchanging two sites of degrees $p,p'$ gives the exterior sign $(-1)^{pp'}$ and the top cohomology sign $-1$. Multiplying a tensor by $(-1)^{\sum_i (i-1)d_i}$ converts this to the sign of interchanging degrees $p+1,p'+1$ modulo two. The same convention converts the sign of deleting a symbol at position $i$ from the preceding site degrees to that from their shifted degrees. Thus invariant tensors are symmetric in the commuting slots and alternating in the others. We can use symmetrized tensors or the corresponding products by the averaging isomorphism.

With binary letters $X,Y$ introduce six anticommuting parameters $\eta_{i,\alpha}$, $i=1,2,3$, $\alpha=X,Y$. Up to a common sign and nonzero normalization, on the indicated components the map is extraction of their full product after substitution
$$
 B_k\ \longmapsto\ B_k+
       \sum_{i,j,\alpha}\epsilon_{ijk}\eta_{i,\alpha}\alpha A_j .             \tag{3}
$$
Here $\epsilon_{123}=1$ and $\epsilon$ alternates. In fact removal of color $i$ from a pair leaving $j$ gives this sign. Multiplication by a binary letter on the line cohomology is precomposition of a linear function on binary forms by multiplication by that letter. Expanding in distinct positions gives (3), with the alternating signs just computed. A factor in $F$ is always left unchanged. The six-parameter extraction is equivariant under the special linear group of colors since its top exterior action has determinant one. Below we keep the color projection on the output.

## 4. A determinant vanishing on forms with a common factor

Let the relevant target of ordinary binary multiplication be $U_{3q-1}$. Set $W=U_{q-1}$ at even $J$. At odd $J$ let $W$ be the kernel in $U_q$ of a nonzero linear combination of evaluations at two distinct points. We allow any combination, including a single evaluation. In either case $\dim W=q$. Take a quotient $R:W\to\mathbb C^2$, with kernel $W_0$. We choose three forms $w_1,w_2,w_3$ of degree $3q-J-2$ such that $U_1 w_k\subset W$ and
$$
     M_k=\big(R(Xw_k),R(Yw_k)\big),\qquad
                  M_1=I,\quad M_2=E_{12},\quad M_3=E_{21}.                    \tag{4}
$$
For even $J$ take monomials in $X,Y$ of degree $q-2$ with respective $Y$-exponents $1,0,2$ and use coefficients of exponents one and two for $R$. For odd $J$ let $g$ be the product of the two linear forms vanishing at the specified points. Inside $g U_{q-2}\subset W$, use these same coefficient functions after division by $g$, extending them to $W$. Take $g$ times the three monomials in degree $q-3$ with the same exponents. This uses $q\ge5$.

Form a determinant with $3q$ columns in $U_{3q-1}$ as follows.

* For each $i$ take $A_i W_0$, meaning one column per vector of a fixed basis.
* For each $k$ take two columns $B_k w_k$, with the entries of each such column odd.

Expand the ordinary alternating sum with entries multiplied in column order. Repetition of an odd column gives alternating slots in its coefficients. With all input forms divisible by one linear form the columns land in its multiples, of dimension $3q-1$, so the determinant vanishes. This also holds after polarization in the individual slots, by supplying the same common factor before polarization. For odd $J$ multiply by any degree-$k$ polynomial in $F$, now using $k$ from the table. For even $J$ also multiply by
$$
                       B_1(p) B_2(p) B_3(p)
$$
at a common point $p$. These products have exactly the degrees of the input pattern $f$ and belong to the kernel of Section 2.

### The term after the six substitutions

Consider first just the determinant and take all six parameters in (3). On expanding, the result is a nonzero constant times
$$
                \Psi_W(A)=\det(A_1 W,\ A_2 W,\ A_3 W).                       \tag{5}
$$
Here and below the scalar depends on the bases. To see this introduce commuting indeterminates $z_k$. Replace the two identical columns for each $k$ by taking the coefficient of $z_1^2z_2^2z_3^2$ in six copies of the sum of those columns weighted by $z_k$. Interchanging two odd columns leaves the determinant unchanged, so the multinomial factor is nonzero. After (3) with $B=0$, taking the product of the six $\eta$'s gives, up to a factor $6!$ and sign, the determinant of the six coefficient columns of this sum. In the quotient by $A_i W_0$ in each abstract copy of $W$, their matrix has blocks
$$
                  \left(\sum_k\epsilon_{ijk} z_k M_k\right)_{j,i=1}^3 .
$$
This computation takes place before applying $(u_1,u_2,u_3)\mapsto\sum A_i u_i$ and hence holds even if (5) vanishes. The block determinant is a nonzero constant times $z_1^2 z_2^2 z_3^2$. Indeed a nonzero permutation term uses two entries in each block row and column, with diagonal blocks zero, hence two of each color. At all $z_k=1$ eliminate using $I$. The remaining two by two block is up to sign the commutator of $E_{12}$ and $E_{21}$, which is invertible. This proves the assertion.

### Even $J$

There is a possible interaction with the three extra evaluations. To prove nonvanishing at a specified weight, take $p=(1,0)$ and $A_1,A_2,A_3$ the monomials of degree $2q$ with respective $Y$-exponents $q,2q,0$. Then (5) is nonzero as the columns are all the monomials. Set $B_k=\theta_k X^{2q+1}$ with independent odd variables $\theta_k$. After (3) extract the coefficient of all six parameters and the three $\theta$'s. We can make a triangular change of odd variables by taking the three substituted evaluations as the new $\theta$'s. This preserves the top coefficient. The three extra factors now use every $\theta$, so the substitutions inside the determinant use only the $\eta$'s, with $\alpha A_j$ replaced by
$$
                     \alpha A_j-(\alpha A_j)(p)X^{2q+1}.
$$
This just sets the $X$ column in every block of block row $j=3$ to zero. The block determinant is still nonzero. At $z_1=z_2=z_3=1$ its kernel equations in pairs $u_i=(u_i^X,u_i^Y)$ are
$$
 M_2u_3-M_3u_2=0,\qquad M_3u_1-u_3=0,\qquad
                    (0,u_2^Y)-(u_1^Y,0)=0 .
$$
These force first $u_1^Y=u_2^Y=0$ and then all the other coordinates to vanish. The same block count proves nonvanishing of the required coefficient.

We must also check **projection to the color determinant type**. We do this at the very same specialization. Let $C=\mathbb C^3$ be the color space, $H=W/W_0\simeq\mathbb C^2$ and let $P$ be projection onto the third coordinate in $C$. In the block calculation before setting the $X$ columns to zero, write $T_X,T_Y:C\to C\otimes H$ for the two groups of three columns, retaining the commuting variables $z_k$. Setting the columns in block row three to zero for $X$ is exactly replacing $T_X$ by $((1-P)\otimes 1)T_X$.

Now change colors by a matrix in $\mathrm{SU}(3)$ and repeat the evaluation. The three specialized $B_k=\theta_k X^{2q+1}$ transform by a change of the three odd scalars of determinant one. After their triangular change using the extra evaluations, the modification to $X A_j$ subtracts its component on $X A_3^{\rm old}$, since only $A_3^{\rm old}$ has nonzero value at $p$. The $Y$ columns have no modification. Explicitly identify $C\otimes W$ with the target by the three original monomials $A_i^{\rm old}$. If $g$ is the matrix taking the old coordinate columns to the new ones, the three maps on the color factor in the fixed columns, the $X$ columns and the $Y$ columns are $g,(1-P)g,g$. Pull $g$ out of all columns, with determinant factor $(\det g)^q=1$. The only change is therefore $P\mapsto g^{-1}Pg$. As colors vary with Haar measure, $g$ is Haar distributed as well, regardless of the use of the transpose or dual convention.

In the determinant, averaging now acts only on $\bigwedge^3 T_X$, by the average of
$$
                \bigwedge^3\big((1-g^{-1}Pg)\otimes 1_H\big).
$$
The exterior Cauchy decomposition of the range has two terms
$$
      \bigwedge^3 C\otimes\operatorname{Sym}^3 H,\qquad
      \mathbf S_{(2,1)} C\otimes\mathbf S_{(2,1)} H .
$$
The first term of $\bigwedge^3 T_X$ vanishes identically. Indeed contracting $H$ by any one functional in all three positions gives the determinant of a three by three skew-symmetric matrix, by the block formula. Pure cubes span the required dual space. On the second term the averaging operator is $1/4$ times the identity. It is scalar on the color factor by irreducibility, and its scalar is the ratio of the trace of a rank-two projection in this Schur functor to its dimension, namely $2/8$. Consequently the projected coefficient at our specialization is one quarter of the **unmodified** determinant coefficient, still nonzero. Taking the coefficient of $z_1^2z_2^2z_3^2$ commutes with this averaging.

The determinant by itself has torus weight zero as an element of the polynomial space in the $A,B$ variables. Indeed the fixed column multipliers have total degree $3(q-2)(q-1)+6(q-2)$ and total $Y$-exponent $3(q(q-1)/2-3)+6$, half that degree. The target determinant has weight zero. Thus after including the three evaluations and extracting the parameters the resulting vector has weight of absolute value $e$. The span under the binary group consequently contains some $U_{e'}$ with $e'\ge e$ of the same parity. To bound $e'$ from above, the binary span of the determinant is an image of the tensor product of three copies of $\bigwedge^{q-2}U_{q-1}$ and six copies of $U_{q-2}$, by varying the fixed column multipliers. Its largest possible weight is $3\cdot2(q-2)+6(q-2)$. The evaluations contribute at most $e$, and (3) with full extraction is equivariant. This proves the claimed interval.

### Odd $J$

Choose once and for all an invariant volume form on $U_q$. Under $\bigwedge^q U_q\simeq U_q^*$ the determinant (5) is cubic in the functional $\ell$ cutting out $W$. Indeed use the alternating product of a basis of $W$ for each of the three groups of columns. Denote the resulting equivariant linear map from $\operatorname{Sym}^3 U_q^*$ to polynomials in the $A$'s by $\Psi$. It vanishes on $(\mathrm{ev}_p)^3$ since every column then vanishes at $p$. In the expansion of
$$
           \Psi\big((\mathrm{ev}_p+t\,\mathrm{ev}_u)^3\big)
$$
take the coefficient of $t$ and then of order two as $u$ tends to $p$ in an affine coordinate. For $p$ the highest evaluation line, this is a highest vector of weight $3q-4$ if nonzero. The weight $3q-2$ vector obtained by raising is killed, since differentiating $\Psi((\mathrm{ev}_p)^3)=0$ once gives zero. These coefficients belong to the image of the construction by interpolation, since every combination of evaluations at distinct points was allowed.

To check nonvanishing set the $A_i$ equal to powers of three pairwise independent linear forms of degree one, with exponent $2q-1$. The map
$$
               U_q^3\longrightarrow U_{3q-1},\qquad
                         (h_i)\longmapsto \sum_i A_i h_i
$$
is onto, with kernel $D$ of dimension three. Indeed the dual annihilator consists of binary forms vanishing to order at least $q+1$ at the three corresponding points, impossible by degree. This jet description follows by differentiating pure powers up to order $q$. The same argument with $q-1$ in the source and $3q-2$ in the target gives a one-dimensional kernel, spanned by a tuple $H$.

By complementary minors, (5) is proportional by a fixed nonzero scalar to $\det(D\to\mathbb C^3)$ given by applying $\ell$ to all three components. This follows also by adjoining the three functionals to the surjection and expanding the resulting square determinant in a basis starting with $D$. At $\mathrm{ev}_p$ the kernel is the line spanned by $L_p H$, where $L_p$ is a nonzero linear form vanishing at $p$. Its image is the plane annihilated by $A(p)$. Hence the first variation in the direction $\mathrm{ev}_u$ is a nonzero multiple, independent of $u$, of
$$
                          L_p(u)\,A(p)\cdot H(u).
$$
The coefficient of order two is nonzero for general $p$. Otherwise $A\cdot H'=0$, so also $A'\cdot H=0$ by differentiating the relation. Then $H$ would be proportional over the rational function field to $A\times A'$. For the three powers the primitive homogeneous tuple for this cross product consists of nonzero constants times pairwise products of the underlying linear forms to exponent $2q-2$. Its entries have no common factor and have degree $4q-4>q-1$. This is impossible. Moving the general point to the highest evaluation line proves the assertion. In this odd case color projection fixes the result because (5) transforms by the $q$-th power of the color determinant, and each $F$ contributes one more power.

Finally multiplication by the arbitrary degree-$k$ polynomials in the untouched $F$ variables is injective on the tensor product of these two spaces, since the variables are disjoint. This proves (2).

## 5. The binary inequality

Put $t=r-J$. We prove
$$
                U_{e'}G(J+2,k)\succeq U_{a_0-1}G(J,t).                       \tag{6}
$$
For $9\le J<40$ this is checked in [lift.py](lift.py) for the entire interval of possible $e'$ at each admissible $a_0$. It constructs the first half of each Gaussian by multiplying the factors $(1-z^{p+i})/(1-z^i)$ in a new variable $z$ and uses weight subtraction for the string product. For outputs of order $v$ at least the upper bound for $e'$, increasing $e'$ by two only widens the Clebsch–Gordan interval $[v-e',v+e']$, so the first test suffices there. See [the counts](lift.txt).

Let $J\ge40$. There is a shift $\delta\le4$ such that every multiplicity at $u$ in $G(J,t)$ is at most that at $u+\delta$ in $G(J+2,k)$. Indeed, realized as degree $J$ in $\operatorname{Sym}(U_t)$, multiply highest vectors by a fixed highest vector of order $2(t\bmod2)$ in $G(2,t)$. Then use reciprocity to multiply in $\operatorname{Sym}(U_{J+2})$ by a highest vector of order at most two in $G(J+2,k-t)$. All these multiplications are injective. For the last assertion both indices are at least five, since $k-t$ is $q-2$ or $q-3$. For indices in $\{5,6,7,8\}$ the least orders by weight subtraction are
$$
                 \begin{pmatrix}
                    1&2&1&0\\
                    2&0&2&0\\
                    1&2&1&0\\
                    0&0&0&0
                 \end{pmatrix}.
$$
Increase either index by multiples of four using the invariant in $G(4,j)$ for every $j\ge2$. In fact $G(4,2)$ and $G(4,3)$ have an invariant by weight subtraction, and $2,3$ generate all integers at least two.

Set $b_0=a_0-1$. We have $e'\ge b_0+\delta$, and $e'-b_0-\delta$ is even by the central character in (6), also immediate from the table. If $v\ge e'$, map each input order $u$ in the interval $[v-b_0,v+b_0]$ to $u+\delta$. This gives the required multiplicity bound. If $v<e'$, first increase each input $u$ by $e'-b_0-\delta$, then apply the shift. The resulting order $u+e'-b_0$ lies in $[e'-v,e'+v]$ for every $|v-b_0|\le u\le v+b_0$. The first increase is allowed because the multiplicities of $G(J,t)$ are nondecreasing in steps of two through $2e'$. Indeed
$$
          2e'\le18J-42\le t-3,\qquad
               t\ge (J^2-3J-1)/2
$$
for $J\ge40$. Apply [the long-string estimate (8)](../long-strings/Proof.md#2-grouping-the-short-constituents) with $L$ the greatest odd integer at most $t-1$. This proves (6).

## 6. The finite generator calculation

For $3\le J\le8$ the [direct computation](cutoff.py) uses the following facts proved in [the main note](Proof.md). At $n=r+J$ and $J<r$ one has
$$
       P_{n,c}=\sum_{j=0}^{J-1}(-1)^j \bigwedge^j U_c\, K_{n-j,c}
       \quad(c\ge 3),\qquad
       T_r=\sum_{i=0}^{r-3}(-1)^i\bigwedge^i U_n\,P_{n,r-i}.                 \tag{7}
$$
The first equality requires care. The occupied **quotient of shear invariants** is obtained by pure binary division. The outer Koszul complex on the invariants has no negative cohomology for $J<r$, so the quotient identifies with its occupied image and the alternating sum is exact. The second equality follows by absence of higher inner Koszul homology in degree $r$. Lower twists $c\le2$ have $K_{l,c}=0$. For $c=2$ use the fact that a polynomial on symmetric matrices of highest weight has even row lengths, whereas $\nu$ contains a three. Indeed triangular elimination on the dense open set of nonzero leading principal minors makes the restriction of a highest polynomial to diagonal matrices injective, and the torus on the diagonal entries has only even weights. At $c=0,1$ there is at most one row.

Here are details for reproducing the characters $K_{l,c}$. In the [complementary-minor model](../one-short/Proof.md#4-the-first-two-site-counts) their dual shape is $(3^{j-1})$ for $l=r+j$. Thus take alternating sites with binary degree minus dual degree $c-3$. The two incidence rows contribute two vertical-strip removals from the dual shape, of sizes $i_1,i_2$, with sign $(-1)^{i_1+i_2}$ and second binary exponent shifted by $i_2$. In the remaining type $\xi$, transpose by the symmetric-function involution in the dual alphabet, so that three variables suffice. For the unrestricted alternating sites the generating series, after this involution, has logarithm
$$
  \sum_{S\subseteq\{1,2,3\}}\ \sum_{h\ge1}
           \frac{(-1)^{(|S|+1)(h-1)}}h\,
           T^h \Big(\prod_{i\in S} y_i\Big)^h
                              \sum_{d=0}^{c-3+|S|} z^{dh}.
$$
Here $T$ counts sites and $z$ counts the second binary exponent. Indeed the exterior series gives the sign $(-1)^{h-1}$. The involution at power sums of indices multiplied by $h$ transforms the complete function at degree $m$ into the elementary function with additional sign $(-1)^{m(h-1)}$. This follows from the power-sum signs $(-1)^{k-1}$. The empty set gives $\bigwedge^l U_{c-3}$ at dual degree zero with the second exponent starting at $\binom l2$. Logarithmic differentiation in total dual degree gives the recursion in the program, and multiplying by the three-variable alternant extracts $\xi^{\mathsf t}$. We may suppress a coefficient if $l>c-2+|\xi|$ because at most $c-2$ sites have degree zero, or if $|\xi|>3l$ by the involuted series.

The code evaluates the binary coefficient polynomials at $z=2^{384}$ with exact integer operations. Decoding is needed only for $K$. Its nonnegative coefficients are bounded by $(8(c+1))^l 2^{2(j-1)}$, below the base in every test. Indeed the involuted series has eight choices of $S$ with at most $c+1$ binary letters per choice, using exterior or symmetric powers. Tensor words bound the sum of dimensions, and each vertical strip has at most $2^{j-1}$ choices. A Schur multiplicity is bounded by the corresponding weight dimension. The program checks the base bound, symmetry and nonnegative multiplicities.

The [results](cutoff.txt) give (1) throughout $4\le J\le8$ and also for $J=3,r=5$. At $J=3,r=4$ the generator is $U_5+U_1$ and the right side of (1) is $U_5+U_3+U_1$. That pair is treated separately in the main proof. This completes the proposition.
