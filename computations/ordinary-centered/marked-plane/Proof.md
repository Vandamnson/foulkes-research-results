# The adjacent transfer at a final part of one

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending. Work over the complex numbers.

## 1. Statement and the extra cofactor

Let $b=a+1$ be even with $b\ge4$. Consider the adjacent transfer
$$
 M=\operatorname{Av}_b\prod_{i=1}^a(v_b\cdot\partial_{v_i}):
       \operatorname{Sym}^a(\operatorname{Sym}^b V)
          \longrightarrow\operatorname{Sym}^b(\operatorname{Sym}^a V).
$$

**Theorem.** The map $M$ is injective on the entire isotypic component of type
$$
                      \lambda=(2b-1,b^{a-2},1).
$$

This concerns one family of types. The ordinary comparison for these types is already contained in [the one-deficit calculation](../one-deficit/Comparison.md). The proof here establishes a property of this specific map. We use [the planar-kernel argument](../planar-kernel/Proof.md) and write **PK** for that paper.

Put $t=b-1=a$. Use the first $a$ letter coordinates, writing $x_i$ for the first one in slot $i$. If $\dim V<a$ the stated type is absent. Write $D_i$ for the signed maximal cofactor on the first $a-1$ rows of the $a$ old columns, omitting $i$ with sign $(-1)^{i-1}$. The highest vectors in the source are
$$
       F_f=\det(v_1,\ldots,v_a)\, f((x_iD_i)_{i=1}^a)
$$
where $f$ is symmetric of degree $t$ on the centered hyperplane in $t$ variables. The determinant here uses the first $a$ rows.

Indeed the formula has the required multidegrees and weight. Permutations supply only the sign to power $t+1=b$. To see injectivity, complete any nonzero centered row to a row basis of the centered hyperplane, making all cofactors equal and nonzero. Add a final row giving nonzero determinant. Equality of dimensions is the [centered source calculation](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices), with one transverse letter and $M$ there equal to $t$.

Among representatives of $f$ in $t$ variables there is exactly one symmetric representative having no exponents one. Eliminate a singleton in a monomial orbit sum by the centered relation, reducing the number of occupied labels as in PK §1. Independence follows by dimension, since in degree $t$ symmetric centered polynomials have a basis of products of elementary symmetric functions of degrees $2,\ldots,t$. In particular
$$
 R_t=[z^t]\prod_i N(zX_i),\qquad N(z)=(1-z)e^z,
$$
represents $(-1)^t e_t$, where $e_t$ is the product of all $t$ variables. We write $u_\mu$ for an ordered coefficient of the representative times the product of its exponent factorials, and $v_\mu=u_\mu/\prod_i(1-\mu_i)$ if there is no one. Zeros may be discarded. The coefficients $v_\mu$ are all one for $R_t$.

## 2. The plane with a marked linear factor

On the $b$ output slots take signed complementary cofactors $P_{ri}$ of the first $a-1$ rows with the sign of the list $r,i$ followed by the remaining labels in order. Write $d_r$ for the signed cofactor of the first $a$ rows with $r$ first. On the full rank locus write
$$
          P_{ri}=[z_r,z_i],\qquad d_r=L(z_r),\qquad \sum_i x_i z_i=0,
$$
where the two rows of the planar tuple $z$ span the kernel of the first $a-1$ rows.
Their common exterior scalar can be adjusted by a basis change. Varying the last row gives every linear form $L$, since contracting a nonzero two-vector by arbitrary covectors spans its two-plane. Conversely, for any rank-two $z$ and nonzero $x$ satisfying the displayed constraint, one can complete $x$ to a basis of the annihilator. The resulting $P_{ri}$ agree with the desired brackets up to a common nonzero scalar. This freedom is sufficient for every vanishing test below.

For receiver $r$, the signs converting the original determinant and original $D_i$ into $d_r$ and $P_{ri}$ respectively are both $(-1)^{r-1}$, hence cancel in the product. Under replacement $v_j\mapsto v_j+s_jv_r$ for $j\ne r$, the kernel columns transform by replacing $z_r$ by $Z=z_r-\sum_{j\ne r}s_j z_j$. This follows by inverse shear on kernel vectors and the fact that its determinant is one. Thus, up to the common averaging denominator, the output is
$$
 \sum_r [\textstyle\prod_{j\ne r}s_j]\,
     L(Z) f\big(((x_i+s_i x_r)[Z,z_i])_{i\ne r}\big).                    \tag{1}
$$
The arguments of $f$ are centered by the displayed constraint. One may compute modulo $s_j^2$ throughout.

When all $x_i$ are nonzero set $w_i=x_i z_i$, $q_i=s_i x_r/x_i$. Then $Z=-\sum_{j\ne r}(1+q_j)w_j/x_r$. Consequently $L(Z)$ supplies the negative sign and one factor $x_r^{-1}$, while each argument of $f$ supplies $x_r^{-1}$ times the bracket of $(1+q_i)w_i$ with $\sum_{j\ne r}(1+q_j)w_j$. Extraction cancels the combined $x_r^{-b}$ up to the common factor $1/\prod_i x_i$.

Put $W_r=\sum_{i\ne r}w_i$ and $E_i=w_i\cdot\partial_{w_i}$. In particular $MF_f=0$ implies
$$
  \Phi_L(f)=
     \sum_r \left(\prod_{i\ne r} E_i\right)
               L(W_r) f\big(([w_i,W_r])_{i\ne r}\big)=0
      \qquad\text{on }\sum_i w_i=0                                      \tag{2}
$$
for every $L$. Euler operators act before restriction. All centered rank-two tuples are tested by taking $x_i=1$, and then density applies.

## 3. Deletion tests

Use the bilinear factorial pairing of PK §2. Relabel the slots $0,\ldots,t$. Fix $L$ to be second coordinate and use translation-invariant tests
$$
 H=\left(\prod_{ij\in G}[w_i-w_0,w_j-w_0]\right)L(w_\ell-w_0)
$$
for $t$ oriented edges on $1,\ldots,t$ and a mark $\ell$ among these labels. Each $H$ annihilates the ideal of the centered constraint, since multiplication by a sum of coordinates is adjoint to simultaneous translation differentiation. For $f$ in the kernel every such test therefore pairs to zero with (2).

For the summand in (2) indexed by $r$, called deletion of $r$, set $w_r=0$ in $H$, apply the Euler operators by adjunction, and set $w_i=(X_i,1)$ on every remaining column. Pair the resulting polynomial with $f$, with common scalar $(t+2)!/2$.

To verify this rule, take a real orthogonal label change with first new column $V=W_r/\sqrt t$ and all other columns transverse. The source factor $L(W_r)f(([w_i,W_r]))$ has degree $t+1$ in $V$.
Only terms using $V$ in each bracket and the marked linear factor can pair. The others vanish at the stated evaluation because transverse columns have second coordinate zero. For transverse combinations $U,U'$ with label vectors $p,q$ one has
$$
 \langle L(V)[U,V]^t,L(V)[U',V]^t\rangle
     =(t!)^2\sum_{j=0}^t(t-j+1)\,(p\cdot q)^t
     =(t!)^2\frac{(t+1)(t+2)}2(p\cdot q)^t.
$$
The ordinary power pairing is $t!(p\cdot q)^t$. The powers of $\sqrt t$ match since $W_r=\sqrt t V$ and $V$ evaluates with second coordinate $\sqrt t$. Polarization proves the rule, and Euler operators preserve the required class of tests.

Equivalently scale remaining columns by $1+s_i$ and extract $\prod_{i\ne r}s_i$ modulo $s_i^2$. For a nonroot deletion, an edge avoiding the deleted label has zero constant term and uses only $s_i,s_j,s_0$. Four copies of such an edge kill the deletion. Three copies together with a mark at one endpoint do so as well.

### 3.1. An isolated mark

Put the mark on a label that occurs on no edge, and take a graph on the other $t-1$ labels containing an edge repeated four times. Deletion of the marked label vanishes. At every other deletion its Euler derivative supplies exactly one after evaluation, so the test is the unmarked graph test on $t-1$ labels plus root with $t$ edges. The polynomial paired with it is the restriction of $f$ obtained by setting one variable zero. Every no-one coefficient survives this restriction, since at most $\lfloor t/2\rfloor$ labels occur.

Thus all the graph equations of PK §§2.2–5 hold at formal parameter $b_{\rm PK}=t$. These equations use graphs containing a fourfold edge. Their derivation from the deletion rule is independent of parity. For clarity, we spell out the consequences, including the one change due to odd $t$.

## 4. The reduction at large support

Assume $t\ge31$ through Section 5. PK §2.2 gives
$$
 v_{p,q,r,s,\rho}-v_{p+q,r,s,\rho}-v_{p,q,r+s,\rho}
                                +v_{p+q,r+s,\rho}=0
$$
when all parts are at least two, their total is $t$ and $\rho$ has at least three parts. Indeed the cited argument uses two disjoint fourfold edges, leaves and additional arbitrary differences. It yields joint fourth differences on the two pairs of divided-power coefficients. Symmetry and the missing exponent one leave the unique one-pair kernel sequence proportional to $(1-j)(1-d+j)$ at pair total $d$, producing the displayed normalization.

By PK §3 the normalized coefficients at support at least six are therefore of the form $c+\sum_i h_{\mu_i}$. In brief, the difference from merging any pair $p,q$ in a list of at least seven parts depends only on that pair. To see this, split the other parts down to twos and threes, connecting two threes with three twos through a six. Merging three parts in either order gives the cocycle relation on the pair differences. With $h_2=0$, the pairs involving two determine the recurrence $h_{j+2}=h_j-d(2,j)$ where $d$ is the merge difference, and $2h_3=h_6+d(3,3)$. The cocycle relation reduces all remaining pairs by transferring two units between them. Removing the sum of these $h$ therefore leaves a constant, by the same connectivity for support at least six.

Accordingly
$$
 f=c R_t+\left[\sum_i e^{X_i} A(X_i)\prod_{j\ne i} N(X_j)\right]_t+F,
 \qquad
 A(z)=e^{-z}\sum_{j\ge2}(1-j)h_j z^j/j!,                              \tag{3}
$$
where $[\,\cdot\,]_d$ selects homogeneous degree $d$, $F$ has support at most five and no exponent one, and undefined $h_j$ are arbitrary.
In applying PK §3 its constant term must be retained, because $R_t$ becomes zero only after the isolated-mark restriction and centering.

Use the isolated-mark triangle identities of PK §§4–5 with $s=6,7$ centers, $k=s+1$ copies of the repeated edge and all remaining edges attached as leaves. The remainder contributes zero in the cyclic sum. At $s=7$ too many labels would be needed, and at $s=6$ its terms are differences that telescope because $k=7$ is odd. Write $a_n=(-1)^n n![z^n]A(z)$. The coefficient calculation there gives
$$
             n a_n-a_{n-1}+(2k+1-n)a_{n-2}
               \quad\text{constant for } k+4\le n\le t-2k+3
$$
at each of $k=7,8$. Subtracting gives a common value $c'$ of $a_j$ for $10\le j\le t-15$. In the coefficient equation of PK §5 with $k=8$ and $e=2$, take
$$
        i=\lfloor(t-20)/2\rfloor,\qquad j=\lceil(t-20)/2\rceil.
$$
Then $r_i+r_j=0$, where $r_i=(i+8)a_{i+8}-i a_{i+7}$ and likewise for $j$. All four indices lie in the constant range. Hence $16c'=0$. This is the required parity adjustment.

Truncate $A$ to degree nine. Every removed term in (3) has an exponent at least $t-14$, leaving at most seven other occupied labels. Adding these terms to $F$ gives support at most eight. In support sizes six through eight every remaining term has an exponent at least $t-14$.

## 5. The marked triangle

Here the mark belongs to an endpoint of the repeated edge. Use $s$ centers $X,Y,Z_1,\ldots,Z_{s-2}$, write $Z$ for the last list, set $k=s\ge3$, $\sigma=(-1)^k$, and write $W=-X-Y-\sum Z_j$. Put $f_s=f(X,Y,Z,0,\ldots,0)$ and $E_X=X\partial_X$ with analogous notation for other scalar variables. Define
$$
 T(X,Y)=(k+1+E_X)(k+E_Y)\left(\prod_j E_{Z_j}\right)
                         (\partial_X-\partial_Y)^k f_s.
$$
Arguments $Z$ are suppressed. We claim
$$
       T(X,Y)-\sigma T(W,Y)+\sigma T(X,W)-T(W,X)=0.                    \tag{4}
$$

Take $k$ copies of the edge $X,Y$, with the mark at $X$, and attach the $t-s$ other labels as individual leaves arbitrarily to centers. The edge count is $t$. By Section 3 only deletions of $0,X,Y$ can contribute. Scale the remaining columns as $(z_i X_i,z_i)$ and differentiate once per $z_i$ at one. Each leaf variable occurs in degree at most one and can therefore be set to zero in the factorial pairing. Its scale derivative then gives the scaled coordinate of its center minus that of the root. At deletion of $0$ these factors furnish any monomial $P$ of degree $t-s$ in the scaled center variables. The triangle and mark give
$$
                         (X-Y)^k z_X^{k+1} z_Y^k.
$$
Applying the remaining scale derivatives and moving operators across the pairing gives $\langle T,P\rangle$.

At deletion of $X$, exchange the names $X$ and $0$ using symmetry of $f$. The repeated edge supplies $\sigma$ and the mark becomes $-z_X$. The scaled $X$ in $P$ becomes its negative and is subtracted from every other original coordinate, as in PK §4. The transpose in the factorial pairing replaces the dual variable $X$ by $W$. This gives $-\sigma T(W,Y)$. At deletion of $Y$ the same exchange with $0$ supplies $\sigma$, with mark $z_X-z_Y$. The first term gives $\sigma T(X,W)$. The second term places the extra degree at the second endpoint, amounting to $-\sigma^2 T(W,X)$ by symmetry of $f$ and reversal of the difference operator. Since $P$ is arbitrary this proves (4).

### 5.1. Removing the additive part

Descend through $\ell=8,\ldots,2$ assuming $\deg A\le\ell+1$ and $F$ has support at most $\ell$ in (3). Take $s=k=\ell+1$. The $R_t$ term vanishes from $T$ since after the common exponential is removed, the product $(1-X)(1-Y)$ has degree at most two along the difference direction. For the same reason the additive contribution to $T$ is the component of degree $t-k$ of
$$
\begin{aligned}
 &(-1)^{s-2}\prod_j Z_j^2\, e^{-W}\Psi(X,Y),\\
 \Psi(X,Y)&=(k+1+X+E_X)(k+Y+E_Y)
                    \big(B(X,Y)+\sigma B(Y,X)\big),\\
 B(X,Y)&=(1-Y)A^{(k)}(X)+kA^{(k-1)}(X).
\end{aligned}
$$
This uses $E_z N(z)=-z^2 e^z$. Since $\deg A\le k$ we have $\deg\Psi\le3$.

Every $Z$ must occur in a contributing term of $F$ and so must at least one of $X,Y$. Thus the contribution uses exactly $\ell$ labels and depends on only one of $X,Y$ at a time. Apply to (4) the operator
$$
 \mathcal D=(\partial_X-\partial_Y)(\partial_Y-\partial_W)
                                    (\partial_W-\partial_X).
$$
It is tangent to $X+Y+W+\sum Z_j=0$ and kills every such one-variable contribution. Divide by $\prod Z_j^2$. The resulting equation in independent $X,Y,W$ has homogeneous degree
$$
             t-k-2(s-2)-3=t-3\ell-2\ge5.
$$
Independence holds because the sum of the $Z_j$ is free and there is no remaining explicit dependence on those variables.

The terms are homogeneous components of the three exponentials $e^{-W},e^{-X},e^{-Y}$ times polynomial coefficients of degree at most two. Indeed at least one difference derivative kills each exponential and therefore acts on its polynomial. Every term from $e^{-W}$ has $W$-degree at least three, and the other two exponentials have $W$-degree at most two. The coefficient of $e^{-W}$ involves only $X,Y$, so separating by powers of $W$ gives
$$
       (\partial_X-\partial_Y)(1+\partial_X)(1+\partial_Y)\Psi=0.
$$
The last two operators are invertible on bounded-degree polynomials and commute with the first. Thus $\Psi$ is a polynomial in $X+Y$. If $B(X,Y)+\sigma B(Y,X)$ were nonzero the highest homogeneous term of $\Psi$ would be divisible by $XY$, impossible. A leading term $c X^k$ of $A$ would give the linear term
$$
         k!c\big((k-\sigma)X+(\sigma k-1)Y\big)
$$
in that sum, also impossible. Therefore $\deg A\le k-1=\ell$.

### 5.2. Removing the top support

Let $F_\ell(X,Z)$ be the part on exactly the $\ell$ specified labels. Set
$$
 H(X)=\prod_j E_{Z_j}\,\partial_X^k F_\ell(X,Z),\qquad
 U(X)=k(k+1+E_X)H(X),\qquad V(X)=(k+1)(k+E_X)H(X).
$$
The remaining terms of $T$ are $U(X)+\sigma V(Y)$. Equation (4) becomes
$$
       (1+\sigma)(U(X)-U(W))+(\sigma-1)V(Y)+V(W)-\sigma V(X)=0.
$$
For even $k$, this says $2U-V=(k(k+1)+(k-1)E_X)H$ is constant in $X$. For odd $k$ it says $V(X)+V(W)=2V(Y)$, and permuting the three variables proves $V$ constant in $X$. In either case $H$ is constant in $X$. Thus all exponents of $F_\ell$ are at most $k$ by symmetry.

For $\ell\le5$ this is impossible because $t\ge31>\ell(\ell+1)$. For $6\le\ell\le8$ it contradicts the exponent at least $t-14$ obtained in Section 4. Hence $F_\ell=0$ and the induction continues.

After the step $\ell=2$, the only possible additive term comes from $A=c X^2$. Its normalized coefficient on a partition $\mu$ is $\sum_i(-c\mu_i)=-ct$, so it is a multiple of $R_t$. The remainder of support at most one is a multiple of $p_t=\sum_i X_i^t$. Every putative kernel vector therefore has
$$
                            f\in\langle p_t,e_t\rangle.                  \tag{5}
$$

## 6. Finite degrees

For odd $3\le t\le29$ the same conclusion follows from a finite rank certificate. Degree three has just the power sum, and the two-dimensional span in (5) is the full space at degree five. For the remaining degrees use the unmarked graph equations from PK §10 with the isolated-mark interpretation of Section 3.1. Only the split equations and the graphs encoded by the list PATTERNS of [the PK certificate](../planar-kernel/certificate.py) are used. Every graph in these tests has the requisite fourfold edge.

At $t=7$ include also (4) with $s=3$ at $(X,Y,Z,W)=(1,2,3,-6)$. In the ordered normalized columns $(7),(2,5),(3,4),(2,2,3)$ the resulting row after multiplication by $4!$ is
$$
                       (0,250560,-279936,29376).
$$

The script [marked.py](marked.py) computes the following ranks modulo $1000003$, giving lower bounds over the rationals. The ranks are two less than the number of columns.
$$
\begin{array}{c|rrrrrrrrrrrr}
t&7&9&11&13&15&17&19&21&23&25&27&29\\ \hline
\text{columns}&4&8&14&24&41&66&105&165&253&383&574&847\\
\text{rank}&2&6&12&22&39&64&103&163&251&381&572&845
\end{array}
$$

For clarity the two null directions are exact over $\mathbb Q$. On restricting to $t-1$ variables and centering, $R_t$ is zero. For $p_t$ on the unmarked graph, the Euler product in the deletion of $r$ sends the summand at $i$ to
$$
              \frac{t\,t!}{2}[w_i,w_r]^2
                     \prod_{j\ne i,r}[w_i,w_j]
$$
on the centered tuple of $t$ columns. There are $t-2$ Euler differentiations away from $i$ and $r$, followed by the Euler factor $t$ at $i$. The sum over $r\ne i$ vanishes by centering, regardless of the parity of $t$. The split equations kill both directions directly, and the displayed extra row at $t=7$ does as well. Thus a nonzero maximal minor at the indicated rank modulo the prime proves the claimed kernel bound in characteristic zero.

## 7. Distinguishing the last two vectors

Return to (1), taking $L$ now to be first coordinate. Put
$$
                 d_j^{(i)}=z_{1j}+s[z_j,z_i]
$$
for an auxiliary scalar $s$. At $f=p_t$ use
$$
 L(Z)[Z,z_i]^t=\binom bt^{-1}[s^t](L(Z)+s[Z,z_i])^b.
$$
For a fixed summand $i\ne r$ the positive factor $(x_i+s_i x_r)^t$ contributes either its constant term or its term linear in $s_i$. Discarding the common nonzero factor $(-1)^{b-1}b!/\binom bt$, the whole output equals
$$
 [s^t]\sum_i\sum_{r\ne i}
  \left(x_i^t\prod_j d_j^{(i)}
       -\frac t2 x_i^{t-1}x_r(d_r^{(i)})^2
                       \prod_{j\notin\{i,r\}}d_j^{(i)}\right).
$$
The factor $1/2$ comes from leaving two copies of the receiver in the $b$th power.
Since $\sum_j x_j d_j^{(i)}=0$, summing over $r$ simplifies the expression to
$$
         \left(b-1+\frac t2\right)[s^t]\sum_i x_i^t\prod_j d_j^{(i)}.     \tag{6}
$$
This is nonzero. Indeed take $z_1=e_1,z_2=e_2,z_3=e_1+e_2$ in the plane, all other $z_j=e_1$, and $(x_1,x_2,x_3)=(1,1,-1)$ with all other entries zero. The constraint holds. The coefficient is taken in
$$
                             -s(1-s)+s(1+s)^{b-2},
$$
whose degree-$t$ term has coefficient one. This finishes $t=3$.

Assume henceforth $t\ge5$. Split the $b$ slots into groups $A,B$ of sizes $3,h$ with $h=b-3$ odd and at least three. Use
$$
 z_i=e_1\ (i\in A),\qquad z_i=e_2\ (i\in B),\qquad
 x_A=\alpha(1,1,-2),\quad x_B=\beta(1,-1,0,\ldots,0).
$$
Again the constraint holds. Formula (6) has no mixed coefficient in $\alpha,\beta$. We show that (1) for $e_t$ has a nonzero $\alpha^h\beta^2$ term. Here $e_j(x_A),p_j(x_A)$ and their analogues for $B$ are elementary and power sums on the indicated groups, with $p_0$ the group size.

For receiver $r$ put $R_A=\sum_{j\in A\setminus\{r\}}s_j$ and likewise for $B$. The negative-variable factor of the summand for $e_t$ is
$$
 L(Z)\prod_{i\ne r}[Z,z_i]
   =\begin{cases}
       (1-R_A)^{h+1}R_B^2 &r\in A,\\
       R_A^h(1-R_B)^3 &r\in B.
     \end{cases}
$$
Multiply by $\prod_{i\ne r}(x_i+s_i x_r)$ and extract all the $s_i$ once. For $r\in A$ the term $R_B^2$ selects a pair in $B$, and the other factor can select zero, one or two indices of $A\setminus\{r\}$. The resulting sum is
$$
\begin{aligned}
 &2e_2(x_B)\sum_{r\in A}
     \big(x_r^h-(h+1)x_r^{h-1} e_1(x_{A\setminus\{r\}})
                 +h(h+1)x_r^{h-2}e_2(x_{A\setminus\{r\}})\big)\\
 &\hspace{6mm}=2e_2(x_B)
       \big((h+2)p_h(x_A)+h(h+1)e_3(x_A)p_{h-3}(x_A)\big).
\end{aligned}
$$
This is a nonzero multiple of $\alpha^h\beta^2$, since at $\alpha=1$ both terms in parentheses are negative.

For $r\in B$, $R_A^h$ vanishes in the squarefree calculation if $h>3$. If $h=3$ the same extraction gives the additional sum
$$
       6e_3(x_A)\big(4p_2(x_B)+6e_2(x_B)\big)=-12e_3(x_A)e_2(x_B).
$$
At $h=3$ the contribution from $A$ is $102e_3(x_A)e_2(x_B)$, leaving $90e_3(x_A)e_2(x_B)\ne0$. Thus $e_t$ and $p_t$ have independent images in all cases where they are independent on the source. Combined with (5) this proves the theorem.

## 8. One pencil for the full series

Put $\lambda(j)=(b+j,b^{a-2},b-j)$ for $0\le j\le b$. For $j\le b-2$ the [two-full-column theorem](../four-slot-transfer/Four.md#1-statements) gives injectivity of $M$. The present result does so for $j=b-1$. For $j=b$, PK gives exactly one copy in the kernel and the [exchange calculation](../adjacent-casimir/Proof.md) sends that copy outside the entire image of $M$.

In the unnormalized convention $M_{\rm sum}=bM$, let
$$
       M_u=\prod_{i\ne u} E_{ui},\qquad
       M_{\rm sum}=\sum_u M_u,\qquad N=\sum_{u}\sum_{i\ne u}E_{ui}E_{iu}M_u .
$$
It follows that **one** $M_{\rm sum}+\tau N$ is injective on the direct sum over all $j$ for every transcendental $\tau$. Indeed on each of the first $b$ types a maximal minor is already nonzero at $\tau=0$, and on the last type a maximal minor has a nonzero linear coefficient. Both maps are defined over $\mathbb Q$. This proves the simultaneous assertion for all even $b\ge4$ and every letter dimension.

For odd $b=a+1\ge5$ the source has none of the indicated types. In fact the scalar centered polynomial of degree $j$ in the corresponding cofactor realization would have to be alternating, by the [one-deficit calculation](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices). Every such polynomial is divisible by the Vandermonde, of degree $\binom a2>b$. This follows on the centered hyperplane too, by extending along the mean. At $b=3$ one has $a=2$ and the source types are $(6)$ and $(4,2)$ by the centered description. The transfer is nonzero on pure powers and the two-full-column theorem applies to $(4,2)$. Thus every transcendental $\tau$ works in that size as well.

This is an injectivity statement for this series of shapes. The unrestricted conjecture remains open here.
