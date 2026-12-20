# Interpolation and the missing letter in Foulkes transfer

Research draft of 20 December 2026. We prescribe the values of a symmetric multilinear form on all products obtained by omitting one of several points. Pairwise agreement suffices in a range of degrees. At the square we find an alternating obstruction for infinitely many orders, determine the interpolation problem on a family of rectangular types and obtain a restriction on the last row of a possible Foulkes kernel. The unrestricted ordinary comparison remains open.

## 1. Values on products with one point omitted

Work over $\mathbb C$. Write $V$ for the space of points, $W=V^\vee$ for the space of letters, $S^j$ for a symmetric power and $P_{\mathbf m}=\bigotimes_{i=0}^k S^{m_i}W$. Take $k+1$ points $v_0,\ldots,v_k$ with $k\ge1$. Put $Q_i=\prod_{j\ne i}v_j\in S^k V$ and consider
$$
  \mathcal L:S^k W\otimes P_{\mathbf m}\longrightarrow
       \bigoplus_{i=0}^k P_{\mathbf m+\mathbf 1-e_i},
              \qquad C\longmapsto (C(Q_i))_i .                       \tag{1}
$$
Here $C$ is a linear functional on $S^kV$ whose coefficients are polynomials in the points. The multidegree of these coefficients is $\mathbf m$. We call a tuple $(G_i)$ compatible if
$$
                 G_i=G_j\quad\text{when }v_i=v_j .                  \tag{2}
$$
Every image is compatible. Values at proportional nonzero points follow by homogeneity.

**Theorem 1.** Suppose all $m_i\ge k$. After ordering the points, assume
$$
                 m_j\ge (k-j)(k-1)\qquad(0\le j<k).                \tag{3}
$$
Then every compatible tuple lifts through (1), in any dimension. For equal $m_i=b-1$ it suffices that
$$
                       b\ge B_k=1+\max\{k,k(k-1)\}.                 \tag{4}
$$
Even without (3), if all $m_i\ge k$, the image contains every summand of the target with $k+1$ rows.

**The square.** For $k\ge2$ take $m_i=k$. On the type with $k$ rows of length $k+2$ every tuple is compatible. The cokernel of (1) on its multiplicity space is zero for even $k$ and is the sign representation of the permutation group on the points for odd $k$. In particular, the obstruction for odd $k$ disappears on averaging. Section 5 computes the same problem for every $m_i=qk$ with positive integer $q$.

For the application put $a=k+1$. On symmetric inputs the dual of (1) sends a polynomial $A$ of degree $a-1$ on $S^b V$, valued in $(S^{b-1}V)^\vee$, to
$$
                         (L,Q)\longmapsto A(LQ)(Q).                  \tag{5}
$$
Here $L\in V$ and $Q\in S^{b-1}V$. We prove injectivity in (4) and on all types of length $a$ for $b\ge a$. The [earlier question](../strip-relations/Strips.md#111-detecting-a-missing-letter) asks whether a direction absent from $L\mapsto F(LQ)$ must also be absent from $F$ in the corresponding sense. Section 6 gives consequences for this question and for the ordinary multiplicities.

## 2. Two tools for the degree bounds

**Contraction.** Suppose a symmetric $r$-linear form with polynomial coefficients is prescribed. We want it to result from inserting further points $w_1,\ldots,w_p$ into a symmetric $(r+p)$-linear form. If the prescribed degrees at these points are $d_1,\ldots,d_p$, it suffices that $d_j\ge r+j$. Indeed the adjoint in factorial norms successively applies $u\cdot\partial_{w_j}$ to a polynomial with initial $u$-degree $r$. At each step the donor has strictly greater degree than $u$, so the adjoint is injective. The statement follows by duality. Each contraction spends one of the prescribed degrees at that point.

We also use the following form with repetitions. In the ring on $w_1,\ldots,w_r$, every polynomial of multidegree $(d_1,\ldots,d_r)$ is a sum of multiples of
$$
                       \prod_{j=1}^r l(w_j)^s,\qquad l\in W,         \tag{6}
$$
if $d_j\ge js$ for all $j$ in some order. The coefficient degrees are $d_j-s$. To see this, polarize the common $l$ and take the adjoint. It is proportional to $\prod_j(u\cdot\partial_{w_j})^s$ with initial receiver degree zero. The $j$th power is injective because the donor degree exceeds the receiver degree by at least $s$ before the power starts. On each finite $\mathfrak{sl}_2$ string the number of available steps in this direction is at least the initial degree difference. This is the power version of the transfer argument in [OpenAI's paper](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex), as used in [Peng, Section 2](https://hexagonmath.org/pdf/2612.00293v2#page=3).

**Coincidences at one point.** Suppose a polynomial of degree $m$ at $v$ and positive degrees $d_j$ at $w_j$ vanishes when $w_j=v$ for each $1\le j\le r$. If $m\ge r$, it is a sum of multiples of
$$
            \prod_{j=1}^r B_j(v,w_j),\qquad B_j\in\bigwedge^2 W.      \tag{7}
$$
This assertion needs the degree condition at the common point. Here is a proof including the passage to simultaneous vanishing.

On the projective space of lines in $V$ put
$$
   M_d=\ker\big(S^d W\otimes\mathcal O\longrightarrow\mathcal O(d)\big).
$$
At a line $[v]$ its fiber consists of the degree-$d$ polynomials vanishing at $v$. Thus the required polynomials are the sections of $(\bigotimes_j M_{d_j})(m)$, by intersecting the separate kernels in the fibers. These are subbundles since all the evaluation maps are locally split.

The bundle $M_d$ has a resolution with terms sums of $\mathcal O(-1-i)$ in positions $i\ge0$. In position zero its generators are the two-letter brackets times monomials of degree $d-1$ in the other point. For completeness let $R=S(W)$. Order the degree-$d$ monomials in decreasing lexicographic order. For a new monomial $p$ with largest variable index $j$, the ideal of its predecessors divided by $p$ in the sense of an ideal quotient is generated by the variables of indices less than $j$. Replacing the last variable proves one inclusion. A predecessor dividing $fp$ has an earlier increased exponent, proving the other on monomials. The new generator therefore adds a quotient $R/(x_1,\ldots,x_{j-1})(-d)$. Its Koszul resolution has shifts $d+i$ in position $i$. Lifting these free modules successively along the quotient and adding the resolution of the preceding ideal gives a resolution with the same shifts. In the first relations the lifts are the exchanges of a variable with the last variable of $p$. Sheafifying the resulting resolution of the $d$th power of the irrelevant ideal, twisting by $d$ and taking the kernel gives the assertion.

Tensor the bundle resolutions, which are locally split. After twisting by $m$ the term in position $i$ is a sum of $\mathcal O(m-r-i)$. For $i>0$ its $i$th cohomology is zero since $m-r-i\ge-i$, by [projective space cohomology](https://stacks.math.columbia.edu/tag/01XS). Successive connecting maps show that the sections in position zero surject onto the required sections. This proves (7). Extra polynomial parameters may be carried throughout by taking coefficients.

## 3. Clearing denominators in one interpolation

We first use just $r+1$ points $v_0=v,v_1,\ldots,v_r$. We seek a value at the product omitting $v$, with zero at the other $r$ products. In this section $Q_i$ omits $v_i$ from these $r+1$ points only.

Partition the indices $1,\ldots,r$ into $s$ nonempty groups. For each group take a linear functional $Z_j$ in a fresh argument, also linear separately in the points of its group, which vanishes on each point of that group. An alternating determinant with the fresh argument in its first slot has this property. Put
$$
                  D(w)=\prod_{j=1}^s Z_j(w).
$$
Thus $D(v_i)=0$ for $i>0$. For every linear form $l$ we can prescribe
$$
             G_0=D(v)\prod_{i=1}^r l(v_i)^s,\qquad G_i=0\ (i>0),     \tag{8}
$$
with coefficient degrees $s$ at every point.

**The formula.** Set $h=l+\sum_{j=1}^s z_j Z_j$ with scalar variables $z_j$ and write $l_i=l(v_i)$. For $Q\in S^r V$ use $Q(h)$ for evaluation on $h$. The required functional is
$$
 C(Q)=\frac{(-1)^s}{s!}\,l_0^{s+1}\prod_{i=1}^r l_i^s
            \,[z_1\cdots z_s]\,\frac{Q(h)}{\prod_{i=0}^r h(v_i)} . \tag{9}
$$
First suppose every $l_i$ is nonzero. At $Q_i$ the fraction reduces to $1/h(v_i)$, giving (8). To verify polynomiality expand each reciprocal as a geometric series at zero. At $v_0$ the pole order is at most $s+1$. At each other point at least one direction $Z_j$ vanishes. That reciprocal can supply at most $s-1$ different variables in the indicated coefficient. Thus its pole order is at most $s$, precisely the saving in (9). The numerator introduces no poles. Each term uses each $Z_j$ once, providing degree one at each of the last $r$ points. Factoring out one $l_i$ per denominator shows that the remaining degree at those points is $s-1$, and at $v_0$ it is $s$. This proves the coefficient degrees. The identities now extend to every choice of points and $l$.

**Saving an entire group.** Apply (7) to a prescribed $G_0$ that vanishes on each coincidence with $v$. Handle one product of brackets at a time. Average the product in (7) over permutations of $w_1,\ldots,w_r$ with $w_j=v_j$, holding its polynomial multiplier fixed. This average is the value on $Q_0$ of the symmetric product of the linear forms $B_j(v,-)$. At any other $Q_i$ that value is zero because one argument is $v$. The polynomial multiplier is allowed as a coefficient.

The difference from this average is a sum of differences from interchanging two assignments, by decomposing permutations into transpositions. For the two affected slots the factor is
$$
               B(v,w)B'(v,w')-B(v,w')B'(v,w).
$$
As an alternating form in $(w,w')$ this is the contraction of $B\wedge\iota_v B'$ with $v$, where $\iota_v B'=B'(v,-)$. Expanding the three-form in a fixed basis writes the factor as a sum of alternating determinants on $(v,w,w')$ times linear forms in $v$. These terms have just $s=r-1$ groups, one pair and the other indices singletons. In particular only the differences require (9).

Suppose the residual multiplier degrees at the other points are $d_j-1$, with $d_j-1\ge j(r-1)$ in some order. Apply (6) with $s=r-1$ to these residual degrees, leaving the center untouched. Now (9) lifts each term. At the center the degree beyond $r-1$ includes the extra linear form just obtained. For $r=1$ the average alone suffices. We have proved the required interpolation at one point.

## 4. From one prescribed point to all points

Take a compatible tuple in (1). Process $v_0,\ldots,v_k$ in the order in (3), subtracting the values already produced. Suppose the residual is zero at the indices less than $r$. Its value at index $r$ vanishes whenever $v_r$ coincides with an earlier point, by (2).

Temporarily take just $v_r$ and the $r$ earlier points, treating later points as parameters. Section 3 lifts this value with zero at the earlier indices. Indeed $m_r\ge r$ and, numbering the earlier points in reverse order by $j=1,\ldots,r$, their residual degrees after the brackets are
$$
                        m_{r-j}\ge (k-r+j)(k-1)\ge j(r-1).
$$
At $r=0$ simply take the desired value as a scalar. In either case we have a symmetric $r$-linear form with polynomial coefficients of degrees $m_l+1$ in the later points $v_l$. By the first contraction argument in Section 2 it is the result of inserting those later points into a symmetric $k$-linear form. Indeed $m_l+1\ge k$ suffices. This preserves the new value and every earlier zero. Subtraction and induction prove the first part of Theorem 1.

**Full height.** To test types with $k+1$ rows we may work in dimension $k+1$, by stability of the multiplicity maps on increasing the number of letters. In fact we can lift an arbitrary multiple of the determinant $D=\det(v_0,\ldots,v_k)$ at any one index $i$, with zero at all other indices. Let the desired value be $D R$. There is a symmetric $k$-linear form $H$ with $H(Q_i)=R$, by Section 2 since the other degrees of $R$ are $m_j\ge k$. Its coefficient degree at each point is $m_j-1$, including at $i$. Write $Z(w)$ for $D$ with $v_i$ replaced by $w$. Use the symmetric form
$$
 \begin{aligned}
 C(w_1,\ldots,w_k)={}&D H(w_1,\ldots,w_k)\\
    &-\sum_{p=1}^k Z(w_p)
                H(w_1,\ldots,w_{p-1},v_i,w_{p+1},\ldots,w_k).
 \end{aligned}                                                     \tag{10}
$$
At $Q_i$ every subtracted term is zero. At another product exactly the term evaluating $Z$ at $v_i$ cancels the first term. All coefficient degrees are correct. By the matrix Cauchy decomposition the entire part of length $k+1$ is divisible by $D$. One can also see this on products of highest minors since the first column has height $k+1$. This proves the last assertion of Theorem 1.

## 5. A rectangular obstruction and its symmetry

**Theorem 2.** Let $k\ge2$, $q\ge1$ and $m_i=qk$ for every $i$. Put $c=q(k+1)+1$. On the type $(c^k)$ the target of (1) has multiplicity $k+1$, all compatible. Its multiplicity in the cokernel is one when $q=1$ and $k$ is odd, and zero otherwise. The exceptional line has the sign action on the labels.

Work in dimension $k$ and put
$$
 d_i=(-1)^i\det(v_0,\ldots,\widehat v_i,\ldots,v_k),\qquad
                      D=\prod_{i=0}^k d_i .
$$
Thus $\sum d_i v_i=0$. The type in question is the one-dimensional determinant character of exponent $c$ on the letters. Every tuple of this type has the form
$$
                        G_i=b_i d_i D^q\,                             \tag{11}
$$
for arbitrary constants $b_i$. Indeed the displayed polynomial has the required degrees and character, and is nonzero at a generic frame. Its ratio with any other polynomial of the same kind is invariant under changes of basis and independent rescalings of the points. These operations act transitively on the open set where every $d_i$ is nonzero. Every pairwise coincidence kills at least one factor of $D$ since $k\ge2$.

**Coordinates on a frame.** By complete reducibility a lift of (11), if it exists, may have the same determinant character. For such a lift set
$$
            u=\sum_{i=0}^k t_i d_i v_i,\qquad
            P(t)=\frac{C(u^k)}{D^{q+1}} .                            \tag{12}
$$
Then $P$ is a degree-$k$ polynomial independent of the generic frame. Indeed a change of points by a common matrix $g$ transforms $u$ to $\det(g)g u$. The exponent is $c+k=(q+1)(k+1)$ in the numerator and denominator. Independent rescalings cancel by $m_i+k=(q+1)k$. Also $P$ is invariant under translating all $t_i$ together.

The exact condition on $P$ besides translation invariance is
$$
                            \deg_{t_i}P\le q+1\quad\text{for all }i. \tag{13}
$$
To verify this set $t_j=0$ and solve for the other $t_i$ by Cramer's rule. Up to signs they are the determinants replacing $v_i$ by $u$ in the minor omitting $j$, divided by $d_i d_j$. At the divisor $d_i=0$ take $j\ne i$. The other minors are generically nonzero there. For a fixed such frame the rescaled coordinates $t_l d_l$, $l\ne j$, are independent linear coordinates on the free vector $u$. Consequently the pole order in $P$ is its degree in $t_i$ after setting $t_j=0$. This is the original degree, since translation invariance permits replacing all the arguments by $t_l-t_j$ without changing $P$. The factor $D^{q+1}$ clears exactly the allowed orders. Conversely, given (13), no pole remains on any of the pairwise nonassociate irreducible minors $d_i$. These minors contain every possible denominator, so $C(u^k)$ is polynomial. Reversing the scalings gives the required multidegrees and character. Polarization gives $C$.

The coefficient of $\prod_{j\ne i}t_j$ on the numerator in (12) is $k!\,C(Q_i)D/d_i$. Hence the tuple (11) lifts exactly when the vector $(k!b_i)_i$ occurs as the coefficients of these squarefree monomials in $P$.

**Computing the image.** For even $k$ pair the indices other than $i$ and multiply the squared differences $(t_p-t_l)^2$ over the pairs. The polynomial satisfies (13) and gives a nonzero multiple of just the $i$th coordinate. For odd $k$ and $q\ge2$ take three indices other than $i$, use $(t_p-t_l)^2(t_p-t_j)$ on them and pair the rest. Again we obtain just the desired coordinate.

Now let $k$ be odd and $q=1$. For two distinct indices $i,j$ multiply $t_i-t_j$ by paired squared differences on the other indices. This gives all differences of coordinate vectors up to nonzero constants. To see that their span is the full image it suffices to prove that the symmetrization of every $P$ is zero. Indeed the sum of the specified squarefree coefficients is unchanged by symmetrization.

In the symmetric polynomials in $k+1$ variables with exponents at most two, degrees $k$ and $k-1$ both have dimension $(k+1)/2$. Count the possible numbers of squared variables. The operator $\sum_i\partial_{t_i}$ from the former space onto the latter is surjective. To see this, homogenize each variable separately to degree two. The operator becomes a simultaneous transfer from the $t$ letters to the homogenizing letters. Its reverse is injective at degree $k-1$ by the degree difference, and the factorial metric respects the permutation invariants. The two dimensions agree, so there is no symmetric translation-invariant vector at degree $k$.

Thus (11) has the single lifting condition $\sum_i b_i=0$. Each $d_i$ transforms by the sign times permutation of the indices. The quotient therefore has character $\operatorname{sgn}^{1+q(k+1)}=\operatorname{sgn}$ in this case. This proves Theorem 2. For example at four points, with all $m_i=3$, the obstruction occurs on $(5,5,5)$. Taking all $b_i=1$ exhibits a compatible tuple with no lift.

## 6. Omitting several points

We now take $a$ points, numbered $1,\ldots,a$, and omit $q$ of them, where $1\le q\le a$. Put $p=a-q$, and for $|I|=q$ put $Q_I=\prod_{j\notin I}v_j$. For $b\ge a$ consider
$$
 \mathcal L_q:S^p W\otimes\bigotimes_{j=1}^a S^{b-1}W
          \longrightarrow \bigoplus_{|I|=q}
              \left(\bigotimes_{i\in I}S^{b-1}W\right)
                 \otimes\left(\bigotimes_{j\notin I}S^bW\right) .     \tag{14}
$$
It evaluates $C$ at each $Q_I$. The previous (1) with $k=a-1$ is the case $q=1$. We use the convention that $Q_I=1$ for $p=0$.

**Theorem 3.** Put $e=\min(q,p)$. The map (14) surjects onto every type $\nu$ with $\nu_a\ge e$ in its target. More precisely in dimension $a$ every tuple of multiples of $D^e$, for $D=\det(v_1,\ldots,v_a)$, lifts, with the values prescribed independently.

**Proof.** Work on one component $I$ at a time, with desired value $D^e R$. By Section 2 we may write $R=H(Q_I)$, since the degrees at points outside $I$ are $b-e\ge p$. The coefficients of $H$ have degree $b-1-e$ in each point. Let $Z_i$ denote the determinant with column $i$ replaced by its argument. On symmetric $p$-linear forms set
$$
 (\mathcal T_i H)(w_1,\ldots,w_p)=
    \sum_{l=1}^p Z_i(w_l) H(w_1,\ldots,w_{l-1},v_i,w_{l+1},\ldots,w_p).
$$
It adds one coefficient degree at each point. At $Q_J$ it multiplies the value by $D$ for $i\notin J$ and by zero for $i\in J$, independently of any polynomial dependence of $H$ on the points. Thus either of the operators
$$
            \prod_{i\in I}(D-\mathcal T_i),\qquad
            \prod_{j\notin I}\mathcal T_j\,                              \tag{15}
$$
isolates exactly the desired component, at cost $q$ or $p$ respectively. Products may be taken in any fixed order. Use the shorter product, with the identity for $p=0$. This proves the assertion in dimension $a$, which detects all types in the target since there are only $a$ points. The determinant description of the types follows by removing $e$ full columns in the matrix Cauchy decomposition.

**Averaging.** Symmetrizing the points is exact. Invariant tuples are determined by the value at a single subset $I$, invariant under permutations within $I$ and within its complement. On dualizing the averaged map one obtains
$$
 \begin{aligned}
  \Theta_q:S^p(S^b V)\otimes S^q(S^{b-1} V)
            &\longrightarrow S^p V\otimes S^a(S^{b-1} V),\\
  A&\longmapsto \big((L,Q)\longmapsto A(LQ,Q)\big).
 \end{aligned}                                                       \tag{16}
$$
In this display the arguments of the polynomials on the dual modules are in $W$ and $S^{b-1} W$. Equivalently interchange $V,W$ throughout (16) so the arguments belong to $V$ and $S^{b-1}V$ as in (5). To verify (16), evaluate (14) on $l^p\otimes f^{\odot a}$ and pair with the dual tensor. The marked component is $(lf)^{\odot p}\otimes f^{\odot q}$, with the two blocks ordered as in (16). Powers span. Here $\odot$ denotes multiplication in the outer symmetric algebra.

Thus $\Theta_q$ is injective on each type with $\nu_a\ge e$. For $q=1$ all invariant tuples satisfy (2) since a transposition preserves the common value at coincident points. Consequently (5) is injective in all dimensions for $b\ge B_{a-1}$. These statements compare multiplicities with extra tensor factors. In particular, at $b=a$ and $q=1$ the two sides are the adjacent ordinary pair at $(a-1,a)$ tensored with $S^{a-1}$, in reverse order of the tensor factors. We have no general cancellation of this factor in a multiplicity inequality.

**Propagation for one mark.** For fixed $a$ and $b\ge a$, it suffices to test injectivity of (5) in dimension $a-1$ at $b$ to obtain it in all dimensions at all larger degrees. Indeed Theorem 3 handles the remaining possible length $a$. In the dual picture, the next target has one slot of degree $b$ and $a-1$ slots of degree $b+1$. Section 2 with initial receiver degree zero shows it is generated from the previous target by the product of one common linear form over all slots, allowing linear combinations. Average in the unmarked slots. Such a multiplier commutes with (1) on invariant tuples, so surjectivity propagates. For example at $a=b=4$ the [symmetric test](marked.py) in three letters has rank $182$ on all $182$ columns of weight $(5,5,5)$. Every partition of $15$ of length at most three dominates this weight and hence contains it by the tableau rule. The test therefore settles (5) at order four, even though the labeled problem fails at its square.

## 7. How many letters must come from the last row?

We now use polynomial functions on $S^b V$. Let $K_{a,b}$ be the degree-$a$ equations of split forms, the kernel of the canonical map from $X_{a,b}=S^a(S^b W)$ to $Y_b=S^b(S^a W)$. The map sends $P$ to its values on products of $b$ vectors. Write
$$
            \Delta P(L,Q)=P(LQ),\qquad L\in V,\quad Q\in S^{b-1}V .
$$
For $P\in K_{a,b}$ every coefficient in $L$ belongs to $K_{a,b-1}$.

For $z\in V$ let $P^{(q)}_T$ be the $q$th derivative of $P$ at $T$. In (16), using the convention of (5), take
$$
         A_z(T,Q)=P^{(q)}_T(zQ,\ldots,zQ).
$$
The output is $\partial_{L,z}^q\Delta P$, the directional derivative in $L$. In the model of polynomials of degree $b$ in each of $a$ slots, $A_z$ amounts to differentiating once in direction $z$ at each of $q$ specified slots, up to a nonzero scalar. Indeed polarization in the two groups tests the multilinear form of $P$ on $p$ ordinary arguments and $q$ arguments divisible by $z$. Testing on powers in each argument gives exactly the indicated slot derivatives.

At $q=1$ the injectivity in (4) shows that if $\Delta P(L,Q)$ is independent of a direction $z$ in $L$, then $P$ factors through $S^b(V/\mathbb C z)$. The derivative vanishes in every direction in $zS^{b-1}V$, the kernel of that quotient. The converse is immediate. Applying this to each direction separately allows an arbitrary subspace of absent directions.

**Theorem 4.** Let $b\ge a\ge2$ and let $\lambda$ have exactly $a$ rows. Set $l=\lambda_a$. Define
$$
   r(l)=
      \begin{cases}
          \lfloor l/2\rfloor & l<a,\\
          a & l\ge a .
      \end{cases}                                                     \tag{17}
$$
If $l=1$ and $b\ge B_{a-1}$ we may use $r(1)=1$. In dimension $a$ choose coordinates with last basis vector $z$. On the entire part of type $\lambda$ in $X_{a,b}$, retaining only the coefficients of $\Delta P$ with last coordinate exponent at least $r(l)$ in $L$ gives an injection.

**Proof.** Write $q=r(l)$ and assume $q\ge1$. We first check on all highest vectors. In the slot model such a vector is
$$
                         D^l H(v_1,\ldots,v_a)
$$
with $H$ independent of the last coordinate of every slot. Indeed the determinant factor follows from the shape, and it accounts for the whole weight of the last letter. Since the cofactors $d_i=\partial_{v_i,z}D$ are also independent of this coordinate, differentiation in $q$ distinct slots gives
$$
                 l(l-1)\cdots(l-q+1)D^{l-q} H\prod_{i=1}^q d_i .     \tag{18}
$$
This is nonzero if the highest vector is nonzero. We have $l-q\ge\min(q,a-q)$ except for the stated use of (4). Hence $\Theta_q$ detects (18) by Theorem 3, or by (4) in the exception.

For the assertion on the whole type we give a direct argument. All its elements are divisible by $D^l$. Thus $A_z$ is still divisible by $D^{l-q}$ for an arbitrary vector in that type. It suffices to check that differentiation in the $q$ slots has zero kernel there. Its kernel on the type is stable under the upper triangular group on the letters since the differentiation is in the last direction, whose line is preserved on the dual space. Any nonzero stable subspace contains a highest vector, by taking a lexicographically largest weight and applying the raises. This contradicts (18). For $q=0$ ordinary extraction is injective by successive transfers from slots of degree $b$ to a receiver starting empty, as in Section 2. This proves the theorem.

**Rank.** For $q=r(l)$ every nonzero extraction of type $\lambda$ has coefficient rank at least
$$
                              \binom{a+q-1}{q}.                     \tag{19}
$$
Here the rank is across $S^a W$ and $X_{a,b-1}$. If a smaller rank occurred, the closed invariant locus of such ranks in projective space would contain a highest line. To see this, take a diagonal limit to a weight line and maximize its weight lexicographically in that locus. Any nonzero raise would give a larger weight in the locus by a unipotent limit. At a highest line the coefficient space in the receiver is spanned by monomials and closed under replacing letters by earlier ones. By Theorem 4 a monomial uses the last letter at least $q$ times. Keeping $q$ such positions free and moving everything else to the first letter gives all degree-$q$ monomials times the first letter to power $a-q$, proving (19). For more than $a$ letters the same bound follows by restricting to a suitable $a$-space, or by the highest line argument.

For instance, for even $2\le l\le b$ the highest vector $D^l\prod_i x_1(v_i)^{b-l}$ has rank exactly $\binom{a+j-1}{j}$ with $j=\min(l,a)$. For $l\ge a$ this follows from (19). For $l<a$ at most $l$ receiver letters can come from the determinant. The coefficient of the receiver monomial $x_1^{a-l}x_a^l$ is nonzero. Indeed take a matrix of determinant one with first row all ones and last cofactor row $c=(1,\ldots,1,-(a-1))$. Choose the first $a-1$ rows to span its annihilator and complete with determinant one and last row pairing to one with $c$. The coefficient in the product of the slot derivatives is $l!(b-l)^{a-l}$ times the elementary symmetric function $e_l(c)=\binom{a-1}{l}-(a-1)\binom{a-1}{l-1}\ne0$. Upper triangular closure gives the exact rank. This example concerns the whole polynomial space.

**Ordinary comparison.** Put $k_{a,b}(\lambda)=[K_{a,b}]_\lambda$, where brackets denote Schur multiplicity. Then
$$
 k_{a,b}(\lambda)\le
 \sum_{\substack{\lambda/\nu\ \text{horizontal of size }a\\
                  \nu_a\le\lambda_a-r(l)}} k_{a,b-1}(\nu).            \tag{20}
$$
Indeed an unprojected extraction of a highest vector uses exactly $\lambda_a$ last letters in total. A term of second type $\nu$ uses at least $\nu_a$ there, by the determinant factor. Each allowed strip has multiplicity one by Pieri. The projection of Theorem 4 kills every omitted block and is injective on the highest space, proving (20). This is a separate estimate from the [binary projection estimate](../marked-transfer/Binary.md#6-the-ordinary-comparison-and-the-square-kernel). Injectivity of two projections separately would not justify keeping just the intersection of their strip lists.

In particular when $\lambda_a\ge a$ only the strip consisting of $a$ boxes in the last row remains. Writing $l=ta+u$ with $0\le u<a$, we can remove this strip $\min(t,b-a)$ times, lowering the second degree by one each time. This conclusion holds for every height equal to the outer degree, without a lower bound on the gap.

Let $I_b$ be the kernel of the reverse canonical map $Y_b\to X_{a,b}$. On each type the two canonical maps have the same rank by adjunction. Consequently $[Y_b]_\lambda-[X_{a,b}]_\lambda=[I_b]_\lambda-k_{a,b}(\lambda)$. In particular (20) proves the ordinary comparison whenever the displayed sum is at most $[I_b]_\lambda$, including when none of its predecessors occurs in the smaller kernel. In general this last comparison of multiplicities is still required.

**An example with a singular square.** Use the square list of [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6(b)](https://arxiv.org/pdf/1509.03944#page=3). For $\lambda=(13,6,6,3,2)$ at $(a,b)=(5,6)$, the only square predecessor in that list is $(12,6,3,2,2)$. Its strip removes no box from the fifth row, so (20) gives zero kernel. The ordinary multiplicities are $2$ and $9$. In all, [the strip count](strips.py) starts with $339$ strips ending at $184$ five-row types and keeps $307$, excluding every predecessor at six types. Five of the six have positive input. The comparison at this order is already known by part (a) of the cited theorem.

The [square calculation](singular.py) checks the predecessor directly. Dividing by $D^2$ leaves type $(10,4,1)$ in $S^5(S^3 W)$, with multiplicity one by the raising equations. The square map therefore acts by a scalar. Evaluation on one frame gives a nonzero source value and zero after the map. Before applying any projection, extraction has $63$ nonzero receiver coefficients. All have distinct residual weights. Grouping by the fifth exponent $0,1,2$ gives $37,19,7$ respectively. The theorem guarantees detection at exponent at least one. For this vector $26$ coefficients do so.

The [reproduction guide](README.md) and [review record](REVIEW.md) give the tests of interpolation, the alternating obstruction and the two applications. Independent review and formal verification are pending.
