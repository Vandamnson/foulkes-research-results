# Centered frames and the differential order of Foulkes transfers

Research draft of 20 December 2026. Characteristic zero. Independent review is pending. The ordinary conjecture remains open.

## 1. What must a transfer accomplish?

Let $2\le a<b$, $k=b-a$, $N=ab$ and $S^j=\operatorname{Sym}^j$. Ordinary Foulkes asks for a $\mathrm{GL}(V)$-equivariant injection
$$
             X=S^a(S^b V)\ \longrightarrow\ Y=S^b(S^a V).
$$
We take $V$ of dimension $b-1$ over $\mathbb C$. This sees every type in $X$, by Pieri. Multiplicities in this range are the stable ones by the Schur functor decomposition of tensor space. Use vector arguments in $V^*$.

We put both spaces in a single coordinate ring $R$ on $b$ vectors $y_1,\ldots,y_b$ with $\sum_i y_i=0$. Let $I_i$ be the ideal of $y_i=0$. In degree $N$ the following descriptions are exact.
$$
 \begin{aligned}
 X &\simeq \left(\bigcap_{i=1}^a I_i^b\right)_N^{S_a\times S_k},\\
 Y &\simeq \left(\bigcap_{i=1}^b I_i^a\right)_N^{S_b}.
 \end{aligned}                                                     \tag{1}
$$
The first description retains a choice of occupied sites. A transfer has to change both the orders of vanishing and the permutation symmetry. Section 2 gives the isomorphisms for all orders and degrees. Section 3 realizes the ordinary slot operators as first-order differential operators on these spaces.

**Theorem A.** Sum the input over all choices of the $a$ occupied sites, producing $JX\subset R_N^{S_b}$. The map $J$ is injective for every $a<b$. If $k\ge2$ then $JX\cap Y=0$. If $k=1$, the intersection is exactly the image under $J$ of the sum of input types with last part $\lambda_a\ge a$, padding by zeros.

For the quantitative result, take a polynomial $f(x_1,\ldots,x_a)$ in $X$. A construction of order at most $r$ is a sum of terms
$$
         p(y)\,(\partial^\alpha f)(y_{i_1},\ldots,y_{i_a}),
   \qquad |\alpha|=\deg p\le r,\qquad i_1,\ldots,i_a\ \text{distinct}.       \tag{2}
$$
Here $p$ is homogeneous and the partial derivatives use arbitrary coordinates. This includes slot permutations, averaging and any sequence of at most $r$ elementary transfers, by the product rule. The definition allows arbitrary coefficients in the sum. A general linear change mixing the sites before evaluation has a cost in this model.

**Theorem B.** Suppose a construction (2) takes $\prod_{i=1}^a\ell(x_i)^b$ to a nonzero multiple of $\prod_{j=1}^b\ell(y_j)^a$ for a nonzero $\ell\in V$. This is necessary for any equivariant injection into $Y$. Then
$$
 \boxed{\quad r\ \ge\ (2-\sqrt3)(1-5/b)\,a(b-a),\qquad
                     r\ \ge\ a(b-a)/10 .\quad}                         \tag{3}
$$
There is a more precise bound for each grouping of the sites. In particular for all $k$ we have $r\ge k(a-k)$, useful when $k$ is small. For $b=a+1$ the exact minimum on the one-row representation is $a-1$. Every output polynomial then lies in the span of restrictions of multidegrees obtainable by $a-1$ moves. This spanning assertion does not produce a single map on $X$. Section 6 exhibits the failure of a natural such map.

The marked transfer of [Common refinements](../common-refinements/Refinements.md) uses $ak$ derivatives. It is injective before output averaging and has a known kernel after averaging in the adjacent family. Theorem B shows that even allowing arbitrary cancellations on centered frames, a uniform injection in model (2) needs order comparable to $ak$. This leaves room for changes in the choice of operator or in the realization of the source.

## 2. Recovering a polynomial from its centered restriction

For this section use $n$ sites and $\dim V=n-1$, $n\ge2$. Let $R$ be their centered ring as above. Write $A$ for the ring on independent vectors $x_i$ and $A_{\mathbf c}$ for the component of multidegree $\mathbf c$. A negative entry gives the zero space. Put
$$
 H_d(\mathbf m)=\left(\bigcap_i I_i^{m_i}\right)_d,\qquad
       e=d-\sum_i m_i,\qquad c_i=m_i+e,\qquad m_i\ge0 .
$$
Use the signed minors $p_i=(-1)^{i-1}\det(x_1,\ldots,\widehat x_i,\ldots,x_n)$ in fixed coordinates. They satisfy $\sum_i p_i x_i=0$ and on centered frames all equal a single polynomial $\Delta$. Put $B=(p_1,\ldots,p_n)\subset A$.

**Frame formula.** There is a linear isomorphism
$$
 \begin{aligned}
 H_d(\mathbf m)&\longrightarrow (B^{\max(e,0)})_{\mathbf c},\\
 g&\longmapsto
 \Phi_{\mathbf m}(g)(x)=
       \frac{g(p_1x_1,\ldots,p_nx_n)}{\prod_i p_i^{m_i}} .
 \end{aligned}                                                        \tag{4}
$$
Its inverse is $G\mapsto\Delta^{-e}G|_{\sum y_i=0}$. Passing from $g$ to $G$ adds a factor $\det(V)^e$ to the representation and twists by $\operatorname{sgn}^e$ under permutations preserving $\mathbf m$. For $e\ge0$ the right side consists exactly of all types with last part at least $e$.

**Proof.** Membership in $I_i^{m_i}$ separately supplies a factor $p_i^{m_i}$ in the numerator. The minors are pairwise coprime. Indeed a common factor of $p_i,p_j$ is independent of both slots, and expanding in slot $j$ forces it to divide every maximal minor on the other $n-2$ columns. For each row one of those minors is independent of that row. Their common factors must therefore be constant. Thus the quotient is polynomial. Scaling $x_i$ scales every vector in the numerator, and every denominator minor except $p_i$. This gives $c_i$. The transformation laws of the minors give the two twists. On centered inputs the quotient agrees with $\Delta^e g$ on the open set $\Delta\ne0$, proving injectivity.

For $e\ge0$, the determinant twist puts every image type in the indicated range. To see that this range equals $B^e$, use the matrix Cauchy decomposition for the two general linear groups on letters and slots. In each summand a joint highest vector is a product of leading minors with sizes the column lengths of the diagram. At least $e$ full columns put that vector, and hence the whole summand, in $B^e$. Conversely the generators of $B^e$ have the common letter character $\det(V)^e$, so multiplication cannot give a shorter last row. Taking a slot weight gives the multidegree assertion.

For $e\ge0$, express $G$ as a sum of terms $\prod_i p_i^{u_i} F$ with $\sum_i u_i=e$, taking the required multidegree term by term. Then $F$ has degree $m_i+u_i$ at each site. The proposed inverse just restricts these $F$ and adds them, giving an element of $H_d(\mathbf m)$. For $e<0$ the inverse multiplies the centered restriction by $\Delta^{-e}$. This restores the orders, since $\Delta$ lies in every $I_i$ by choosing a minor containing site $i$. In either case the degree is $\sum c_i-(n-1)e=d$. Finally multihomogeneous polynomials are determined by restriction to centered tuples. A generic independent tuple can be rescaled to such a tuple using the nonzero $p_i$. This proves surjectivity.

At $e=0$ the inverse to (4) is ordinary restriction, proving (1). More generally the proof yields
$$
    H_d(\mathbf m)=\left(\prod I_i^{m_i}\right)_d
                \qquad(d\ge\textstyle\sum m_i).
$$
This last equality also follows from the primary decomposition of products of linear ideals due to Conca and Herzog, as stated by [Bruns and Conca, Theorem 6.2](https://arxiv.org/pdf/1602.07996). Any proper subcollection of the sites is independent, so the sum-ideal conditions on fewer than $n-1$ sites follow from the individual ones. The homogeneous maximal ideal condition is met in the displayed degrees. Formula (4) also describes the lower degrees and the actual change of variables.

## 3. A graded algebra and its transfers

Keep the separate orders as formal labels by placing $H_d(\mathbf m)z^{\mathbf m}$ inside $R[z_1,\ldots,z_n]$. Their direct sum is an algebra. The maps in (4) are multiplicative if the target keeps $e$ as a formal integer degree, sending $gz^{\mathbf m}$ to $\Phi_{\mathbf m}(g)t^e$ in $A[t,t^{-1}]$. Indeed $e$ adds and the denominator factors multiply. The image in degree $(\mathbf c,e)$ is exactly (4) when $c_i-e\ge0$. At $e=0$ this recovers the whole independent polynomial ring.

For $i\ne j$, $m_i\ge1$, set $\mathbf m'=\mathbf m-\varepsilon_i+\varepsilon_j$. In the centered ring the operator
$$
 L_{ji}^{\mathbf m}=y_j\cdot(\partial_{y_i}-\partial_{y_j})+m_j
 \quad\text{takes}\quad H_d(\mathbf m)\longrightarrow H_d(\mathbf m').
                                                                    \tag{5}
$$
The difference of derivatives is tangent to the sum-zero space. At $i$ the order can drop by at most one. At $j$ the Euler term cancels the component of degree $m_j$ in a normal expansion. More explicitly, eliminate $y_i$ and differentiate in $y_j$ holding the other remaining sites fixed. The operator becomes $m_j-y_j\cdot\partial_{y_j}$. All other required orders are preserved.

Write $E_{ji}=x_j\cdot\partial_{x_i}$. Then
$$
            \Phi_{\mathbf m'} L_{ji}^{\mathbf m}=E_{ji}\Phi_{\mathbf m}.
                                                                    \tag{6}
$$
In fact $E_{ji}p_j=-p_i$ and the other minors are killed. Differentiating the numerator in (4) changes its arguments $i$ and $j$ by $p_i x_j$ and $-p_i x_j$. The logarithmic derivative of the reciprocal denominator supplies $m_jp_i/p_j$. Factoring $p_i/p_j$ out of both terms changes the denominator to the correct one for $\mathbf m'$.

Consequently the entire slot action at $e=0$ lives on the graded algebra, with zero action when the donor is empty and diagonal operators given by the degrees. It includes each transfer $\mathfrak{sl}_2$. For example a transfer from $i$ to $j$ is injective when $m_i>m_j$. In independent variables with factorial monomial norms squared, the difference of the squared norms of $E_{ji}G$ and $E_{ij}G$ is $(m_i-m_j)\|G\|^2$ by the commutator. In the centered realization it is essential to retain the order labels through these steps. Forgetting them and averaging is a separate operation.

## 4. The first nonzero term of the averaged input

For symmetric $f$ of degree $b$ in each of $a$ slots let
$$
             J_n f=\sum_{|S|=a} f(y_S),\qquad \sum_{i=1}^n y_i=0,
                                                                    \tag{7}
$$
where $n\ge a+1$. Use $J=J_b$. At $n=a+1$ work first in dimension $a$. The $a$ occupied arguments of $f$ are independent. Let $t$ be the largest power of their determinant dividing a nonzero $f$.

**Order at the omitted site.** The unaveraged $f$ vanishes to order exactly $t$ along $\sum_{i=1}^a y_i=0$. Indeed order at least $s$, for $0\le s\le b$, requires membership in $H_{ab}(b,\ldots,b,s)$ on the $a+1$ sites. In (4) the excess is $-s$, and the inverse describes precisely $\Delta^s$ times a polynomial of degrees $(b-s,\ldots,b-s,0)$. Order greater than $b$ is impossible by the negative degree in (4).

Fix an omitted site. Every summand of (7) except the one omitting this site vanishes there to order at least $b$. Thus $J_{a+1}f$ has order exactly $t$ when $t<b$. For $t=b$ the input is a scalar multiple of a determinant power and symmetry requires even $b$. All $a+1$ summands then agree on the centered frame and the sum is nonzero. This proves injectivity and the order formula at $n=a+1$. Injectivity extends to larger dimensions by restricting to every $a$-dimensional subspace, since any $a$ arguments lie in one such subspace.

For $n>a+1$ putting the final site equal to zero gives exactly $J_{n-1}f$. This proves injectivity by induction. It also shows that for $b>a+1$ a nonzero $J_b f$ has order zero at each site. At $b=a+1$ its order is $t$, and the subspace divisible by $\Delta^a$ consists of the types with $\lambda_a\ge a$ by the square matrix version of the Cauchy argument in Section 2. This proves Theorem A.

In particular order zero cannot suffice even on the one-row representation. To see this, average (2) over the output sites. At order zero the result is proportional to (7) for $f=\prod_i\ell(x_i)^b$, which is outside $Y$ since $t=0$ in the adjacent case.

## 5. Grouping the sites

We prove (3). The one-row type $(N)$ occurs once on each side. For a highest letter $\ell$ the two products in Theorem B span the corresponding highest lines. This follows directly by using only that letter. Equivariance extends the test to any nonzero $\ell$.

Set $y_i=u_i v$ for $\ell(v)=1$ and $\sum_i u_i=0$. For a monomial $u^\alpha$ of total degree $N$ define
$$
    d_S(\alpha)=\sum_{i\in S}(b-\alpha_i)_+,\qquad
    d(\alpha)=\min_{|S|=a}d_S(\alpha).
$$
This counts the fewest letters moved from the profile $b$ on $S$ and zero elsewhere, minimized over $S$. Evaluating a term of (2) on the prescribed input gives a sum of monomials with $d(\alpha)\le r$. Each derivative removes one letter from its donor. Expanding the coefficient polynomial distributes the same number of letters. We therefore need to express $(u_1\cdots u_b)^a$ on $\sum_i u_i=0$ using only these monomials.

**Grouping bound.** For any splitting $b=s_1+\cdots+s_g$ with $s_j\ge2$,
$$
     r\ \ge\ \min_{\substack{0\le n_j\le s_j,\ n_j\ \mathrm{integral}\\
                              \sum_j n_j=a}}
                  \frac12\sum_{j=1}^g |bn_j-a s_j| .                  \tag{8}
$$
In each group $j$ put the $u_i$ equal to fixed nonzero scalars summing to zero, all multiplied by a common indeterminate $w_j$. The desired product is a nonzero multiple of $\prod_j w_j^{as_j}$. At least one term must have those degrees. If $n_j$ donors are placed in group $j$, the starting degree there is $bn_j$. Each move can correct at most one unit of total deficit. This proves (8). The same argument works for vector inputs whenever the output survives on tuples centered separately within each group and has the required group degrees.

**Two sizes suffice.** Put $x=a/b$. For $q=2,3$ let $f_q=qx-\lfloor qx\rfloor$ and $c_q=f_q(1-f_q)/q$. Take as many groups of size $q$ as possible, adding any leftover sites to the last group. Let $m_q$ be the number of groups of size exactly $q$. For any integer $n$ the chord between the two neighboring integers of $qx$ gives
$$
    \tfrac12|n-qx|\ \ge\ f_q(1-f_q)+(\tfrac12-f_q)(n-qx).
$$
For the exceptional group use $\tfrac12|n-sx|\ge(\tfrac12-f_q)(n-sx)$. Since the signed errors sum to zero, (8) gives
$$
     r\ge b\,m_q f_q(1-f_q)= b^2 (q m_q/b)c_q .
$$
Here $q m_q\ge b-5$. For $b\ge6$ also $q m_q/b\ge3/8$. Indeed the estimate for pairs follows from $2m_2\ge b-3$. For triples write $b=3h+j$ with $h\ge2$, $0\le j\le2$ and use $3(h-1)/(3h+2)\ge3/8$.

It remains to check the elementary inequality
$$
                 \max(c_2,c_3)\ge (2-\sqrt3)x(1-x).                  \tag{9}
$$
By symmetry take $0<x\le1/2$. The ratio $c_2/(x(1-x))=(1-2x)/(1-x)$ decreases. Up to $x=1/3$ it is at least $1/2$. From $1/3$ to $1/2$, $c_3/(x(1-x))=3-2/(3x(1-x))$ increases. The ratios coincide at $x=1-1/\sqrt3$ with value $2-\sqrt3$. This proves (9) and the first bound in (3). Since $3(2-\sqrt3)/8>1/10$ we also obtain the second bound for $b\ge6$. For $b\le5$ use $r\ge1$ from Section 4 and $a(b-a)\le6$.

## 6. An exact adjacent threshold

We now show $r\ge k(a-k)$ for all $b$, including odd $b$ where the pair grouping has a remainder. We only need $k<a$.

Use the factorial pairing $\langle u^\alpha,t^\beta\rangle=\mathbf1_{\alpha=\beta}\prod_i\alpha_i!$. A polynomial $P(t)$ invariant under common translation pairs to zero with the ideal generated by $\sum_i u_i$, by adjunction with $\sum_i\partial_{t_i}$. We seek such a polynomial with nonzero balanced coefficient $[t_1^a\cdots t_b^a]P$ and with all monomials of distance at least $k(a-k)$.

On a pair take $(t_1-t_2)^{2a}$. For the odd remainder we need a triple with one extra support condition.

**Triple lemma.** There is a symmetric translation-invariant polynomial $Q$ of degree $3a$ on three scalar variables, with nonzero balanced coefficient, such that no two exponents in any monomial are both greater than $a$.

**Proof.** With centered variables $t_i-\bar t$ the symmetric algebra of translation invariants is freely generated by their second and third elementary symmetric functions. This follows by splitting off the mean in the elementary symmetric polynomial ring. In degree $3a$ there are $\lfloor a/2\rfloor+1$ products, by counting $2i+3j=3a$. Restriction to $(x,y,0)$ is injective by translation. In
$$
             p(x,y)=Q(x,y,0)=\sum_j c_j x^{3a-j}y^j
$$
impose $c_j=0$ for $a<j<2a$. By symmetry these give at most $\lfloor a/2\rfloor$ conditions, so a nonzero solution exists. The identity $Q(x,y,z)=p(x-z,y-z)$ excludes simultaneous exponents greater than $a$ on $x,y$, and symmetry covers every pair.

If $c_a=0$, then $c_{2a}=0$. Hence $\partial_y^a p$ is divisible by $y^{a+1}$. Now use the symmetry
$$
             p(x,y)=p(-x,y-x)
$$
obtained by interchanging the first and third arguments and translating. Thus the derivative is also divisible by $(y-x)^{a+1}$. Its degree is $2a$, forcing it to vanish. Symmetry in $x,y$ would then give degree at most $a-1$ in each variable, impossible. Finally only $j=a,2a$ can contribute to the balanced coefficient of $p(x-z,y-z)$, giving $2(-1)^a\binom{2a}{a}c_a\ne0$.

**The distance estimate.** Take disjoint pairs, replacing the last three sites by a triple if $b$ is odd. Multiply the corresponding polynomials to get $P$. For any donor set $S$ of size $a$, write
$$
         d_S(\alpha)=\sum_{i\notin S}\alpha_i+
                               \sum_{i\in S}(\alpha_i-b)_+ .           \tag{10}
$$
This is the same distance by equality of total degrees. For a pair containing one omitted site its contribution is at least $2a-b=a-k$, and for two omissions it is $2a$. A triple with one omission and two donors has one donor with exponent at most $a$ by the lemma. The two donors can therefore retain at most $a+b$ of the $3a$ letters, again leaving at least $a-k$. With two or three omissions the contributions are at least $3a-b$ or $3a$ respectively. Thus each group pays at least $a-k$ per omitted site. This proves the lower bound by the nonzero pairing with the balanced monomial.

**Sharpness on the one-row type.** For $b=a+1$ number the receiving site $0$ and the others $1,\ldots,a$. The relation $\sum_i y_i=0$ yields
$$
   \ell(y_0)^a\prod_{i=1}^a\ell(y_i)^a
      =-\ell(y_0)^{a-1}\prod_{i=1}^a\ell(y_i)^a\sum_{j=1}^a\ell(y_j).
$$
The right side is obtained on the stated input by
$$
          U=-b^{1-a}\sum_{j=1}^a
                    \prod_{i\ne j}
                          (y_0\cdot\partial_{x_i}),\qquad x_i=y_i,
                                                                    \tag{11}
$$
where the product uses the other donors and substitution follows differentiation. Pure powers span $S^N V$, giving the asserted order on the whole one-row submodule. More generally expand an arbitrary target monomial by replacing just one of its factors at site $0$ using the same linear relation. Every resulting profile has one site of degree $a-1$, one of degree $a+1$ and $a-1$ of degree $a$. Each such profile is $a-1$ moves from the input profile. This argument concerns slot degrees only. It does not assign the tensor letters inside those degrees to input factors.

**Where the construction fails.** Even after averaging (11) over output positions, the result on all of $X$ need not lie in $Y$. For $a\ge3$ use two coordinates $X_i,Z_i$ of the arguments and take the symmetric polynomial
$$
              f=\sum_{i=1}^a Z_i^2 X_i^{b-2}\prod_{j\ne i}X_j^b .
$$
Put $(X_0,Z_0)=(s,0)$ and vary the other sites to keep the tuple centered. Every term with receiving site different from zero has order at least $a$ in $s$, since site zero then retains at least $b-1$ letters. With receiving site zero the coefficient of $s^{a-1}$ in (11) is
$$
               -\frac2b\left(\prod_{i=1}^a X_i^a\right)
                               \sum_{i=1}^a Z_i^2/X_i ,
$$
using values at $s=0$. Indeed for the summand with $Z_i^2$ the undifferentiated choice contributes $X_i$ and the other choices contribute $(b-2)\sum_{j\ne i}X_j/b$. Taking $X_1=\cdots=X_{a-1}=1$, $X_a=1-a$ and $Z=(1,-1,0,\ldots,0)$ gives a nonzero coefficient, which survives averaging. This violates (1).

Thus the graded algebra provides exact transfers before averaging, and the centered relation does save one differentiation on the one-row type. A general injection would have to meet the order conditions simultaneously on the other representations. Nothing here proves that such an injection must use the canonical routing, or rules out an injection of higher order.
