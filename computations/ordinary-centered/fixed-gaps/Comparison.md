# Fixed gaps and concentrated deviations in the Foulkes comparison

Research draft of 20 December 2026. Independent mathematical review is pending.

## 1. A comparison with growing tails

For a partition $\lambda$ of $ab$, write
$$
      S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
We work over $\mathbb C$. Take $b=a+q$ with $q\ge1$, assume $\ell(\lambda)\le a$ and pad to $b$ rows. At an even reference width $c=a+D>0$ form the two partitions
$$
  \gamma=(c-\lambda_b,\ldots,c-\lambda_1)_+,\qquad
  \theta=(\lambda_1-c,\ldots,\lambda_b-c)_+ .
$$
Here the subscript keeps only positive parts. The first $q$ deficits are $c$. Put $v=|\theta|$. We have
$$
                       |\gamma|=Db+v.                              \tag{1}
$$
Separate initial segments of lengths $L\ge q$ and $R\ge1$ in the two partitions. We write
$$
   \gamma=(\Gamma,\beta),\qquad \theta=(\Theta,\tau),\qquad
   u=|\beta|+|\tau|,\qquad f=L+R-1 .
$$

**Theorem 1.** Fix $q,L,R$, any integer $D$, and $\delta>0$. There are constants $\varepsilon,\kappa>0$ and $v_0$ depending only on these data such that
$$
  \Gamma_L,\Theta_R\ge\delta v,\qquad u\le\varepsilon v,\qquad v\ge v_0
  \quad\Longrightarrow\quad
  \boxed{\,T\ge\exp\big(\kappa v^{f/(f+1)}\big)\,S\,}.                \tag{2}
$$
There is no further bound on the lengths of the two tails. In particular they can be proportional to $v$. The sign of $D$ is free. Both parities of $a$ occur by choosing $D$ of the appropriate parity. The constants here are existential.

**Corollary 2.** Fix $q$ and let $D$ range in a bounded set with $a+D$ even. Suppose $v\to\infty$ and all but $o(v)$ of the absolute deviations from $c$ lie in a bounded number of rows. Then $T\ge S$ eventually, strictly whenever $S>0$.

Indeed, pass along any putative failures to fixed $D$ and fixed lengths of initial segments accounting for these deviations, including the padding. Pass again so that all their entries divided by $v$ converge in $[0,\infty]$. Keep just those with positive limits. At least one excess remains. All the padding remains too, since for the original length $L$,
$$
               v\le Lc+o(v)+|D|b,\qquad b=c+q-D .
$$
The discarded entries cost $o(v)$. Apply (2) with a positive lower bound on the retained ratios.

The [preceding paper](../commuting-raises/Comparison.md) proves an explicit estimate for $D=2$, $L=3$, $R=1$, together with a statement on increments. Here the main issue is how to prescribe all the large rows simultaneously, including exact ties. We use a rational change of coordinates on a fixed finite set of letters, then convert a whole product of coordinates to a highest vector. Doing this for one bracket at a time would impose separate congruences on the brackets. Only their sum is prescribed by (1).

Section 10 gives a family with arbitrarily many fixed missing rows. Sections 11 through 14 give separate finite constructions. We study ordinary multiplicities. The unrestricted conjecture remains open in this work.

## 2. Brackets and the source bound

For two ordered alphabets $Y,X$ and integer $e$, take the polynomial algebra with one variable
$$
    B_{\mu,\nu}=[Y^\mu X^\nu],\qquad |\mu|=j+e,\quad |\nu|=j .      \tag{3}
$$
for every allowed monomial, so $j\ge\max(0,-e)$. Use linearity inside brackets. Letter substitutions and contractions $\partial_{Y_i}\partial_{X_j}$ act on one bracket at a time and extend by the product rule. A harmonic polynomial lies in the joint kernel of the contractions. A highest polynomial is a weight vector killed by the operations replacing one letter by an earlier one in the same alphabet.

Use the [mixed identity](../mixed-center/Mixed.md) and its [harmonic realization](../harmonic-products/Algebra.md#1-harmonic-realization). The highest harmonic dimensions to be compared have the following parameters, with $d=D-q$.
$$
\begin{array}{c|c|c|c|c}
 &\text{bracket count}& e& Y\text{ type}& X\text{ type}\\ \hline
 T&b&D&(\Gamma,\beta)&(\Theta,\tau)\\
 S&a&d&(\Gamma_{q+1},\ldots,\Gamma_L,\beta)&(\Theta,\tau)
\end{array}                                                       \tag{4}
$$
In fact, twist the site representation by the inverse determinant power $c$ and dualize to read deficits first. Its balanced weight is $e$ at each site and the permutation type is trivial since $c$ is even. For $e<0$ one can interchange the alphabets in the mixed identity. The two lengths together are at most the number of sites on each line. In passing to the source we delete precisely the $q$ extra zeros. If $\ell(\lambda)>a$, the ordinary source vanishes by the site description.

Write $Y=U\oplus W$, $X=V\oplus Z$, identifying alphabets with their spans. The first blocks, called the core, have dimensions $L,R$ on the target and $H=L-q,R$ on the source. The last blocks have dimensions $\ell(\beta),\ell(\tau)$ throughout. Empty blocks cause no difficulty.

A bracket using $p$ letters of $W$ and $r$ of $Z$ is called colored if $p+r>0$. For fixed $j,p,r$ and fixed monomials on the two core blocks it contributes a copy of
$$
                    \operatorname{Sym}^p W\otimes\operatorname{Sym}^r Z .
$$
Call these data a label for the copy. A profile specifies the multiplicities of colored labels in a product. Let $M$ be the sum, over all source profiles of total $X$ degree at most $v$, of the dimensions of their highest spaces of types $\beta,\tau$ on $W,Z$. Each space uses the indicated symmetric powers of the copies. There are at most $u$ colored factors in a contributing profile. No contraction or core condition enters $M$.

**Lemma 3.** Put $s=f-q\ge0$. Uniformly in the data,
$$
                  S\le M\,P\,\exp\big(o(v^{f/(f+1)})\big),           \tag{5}
$$
where $P=1$ for $d\le2$. For $d\ge3$ use
$$
    P=\prod_{i=1}^H(1+\Gamma_{q+i})^{h_i-h_{i-1}},\qquad
    h_i=\binom{i+d-1}{d},\qquad h_0=0 .                             \tag{6}
$$

**Proof.** At fixed $p,r$ the number of labels through degree $j$ is $O((j+1)^s)$. For $H>0$ the product of the two composition counts at a single degree $k$ is $O((k+1)^{H+R-2})$. For $H=0$ one needs $k=p-d$, leaving only the $R$-letter choice.

First count uncolored brackets of positive $X$ degree. For $H=0$ only one degree can occur and the number of products is polynomial in $1+v$. Otherwise $s\ge1$ and the logarithm of the number of products is bounded, for $0<t\le1$, by
$$
  tv+C\sum_{m\ge1}m^{-1}\sum_{j\ge1} j^{s-1}e^{-tmj}
        \ \le\ tv+C' t^{-s}.
$$
Use the product of the geometric series evaluated at $e^{-t}$ and the boundedness of $x^s\sum_{j\ge1} j^{s-1}e^{-xj}$ for $x>0$. Take $t=v^{-1/(s+1)}$ and use $s<f$.

Uncolored degree-zero brackets are absent for $d<0$ and the count of empty brackets is forced for $d=0$. For $d\ge3$ sort the ground monomials by the largest letter index $i$ they use. Each of the $h_i-h_{i-1}$ exponents is at most $\Gamma_{q+i}$, giving (6).

For $d=1,2$ the ground algebra on the first $H$ letters is multiplicity free. This is immediate in degree one. For quadratics the leading principal minors give the weights generated by twice the fundamental weights. Indeed triangular elimination on a symmetric matrix with nonvanishing leading minors diagonalizes it by the unipotent changes fixing those minors. A highest vector is determined there by its diagonal restriction, a single monomial up to scalar at a given weight.

Keep the highest condition on these $H$ letters in addition to the tail conditions. Fix the count of all nonground factors and let $B$ be their space after taking the two tail highest spaces, keeping all core weights. In $S_\rho U\otimes B$ the projection of a highest vector to the highest line of $S_\rho U$ tensored with $B$ is injective on the highest space. Otherwise the nonzero terms of least lowering height in the first factor would be killed there by every simple raising, forcing height zero. At required weight $\omega$ the image uses $B_{\omega-\rho}$. Summing over the distinct $\rho$ costs at most $\dim B$. The count fixes the ground degree, and summing over counts uses each nonground product once. This avoids any polynomial loss in $a$ when $a$ is arbitrarily large compared with $v$. The preceding scalar count and $M$ now give (5).

## 3. Rational tensors from the first degrees

Work on the target. Choose a fixed integer $K$ sufficiently large in terms of $L,R,D$. The core brackets through $X$ degree $K$ span a space $A$. Their values are the coordinates of a point $z\in A^*$. Let
$$
    G=(GL(U)\times GL(V))\ltimes C,\qquad
             C=\langle\partial_{U_i}\partial_{V_j}\rangle .
$$
The vector group acts by exponentials. We always use the dual action on points, so the action on coordinate functions is the original bracket action. Define
$$
   Z_D=\{(\zeta I_U,\zeta^{-1}I_V,0):\ \zeta\in\mathbb C^*,
                      \ \zeta^D=1\}.
$$
When $D=0$ the last condition is automatic.

**Lemma 4.** The stabilizer of a generic point, also over extension fields, is $Z_D$. For every finite dimensional rational $G$-module $E$ on which $Z_D$ acts trivially, the values of rational equivariant maps $A^*\dashrightarrow E$ span $E$ over $\mathbb C(z)$.

**Proof of the stabilizer statement.** Use independent indeterminates for the coordinates of $z$. An element $g$ fixing $z$ has
$$
                    \operatorname{rank}(g-I)\le L^2+R^2+LR .
$$
Indeed over the field of the matrix and translation parameters its fixed space bounds the transcendence degree of $z$ by that space's dimension, and the parameters contribute at most the displayed number. Ranks can be computed on the coordinate functions.

The diagonal blocks are the actions on $\operatorname{Sym}^{j+D}U\otimes\operatorname{Sym}^j V$. In the consecutive range where both degrees are positive, an identity block requires both matrices to be scalar. This follows by testing pure powers on all lines. For scalars $\alpha,\eta$ the value is $\alpha^D(\alpha\eta)^j$. Two consecutive identities force the element of the linear part into $Z_D$. Otherwise at least half the blocks, up to rounding, contribute rank. Block triangularity adds these lower bounds. If the linear part acts trivially and the translation is nonzero, every first adjacent block in this range has positive rank, by testing powers of a pair of letters with nonzero contraction coefficient. These ranks also add as a lower bound, by using the first nonzero block diagonal. Taking $K$ large proves the assertion.

**Proof of spanning.** We give the descent argument to specify why no rational choice of a group element carrying one generic point to another is needed. Put $F=\mathbb C(z)^G$ and $B=\mathbb C(z)$. For independent generic elements $g_i$ the evaluation
$$
 B^{\otimes_F n}\longrightarrow \mathbb C(z,g_2,\ldots,g_n),\qquad
             (z_1,\ldots,z_n)=(z,g_2z,\ldots,g_nz)                  \tag{7}
$$
is injective, where the tensor notation denotes $n$ copies over $F$. For two factors take $F$-independent functions $b_i$ in the second copy. A shortest relation on $b_i(gz)$ over $B$, normalized at one coefficient, has unique coefficients. Replacing $z$ by $hz$ and $g$ by $gh^{-1}$ for a fixed $h$ leaves the functions unchanged. Thus the coefficients belong to $F$, impossible upon setting $g=1$. For further factors the same independence holds after adjoining the earlier independent group parameters, which give a purely transcendental extension. Induct on $n$.

Write $\rho$ for the action on $E$. The entries of $\rho(g)$ belong to $\mathbb C(z,gz)$. Indeed any two embeddings of $\mathbb C(z,g)$ over this field into a sufficiently large algebraically closed extension give two elements carrying $z$ to the same point. Their quotient fixes $z$, so the entries agree. In characteristic zero this forces membership in the base field, by varying a transcendence basis or taking distinct separable conjugates. By (7) the matrix can be written $C_{12}$ over the fraction field of the tensor square, with
$$
             C_{23} C_{12}= C_{13}
$$
in the fraction field of the tensor cube. To see the identity evaluate on $z,g_2z,g_3z$, using $g_3 g_2^{-1}$ from the second point to the third.

Specialize the first copy to a finite extension $F'/F$ keeping the matrices defined and invertible. Here are details. Clear the finitely many denominators in the identity, including the expressions for the inverse matrices. For each denominator that involves the first copy, expand it along an $F$-basis of the remaining tensor factors and retain one nonzero first coefficient. Take the finitely generated $F$-subalgebra of $B$ containing all the first coefficients used, with the retained ones inverted. A maximal ideal gives such a specialization by the field form of the Nullstellensatz. The field $F$ is relatively algebraically closed in $B$, since a nontrivial finite subextension would contradict the domain property of the tensor square. Thus $B\otimes_F F'$ is a field. Indeed a monic factor over $B$ of a minimal polynomial over $F$ has coefficients algebraic over $F$, hence in $F$. The same reasoning applies to the purely transcendental extension by generic group parameters.

After this specialization the identity reads $P(gz)=\rho(g)P(z)$ with $P$ invertible over $B\otimes_F F'$, obtained by fixing the first argument of $C_{12}$. Expand its columns in an $F$-basis of $F'$. The resulting vectors are rational equivariant maps, and they span over $B$ because the original columns are independent over the extension. This proves Lemma 4.

We will clear denominators of fixed finite collections of these maps. The least common denominator of the entries of any finite dimensional stable space of rational functions is a relative invariant. A change of variables preserves the least denominator up to scalar by unique factorization. The resulting character is trivial on additive groups and is a product of determinant powers on the general linear factors. The same conclusion holds for affine transformation rules by adjoining the constant function.

## 4. Removing the differential equations

Call brackets through $X$ degree $K$ low and the others high. Use $\mathcal K$ for the field of all low coordinates, including those with tail letters. We will work over this field for independence only.

**Lemma 5.** There are normalized high coordinates, indexed by the original high brackets, with the following properties.

* They are algebraically independent over $\mathcal K$ and transform as the original brackets under the four separate general linear groups.
* They are fixed by all contraction exponentials and by the substitutions from $W$ into $U$ and from $Z$ into $V$.
* For a high bracket of $X$ degree $j$, a fixed nonzero polynomial in low core coordinates to power $O(1+j)$ clears its denominator. The cleared expression has bracket count at most $O(1+j)$ in each term. All constants and the clearing polynomial can be chosen independently of the tail dimensions. The clearing polynomial is a relative invariant of $G$.

**Proof.** We give the normalization on points, then read off coordinate functions. First use Lemma 4 on $C\oplus\mathbb C$, with linear part acting on $C$ by conjugation and translation $t$ acting by $(x,s)\mapsto(x+st,s)$. The central group $Z_D$ is trivial here. Divide a map having nonzero last coordinate by that coordinate. This gives a rational $\alpha(z)\in C$ transforming by translation under $C$ and linearly under the core linear group. Apply the translation $-\alpha(z)$ to the whole point.

The remaining group $N$ is generated by the following three spaces of infinitesimal operations, with all available indices.
$$
\begin{array}{c|l}
 W & U_i\partial_{W_m},\quad \partial_{W_m}\partial_{V_j}\\
 Z & V_j\partial_{Z_n},\quad \partial_{U_i}\partial_{Z_n}\\
 W,Z & \partial_{W_m}\partial_{Z_n}
\end{array}                                                       \tag{8}
$$
These fix the core. Bracketing the first two rows gives only the last, which is central in $N$. Core translations normalize $N$ and preserve the first two rows separately. These facts follow by differentiating the letter substitutions.

On the low coordinates with one specified $W$ and no $Z$, the first row acts by translations. Write its response matrix as $A_W$ with $L+R$ columns. Apart from a common sign from the dual action, on $[W_m U^\mu V^\nu]$ the responses are
$$
              [U_i U^\mu V^\nu],\qquad
                         \nu_j[U^\mu V^{\nu-e_j}].
$$
The second row acts in the same way on one $Z$ with no $W$, with the alphabets exchanged. The third row translates low coordinates containing one of each specified letter by the vector of matching core values with these two letters deleted.

Each response has full column rank generically. For example, a fixed nonzero combination of the first row has a nonzero response as a linear function of the core coordinates at each sufficiently large degree through $K$. A nonzero substitution is seen by multiplication by a nonzero linear form. A nonzero contraction is seen on a suitable power of a letter. The two contributions use layers $j,j-1$. Taking alternate $j$ gives independent equations on a raw core point if that combination has zero response. More than $L+R$ such equations are impossible for an independent generic point, even allowing the coefficients to depend on the point, by the transcendence count in Lemma 4. The same argument applies to the second row. The third response is nonzero already on the raw core. Ranks persist after core normalization since core translations conjugate the row spaces invertibly and act invertibly within each low space of fixed tail content.

We need left inverses respecting the linear groups. Each response $A$ on the core-normalized point is rational in the original core, invariant under core translations and equivariant under $GL(U)\times GL(V)$. Treat a single tail index, or pair of indices, at a time. The group $Z_D$ acts by the same scalar on the parameter and value spaces. For the three rows these scalars are respectively $\zeta,\zeta^{-1},1$ on points and parameters. Apply Lemma 4 to the space of maps in the reverse direction with core translations acting trivially. Some rational equivariant $B$ has $BA$ invertible. Indeed the available maps span over the core field and the determinant is a nonzero polynomial in the combination coefficients. A choice of constant complex coefficients suffices. Use $(BA)^{-1}B$ as left inverse.

For the first two rows translate so that each left inverse applied to its array gives zero. Neither row changes the other's array. Then normalize the one-of-each arrays by the last row. For every point in this open set the normalized point on the $N$ orbit is unique. The first two parameters are forced and the central parameter is then forced. Thus the combined normalization is invariant under all required operations. It commutes with the two core linear groups. Using the same left inverses for all indices also gives equivariance under both tail groups.

All parameters use only low coordinates. The fixed core rational functions have common relative denominators by Section 3. Low tail arrays enter polynomially with bounded degree because $K$ is fixed. The successive translations and substitutions are a fixed number of stages. At a stage a bracket of degree $j$ uses at most $2j+|D|$ replacements or contractions, independent of how many indices are available. No stage increases the letter count inside a bracket. This gives the stated bounds after clearing denominators. Finally, for fixed low values the group element used is invertible and preserves the low space of functions. On any finite truncation through degree greater than $K$ it acts on the high coordinates by an invertible linear change plus low terms. The normalized coordinates are therefore independent over $\mathcal K$.

## 5. Prescribing two highest weights

Give $U,V$ charges $1,-1$ respectively and their duals the opposite charges. The tail letters have charge zero. The charge of a tensor records its action under $(\zeta I_U,\zeta^{-1}I_V)$. In this section a congruence modulo zero means equality.

Consider products of high normalized coordinates with a specified list of degrees and tail contents, and fixed core monomials at each position. Allow linear combinations on the tail letters that give highest vectors of weights $\beta,\tau$. The core monomials can be fixed separately for each product space. The number of core slots of the two kinds in a list is denoted by $m,n$. If there are $l$ brackets, then
$$
                m-n=Dl-|\beta|+|\tau|
                    \equiv|\Gamma|-|\Theta|\pmod D .               \tag{9}
$$
This is the same congruence for all lists.

**Lemma 6.** Take a family as above independent over $\mathcal K$, and two partitions $\rho,\sigma$ in $L,R$ letters with $|\rho|-|\sigma|$ satisfying (9). Suppose $B_0$ bounds
$$
                   1+|\rho|+|\sigma|+\sum_{\text{list}}(1+j)
$$
for every list, summing $1+j$ over its brackets. For any fixed positive step $J$ we can obtain at least as many independent harmonic highest polynomials over $\mathcal K$ with the same tail weights and common core weights
$$
             \rho+(t^L),\qquad \sigma+(w^R),\qquad
                   t,w\in J\mathbb Z_{\ge0}.                       \tag{10}
$$
The shifts and bracket counts are $O(B_0+J)$, uniformly in the tail dimensions. Each polynomial can be taken homogeneous in bracket count.

**Proof.** For a list use ordered core slots before symmetrizing within brackets. Let $P=U^{\otimes m}\otimes V^{\otimes n}$ be the input to the bracket construction and $Q=U^{\otimes|\rho|}\otimes V^{\otimes|\sigma|}$ the desired tensor space. A choice of order within each type is understood. A tail highest vector in a symmetric product of copies can be lifted to the ordered tail tensor factors by the symmetrization section in characteristic zero. This section respects both tail groups. Fix this lift while varying the core slots. Substitution into the normalized brackets and multiplication give an equivariant linear map from $P$ to rational functions for the two core linear groups. Its values satisfy the required tail and differential equations.

Use rational arrays in $\operatorname{Hom}(Q,P)=P\otimes Q^*$ evaluated on the low core, equivariant for the core linear groups and invariant under core translations. Such arrays spanning the entire space over the core field can be obtained with linear cost. Pair opposite charges among their slots. Split the remaining slots into groups of $|D|$ of the same charge by (9). When $D=0$ there are no remaining slots. Every group is trivial on $Z_D$. Only finitely many types of group occur. Apply Lemma 4 with trivial translation action to each type and take tensor products, permuting the slots back. This supplies the spanning assertion using only fixed finite families of rational functions.

In $Q$ take the nonzero highest tensor given by alternating the first $i$ basis letters for each column of height $i$ of the corresponding partition. Apply the arrays to this tensor and feed the result into the bracket construction. Explicitly, if $F_p(x)$ denotes the bracket expression linear in $p\in P$ at a point $x$, the new expression on $y\in Q$ is
$$
                       F_{A(z)y}(x).
$$
Since $A(gz)=g_P A(z)g_Q^{-1}$, the action on these functions is the action on $y$. Thus the resulting functions have the requested core highest weights. They still satisfy all differential and tail conditions. Over $\mathcal K$ their span contains the original expression, since an arbitrary linear map can send the nonzero highest tensor to the original core monomial tensor. This argument is applied to the whole list with its chosen tail vector. It requires no separate charge constraint on an individual bracket.

Clear all denominators by the same relative invariant to the same power, a multiple of $J$ of size $O(B_0+J)$. This follows from Lemma 5 and the bounded tensor groups. The clearing polynomial has only low core variables. Its character on functions is a nonnegative power of each determinant by polynomiality, giving (10). Multiplication by it is invertible over $\mathcal K$. The bound on bracket counts follows from the same degree estimates. Splitting into bracket counts preserves all conditions and can only enlarge the span. Select an independent subfamily over $\mathcal K$ of the desired size. When $D\ne0$, the two total weights already determine the bracket count.

## 6. Filling rectangular columns

We next supply the rest of the core weights. For $D\ne0$ order the two core alphabets so the first has the larger total weight, interchanging them when $D<0$. Denote their dimensions by $l,r$ and put $e=|D|$. A rectangular pair of heights $i,j$ has weights $(A^i),(B^j)$, with trailing zeros understood. Its masses are $iA,jB$. A polynomial of these weights with $m$ brackets satisfies $iA-jB=em$.

**Lemma 7.** For each $1\le i\le l$, $1\le j\le r$ the following ratios $jB/(iA)$ are available from nonzero harmonic highest polynomials in the core.

* If $e\ge2$, ratio zero is available.
* If $e=1$, there is a ratio $\nu_{ij}/(1+\nu_{ij})$, where $\nu_{1j}=0$ and $0<\nu_{ij}<\min(i-1,j)$ for $i\ge2$.
* For $e>0$ ratios arbitrarily close to one from below are available. For $D=0$ ratio one is available with arbitrarily large equal mass per bracket.

**Proof.** For $e\ge2$ use the [ground rectangle construction](../harmonic-products/Algebra.md#4-a-multiplier-at-any-fixed-dge2) from the discriminant of degree-$e$ forms in $i$ variables. Equivalently its polynomial on the dual space is a relative invariant under $GL_i$. In one variable use a single bracket.

For $e=1$ combine the [degree-one construction](../harmonic-products/Degree-one.md) with the [two-letter refinement](../unequal-rows/Reverse.md#1-degree-one-in-the-reversed-calculation). We recall the bounds because both strict inequalities will be used. Write $t$ for total second mass and $m$ for bracket count, so $\nu=t/m$. For $i=1$ take a single first letter. For $i\ge3,j=1$ the bordered determinant gives $t=i-1,m=i+1$. For $i\ge3,j\ge2$ take the brackets of second degrees zero through two. Their number
$$
           i+\binom{i+1}2j+\binom{i+2}3\binom{j+1}2
                    > i^2+j^2+ij
$$
exceeds the parameter count for the two special linear groups and all contractions. A nonconstant polynomial invariant exists. Indeed the orbit argument in [the invariant dimension bound](../reverse-growth/Multipliers.md#1-a-dimension-bound) applies also with these additive parameters. Evaluation of monomials through degree $k$ along an orbit has rank $O(k^{i^2+j^2+ij})$ over the generic point field. Coefficients of the unique expressions in a maximal independent sublist are rational invariants by right translation. Some coefficient is nonconstant, or evaluation at the identity gives constant linear relations among distinct coordinate monomials. A reduced numerator or denominator gives a nonconstant invariant since these groups have no nontrivial characters.

Select a homogeneous component with $m>0$ and fixed $t$. It is harmonic since each contraction lowers $t$ by one. Pure ground terms alone cannot be $SL_i$ invariant, so $t>0$. If $t=2m$ the component uses only top brackets. In a fixed contraction the coefficients of the independent degree-one output brackets are then nonzero scalar multiples of partial derivatives with respect to the corresponding top brackets. Varying the contraction tests every such partial derivative, an impossibility. Thus $t<2m$.

For $i=2$ write the first letters as $x_1,x_2$, their ground variables as $u_1,u_2$, and the second letters as $y$. Use the independent generators
$$
         F_\alpha=[(u_1x_2-u_2x_1)^{|\alpha|+1}y^\alpha],
                      \qquad 1\le|\alpha|\le k .
$$
The $u_i$ are external coefficients. Setting $(u_1,u_2)=(1,0)$ gives distinct free generators. Each $F_\alpha$ is $SL_2$ invariant. Contractions act on them by $-u_2$ or $u_1$ times the commuting derivations
$$
         D_s F_\alpha=(|\alpha|+1)\alpha_s F_{\alpha-e_s},
                       \qquad F_0=0 .
$$
These are normalized as a family by $SL_j$. For sufficiently large $k$ the number of generators exceeds $j^2+j$, so the same orbit argument gives a nonconstant invariant of $SL_j$ and these translations. For a component of positive factor count $n$ and total second mass $t$, one has $0<t<m=t+2n$. This proves the low ratios in all dimensions.

For the high ratios use the ordered site model of Section 2. Denote its letter matrices by $Y,X$ in the current order. For $e>0$ first raise the chosen low polynomial to a power in the bracket algebra so its number of sites $m$ is divisible by both $i,j$ and at least $i+j$. It remains nonzero and harmonic. For $D=0$ start with $m$ empty brackets. The symmetric ordered polynomial represents a nonzero class modulo the entries of $YX^\top$ by the factorial inner product.

On these same sites partition the columns into blocks of size $i$ for $Y$ and into blocks of size $j$ for $X$. Take the product of their maximal minors, raise it to a large even power $k$ and sum over all simultaneous column permutations. This symmetric polynomial adds $k$ to both degrees at every site. Its product with the preceding class is nonzero in the quotient.

Here are details of nonvanishing. The entries of $YX^\top$ have pairwise coprime squarefree leading monomials in the [order used for the harmonic realization](../harmonic-products/Algebra.md#1-harmonic-realization). The ideal is radical, since a nonzero reduced remainder has no power whose leading term is divisible by one of those monomials. The locus with $Y$ of full rank is dense in the zero set. Holding $X$ fixed, the rows of $Y$ lie in a space of dimension at least $i$ and can be perturbed to independent rows. Over this open set the possible $X$ form a vector bundle, hence the whole zero set is irreducible. Its real points are dense by the rational charts solving for $X$ at a nonzero minor of $Y$. For generic real $Y$ all maximal minors are nonzero and its kernel projects onto each set of $j$ coordinates since $m-j\ge i$. Generic real rows of $X$ in that kernel therefore have all maximal minors nonzero. The even power sum is positive there. The product in the quotient is nonzero by irreducibility and radicality.

Passing from the quotient back to the harmonic subspace preserves the highest weights and symmetry. The two masses have each increased by $km$. This proves the remaining assertions. The multiplication on the same ordered sites here is used only to produce these fixed polynomials. Elsewhere products use the polynomial algebra of brackets.

## 7. Exact filling, including ties

Represent a partition $p$ by its column counts $\Delta_i p=p_i-p_{i+1}$, using zero after the last part. At height $i$ the mass is $i\Delta_i p$. For $D\ne0$ let $p,t$ denote residual core partitions, in the order of Section 6, with sums $P_1,T_1$. Choose a low and a high ratio for each pair of heights by Lemma 7. For $e=1$ choose the high ratios strictly above all the low ratios.

**Lemma 8.** There are a fixed step $J$ divisible by $|D|$ when $D\ne0$, and a constant $\xi_0>0$, with the following property for large $v$ in Theorem 1. Remove partitions of total size at most $\xi_0 v$ from $\Gamma,\Theta$ by entrywise subtraction. At $D\ge2$ we may further remove a partition of size at most $Db/4$ from the first core. Suppose that the remaining lists are partitions with positive last entries and all column counts divisible by $J$. At $D=0$ require equal remaining masses. Then the remaining lists are the weights of a nonzero harmonic highest polynomial in the core. At $D=0$ it can be taken to use at most $b/3$ brackets.

Here and below $\varepsilon$ is taken sufficiently small in terms of the fixed data. We can increase $J$ to any multiple.

**Proof for nonzero difference.** We have $b\ge\delta v-O(1)$ since $c=\Gamma_1$. By (1) and the permitted losses,
$$
             P_1-T_1\ge |D|b/2,\qquad P_1=O(b),\qquad
                          P_1,T_1\gg v .                           \tag{11}
$$
For the last bound the smaller side is untouched by the further removal. In particular $T_1/P_1$ is uniformly below one. Choose all the high ratios larger by a fixed margin than this upper bound.

We first prove real cone membership, with room for bounded errors. Write $p_i^*=i\Delta_i p$, $t_j^*=j\Delta_j t$. By a convex combination of high pairs, splitting the first mass at each $i$ among $j$ in proportion to $t_j^*$ divided by the high ratio, we realize the first list $p$ and a multiple of $t$ of total mass strictly larger than $T_1$. Explicitly, for a row of positive ratios $r_{ij}$ assign shares
$$
              \frac{t_j^*/r_{ij}}{\sum_h t_h^*/r_{ih}}.
$$
This produces second mass at $i$ equal to $p_i^* T_1/\sum_j(t_j^*/r_{ij})$, distributed as $t$. Ratios zero throughout a row give second mass zero. We need a choice giving less than $T_1$ at the low end. For $e\ge2$ use only pure pairs.

For $D=1$ the low ratios are bounded by $(i-1)/i$ with a fixed strict margin for every $i\ge2$. Thus the low second mass is at most
$$
        P_1-p_1-\omega\sum_{i\ge2}p_i^*
$$
for some fixed $\omega>0$. Here $L\ge2$, since $|\Gamma|\ge b+v-u$ and $\Gamma_1=c\le b$. Also $p_2\ge(\delta-\xi_0)v$, and
$$
          P_1-p_1-T_1\le b-c+O((\varepsilon+\xi_0)v)
                         =q-1+O((\varepsilon+\xi_0)v).
$$
This proves strict slack of order $v$ for small enough losses.

For $D=-1$ the smaller partition comes from $\Gamma$, so $t_1\ge c-\xi_0 v=b-q-1-\xi_0 v$. At $i\ge2$ the low ratio is $\nu_{ij}/(1+\nu_{ij})$ with $\nu_{ij}\le(1-\omega)j$ for some fixed $\omega>0$. Its denominator in the share formula satisfies
$$
          \sum_j t_j^*/r_{ij}\ \ge\ T_1+t_1/(1-\omega) .
$$
This is greater than $P_1$ by a fixed multiple of $b$, since $P_1-T_1=b+O((\varepsilon+\xi_0)v)$. The same low upper bound on output holds at $i=1$ by using zero. Again the output is below $T_1$ by a fixed multiple of $v$. Interpolation between the low and high constructions now gives the pair $(p,t)$. All estimates persist under bounded changes to the column counts that keep them nonnegative, for sufficiently large $v$.

We explain the integer step. Fix the supports of the two lists of column counts, allowing any nonempty subsets of the heights. Use the integral column vectors of the two chosen pairs for each pair of supported heights. These generate a lattice of full rank on that support since their two mass ratios differ. The lattice therefore contains a fixed multiple of every coordinate vector. There is a fixed sum $z$ of generators such that every lattice point $x$ with $x-z$ in the real cone is a nonnegative integral sum. Indeed round down nonnegative coefficients in an expression for $x-z$. The remainder belongs to the lattice and a fixed bounded set. For each of the finitely many possible remainders choose an integral expression with signed coefficients. Choose $z$ in advance with coefficients large enough to absorb every negative coefficient in these expressions.

Take $J$ divisible by the lattice steps and $|D|$, and larger than all coordinates of the chosen sums $z$, over the finitely many supports. Each positive count is at least $J$, so subtraction of $z$ preserves nonnegativity. The strict estimates just proved show that the result is in the cone. This proves the integer assertion. Working on each support is essential when some adjacent parts agree.

**Proof for zero difference.** For each pair of heights use equal masses with mass per bracket greater than $6/\delta$ by Lemma 7. Take $J$ a common multiple of these pair masses. At each height both lists of masses are then multiples of $J$. Pair groups of mass $J$ from the two lists arbitrarily and use enough copies of the corresponding polynomial. The remaining second mass is at most $v$, so at most $b/3$ brackets are needed for large $v$. In all cases products are nonzero by the domain property.

## 8. Large ground degrees

The next step matters when $a$ can grow much faster than $v$. For $d=D-q\ge3$ we must recover the factor $P$ of (6) without reducing the exponential gain. There is no such step for $d\le2$.

**Lemma 9.** Suppose $d\ge3$ and after the first removal of Lemma 8 we have lists $\Gamma',\Theta'$ with column counts divisible by $J$, with the last parts still at least $\delta v/2$. Assume the first removal subtracts only bounded column counts below full height, with a possible larger subtraction at full height. There is a further removal as in Lemma 8 whose positive weight is realized by at least $c_1 P$ linearly independent pure ground highest polynomials, for a fixed $c_1>0$. The residual lists still satisfy the divisibility and positivity requirements.

**Proof.** We have $H\ge d$ for large $v$, since
$$
              Hc\ge da+v-|\beta|.
$$
The same estimate after subtracting $(d-1)c$ gives $\Gamma_{q+d}\gg a$. By (6) and the [independent invariant bound](../reverse-growth/Multipliers.md#2-column-lengths-for-simultaneous-multiplication), the pure target algebra on the first $q+k$ letters has homogeneous invariants for $SL_{q+k}$ of transcendence degree at least
$$
       E_k=\binom{q+k+D-1}{D}-(q+k)^2> h_k+k,\qquad d\le k\le H.      \tag{12}
$$
The dimension bound is the orbit count of Section 6 with all ground coordinates. For the inequality reduce to $q=1$ by monotonicity in dimension and degree in this range. Pascal's identity gives a binomial difference at least $\binom{k+d}d\ge\binom{k+3}3>(k+1)^2+k$ for $k\ge3$.

Write $b_k=\Delta_{q+k}\Gamma'$ for $d\le k\le H$. Assign each $1\le i\le H$ to a $k\ge\max(i,d)$ maximizing $b_k$ there. Then
$$
                     1+\Gamma_{q+i}\ll 1+b_k .                    \tag{13}
$$
For $i\ge d$ sum the remaining column counts and use $\Gamma'_L\ge\delta v/2$ to absorb the first removal. For $i<d$ use $\Gamma_{q+d}\gg a$ and $\Gamma_{q+i}\le c$.

Let $e_k$ be the sum of $h_i-h_{i-1}$ assigned to $k$. At each height with $e_k>0$ select $e_k+1$ homogeneous invariants algebraically independent together with the previous choices. This is possible in increasing order since the cumulative number through $k$ is at most $h_k+k$, by (12). Each invariant gives a rectangle of height $q+k$. By powers take a common width $J'$ divisible by $J$, fixed over the finitely many assignments. The invariants remain algebraically independent.

At each selected height remove $n_k J'$ columns with $n_k=\lfloor\eta b_k/J'\rfloor$ for a small fixed $\eta>0$. The mass removed is at most $\eta|\Gamma'|\le Db/4$ by (1) and $b\gg v$. A positive last part remains and all differences are still divisible by $J$. Monomials taking $n_k$ factors at each height are independent, and their number satisfies
$$
         \prod_{k:e_k>0}\binom{n_k+e_k}{e_k}
                  \gg \prod_k(1+b_k)^{e_k}\gg P
$$
by (13), including bounded counts by decreasing the implicit constant. They use only ground coordinates and so belong to $\mathcal K$.

## 9. Encoding and comparison

We now prove Theorem 1. Fix the step $J$ of Lemma 8. We first choose $\rho,\sigma$ for Lemma 6. For $D\ne0$ take the least nonnegative residues of every column count of $\Gamma,\Theta$ modulo $J$. The resulting partitions have bounded size and satisfy (9). For $D=0$ take residues modulo $JLR$ instead. We must have
$$
                         |\rho|-|\sigma|=|\tau|-|\beta|.
$$
The required change in this difference is a multiple of $JLR$ by (1). For a positive change add that mass in columns of height $L$ to $\rho$, and for a negative change add its absolute value in columns of height $R$ to $\sigma$. The added widths are multiples of $J$ and total size is $O(1+u)$. In all cases the subtractions below full height are bounded and leave nonnegative multiples of $J$.

**Encoding the colored factors.** At fixed $p,r$ with $p+r>0$, target brackets in degree $k=K+p+r+i$, $i\ge1$, give
$$
       \binom{k+D-p+L-1}{L-1}\binom{k-r+R-1}{R-1}
                     \gg i^{f-1}                                  \tag{14}
$$
separate copies of the same tail module. Order source and target labels for these $p,r$ by increasing degree, breaking ties arbitrarily. Map consecutive source labels to consecutive target labels in this supply. By Lemma 3 and (14), a source label of degree $j$ uses a target degree bounded by
$$
              K+p+r+C(j+1)^\alpha,\qquad
                        \alpha=(f-q)/f<1 .
$$
Use normalized high brackets for the image. This is an injective renaming of polynomial variables over $\mathcal K$, equivariant on the two tails. In particular every one of the $M$ independent highest vectors on the tails survives with independence over $\mathcal K$. For $n\le u$ colored factors, concavity gives the total cost, measured by the sum of one plus the new degrees, at most
$$
            C'\big(u+u^{1-\alpha}(v+u)^\alpha\big).                  \tag{15}
$$
Use zero cost for the empty profile. This is a small multiple of $v$ when $\varepsilon$ is small, since $\alpha<1$.

**Extra uncolored factors.** Independently take all uncolored normalized variables of degrees $K+1$ through $K+\lfloor\eta_1 v^{1/(f+1)}\rfloor$ with $\eta_1>0$ fixed and small. By the same composition count their number $N$ and total cost satisfy
$$
             N\gg_{\eta_1} v^{f/(f+1)},\qquad
          \sum (1+k)=O(\eta_1^{f+1}v)
$$
for large $v$. Take every subset, using a factor once if selected. This yields $2^N M$ independent vectors over $\mathcal K$ since the uncolored variables are disjoint from the colored ones. Every vector uses a fixed list in the sense of Lemma 6.

**Exact weights.** Choose $\eta_1$, then $\varepsilon$, sufficiently small and finally $v_0$ large. By (15) and Lemma 6 we get $2^N M$ independent harmonic highest polynomials over $\mathcal K$ with common core weights (10) and the original tail weights. Their total core weight can be made at most $\xi_0 v$, and their bracket counts at most $b/3$, since $b\ge\delta v-O(1)$. We may decrease $\xi_0$ so the remaining last parts are at least $\delta v/2$. All constants in the cost estimates were fixed before these choices.

Subtract (10) from $\Gamma,\Theta$. The remainders are partitions with all column counts divisible by $J$. When $D=0$ they have equal mass since each polynomial has equal total degrees on the two alphabets. For $d\ge3$ make the further removal of Lemma 9. For $d\le2$ take just the constant polynomial at that step. Use Lemma 8 to fill all remaining core weights by a single nonzero harmonic highest polynomial.

Multiplication by all the ground choices gives at least $c_2 P\,2^N M$ independent vectors over $\mathbb C$. Indeed any relation would be a relation among the first $2^N M$ vectors with coefficients in $\mathcal K$, and each of those coefficients is a linear combination of independent ground choices. The common filling polynomial can be cancelled by the domain property. All core factors are killed by the cross substitutions in (8) because they contain no tail letters. For $D\ne0$ the final weights force the count $b$ by (1). For $D=0$ at most $2b/3$ brackets were used. Bring each count to $b$ with empty brackets before multiplying by the common factor, allowing for its count. These powers of the low variable $[1]$ preserve independence over $\mathcal K$.

Thus (4) supplies a lower bound for $T$. Together with (5) it gives, when $S>0$,
$$
        \log(T/S)\ge N\log 2-o(v^{f/(f+1)})+\log c_2 .
$$
This proves (2) with some $\kappa>0$. If $S=0$ the assertion is immediate.

## 10. Positive sources and the remaining restriction

Here is a family in every fixed gap with linearly many exceptional rows and positive source. Set $D=q$, take $b=c$ even and $a=b-q\ge v$, and take $v$ even. Put
$$
     k=\lfloor\omega v\rfloor,\qquad h=v-k,\qquad
         \gamma=(c^q,h,1^k),\qquad \theta=(h,1^k)
$$
with a sufficiently small fixed $\omega>0$. Reconstruct the partition at width $c$ using the intervening rows of width $c$. The size follows from (1), and the two lengths fit. Use $L=q+1,R=1,\delta=1/2$ in Theorem 1.

In the source $d=0$ and the two types are $(h,1^k)$. To see positivity directly, write $Y_1,\ldots,Y_{k+1}$ and $X_1,\ldots,X_{k+1}$ for its letters. Invert the empty bracket $E=[1]$. Core and tail contractions together translate $[Y_i X_j]$ independently by multiples of $E$. Translate all these entries to zero, and denote the resulting bracket of bidegree $(2,2)$ on $Y_1Y_i X_1X_j$ by $A_{ij}$. In formulas, with $B_{rs}=[Y_rX_s]$, use
$$
 A_{ij}=\left[\exp\left(-\sum_{r,s}(B_{rs}/E)
           \partial_{Y_r}\partial_{X_s}\right)Y_1Y_i X_1 X_j\right].
$$
The coefficients are external. These entries are invariant under all contractions by translation, and the full family of normalized bidegree $(2,2)$ brackets transforms naturally. The $A_{ij}$ are independent over the lower degrees since each equals its original free bracket plus lower terms. Also $EA_{ij}$ is polynomial, since the second-order term inside the brackets evaluates on $E$.

Take
$$
                 E^{a-v/2}\det(A)\,A_{11}^{v/2-k-1}.
$$
There are $v/2$ entries counted with multiplicity and $a-v/2\ge v/2$, so all denominators clear. The count is $a$ since each $A_{ij}$ has bracket degree one. The determinant is highest by row and column operations, and the first entry is highest. The weights on both sides are $(v-k,1^k)$. This proves $S>0$, so the theorem yields strict growth.

**An arbitrary fixed number of missing rows.** Fix $q,h\ge1$. For even $b$ sufficiently large, let $\beta$ be any partition with $|\beta|\le\omega b$ for a sufficiently small fixed $\omega>0$. Take
$$
       \gamma=(b^{q+h},\beta),\qquad \theta=(hb+|\beta|),\qquad c=b .
$$
The ordinary partition has $h$ missing rows among the first $a$, one long row of length $(h+1)b+|\beta|$, and the remaining deficits $\beta$ below width $b$. Here $M=hb+|\beta|$ boxes move from $(b^a)$. Theorem 1 applies with $L=q+h$, $R=1$ and $\delta=1/(h+1)$. For $h\ge2$ this is already beyond the moved-box range of the [rectangle-window estimate](../rectangle-window/Comparison.md). For $h=1$ it can exceed that range by a positive fraction of $b$.

We show $S>0$ for every such $\beta$ with even parts. For $l,t\ge1$ and a single $X$ letter take the moment determinant on the first $l$ deficit letters
$$
    H_{l,t}=\det\left(\frac{[Y^{\alpha+\nu} X^{|\alpha+\nu|}]}
                                   {|\alpha+\nu|!}\right)_
                   {|\alpha|,|\nu|\le t} .
$$
Rows and columns range over all nonnegative $l$-tuples through degree $t$, including zero. This is nonzero. Specialize each divided bracket to the sum of the corresponding monomial over a set of real points whose evaluations span the dual of polynomials through degree $t$. The resulting Gram matrix is positive definite. Each contraction $\partial_{Y_i}\partial_X$ acts on the divided moments as ordinary differentiation of the indexing monomial in $Y_i$. On the matrix this is a sum of a strictly triangular row operation and its column counterpart, so it kills the determinant. Replacing a later $Y$ letter by an earlier one works in exactly the same way, using a monomial order within each degree. The count and common weight on the first $l$ letters are
$$
                N_{l,t}=\binom{l+t}{l},\qquad
                B_{l,t}=2\binom{l+t}{l+1}.
$$
Indeed each index occurs once on each side, and summing one coordinate over the list gives the second binomial coefficient. Thus $H_{l,1}$ gives width two at cost $l+1$. At $l=h,t=h+1$ one has width $2N$ at cost $N=N_{h,h+1}$.

Write $d_i=\beta_i/2$, extending by zeros. Take $d_i-d_{i+1}$ copies of $H_{h+i,1}$ at each $i\ge1$. This realizes $\beta$ and adds $2d_1$ to each of the first $h$ entries. Divide $(b-2d_1)/2$ by $N$, writing it as $Nr+s$ with $0\le s<N$. Use $r$ copies of $H_{h,h+1}$ and $s$ of $H_{h,1}$. The two weights are now exactly $(b^h,\beta)$ and $(hb+|\beta|)$. The count is
$$
             (h+1)d_1+|\beta|/2+Nr+(h+1)s
                     \le b/2+h d_1+|\beta|/2+hN .
$$
For small enough $\omega$ and large $b$ this is at most $a$. Pad with empty brackets. The resulting nonzero harmonic highest vector proves strict comparison in this family. In particular $\beta=(2^k)$ allows linearly many further changed rows.

The obstruction to extending this proof is visible in (15). When $u$ is comparable to $v$ with no small constant, the present conversion and denominator bounds can spend the available core weights before the filling step. For example, take $q=1$, $a$ even and $\lambda=((a+1)^a)$. At $c=a$ the entire excess is distributed in unit rows. At any other even width within bounded distance of $a$ there are again $a$ equal nonzero deviations. No fixed prefix captures them. This example illustrates a limitation of the hypothesis, irrespective of other ways to compare that particular coefficient. Uniform control of the tail cost and of growing gaps is still missing.

## 11. A band with no concentration assumption

There is another way to proceed when a large mass is spread across small deviations. The following result is independent of Theorem 1. Pad $\lambda$ to $a$ parts and suppose
$$
                    b-2\le \lambda_i\le b+2 \quad(1\le i\le a).     \tag{16}
$$
In particular every row can differ from $b$.

**Theorem 10.** Let $1\le a<b$ and assume (16).

* For odd $b$ and $a\ge7$ one has $S=0$.
* For even $b$ one has $S=0$ unless
$$
      \lambda=\big((b+2)^m,b^{a-2m},(b-2)^m\big),
                          \qquad 0\le2m\le a .                      \tag{17}
$$
For (17) one has $S=1$. In particular $S\le T$ for even $b$ if $a$ is even, if $a\ge4q$, or if $q\ge a+2$, where $q=b-a$.

**Source.** Center at $b$ on $a$ sites. Both auxiliary partitions have width at most two. In the mixed identity any factor of degree $j\ge3$ on either alphabet forces width at least three by Pieri, even before imposing the harmonic equations.

For odd $b$ the site power is exterior. At most one empty bracket occurs. Among degree-one factors $\bigwedge^k(Y\otimes X)$ pairs conjugate partitions by exterior Cauchy, so both having width at most two forces $k\le4$. Among $s$ factors of degree two, either alphabet in the ordinary tensor power $(\operatorname{Sym}^2 Y)^{\otimes s}$ can contribute only $(2^s)$ at width at most two. Its height is at most $s$ by Pieri and the size is $2s$. It has multiplicity one by successive horizontal strips. The permutation character there is trivial since the square of the determinant on $s$ columns realizes it. The same holds on $X$, so an exterior product of these factors has $s\le1$. These bounds hold together since further tensor products only enlarge the diagrams. Hence there are at most six sites.

For even $b$ invert the empty bracket and translate the degree-one array to zero as in Section 10. Restriction to that array equal to zero and empty bracket equal to one is injective on homogeneous harmonic polynomials. The translation recovers the polynomial for arbitrary degree-one array, and homogeneity recovers the missing empty degree. Restriction respects both linear groups. Now only factors of degree two can remain at the indicated widths, giving the upper bound and the shape (17) by the preceding Pieri argument.

Conversely take the product of the squares of the two determinants on $m$ columns, one on $Y$ and the other on $X$. This is a nonzero symmetric tensor in $m$ copies of $\operatorname{Sym}^2Y\otimes\operatorname{Sym}^2X$. Replace each degree-two bracket by its translated version as in Section 10. The result is nonzero by restriction, and multiplying by $[1]^{a-m}$ clears all denominators since $a\ge2m$. It is harmonic and highest with the two required weights. For $m=0$ simply use $[1]^a$.

**First target cases.** For even $a,b$, all rows in (17) are even. In the ordered polynomial model on $b$ sites take one initial-row minor of height $i$ for each column of height $i$ of $\lambda/2$. Assign the column indices of the minors consecutively around a circle of $b$ positions. No minor repeats a position since its height is at most $b$, and every position is used $a/2$ times. Square the product and symmetrize. It is highest of type $\lambda$, with degree $a$ per site, and nonzero on generic real columns by positivity. For $m=0$ and even $b$ use the [ground invariant lemma](../unequal-rows/Ground.md) in dimension $a$ at $b$ sites.

## 12. Two lists of columns

It remains to construct the target at odd $a$, even $b$, so $q$ is odd. Assume $m>0$. In the ordered mixed model at $c=b$ take a $q$-row matrix $U$ and two $m$-row matrices $Y,X$, all with $b$ columns. The positive alphabet is the vertical stack of $U,Y$, the negative alphabet is $X$, and the weights are
$$
                         (b^q,2^m),\qquad (2^m).
$$
We need symmetry in the $b$ sites and degree difference $q$ at each. As in Lemma 7 it suffices to find a highest polynomial with these properties nonzero on
$$
                            UX^\top=YX^\top=0 .                     \tag{18}
$$

Choose disjoint ordered lists $I,J$ of $m$ sites each. The other $N=b-2m\ge q$ sites are called free. We will specify a product of $b$ maximal $U$ minors, each site used $q$ times, with two of the minors wholly on free sites. Linear combinations of such products are allowed. Mark these two minors with ordered column lists $A,B$, which may overlap. Replace them by
$$
       \det\binom{U}{Y}_{A,I}\quad\text{and}\quad
       \det\binom{U}{Y}_{B,J} .
$$
The subscripts specify concatenated columns. Split both lists into blocks of the same sizes, $I=(I_1,I_2)$ and $J=(J_1,J_2)$, allowing an empty block. Multiply by
$$
                 \det X_{I_1,J_2}\ \det X_{J_1,I_2} .               \tag{19}
$$
Symmetrize over all sites. The added positive and negative degrees match at every site. The initial-row minors give the required highest weights.

**Evaluation.** Use $m$ pairs of columns and $N$ other columns. In pair $i$ the two $U$ columns are the same arbitrary vector $z_i$, the two $Y$ columns are the $i$th unit vector, and the $X$ columns are the $i$th unit vector and its negative. The other columns have $Y=X=0$ and arbitrary $U$. This satisfies (18).

For a nonzero term, (19) forces all $2m$ paired positions into $I,J$. Thus $A,B$ have zero $Y$ entries. The two enlarged minors now require that each of $I,J$ contains one member of every pair. They reduce to the old marked minors times the signs of the two orders of pair labels. Formula (19) further requires $I_1,J_1$ to contain the same set of labels, and likewise for the second blocks. Conversely these conditions suffice for the four extra determinant factors after removing the old marked minors to be nonzero. The product of signs is always $(-1)^m$. Indeed the two orders in (19) exchange the two second blocks, whose label sets agree, so their combined permutation sign is unchanged. One negative unit vector occurs per pair.

Consequently the evaluation reduces, up to a fixed nonzero scalar, to the original products of $U$ minors, symmetrized over the free sites and over the orders in each block independently in $I$ and $J$, then summed over the divisions of the $m$ labels between the two blocks. A choice of two lists without the exchange in (19) would allow different sets of labels in their first blocks.

**Marked minors.** On any even number $n\ge q$ of free sites we can take a symmetric nonzero ground polynomial of site degree $q$ and determinant weight $n$ by the ground invariant lemma. Use a linear combination of products of $n$ maximal minors. For clarity, the rectangular highest space in the matrix algebra is generated under column operations by the $n$th power of one maximal minor by matrix Cauchy. Expanding the transformed minors and projecting to the required column degrees gives the stated form. Mark any two in each term. The evaluation just described restores that polynomial. If further free sites carry another symmetric polynomial, symmetrizing over all free sites is multiplication in the polynomial algebra on $\operatorname{Sym}^q\mathbb C^q$, up to a nonzero scalar. Nonzero factors therefore give a nonzero product.

## 13. Building the blocks

A block of size $s$ uses $s$ sites from each list. We give two constructions. In each one the blocks in $I,J$ have the same label set at evaluation by (19).

**A block of even size $s\ge q$.** Use the same real symmetric ground polynomial from the ground invariant lemma separately on the two blocks. No free sites are needed. After evaluation this gives the square of that polynomial on the corresponding $s$ vectors $z_i$. It is nonnegative on real inputs and is positive for generic real inputs.

**A block of size $1\le s\le q$.** Put $r=q-s$. Use $2r$ additional free sites. Pair the $s$ ordered slots from the first list with the corresponding slots from the second, and pair up the $2r$ additional slots too. This makes $q$ slot pairs. Use the complementary-subset construction of the [ground lemma](../unequal-rows/Ground.md). Assign a different unordered complementary pair of $q$-subsets of $\{1,\ldots,2q\}$ to each slot pair, one subset to each slot. There are at least $q$ such pairs. For each $t=1,\ldots,2q$ take the $U$ determinant on the slots whose subsets contain $t$, ordered by slot pair. Every slot has degree $q$.

In the evaluation, two identical columns can give a nonzero term only when their subsets are disjoint, hence complementary. Thus a repeated $z_i$ forces its slots to be paired. In particular the independent orders in the two lists must agree within this block. For $r=0$ the result is a positive constant times the $2q$th power of the determinant of its $q$ vectors. For $r>0$ and fixed independent $z_i$ the resulting symmetric polynomial on the $2r$ additional free sites is nonzero. Complete the $z_i$ to a basis, and use the remaining $r$ basis vectors twice each. Every surviving assignment puts equal columns in paired slots. All $2q$ determinants then have the same value and there is at least one surviving assignment. This also explains why the complementary pairs for the repeated columns must be distinct.

**Assembly.** Only the following choices are needed.

* For $m\le q$ use the second construction once. The number of remaining free sites is $b-2q$.
* For $m\ge q$ even use the first construction once. There are $N$ remaining free sites.
* For odd $m>q$ use a block of size $q$ by the second construction and a block of size $s=m-q$. If $s\ge q$ use the first construction on it, leaving $N$ free sites. If $s<q$ use the second construction, leaving $b-4q$ free sites.

Use the marked polynomial on the remaining free sites. In each line the remaining count is even and at least $q$ if $a\ge4q$. At $q=1$ the construction works for every $a$ with even $b$, since the last subcase cannot occur and $N\ge1$ is even. For one block, nonvanishing follows from the preceding evaluations and multiplication on the free sites. With two blocks and $s\ge q$, the evaluated terms before the common marked factor are products of squares, positive for generic real vectors.

For two blocks and $s<q$, specialize the $m=q+s$ vectors to one copy of each basis vector and a second copy of the first $s$ basis vectors. The first block must be a basis. For every surviving division the second block then has the same $s$ distinct basis vectors, and the averaged polynomial on its extra free sites is the same. Its nonvanishing was proved above. The first block contributes a positive constant for each such division. Multiplication by the common marked polynomial on free sites preserves nonvanishing. This proves the target assertion for $a\ge4q$ and also for $q=1$.

Finally if $q\ge a+2$, start with (17) at $b_0=a+1$ and the same $m$. Multiply the resulting highest polynomial in the ordinary bracket algebra on $\operatorname{Sym}^a$ by the ground polynomial of dimension $a$ and count $q-1=b-b_0$. That count is even and at least $a$. Its weight $((q-1)^a)$ supplies exactly the missing columns. This proves Theorem 10.

**Corollary 11, using an earlier draft.** Assuming the [logarithmic variation estimate](../logarithmic-bound/Comparison.md) from this project, (16) implies the ordinary comparison for all sufficiently large $a$, uniformly for $b\ge a$.

Indeed equality holds at $b=a$. The only remaining range after Theorem 10 has $a/4<q<a+2$. There $b\le2a+1$. In the earlier estimate pad to $b$ rows. The $q$ zeros alone contribute $qa^2$ to the quadratic numerator, while the normalizing denominator is at most $4b^2$ by (16). Thus the normalized variation is at least a fixed positive multiple of $a$, eventually above the logarithmic threshold. Theorem 10 is independent of this additional input.

For example, at $q=1$, $a$ odd, $m=(a-1)/2$, all but one of the original rows in (17) have deviation two. The two lists in Section 12 handle this case exactly. The concentration hypothesis of Theorem 1 fails. For wider bands the degree-two argument of Section 11 no longer forces a unique source vector, and the present determinant construction alone gives no multiplicity comparison there.

## 14. A finite bound from the largest deviations

We finish with a bound for arbitrary widths. It uses the harmonic equations on the source before normalizing the other two families on the target. This saves the cost of normalizing the balanced degree-one brackets. It also lets us bound two nilpotence orders by the largest $q$ parts on each side.

Take even $b=a+q$, $q>0$. Center at $b$ on $a$ rows, with deficit and excess partitions $\rho,\sigma$, respectively. Put
$$
 \begin{aligned}
       M&=|\rho|=|\sigma|,\qquad H=\sum_{i=1}^q(\rho_i+\sigma_i),\\
       e&=\begin{cases}1&q=1,\\ 2\lceil q/2\rceil&q>1,\end{cases}
            \qquad n=b-eH ,
 \end{aligned}                                                     \tag{20}
$$
padding missing parts by zero. Write $g_q(n)=[s_{(n^q)}]h_n[h_q]$.

**Theorem 12.** If $n\ge\max(q,\min(a,M))$, then
$$
                      T\ge g_q(n)\,S\ge S .                        \tag{21}
$$
In particular, for fixed $q$ the comparison holds whenever $M\le(1-\eta)b$ and $\rho_1+\sigma_1=o(b)$, for every fixed $\eta>0$ and sufficiently large $b$. For odd $b$ in this last asymptotic range the source vanishes because at least $a-M$ scalar factors are required in an exterior product.

For instance, if the deviations have absolute value at most $w$, the finite condition $b\ge\max(q,M)+2eqw$ suffices. When $M$ is close to $b$, Theorem 10 can still cover cases beyond (21). The [earlier rectangle-window draft](../rectangle-window/Comparison.md) already gives a larger asymptotic range for the weak inequality, including the band (16) where $M\le a$. Here the additional conclusions are finite criteria, explicit constructions and the factor in (21). The construction combines the [polarization of a ground invariant](../dual-count/Slices.md#5-an-injective-polynomial-lift) with the [two translations on the harmonic kernel](../unequal-rows/Injection.md#3-substitution-and-removal-of-the-two-families).

**Proof.** Use letters $Y,X$ of types $\rho,\sigma$ on the source and add the first $q$ letters $U$ before $Y$ on the target. A source vector $P$ has $a$ balanced brackets and is killed by all $J_{ij}=\partial_{Y_i}\partial_{X_j}$. Bring its bracket count to $n$ by multiplying or dividing by the appropriate power of $[1]$. This is legitimate since every product has at most $\min(a,M)$ nonempty brackets, and all $J_{ij}$ kill $[1]$. Denote the result by $P_n$.

Let $G$ be any pure ground polynomial of count $n$ in $[f]$, $f\in\operatorname{Sym}^q U$, of character $\det^n$. Such polynomials have dimension $g_q(n)>0$ by the ground lemma, since $n$ is even for $q>1$. For $q=1$ every nonnegative count works. Combine $G$ with $P_n$ by the bilinear map
$$
 \left(\prod_{i=1}^n[f_i],\prod_{i=1}^n[h_i]\right)
      \longmapsto \frac1{n!}\sum_{\pi\in S_n}\prod_{i=1}^n[f_i h_{\pi(i)}].
                                                                    \tag{22}
$$
Here the $h_i$ are balanced monomials on $Y,X$. Write $F$ for the image. Formula (22) commutes with $J$ and the three linear groups. It gives determinant weight $n$ on $U$ and preserves the two other types.

Use the target derivations
$$
    R_{ki}=U_k\partial_{Y_i},\qquad L_{kj}=\partial_{U_k}\partial_{X_j}.
$$
Their cross commutators are entries of $J$ up to sign or zero. They preserve the joint kernel of $J$, where they commute. For independent parameter arrays $r,l$, put
$$
   F(r,l)=\exp\Big(\sum r_{ki}R_{ki}\Big)
                       \exp\Big(\sum l_{kj}L_{kj}\Big) F .
$$
The degrees in $r$ and $l$ separately are at most $\sum_{i\le q}\rho_i$ and $\sum_{j\le q}\sigma_j$. Indeed for fixed $r$ the $Y$ differentiations use a subspace of $Y^*$ of dimension at most $q$. In a suitable basis they involve only the first $q$ coordinates. Every weight in a module of type $\rho$ has total degree in these coordinates at most $\sum_{i\le q}\rho_i$, by column strictness of tableaux. The other exponential commutes with $GL(Y)$ and the same argument on $X$ applies to $l$. Scaling each numerical array by a scalar proves the polynomial degree bounds. This is the step that replaces a charge of $2M$ by $H$ in the denominator estimate.

For completeness, take a pure ground relative invariant $D_0$ of count and determinant exponent $e$. In notation where $D_0'[Z]$ replaces one ground bracket $[f]$ at a time by $Z(f)$, set
$$
  s_{ki}=\frac{D_0'[f\mapsto[Y_i\partial_{U_k}f]]}{eD_0},
   \qquad
  t_{kj}=\frac{D_0'[f\mapsto[X_j U_k f]]}{2eD_0}.
$$
The $R$ translations add their parameters to $s$ and fix $t$. The $L$ translations add their parameters to $t$ and fix $s$. Indeed the derivative replacing $[f]$ by $[U_h\partial_{U_k}f]$ is $e\delta_{hk}D_0$ by the determinant character. For the second formula the derivative of $U_k f$ supplies one more $e\delta_{hk}D_0$ by Euler homogeneity. All $J$ fix both arrays.

It follows that
$$
                              D_0^H F(-s,-t)                        \tag{23}
$$
is polynomial and killed by $R,L,J$. The substitution is made only after forming the exponential polynomial in independent parameters. The translation laws cancel the shifted arguments on the joint kernel of $J$. The arrays transform by the corresponding parameter changes under the three linear groups, as is also seen by the basis-independent differentiation of $D_0$ and cancellation of its character. Thus the two tail highest types persist and the determinant exponent becomes $n+eH=b$. The bracket count is also $b$, since the arrays have count zero.

Finally specialize every balanced block by
$$
                         [f h]=z(f)\,w(h),\qquad w(1)=1 ,
$$
for arbitrary functionals $z,w$ with $D_0(z)\ne0$. Set the unbalanced blocks, including those in the two numerators, to zero. Then (23) evaluates to $D_0(z)^H G(z)P_n(w)$. The two evaluations are independent. Evaluation at $[1]=1$ retains a homogeneous polynomial faithfully, and varying $z$ on a nonempty open set detects all ground polynomials. Thus (23) is injective on the tensor product of the two spaces. This proves (21).
