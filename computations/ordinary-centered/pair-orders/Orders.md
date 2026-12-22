# Pair diagonals and the last row in Foulkes transfer

Research draft of 22 December 2026. Work over $\mathbb C$. The statements below concern one transfer before full averaging. Section 5 gives a bound on the ordinary multiplicity difference. The unrestricted ordinary conjecture remains open in this work.

Let $a\ge2$, write $S^j$ for symmetric power, and put
$$
       W_j=S^j V,\qquad X_{a,b}=S^a W_b .
$$
Regard $F\in X_{a,b}$ as a polynomial on $a$ slots $v_i\in V^*$, symmetric in the slots and homogeneous of degree $b$ in each. Use the same description in ordered slots when symmetry is unnecessary. A receiver $u\in V^*$ starts empty. The transfer is
$$
 D F=\prod_{i=1}^a (u\cdot\partial_{v_i})F
          \quad\in W_a\otimes X_{a,b-1}.                         \tag{1}
$$
The order of $F\ne0$ at a pair is the smallest $r$ for which the coefficient of $t^r$ in
$$
                   F(v+tw,v,Y_1,\ldots,Y_{a-2})
$$
is nonzero as a polynomial. The symmetry makes the chosen pair immaterial. Other arguments such as earlier receivers may occur as coefficients. Throughout, an order in a transferred polynomial refers to two **old** slots. We give the zero polynomial order infinity.

**Theorem 1.** For $b\ge a$, if $F$ has positive order $r$, its transfer has order exactly $r-2$. For every $k\le \min(b-a+1,r/2)$ the successive transfers into $k$ different receivers have order exactly $r-2k$.

Here is one application. Use $a$ letters. Take $e$ to be the last coordinate direction in $V^*$, so $\partial_{u,e}$ differentiates in the last receiver coordinate. We write $X[\lambda]$ for the space of highest vectors of shape $\lambda$, taking raises from later letters to earlier ones.

**Theorem 2.** Suppose $b\ge a$, $a\ge3$, $\lambda\vdash ab$, $\lambda_a=1$ and $0\ne F\in X_{a,b}[\lambda]$. Write $p=ab-\lambda_1$ and $g=b-a$. If $\partial_{u,e} D F=0$, the order $r$ must satisfy
$$
\begin{aligned}
      r&\ge 2g+4,\qquad
      r-1 < (a-2)\min\{b-r,\ p-(a-1)r\}.
\end{aligned}                                                       \tag{2}
$$
In particular retaining the last coordinate of the receiver is injective on this highest space under either of
$$
 \boxed{\quad b\ge 2a-5,\quad
         p\le 2(a-1)(g+2)+\frac{2g+3}{a-2} .\quad}           \tag{3}
$$
The only case on the linear bound where a weak inequality would leave an obstruction is $a=b=5$. A direct calculation below covers that endpoint and its analogues. For $\lambda_a\ge2$ the [previous interpolation argument](../pointed-interpolation/Pointed.md#7-how-many-letters-must-come-from-the-last-row) already forces a last letter for every $b\ge a$. The case $\lambda_a=1$ was the exception in its general last-row estimate. We give no analogous assertion in (3) for an arbitrary number of rows below $a$.

## 1. The leading coefficient

For two equal-degree slots write the polynomial as $F(v+z/2,v-z/2,Y)$. This is even in $z$. Its first nonzero homogeneous component in $z$ is also the leading coefficient $A(v,z,Y)$ in the definition of the order, by changing $v$ by $tz/2$. Thus $r$ is even and at most $b$ by the original definition. For an alternating polynomial the same argument gives odd order.

The first two directional derivatives in (1) together become
$$
       \tfrac14(u\cdot\partial_v)^2-(u\cdot\partial_z)^2 .
$$
The part of degree $r-2$ in $z$ of $DF$ is therefore
$$
        -\left(\prod_{j=1}^{a-2} u\cdot\partial_{Y_j}\right)
                          (u\cdot\partial_z)^2 A(v,z,Y).           \tag{4}
$$
There is no lower part. Since $r\ge2$, the second derivative with independent direction $u$ is nonzero. The remaining donors have degree $b$ each. Their receiver starts with degree two and has degree at most $a-1$ before each transfer. For $E=u\cdot\partial_y$ the factorial monomial metric gives
$$
        \|EP\|^2-\|E^*P\|^2=(\deg_y-\deg_u)\|P\|^2
$$
on a fixed multidegree, by the commutator with $E^*=y\cdot\partial_u$. Hence every remaining transfer is injective, and (4) is nonzero. This proves the first assertion of Theorem 1. At step $j$ the old degree is $b-j+1$, proving the iteration. At order zero there is no assertion of a further drop.

For clarity, in two slots the summands of bidegree $(b,b)$ are the Schur modules of shapes $(2b-i,i)$, once each by Pieri. The kernel of restriction through order $i-1$ consists of the summands with second part at least $i$. Indeed on the summand with second part $q$ its highest polynomial is the $q$th power of the two-row determinant times the first coordinate to power $b-q$ in each slot, of order exactly $q$. The vanishing filtration is equivariant. Consequently an order $r$ in type $\lambda$ requires $\lambda_1\ge 2b-r$ by the Littlewood–Richardson rule.

## 2. Restrictions on the order at fixed shape

Pad $\lambda$ by zeros to length $a$ and set $l=\lambda_a$. Take a highest vector of that shape in dimension $a$. It has the form
$$
              F(v_1,\ldots,v_a)=\det(v_1,\ldots,v_a)^l H
$$
with $H$ independent of the last letter, by the matrix Cauchy decomposition or the initial minors description of highest vectors. In particular $r\ge l$. The following restrictions apply to any such highest vector of order $r$.

First,
$$
                   p\ge (a-1)r .                                   \tag{5}
$$
Set the first coordinate of each slot equal to one, leaving a polynomial $f$ of total degree $p$ in transverse vectors $y_i$. The raising equations into the first letter give invariance under simultaneous translations. Set any one $y_i=0$ by translation. This preserves a nonzero polynomial, and each of the other $a-1$ vectors has degree at least $r$ in every term, by the pair condition. In these coordinates no vector has degree above $r+\delta$, where $\delta=p-(a-1)r$. To bound an individual degree in the original $f$, translate a different vector to zero. Thus one can remove the common first-coordinate power $b-\min(b,r+\delta)$ from every homogeneous slot of $F$.

Put
$$
        d=\min(b-r,\delta),\qquad s=r-l,\qquad
        h=\#\{i:\lambda_i>l\}.
$$
If $h\le1$, necessarily $s=0$. For $h\ge2$ the following tests hold.
$$
 \begin{aligned}
             s&\le(h-1)d,\\
      \lambda_h-l&\ge 2s-(h-2)d,\\
      \lambda_{a-1}-l&\ge a\max(0,s-(a-3)d)
                                  &&\text{if }h=a-1 .
 \end{aligned}                                                       \tag{6}
$$

**Frame calculation.** Remove the common first powers just found and the determinant power $l$. The former are coprime to the determinant. The residual polynomial $R$ has degree $m=s+d$ per slot, uses only the first $h$ letters, and has order $s$ at every pair. A constant or one-letter polynomial cannot have positive order. For $h\ge2$ express one varying slot as $\sum_{i=1}^h t_i v_i$ in a basis of $h$ other generic slots, using the first $h$ coordinates. Vanishing to order at least $s$ near each basis vector forces the individual degrees in $t_i$ to be at most $m-s=d$. Indeed in the affine chart $t_i=1$ all terms of total degree less than $s$ in the other coordinates vanish. The total degree $m$ gives the first bound.

For the second bound use a direction with all coordinates nonzero in this basis, obtained by taking the $h$th coordinate vector in the original alphabet. The directional degree is at most $\lambda_h-l$, since removing first powers does not affect this weight. On the other hand every nonzero polynomial of total degree $m$ in $h$ variables of individual degrees at most $d$ has degree at least $2m-hd$ in that direction. Rescale to direction $(1,\ldots,1)$, homogenize each variable separately to degree $d$, and use the simultaneous $\mathfrak{sl}_2$ action on all the pairs of coordinates. The transfer lowering the $t$-degree is injective through power $2m-hd$ if that number is positive. This follows on each irreducible string, where a positive weight has at least that many steps toward the opposite weight. Dehomogenization returns the directional derivative. This proves the second bound.

When $h=a-1$, the exponent of every $t_i$ is also at least $e_0=\max(0,m-(h-1)d)$. The $t_i$ are ratios of maximal minors. For each $i$ this forces divisibility of $R$ by the $e_0$th power of the numerator minor, since it is irreducible and distinct from the denominator. Vary the slot used as the argument to obtain every maximal minor. These $a$ minors are pairwise coprime and each uses the last available letter once. This proves the last bound of (6).

## 3. When the last coordinate is absent

Suppose $l=1$ and $\partial_{u,e}DF=0$. Write $D^{[j]}$ for successive transfers to $j$ new receivers, one from each old slot to each receiver. The operators commute, and the receivers are symmetric. Thus $D^{[j]} F$ is independent of the last coordinate of **each** receiver. The old slots alone now carry all the raises into earlier letters from the last letter, and all the last-letter weight one. Every receiver coefficient is therefore divisible by the determinant of the old slots. For example, adding any combination of the first $a-1$ rows to the last leaves the coefficient unchanged, and it vanishes at last row zero. This implies vanishing on the dense part of the determinant hypersurface with independent first $a-1$ rows. By symmetry the order at an old pair must be at least two.

If $r/2\le g+1$, Theorem 1 reaches order zero, a contradiction. Thus $r\ge 2g+4$.

The frame calculation yields $s=r-1\le(a-2)d$ with $d=\min\{b-r,p-(a-1)r\}$. It remains to exclude equality. For $a=3,4$ the first inequality $r\ge 2g+4$ already gives $r\ge b$ or more. At equality $r=b$, (6) would require $s=0$, which is impossible. Assume $a\ge5$.

Suppose $s=(a-2)d$. Then $d>0$ and $h=a-1$ by (6). The argument with minors in Section 2 forces the residual polynomial $R$ to contain each signed maximal minor to power $d$. Each slot already has its full degree $(a-1)d$ in their product, so up to a nonzero scalar
$$
               H=\prod_i x(v_i)^{b-r-d}\prod_i d_i^d,              \tag{7}
$$
where $x$ is the first coordinate and $d_i$ denotes the signed minor on the first $a-1$ rows omitting slot $i$. The signs are those of the cofactors in the last row. They satisfy $\sum_i d_i v_i=0$ on the projected vectors. Under a slot permutation the minors are permuted and multiplied by its sign. Since $H$ alternates, both $a$ and $d$ are odd.

In the first $a-1$ coordinates take a frame with $\sum_i v_i=0$ and nonzero common cofactor $D_0$. Write $a=t+q$, $q=t+1$, and let $u$ be the sum over a subset $I$ of $t$ vectors. Choose the frame so $x(u)=0$ and every $x(v_i)\ne0$. Indeed the only relation is the sum, and both groups have size at least two. Prescribe first coordinates in each group all nonzero with sum zero, then complete the frame by adjoining rows.

In (1), two or more derivatives hitting the determinant of $F=\det\cdot H$ give identical columns and hence zero. The term with no derivative on the determinant uses no last letter in the receiver. Thus $\partial_{u,e}DF$ is the sum over $i$ of $d_i$ times the coefficient of $\prod_{j\ne i} z_j$ in $H(v_j+z_j u:1\le j\le a)$, where the $z_j$ are independent scalars. Since $x(u)=0$, the first product of (7) is a fixed nonzero scalar. After the shifts, writing $Z_I=\sum_{j\in I}z_j$ and $Z_{I^c}$ likewise, the minors are
$$
  d_i(z)=D_0
     \begin{cases}
          1-Z_{I^c},&i\in I,\\
          1+Z_I,&i\notin I .
     \end{cases}
$$
This follows by multilinearity, since at most one column can be replaced by $u$ and $u=-\sum_{j\notin I}v_j$.

Use $(w)_{\underline j}=w(w-1)\cdots(w-j+1)$. Up to a common nonzero scalar the required sum from $(1-Z_{I^c})^{td}(1+Z_I)^{qd}$ is
$$
 \begin{aligned}
 &(-1)^q (td)_{\underline{q-1}}(qd)_{\underline{t-1}}
                \big[t(td-q+1)-q(qd-t+1)\big]\\
 &\hspace{24mm}=
      (-1)^q (td)_{\underline{q-1}}(qd)_{\underline{t-1}}
                           (t-q)(ad+1)\ne0 .                        \tag{8}
 \end{aligned}
$$
In particular no equality case is lost.

The first two estimates give $2g+3<(a-2)(a-g-4)$, or $ab<2a^2-6a+5$. For $a\ge5$ this implies $b\le 2a-6$. The other estimate is immediate from $r\ge2g+4$. This proves Theorem 2.

**Whole summands and rank.** The last-coordinate test extends to the entire isotypic component of any type covered by (3) in dimension $a$. Its kernel is invariant under the upper triangular group because substituting earlier letters for later ones cannot introduce an absent last letter. A nonzero kernel would thus contain a highest vector, by taking a maximal weight. For $b\ge2a-5$ the same reasoning together with [Pointed, Theorem 4](../pointed-interpolation/Pointed.md#7-how-many-letters-must-come-from-the-last-row) gives injectivity on the sum of all components with $a$ rows.

For $a\ge3$ and $b\ge\max(a,2a-5)$ each nonzero element of that sum has transfer of matrix rank at least $a$ across $W_a$ and $X_{a,b-1}$. If the element belongs to $K_{a,b}$ as defined in Section 5, the rank is at least $a+2$. These rank assertions are valid also in larger letter spaces. Indeed, if a smaller rank were attained, the closed invariant projective locus of ranks up to that value would contain a highest line. One can take a diagonal limit to a weight line, then a unipotent limit to the highest nonzero term of a raise until no further raise is possible. Such a line uses only the first $a$ letters. Its coefficient space in the receiver is stable under upper triangular substitutions, hence is spanned by monomials closed under replacing letters by earlier ones. The test just proved supplies a monomial using letter $a$. This forces all $a$ monomials in $x^{a-1}V$ on those letters, where $x$ is the first letter. In the kernel case [the tangent estimate, Theorem 2](../tangent-transfer/Tangent.md#2-one-multiplication) requires a monomial outside $x^{a-2}(xV+yV)$, with $y$ the second letter. This supplies both that monomial and $x^{a-2}y^2$ by closure. They are distinct and additional, as required.

## 4. Several receivers and the number of last letters

There is a useful bound even when $l>1$. Let $q(F)$ be the largest exponent of the last receiver coordinate in $DF$. If $l>0$, then for each $1\le j\le\min(r/2,g+1)$,
$$
                    l\le j q(F)+r-2j .                              \tag{9}
$$

To see this, in $D^{[j]}F$ the last-coordinate degree in the receivers together is at most $j q(F)$ by commutation and symmetry. Decompose the old slots into irreducibles under their own letter group. Each surviving component of shape $\nu$ has $\nu_a\ge l-jq(F)$. Indeed take the highest total last-coordinate degree of the receivers in that component. All old-slot coefficients there are killed by each raise from the last letter since the corresponding receiver raise could only contribute from a higher degree. The last-letter degree in the old slots of each nonzero such coefficient is exactly $\nu_a$. One can see this by maximizing its weight further with the raises among the earlier letters. They preserve the common kernel of the last-letter raises, and reach a highest vector in the old summand. This argument uses projections on the old slots commuting with the letter group. Every old summand is divisible by the old determinant to power $\nu_a$, by the matrix Cauchy decomposition. Theorem 1 therefore gives (9).

In particular, if $r\le 2(g+1)$, taking $j=r/2$ forces some nonzero component of the iterated transfer with no last row left in the old slots. At that step one can simply restrict two old slots to be equal. Their common value and the other $a-2$ old slots give at most $a-1$ rows by Pieri. All later transfers preserve this upper bound on the number of old rows, again by Pieri. This assertion requires $r>0$. At $r=0$ the original vector already has fewer than $a$ rows if it is of a single type.

## 5. The ordinary comparison

The canonical map $C_{a,b}:X_{a,b}\to X_{b,a}$ evaluates a polynomial of outer degree $a$ on products of $b$ linear forms. Write $K_{a,b}$ for its kernel. Polarizing the input shows that (1), up to $b^a$, sends a polynomial $P$ to $(u,Q)\mapsto P(uQ)$ with $Q$ of degree $b-1$. Thus transfers send $K_{a,b}$ into $W_a\otimes K_{a,b-1}$. With tensor averaging the reverse canonical map is the adjoint since it reverses the two groupings of tensor positions. The ordinary target multiplicity minus the source multiplicity at $\lambda$ is exactly
$$
      [K_{b,a}]_\lambda-[K_{a,b}]_\lambda ,
$$
where brackets with a subscript denote Schur multiplicity.

Write $K^{\ge r}_{a,b}$ for the subspace of order at least $r$ at an old pair and $G^r_{a,b}=K^{\ge r}_{a,b}/K^{\ge r+2}_{a,b}$ for even $r\ge0$. Here the order is on the polynomial in slots, independently of its order of vanishing on products of forms in the coefficient model. Theorem 1 gives injections
$$
             G^r_{a,b}\ \longrightarrow\
                 S^j W_a\otimes G^{r-2j}_{a,b-j},
 \qquad 1\le j\le \min(g+1,r/2).                                    \tag{10}
$$
Indeed transfer on each term of the filtration drops the order by at most two, and on its first nonzero coefficient the drop is exact. The receivers are separately symmetric as a group. Taking the associated graded does not require a splitting preserved by the transfer.

For $l>0$ let $\mathcal R$ consist of even integers $l\le r\le b$ with $r\ge 2b-\lambda_1$ satisfying (5) and (6), including the rule for $h\le1$. Then
$$
 [K_{a,b}]_\lambda\le
 \sum_{r\in\mathcal R}
    \min_{1\le j\le\min(g+1,r/2)}
            [S^j W_a\otimes G^{r-2j}_{a,b-j}]_\lambda .             \tag{11}
$$
This follows by adding the graded multiplicities. The ordinary comparison holds whenever the right side is at most $[K_{b,a}]_\lambda$. An individual term with $j=1$ uses only horizontal strips of size $a$ and the indicated preceding order. Theorem 2 gives a separate one-step bound at $l=1$ under (3) by retaining only predecessors without an $a$th row. Indeed a last letter in the receiver leaves no last letter in the old slots. Separate injectivity estimates need not hold on the intersection of their lists.

At arbitrary height the same argument bounds the positive-order part by the corresponding sum, with the order-zero multiplicity still to be included. There is no general bound here proving the required sign in (11).


## 6. The square of order five

We use [Cheung, Ikenmeyer and Mkrtchyan, Theorem 6(b)](https://arxiv.org/pdf/1509.03944#page=3) for the eight constituents of $K_{5,5}$, each of multiplicity one. The [calculation of their pair orders](profiles.py) gives
$$
       G^0_{5,5}=\mathbf S_{(14,7,2,2)}V,\qquad
       G^2_{5,5}\simeq K_{5,5}/\mathbf S_{(14,7,2,2)}V,\qquad
       K^{\ge4}_{5,5}=0 .
$$
In particular the other four-row constituent $(9,7,6,3)$ has order two. The two four-row types have different orders.

**How the orders were certified.** The highest bases use the products of minors in [the fixed derivatives note](../square-flags/Operators.md#5-the-eight-missing-copies-at-order-five). To identify the kernel on a multiplicity space of dimension $m$, evaluate the images of its basis on $m$ lists of five vectors. In each monomial of the ordered slot model a slot with exponents $\beta$ contributes the coefficient of that word in the product of the five linear forms times $\prod_i\beta_i!$, omitting a common denominator $5!$. The resulting integer matrix has determinant zero and a nonzero cofactor of size $m-1$. Thus the sample kernel has dimension one and equals the true kernel by the cited decomposition. At $m=1$ the empty cofactor is one. The [record](profiles.txt) gives a primitive integer vector in the specified basis. The program then expands the entire pair substitution until its first nonzero coefficient. Two distinct ordered positions are selected in every orbit representative in all $5\cdot4$ ways, with multiplicities. The others remain symmetrized.

**Full-height test at $(5,6)$.** Start with the five-row shapes obtained by adding a horizontal strip of size five to one of those eight types. Of 184 shapes, 148 occur in the source. For each shape let the cost be the smaller of its source multiplicity and the number of retained predecessors. Here are the [counts](strips.txt).

| Test | Positive-source shapes with no remaining predecessor | Total cost over the 148 shapes |
| --- | ---: | ---: |
| All strips | 0 | 249 |
| Previous last-row rule alone | 5 | 242 |
| Pair orders with (5) and (6) | 52 | 132 |
| Pair orders with the strengthened last-row rule | 63 | 100 |

For the third line we use $j=1$ of (11). The only possible input orders are two and four. An order-two vector requires the order-zero predecessor $(14,7,2,2)$, and the order-four subspace transfers entirely into order two. This gives the sum bound regardless of whether an order-two vector also has transferred terms of higher order.

Here is why the fourth line permits a simultaneous restriction. Let $L$ be the list of strips removing at least one last-row box for $l=1$, or at least $\lfloor l/2\rfloor$ such boxes for $2\le l<5$. The latter cases suffice for the list. Projection to $L$ after transfer is injective, by (3) and the cited interpolation result respectively. Indeed a predecessor with last row $c$ needs at least $c$ last letters in the old slots. On the **subspace** of order at least four every transferred term has order at least two, and all seven such predecessors have exactly order two. Thus one can bound this subspace by their intersection with $L$. On the **quotient** of order two the only candidate is $(14,7,2,2)$, which already belongs to $L$ whenever it is a predecessor. This proves the combined bound, without inferring an intersection rule for arbitrary projections.

Part (a) of the same published theorem already proves injectivity at $(5,6)$. The test uses part (b) only as input. The remaining positive costs are upper bounds on a kernel known to be zero. They measure what the method leaves undecided.
