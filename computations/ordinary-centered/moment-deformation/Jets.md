# The first possible order by degree in the ordinary Foulkes comparison

[Review](Jets-review.md) · [Exact checks](jets.txt) · [Series checks](jet_identities.txt)

Work in characteristic zero. Take $3\le a<b$ and use the [centered presentation](Moments.md) in which a generator $p(f)$ has transverse degree $\deg f$ and order one. We compare the orders of the two algebras whose characters compute the ordinary multiplicities. This note concerns a single order in each transverse degree, allowing both to grow without bound.

Write

$$
 d=ka-s=(k-1)a+c,\qquad 0\le s<a,\qquad c=a-s,\qquad k\ge2 .
$$

For a tail $\rho\vdash d$, put $\rho=(d-p,\nu)$ with $|\nu|=p$. Thus $p$ counts boxes below the first row **of the tail**. The ordinary partition is $(ab-d,\rho)$ when dominant. Let $P$ be the polynomial ring on power sums of degrees $2,\ldots,a$. Both associated graded algebras are quotients of $P$. In degree $d$ the first possible order in $P$ is $k$.

**Theorem 1.** At order $k$ in degree $d$ the target relations in $P$ are contained in the source relations on the $\rho$-isotypic component if

$$
                 p\le c\qquad\text{or}\qquad 2s<a.                 \tag{1}
$$

In particular, under (1),

$$
 [\mathbf S_\rho V:\operatorname{gr}^k A(a,b)_d]
 \ \le\
 [\mathbf S_\rho V:\operatorname{gr}^k A(b,a)_d].
$$

In the second range this holds simultaneously for every tail. No condition relating $b$ to $k$ is needed. At $c=1$ the condition on $p$ matters. For $b=(k-1)a-1$ and $\rho=(b,2)$ the [separate-mark test](Moments.md) disproves inclusion, although the multiplicity inequality there holds.

Here is the count behind the proof. Remove the cap $b$ from the source, writing $A(a,\infty)=R/I_a$. For an alphabet $Y$ put

$$
 \mathcal H_{k,s}(Y)=[q^s]\,
       \prod_{i=1}^k\frac{1}{1-q^i}
       \prod_{i=1}^{k-1}\prod_{y\in Y}\frac{1}{1-q^i y}.            \tag{2}
$$

**Theorem 2.** For $c\ge2$ and $p\le c$, the multiplicity of $(d-p,\nu)$ in $\operatorname{gr}^k A(a,\infty)_d$ is $[s_\nu(Y)]\mathcal H_{k,s}(Y)$. For $2s<a$ the formula holds for every $\rho$. In particular the uncapped source, and hence the source with cap $b$, vanishes in this order if $\sum_{i\ge1} (i-1)\rho_i>s$ in these ranges.

The last assertion follows from Cauchy applied to (2). The first possible weight of $s_\nu(q,\ldots,q^{k-1})$ is at least $\sum_i i\nu_i$, by strict increase in columns. The formula is for the **uncapped** source. The cap argument in Section 5 uses the injectivity proved along with (2).

## 1. Centered sites on a formal curve

Take $V$ with letters $x,y_1,\ldots,y_m$. To every letter $v$ assign a series $V_v(t)=\sum_{i=1}^{a-1} v_i' t^i$ with independent coefficients, writing $X(t),Y_j(t)$ for the respective series. For a polynomial $f$ write $f(t)$ for this substitution. Evaluate on the $a$ sites $V_v(\zeta t)$ indexed by the $a$th roots of unity. These sites are centered. Every power sum of positive degree starts in weight at least $a$ in $t$, and its coefficient there is $a[t^a]f(t)$. Taking weight $ka$ on order at least $k$ therefore gives a well-defined map on the associated graded of the uncapped source. On $P$ the map is the substitution

$$
                     \Phi(p(f))=a[t^a]f(t).                         \tag{3}
$$

In particular it kills the initial relations. Power sums above degree $a$ have zero image in (3). They are also zero in order one of the associated graded by the centered Newton relations.

We prove that (3) detects every class in the components of Theorem 2, and also when $c=1$ and $p\le1$. For $p\le1$ this last fact works at every order. Indeed $a[t^a]X^r$ for $2\le r\le a$ are algebraically independent by triangularity, starting with $a(x_1')^a$. The forms $a[t^a]X^{r-1}Y_j$ are independent over the field of the $x_i'$ by the same triangularity. This detects all polynomials with at most one marked letter, hence the indicated highest spaces.

## 2. Relations on pairs of factors

A profile records the unordered degrees $r_i=a-\delta_i$ of the $k$ factors. Sort so that $\delta_1\le\cdots\le\delta_k$ and $\sum\delta_i=s$. Refine the order-$k$ space by profiles, taking **smaller** $\sum_i\delta_i^2$ first and breaking ties arbitrarily. A relation expressing a vector by profiles of strictly larger sum of squares kills it in this further associated graded. We can work with labeled factors and then take coinvariants for permutations of equal degrees.

**Pair assertion.** In the ranges of Theorem 2, on the component being considered, a pair of degrees $r\ge r'$ can retain only the Pieri types

$$
                   (r+r'-j,j),\qquad j\le g=r-r'.                 \tag{4}
$$

For equal degrees the odd $j$ are already absent. This assertion refers to the refinement by profiles.

Here is the construction. Set $T=r+r'$, $C=T-a\ge c$. A pair with second part $j$ can only feed a total shape with $p\ge j$ by Pieri. Suppose $j>g$ and $j\ge2$. Define

$$
             m_0=\max(0,j-C),\qquad J=j-2m_0 .
$$

If $p\le c$ then $J=j$. Otherwise we are using $2s<a$. Write $r=a-u$, $r'=a-v$, so $u\le v$ and $u+v\le s$. If $j>C$ then

$$
 J-g=2C-j-g\ \ge\ a-u-2v\ \ge\ a-2s>0 .
$$

Thus $J>g$ in all cases. We only need to treat $J\ge2$, since $J=1$ forces $g=0$ and odd $j$.

Take a forest of $m_0$ paths of two edges each and one tree of $J$ edges. The latter can have arbitrary positive bipartition sizes $l,J+1-l$, for $1\le l\le J$, by attaching leaves to the two ends of one edge. On each edge put the alternating tensor $x\otimes y-y\otimes x$ with the first end in the first color class. At a vertex multiply the incident letters into a single argument. Add $T-2j$ individual arguments $x$. Apply the distinct-site expression $M$ of [Moments, equation (2)](Moments.md) multilinearly to these arguments. There are

$$
             j+m_0+1+T-2j=T-j+m_0+1>a
$$

arguments, so this is a relation. Its linear term vanishes by alternation. The quadratic term gives a relation in the associated graded after omitting degrees above $a$.

For clarity, compute that term in slots of degrees $R,S$ with $R+S=T$, both at least $j$. Every edge must cross the two slots. Each connected tree has two possible orientations. All terms are multiples of

$$
             (x_1y_2-y_1x_2)^j x_1^{R-j}x_2^{S-j},
$$

the pair highest vector. Here subscripts denote slots. Set $A=R-j+1$, $B=S-j+1$ and denote rising factorials by $z^{\overline n}$. Up to a common nonzero factor, the coefficient is obtained from

$$
 (UV)^{m_0}(U+V)^{m_0}
   \left(U^l V^{J+1-l}+(-1)^j U^{J+1-l} V^l\right)                 \tag{5}
$$

by sending $U^i V^h$ to $A^{\overline{i-1}} B^{\overline{h-1}}$. In fact the $i,h$ vertices on the two sides are accompanied by $R-j,S-j$ individual letters, chosen in $\binom{T-2j}{R-j}$ ways. The two factorials in $M$ give $(R-j+i-1)!(S-j+h-1)!$. This gives the rule, with the extra factor $1/2$ for an unordered equal split. Flipping a path of two edges has positive sign, and flipping the last tree gives $(-1)^J=(-1)^j$.

Multiplication by $U+V$ before applying the rule multiplies the answer by $A+B+i+h-2$ on a homogeneous input of degree $i+h$. This is a nonzero constant on the line $R+S=T$. Removing $(UV)^{m_0}$ contributes the positive common weight $A^{\overline{m_0}}B^{\overline{m_0}}$ and shifts $A,B$ by $m_0$. The unsymmetrized terms for $1\le l\le J$ now give a basis of polynomials of degree at most $J-1$ on this line. Indeed at $A+m_0=0,-1,\ldots,-(J-1)$ the evaluation matrix is triangular with nonzero diagonal. The other shifted coordinate is positive at all these test points.

Consequently, apart from nonzero weights at the splits, the relations span the polynomials in $R-S$ of parity $j$ and degree at most $J-1$. By interpolation in $(R-S)^2$, they can prescribe arbitrary values at the nonnegative gaps up to $g$, of the parity of $T$, omitting zero for odd $j$. Indeed $g<J$, and in the odd case one divides by the nonzero gap first. Thus the specified pair vector can be expressed using only strictly larger gaps. Each such change strictly increases the sum of squares of the full profile. Multiplying by all other slots and using equivariance proves (4). The case $j=1>g$ was already absent.

## 3. Counting with consecutive differences

First suppose $p\le c$ and $c\ge2$. In every profile $r_i\ge c\ge p$. Dehomogenize each slot by setting $x_i=1$ and writing $w_i$ for its vector of marked letters divided by $x_i$. In marked degree $p$ there is no individual degree restriction left. The highest equations from the marked letters into $x$ are exactly invariance under translating all $w_i$ by a common vector. Such a polynomial is a polynomial in the independent differences

$$
                         w_{i+1}-w_i,\qquad 1\le i<k.
$$

Highest equations among the marked letters themselves can be imposed at the end by taking the Schur character in $Y$. Complete reducibility allows taking these highest spaces before passing to a quotient.

A product containing more than $\delta_{i+1}-\delta_i$ entries of the $i$th difference dies in the refined quotient. On homogenizing, each entry is a two-by-two minor between the indicated slots, with the $x$ row first. The homogenization is possible term by term, since the degree at each slot needed by a product of $p$ differences is at most $p$. A product of $j$ such minors on one pair uses only pair types with second part at least $j$. For instance multiplication from $j$ exterior squares and the remaining single letters gives first row at most $r_i+r_{i+1}-j$ by Pieri. Apply (4).

The character of possible survivors for this profile is thus at most

$$
             \prod_{i=1}^{k-1}\sum_{u=0}^{\delta_{i+1}-\delta_i} h_u(Y)
$$

in the indicated marked degree. We may ignore any additional losses from equal-slot symmetries. Sum over profiles by writing
$s=k\delta_1+\sum_{i<k}(k-i)(\delta_{i+1}-\delta_i)$. Independent geometric series give precisely the upper bound (2).

**Large marked degree when $2s<a$.** To justify the count for arbitrary $p$, it remains to show that $p>s$ gives zero. Fix a profile. In the ordered tensor product the highest vectors are spanned by products of column minors of shape $\rho$ with the given multidegree. This is the matrix realization by products of highest minors, or follows by antisymmetrizing each column before symmetrizing the slots. A column of height $h$ uses $h$ distinct slots and the first $h$ rows. It contributes $h-1$ to $p$.

Call slot 1 the distinguished slot. For each $i>1$ at most $\delta_i-\delta_1$ minors may use both 1 and $i$, by (4) and expansion in these two columns. Put $Q=\sum_{i>1}(\delta_i-\delta_1)\le s$. If the sum of $h-1$ over nonsingleton columns using slot 1 exceeds $Q$, the product is already zero. Otherwise at most $Q$ occurrences of slot 1 are in such columns. Since $r_1\ge a-s>s$, some singleton $x_1$ remains. Take a nonsingleton minor not using slot 1, which exists since $p>s$. Multiply it by this $x_1$ and expand by replacing one of its slots in turn by slot 1 and moving the displaced slot to the singleton. This identity is Laplace expansion with a repeated first row. Each term strictly increases the sum for columns using slot 1. Iteration kills every term. This proves the vanishing.

## 4. Independence on the curve

We prove equality in the count for $p\le c$, $c\ge2$. In particular (3) has no further kernel on these components of the uncapped associated graded.

Pass to the field where the linear coefficient of $X$ is invertible and let $t=T(z)$ be the compositional inverse of $z=X(t)$. Set

$$
 C(z)=a\left(\frac{z}{T(z)}\right)^a\frac{zT'(z)}{T(z)},\qquad
 Z_j(z)=\frac{Y_j(T(z))}{z}.
$$

Change of variable in a formal residue gives, for $r=a-\delta$,

$$
  a[t^a] X(t)^r\, f\big(Y(t)/X(t)\big)
           =[z^\delta] C(z) f\big(Z(z)\big).                         \tag{6}
$$

The coefficients $C_0,\ldots,C_s$ are algebraically independent by the triangular calculation in Section 1, since $s\le a-2$. The coefficients $Z_{j,0},\ldots,Z_{j,s}$ are independent over the field of $X$ by invertible triangular substitution. These are all the coefficients needed.

Use arbitrary ordered deficits $\delta_i\ge0$ of sum $s$. The image of a translation-invariant polynomial $D(w_1,\ldots,w_k)$ of marked degree $p$ under (3) is

$$
 [z_1^{\delta_1}\cdots z_k^{\delta_k}]
       \prod_{i=1}^k C(z_i)\ D\big(Z(z_1),\ldots,Z(z_k)\big).         \tag{7}
$$

Multiplication of slots already implements equal-degree symmetrization. Permuting the deficits and the slots of $D$ together leaves (7) unchanged. All such ordered tests are therefore available.

Consider the coefficient functionals on (7) of monomials in the $C_i$ and in $Z_{j,l}$ for $1\le l\le k-1$. Give these variables weights $i$ and $l$ respectively. Use exactly $k$ factors $C_i$, total marked degree $p$, and total weight $s$. Their character count, recording the marked letters, is (2). Indeed the $C$ monomials count partitions into at most $k$ parts, padding with zeros. Coefficients of $Z$ of weight above $s$ are unnecessary.

These functionals are independent. In a putative dependence, group the $C$ monomials for each marked monomial $Z^\alpha$ into a symmetric polynomial $f_\alpha(z_1,\ldots,z_k)$, using the monomial symmetric functions. These are the coefficients in $\prod C(z_i)$. Since we can test all ordered deficits, the dependence means

$$
 \sum_\alpha f_\alpha(z)\,[Z^\alpha]\,
               D\big(Z(z_1),\ldots,Z(z_k)\big)=0
$$

as a polynomial, for every $D$. Here we may use $Z(z)=\sum_{l=1}^{k-1} Z_{\cdot,l}z^l$, adding formal unused variables if necessary. Over the rational function field of the $z_i$, the $k-1$ differences $Z(z_i)-Z(z_k)$ are an invertible linear change of the $k-1$ coefficient vectors. This is the Vandermonde determinant with the constant column removed by subtraction. Hence the polynomials $D$ span every polynomial of degree $p$ in these coefficient vectors over that field. Every $f_\alpha$ vanishes. The argument works in each marked weight separately.

The upper and lower bounds agree, proving Theorem 2 and the asserted injectivity. In using the marked character we take the space killed by all raisings into $x$ at $x$-degree $d-p$. Each irreducible of leading row $d-p$ contributes the irreducible of its remaining rows on the marked letters, as follows by taking the remaining highest equations. No dimension estimate on the whole representation is substituted for a multiplicity comparison.

## 5. Transferring the cap

We prove Theorem 1. It suffices to handle $p\le c$, since for $2s<a$ the other source components vanish by Theorem 2. Unlike the count, the transfer must account for the relations imposed by **both** caps.

Write $P_{k,d}$ for the order-$k$, degree-$d$ space. As $d>(k-1)a$, every degree-$d$ expression in $P$ has order at least $k$. Thus the target relations here are the order-$k$ projections of the actual site relations $I_b$ after discarding generators above degree $a$. By [Moments, Section 1](Moments.md) it suffices to take one distinct-site list of length greater than $b$ at a time.

On the source side let $D=(q-1)a+c'$ with $1\le c'\le a$ and $D>b$. For every homogeneous polynomial $F$ of degree $D$,

$$
                            a[t^{qa}]F(t)                            \tag{8}
$$

is the image under (3) of an order-$q$ source relation, allowing the zero image. In fact express $p(F)$ on $a$ centered sites in the generators of degrees at most $a$ by the Newton identities and polarization. This expression has order at least $q$ by degree, and the source cap kills $p(F)$. Its order-$q$ term has image (8) by evaluating on the original root-of-unity sites. Products of these images with any further slot images are therefore available.

### The logarithm of a list

Take a linear form $L=x+\sum_j v_j y_j$, and finitely many homogeneous arguments $g_i$ of degrees $n_i\ge2$ with independent parameters $u_i$. In polynomial letters define

$$
 F_r=[z^r]\log\frac{1}{1-Lz-\sum_i u_i g_i z^{n_i}},\qquad
 E(\beta)=\sum_i(n_i-1)\beta_i .
$$

For fixed $\beta$, the coefficient of $u^\beta$ in

$$
        [z^d]\biggl(\sum_{r=1}^a p(F_r)z^r\biggr)^{k}                 \tag{9}
$$

is, up to a nonzero scalar, the target order projection for the list of $\beta_i$ copies of $g_i$ and $d-\sum_i n_i\beta_i$ copies of $L$, if the latter number is nonnegative. To see this, a group of $h$ labeled arguments receives $(h-1)!$ from the logarithm after polarization. The sign in $M$ is the common sign $(-1)^{d-E(\beta)-k}$ and the $k$ factors are ordered. The term $p(F_1)=p(L)$ is zero. Polarizing $L$ via the parameters $v_j$ spans the symmetric linear inputs, and the $g_i$ may be arbitrary monomials. The length condition is

$$
                              d-E(\beta)> b .                       \tag{10}
$$

### A formal root and its omitted coefficients

Allow $x^{-1}$ and formal expansions by the total number of marked letters $y_j$. Define $H$ as the unique series in $u$ with constant term $L$ satisfying

$$
                        H=L+\sum_i u_i g_i H^{1-n_i}.
$$

Every coefficient of $H^r$ is homogeneous of degree $r$, possibly with negative powers of $x$. For $r\ge1$ there is the exact rule

$$
 [u^\gamma]F_r=
 \begin{cases}
       [u^\gamma]H^r/r,& E(\gamma)<r,\\
       0,&E(\gamma)\ge r .
 \end{cases}                                                       \tag{11}
$$

For $\gamma=0$ it is immediate. For $m=|\gamma|>0$, insert one auxiliary parameter multiplying the sum in the equation for $H$. Lagrange inversion at $L$ gives for $[u^\gamma]H^r/r$

$$
 \frac{(r-E(\gamma)-1)_{\underline{m-1}}}{\prod_i\gamma_i!}
       L^{r-E(\gamma)-m}\prod_i g_i^{\gamma_i},
$$

where the subscript is a falling factorial. For $E(\gamma)<r$ this is the logarithm coefficient, with zero from the falling factorial if the required number of linear inputs is negative. For $E(\gamma)\ge r$ the logarithm coefficient is zero by degree. This proves (11).

Substitute the curve in $H$, obtaining $H(t)$ of $t$-order one over the localized coefficient field. Put

$$
 B_r=\frac ar[t^a]H(t)^r,\qquad
 N_r=\sum_{E(\gamma)\ge r} u^\gamma [u^\gamma]B_r .
$$

By (11), $\Phi(p(F_r))=B_r-N_r$, including $r=1$ with value zero. We will use the elementary identity, for $D>(q-1)a$ and $D\le qa$,

$$
 [z^D]\left(\sum_{r=1}^a B_r z^r\right)^q
                       =\frac{qa}{D}[t^{qa}]H(t)^D .               \tag{12}
$$

Indeed if $T$ is the inverse of $H(t)$ in $t$, then
$B_r=[w^{a-r}]\,(w/T(w))^a$ by Lagrange inversion. Since $qa-D<a$, multiplying $q$ times gives $[w^{qa-D}]\,(w/T(w))^{qa}$. Another inversion proves (12).

### Keeping the omitted coefficients

Expand the $k$ factors in (9) after (3) as $B_r-N_r$. In any term fix all the slots from $-N_r$, including their degrees $r_i$ and $u$-indices $\gamma_i$. Let $q$ slots remain and write

$$
            D=d-\sum_i r_i,\qquad \eta=\beta-\sum_i\gamma_i .
$$

Terms with a negative entry of $\eta$ do not contribute. In every contributing term,

$$
       D-E(\eta)=d-E(\beta)+\sum_i\big(E(\gamma_i)-r_i\big)>b .       \tag{13}
$$

In particular $q\ge1$, $D>b$ and $D>(q-1)a$ since the removed slots have sizes at most $a$. The remaining slots sum freely, so (12) replaces them by the coefficient of $u^\eta$ on its right hand side.

Finally take total marked degree $p\le c$. Each removed slot has $r_i\ge c$ by the sum of all $k$ degrees. The coefficient of marked degree $p_i\le p$ in the homogeneous Laurent expression $[u^{\gamma_i}]H^{r_i}$ is polynomial, since its $x$-power is $r_i-p_i\ge0$. The same holds for the combined degree $D\ge c$. Thus every removed slot contributes an actual image under (3) of a degree-$r_i$ power sum, up to a scalar. A linear slot gives zero. The combined slot is an image (8) of a source cap relation by (13). The products have total order $k$. All marked-degree extractions can be made before the curve substitution, by scaling every marked letter.

We have proved that the image of each target relation in this weight is the image of a source relation. Project to the desired isotypic component by equivariance and complete reducibility. The difference has zero image under (3), so Sections 1–4 put it in the uncapped source relations, which remain relations after imposing the cap. This proves Theorem 1.

## 6. Which cap relations are shared?

There is a simpler description of the actual source at this order. Let $U_\infty,U,T$ be the kernels in $P_{k,d}$ for the uncapped source, the source with cap $b$, and the target. For $D>b$ put $q=\lceil D/a\rceil$. Take all polarizations of

$$
             [z^D]\left(\sum_{r=2}^a p(x^r)z^r/r\right)^q
$$

times arbitrary products of $k-q$ generators of total degree $d-D$. Write $W$ for their span over all such $D\le d$. Then, without a condition on $p$,

$$
                         U=U_\infty+W,\qquad W\subseteq T.           \tag{14}
$$

Indeed each displayed coefficient is the target projection of a list of $D$ linear arguments, up to a scalar. On $a$ centered sites it is $q/D$ times the order-$q$ term expressing $p(x^D)$ in low generators. To verify the latter, take $-D[z^D]$ of the logarithm of the degree-$a$ truncation of $\exp(-\sum_{r=2}^a p(x^r)z^r/r)$. At order $q$ no two factors can occur in the same truncated term, since their degrees would sum to more than $a$. This proves both inclusions from $W$.

For the reverse inclusion in the first equality, pass first to the uncapped source. The cap ideal is generated by the $p(F)$ of degrees $D>b$. Each has order at least $q$, and a multiplier of degree $d-D$ has order at least $\lceil(d-D)/a\rceil$. These add to at least $k$. Consequently the order-$k$ projection of any sum of products is already spanned by the products of the indicated first terms. Polarization gives (14). This argument specifically uses the minimum order in degree $d$.

When $b\ge(k-1)a$, only $D=d$ can contribute. Thus in the range of Theorem 2 the **capped source multiplicity** is exactly

$$
                 [s_\nu(Y)]\mathcal H_{k,s}(Y)
                           -\mathbf 1_{\{d>b,\ p=0\}} .             \tag{15}
$$

In fact $W$ then contributes at most one row copy. If $d>b$ it contributes that copy, since the pure $x$ coefficient is nonzero by $2k\le d\le ka$ and the independence of the scalar generators in Section 1.

For example, take $k\ge4$, $a\ge9$, $b=(k-1)a$, $d=ka-4$, and $\rho=(d-2,2)$. The order-$k$ source has exactly **five** copies. In (2) the coefficient of a single marked variable squared receives two contributions at marked weight two, one at weight three, and two at weight four, including the scalar partition factors. Theorem 1 supplies at least five target copies. The [direct calculation](jets.txt) gives 13 target copies for $a=9,k=4$ and 15 for $a=9,k=5$. Here $d>3a$ and $k$ can grow arbitrarily. This is still only one order of the ordinary label $(ab-d,d-2,2)$.

The number being matched can itself be unbounded. Take $t\ge1$, $k\ge\max(4,t)$, $a\ge4t+1$, $b=(k-1)a$, $d=ka-2t$, and $\rho=(d-t,t)$. Keeping just the $t$ marked factors of weight one in (2) leaves scalar weight $t$. Thus both sides have at least the partition number of $t$ copies in this order. Theorem 1 compares the full multiplicities in the order, including the other marked weights.

## Scope

The comparison concerns the least possible order from the degree bound. At a larger order, the slots can be much shorter than $c$. Both the unrestricted use of consecutive differences and the conversion of the omitted terms to polynomials can fail. In particular, a nonnegative difference in this order alone does not imply a nonnegative sum over orders. The full ordinary conjecture remains open in this work.
