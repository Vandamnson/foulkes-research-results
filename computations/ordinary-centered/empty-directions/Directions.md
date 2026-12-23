# Binary directions in the adjacent Foulkes comparison

Research draft of 23 December 2026. Work over $\mathbb C$. Independent review and formal verification are pending. The unrestricted comparison remains open.

## 1. A common bound for both parities

Let $a\ge2$, $b=a+1$, and let $\lambda\vdash a(a+1)$ have exactly $a$ parts with $\lambda_a=1$. Delete its first column and count the remaining boxes below the first two rows,
$$
             \mu=\lambda-(1^a),\qquad
             p=\sum_{i=3}^a\mu_i=\sum_{i=3}^a(\lambda_i-1).
$$
Write $V_j=S^jV$ and $[\,\cdot\,]_\lambda$ for Schur multiplicity.

**Theorem 1.** In stable dimension,
$$
 \boxed{\displaystyle
       2p<a\quad\Longrightarrow\quad
         [S^a V_{a+1}]_\lambda\le [S^{a+1}V_a]_\lambda .}            \tag{1}
$$
The directional derivative on the residual source is injective modulo the determinant relations in this range.

For example, when $p=10$ this applies at every $a\ge21$. The [binary inverse](../binary-omissions/Binary.md) gives the same map at $p\le3$ for every $a$, and for even $a$ with $a\ge14p-30$. The [pairing argument](../odd-matchings/Odd.md) gives a bound quadratic in $p$ at odd $a$. Here we use polynomial identities to identify and separate the pairings. The proof of (1) is uniform in $p$ and uses no numerical rank computations.

The main step is to test the same tensor in several binary directions at once. At even degree these tests force incompatible requirements on the number of tensor factors. At odd degree they first remove an ambiguity involving the alternating form. We then undo the transfers one at a time to pair each exterior position with a distinct active position. The unpaired position provides the final test.

**Boundary examples.** At $a=2p+1$ with $p\ge2$, the partition
$$
             (a^2-p^2-p+1,\ p^2+1,\ p+1,\ 1^{a-3})
$$
is covered. In the residual source take the wedge of $x^{a-i}y^i$ for $0\le i\le p$ and $zx^{a-1-i}y^i$ for $0\le i<p$. The factors are distinct and every elementary raising kills a factor or repeats one. This gives a highest vector of type $\mu$ with second part $p^2$. In particular the family has positive source. This example also meets the [earlier area bound](../alternating-recovery/Matchings.md#1-the-comparison).

Here is a family beyond both of the numerical tests in that earlier theorem. For $q\ge4$ put
$$
 p=\binom{q+2}3,\qquad M=\binom{q+1}2,\qquad
 a\in\{2p+1,2p+2\},\qquad B=\binom{a-M}2+\binom{q+1}3 .
$$
Take
$$
            \lambda=(a^2-B-p+1,\ B+1,\ p+1,\ 1^{a-3}).
$$
In the wedge use the $a-M$ monomials $x^{a-i}y^i$ for $0\le i<a-M$, together with all $x^{a-i-j}y^i z^j$ for $i\ge0$, $j\ge1$, $i+j\le q$. There are $M$ of the latter. Summing exponents gives the indicated weight after removing the first column. The elementary raisings again give zero since $a-M>q$. For $q=4$ and $a=41$ this gives $(1187,476,21,1^{38})$.

In fact $\lambda_2>a^2/4+a$. For $q=4$ the two values of $\lambda_2$ are $476,507$. For $q\ge5$, use $M<a/4$ and $\binom{a-M}2>(3a/4)(3a/4-1)/2>a^2/4+a$ since $a\ge71$. Thus every sum $\lambda_2+\cdots+\lambda_{k+1}$ exceeds $k(a+2-k)-1$, and the area below row one exceeds $\lfloor a^2/4\rfloor+2a-2$. These examples also miss the earlier binary bounds at their respective parities.

**Scope of the improvement.** Our [quadratic second row draft](../quadratic-second/Second.md#1-result-and-outline) already gives eventual comparison for $\lambda_2\ge a^2/8$ without a numerical onset. When $2p<a$ and $\lambda_2<a^2/8$, the area below row one is $\lambda_2+p+a-2<\lfloor a^2/4\rfloor+2a-2$, so the earlier area bound applies. Thus (1) gives an explicit bound and a single injective map on a region whose eventual ordinary comparison is already implied by those two drafts. It does not further constrain asymptotic counterexamples.

**Reduction.** For covector variables define
$$
 \begin{aligned}
 D:\bigwedge^a V_a&\longrightarrow V_a\otimes\bigwedge^a V_{a-1},
   & DF(u;v)&=\left(\prod_{i=1}^a u\cdot\partial_{v_i}\right)F(v),\\
 j: V\otimes\bigwedge^{a+1} V_{a-1}&\longrightarrow
                         V_a\otimes\bigwedge^a V_{a-1},
   & jT(u;v)&=\langle u,T(u,v_1,\ldots,v_a)\rangle.
 \end{aligned}
$$
Use alternating determinants for wedges. By the [determinant reduction](../alternating-recovery/Recovery.md#4-returning-to-the-ordinary-multiplicities) the two multiplicities in (1) are those at $\mu$ in the domain of $D$ and its codomain modulo $\operatorname{im} j$. Indeed, in dimension $a$ the source is divided by a determinant. In the target the coefficients of the signed maximal minors are determined by one coefficient alternating in the other slots. The row relations of the minors give exactly $j$. After the twist is removed, one may work in dimension $a-1$.

For a two-dimensional letter space $U$ and any complement $W$ we will show
$$
           DF=jT,\qquad F\text{ of }W\text{-degree }p,\quad 2p<a
                      \quad\Longrightarrow\quad F=0.                \tag{2}
$$
A highest vector of type $\mu$ has this degree with the first two letters in $U$. For $a=2$ the residual source in one letter vanishes. We take $a\ge3$ from now on.

## 2. Binary factors and active factors

For binary covectors $x,s$ put $[s,x]=s_1x_2-s_2x_1$. The letter space of degree $c$ binary forms is $U_c=S^c U$. Put
$$
 R=U_a^*,\qquad \tau_s(x)=[s,x]^a,\qquad \omega(x,y)=[x,y]^a.
$$
Realize a member $c$ of $R$ as the polynomial $x\mapsto c([x,-]^a)$. In the exterior algebra of $R$, $\iota_s$ means evaluation of the first exterior argument at $s$. The bilinear form $\omega$ on $R^*$ is nondegenerate by the binomial expansion. It is symmetric at even $a$ and alternating at odd $a$.

We use $E_i(s)=s\cdot\partial_{v_i}$. In the Fischer product with orthogonal monomials of squared norm the product of exponent factorials,
$$
   \|E_i(s)G\|^2-\|v_i\cdot\partial_s G\|^2
                       =(\deg_{v_i}-\deg_s)\|G\|^2                  \tag{3}
$$
by commuting the two adjoint transfers. In particular $D$ is injective. At $p=0$, (2) follows since $\dim U_{a-1}=a$ leaves no binary relation. Polarize the outside letters and suppose $p>0$ distinct letters are used once each. This loses nothing since identifying the copies after polarization recovers the original component times nonzero factorials. We can choose $T$ of the corresponding multidegree.

A profile partitions those letters into blocks according to which occur in the same factor. For a fixed profile order the $m$ blocks and put the corresponding factors last. Write $r_i$ for the sizes and $d_i=a-r_i$. Stripping off the outside letters leaves $a-m$ binary factors and $m$ labelled factors $Y_i=U_{d_i}$, which we call active, with arguments $v_i$. Choose a volume form on $U_a$ and pair each wedge of $a-m$ binary factors with wedges of complementary size $m+1$. This identifies the component of the profile with the tensor
$$
       \gamma\in\bigwedge^{m+1}R\otimes\bigotimes_{i=1}^m Y_i,
       \qquad
       m\le p,\quad \sum r_i=p,\quad d_i\ge a-p+m-1 .                \tag{4}
$$
For $I\subseteq\{1,\ldots,m\}$ put $\mathcal D_I(s)=\prod_{i\in I}E_i(s)$. Use $\mathcal D_s$ for all positions and $E_{\hat j}(s)$ for all except $j$. Write $Q_i(s,v_i)=[s,v_i]^{d_i}$, spanning the kernel of $E_i(s)$ at fixed $s\ne0$.

At a binary receiver $u=s$ the profiles stay separate. By [the binary inverse, Lemma 2](../binary-omissions/Binary.md#2-inverting-the-binary-part), the following consequences hold.
* For even $a$,
$$
                      \tau_s\wedge\iota_s\mathcal D_s\gamma=0.        \tag{5}
$$
* For odd $a$, with $h=m-1$,
$$
       \gamma=\omega\wedge H,\qquad
       H\in\bigwedge^h R\otimes\bigotimes_iY_i,\qquad
                        \mathcal D_s\iota_s H=0 .                    \tag{6}
$$

Here is a derivation. On the $a-m$ binary factors the map after transferring from the active ones is
$$
  U_m\otimes\bigwedge^{a-m} U_a\longrightarrow
       U_a\otimes\bigwedge^{a-m} U_{a-1},
           \qquad G(s)\mapsto(\bigwedge^{a-m}\partial_s)G(s).
$$
It is injective by (3) and has equal dimensions. In exterior complements this last operation is contraction by $[s,-]^a$ after pulling back the output by the transpose of $\partial_s$, up to a fixed nonzero scalar. This follows by completing the kernel vector of $\partial_s$ to a basis. The scalar is independent of nonzero $s$ by determinant-one equivariance. Each pulled-back exterior variable contributes a factor $[s,x]$ up to scalar. For $jT$ the marked binary letter $\ell$ gives, after pullback, the factor $\ell(s)\tau_s$ wedged with $m-1$ such pulled-back variables. This proves (5). At odd $a$ the latter expression is the contraction of $\omega$ wedged with $\ell(s)$ times those $m-1$ variables, since their contraction vanishes. The proposed preimage has degree $m$ in $s$. By injectivity of the binary map it equals $\mathcal D_s\gamma$ after normalization and summation. Projecting modulo $\omega$ and using (3) gives $\gamma=\omega\wedge H$. Multiplication by $\omega$ is injective on exterior degree $h<(a+1)/2$. Cancellation gives (6).

We recall the exterior fact we will use. On a symplectic space of dimension $2g$, multiplication by the $k$th power of the symplectic form is injective from exterior degree $l$ if $l+k\le g$. In a symplectic basis the commutator of contraction and multiplication is $g-l$, by counting empty and full pairs. On the resulting finite $\mathfrak{sl}_2$ strings there are at least $g-l$ possible steps of multiplication at degree $l$.

## 3. Testing several directions at once

Let $E$ be a list of $e$ distinct points of the binary projective line with fixed nonzero representatives. A functional on $Y_i$ is said to vanish on $E$ if it kills every $Q_i(t,-)$ for $t\in E$. When we test a tensor by such functionals on a specified set of active factors, the other factors are unchanged.

**Lemma 2.** Suppose $2\le e\le a+1$. Require $e$ to be even when $a$ is odd. For generic $E$ the matrix $G=([s,t]^a)_{s,t\in E}$ is invertible.

**Proof.** For $e=2k$ coalesce $k$ points at each coordinate axis, passing to divided differences within each group. In the limit the two lists of evaluations on degree-$a$ forms give the coefficients of orders $0,\ldots,k-1$ at those axes. Indeed evaluations at $k$ distinct scalar multiples of a parameter in a local coordinate can be recombined by the inverse Vandermonde matrix and divided by the respective powers of the parameter. In these coordinates the extreme $k$ monomials at the two ends pair nondegenerately with each other, by the binomial expansion, and the two lists are individually isotropic.

For $e=2k+1$ at even $a$, $k\ge1$, add $(1,1)$. After removing the extreme pairs, the self-pairing of the remaining evaluation is
$$
              \sum_{i=k}^{a-k}(-1)^i\binom ai
                        =2(-1)^k\binom{a-1}{k-1}\ne0
$$
by Pascal's identity. The limiting matrices are invertible, so the original determinants are nonzero polynomials. $\square$

**Lemma 3.** Fix one point $s$ in the list. Suppose a tensor $B$ is killed by all tests vanishing on $E$ at each of $k$ active factors, for generic choices of the other $e-1$ points. If those active degrees are at least $k+e-1$, then the product of transfers at $s$ from the $k$ positions kills $B$.

**Proof.** Use the product of transfers from these positions into each of the $e$ directions. For fixed directions the product factors through the prescribed tests because in every chosen factor it kills each of the indicated powers. It therefore vanishes, also as a polynomial in the $e-1$ free directions. Start with the fixed $s$. At the last free direction the donor degrees are at least $k$ and each free direction starts empty. All subsequent transfers after the first direction are jointly injective by (3). This proves the lemma. The generic lists of Lemma 2 are available for each fixed nonzero $s$ by an invertible change of coordinates. $\square$

## 4. Even degree

In a fixed profile take $e=m+2$. The inequality $a\ge2p+2$ gives $d_i\ge2m+1=m+e-1$. Test all active positions by functionals vanishing on $E$ as in Lemma 2 and denote the remaining exterior tensor by $\Gamma$. For every $s\in E$,
$$
                         \tau_s\wedge\iota_s\Gamma=0 .
$$
Indeed the tests factor through $\mathcal D_s$ since the only kernel at each active position is the corresponding line of powers. Use (5).

Split $R$ as the span of $\tau_s$ for $s\in E$ and the space of forms vanishing at all points of $E$, possible by the invertible matrix $G$. In the first space, write $b_s=\tau_s$ and let $\alpha_s$ be evaluation at $s$. Thus $\alpha_s(b_t)=G_{st}$. The displayed operators are the derivation actions of $b_s\alpha_s$. The commutator for $s,t$ distinct is the derivation action of
$$
                   G_{st}(b_s\alpha_t-b_t\alpha_s).
$$
Here $G_{st}=G_{ts}\ne0$. These matrices span the Lie algebra of skew operators for the symmetric form with matrix $G$. In fact the displayed differences correspond to all basis wedges under the form's identification with the dual. All act trivially on the second space in the splitting.

Thus only exterior degrees zero and $e$ in the first space can occur in $\Gamma$. To see this in an orthonormal basis for the symmetric form, the infinitesimal rotation on two basis vectors forces zero coefficients for wedges containing exactly one of them. This holds for every pair. The total degree $m+1$ is less than $e$, so $\iota_s\Gamma=0$ for every $s\in E$. Lemma 3 applied to $\iota_s\gamma$ now gives
$$
                            \mathcal D_s\iota_s\gamma=0
                                  \qquad\text{for all }s .
$$

Evaluate the $m+1$ exterior positions at distinct generic points $x_1,\ldots,x_{m+1}$. For each active factor the corresponding $m+1$ powers $Q_i(x_l,-)$ are linearly independent by the Vandermonde determinant. Extend them to a basis. For each $l$ the last equation at $s=x_l$ requires every surviving tensor word to use at least one of the powers with this index. The transfers are injective on the complementary basis vectors. There are $m+1$ required indices and only $m$ active positions. Hence there are no surviving words and $\gamma=0$. This proves (2) at even $a$.

## 5. Replacing a block at odd degree

Let $a$ be odd. Suppose (2) fails and minimize $p$ for this $a$, allowing all alphabets. Then replacing any nonempty subset of the polarized outside letters by binary letters kills $F$ by minimality. Take $m$ maximal among nonzero profiles. For a block $j$ and a degree-$r_j$ form $L$, let $W_{j,L}$ move the active factor $f(v_j)$ into the first exterior position as $L(x)f(x)$. We use
$$
                         W_{j,L}H=\omega\wedge Z_{j,L},               \tag{7}
$$
with $Z_{j,L}$ in exterior degree $h-1$ and the other active positions. This is the [block substitution](../odd-matchings/Odd.md#2-profiles-and-equations). We include its argument so that the constants required here are explicit.

Replace all letters in the block by binary linear forms and look at the profile of the surviving blocks. The inputs with $m-1$ blocks contribute multiples of $\omega$ in the exterior complement by (6). Those with $m$ blocks lose exactly one block, a subset of the replaced one. When it disappears, the newly binary factor contracts the input complement up to sign. Modulo $\omega$, contracting $\omega\wedge H$ gives precisely the operation $W$ for that block, up to a fixed nonzero scalar, as one sees by contracting $\omega$ on a power $[s,-]^a$. The other replaced letters multiply the surviving active factors. Induct on the size of the disappearing block over all maximal profiles. All proper subsets contribute zero modulo $\omega$ by this induction. When the full block disappears, its input profile is unique. Products of linear forms span, proving (7). If $m=1$, this says $L(x)H(x)=0$ with the sole active factor moved, so $H=0$. Take $m\ge2$ below.

## 6. Removing the alternating form from the tests

Put $e$ equal to the smallest even integer at least $h+2$. Then $e\le m+2$. Fix an active index $j$ and test all other active factors by arbitrary functionals vanishing on $E$ as in Lemma 2. Use bars for tested tensors. For $s\in E$, (6) gives
$$
                  \iota_s\bar H=Q_j(s,v_j) B_s .
$$
Indeed the other functionals factor through their transfers at $s$ and $E_j(s)$ has this one-dimensional kernel. Two different contractions on $\bar H$ give zero, since the result would have to lie in both distinct lines of powers. Consequently $\iota_t B_s=0$ for all $s,t\in E$, including $s=t$.

As in Section 4 write $R=R_E\oplus R_0$ using the span of the $\tau_s$ and the space of forms vanishing on $E$. Now $\omega=\omega_E+\omega_0$ with nondegenerate alternating forms on each summand. Indeed contraction by evaluation on $E$ gives exactly $R_E$ and the restricted matrix is invertible. The tensor $\bar H$ has at most one factor in $R_E$ and $B_s$ has none.

**Lemma 4.** For every $L$, $\bar Z_{j,L}$ has no factors in $R_E$.

**Proof.** Write $Z_i$ for its component with $i$ such factors. The left side of (7) has at most two. Hence
$$
              \omega_E\wedge Z_i=-\omega_0\wedge Z_{i+2}
                                    \qquad(i\ge1).
$$
For $i=1,2$ with $i\le h-1$, take $k=\lfloor(h-1-i)/2\rfloor+1$. Then $\omega_E^k\wedge Z_i=0$ by iteration, and $i+k\le e/2$. Exterior injectivity from Section 2 gives $Z_1=Z_2=0$, interpreting absent components as zero. The positive components left now have product zero with $\omega$, since their product has at least three factors in $R_E$ and (7) has at most two. Multiplication is injective in total degree $h-1<(a+1)/2$, proving the claim. $\square$

Set $L_{j,s}(x)=[s,x]^{r_j}$. Contract (7) at $s$ with this choice of $L$. On the left the first exterior factor evaluates to zero, and contraction past that factor gives $-\tau_s\wedge B_s$. On the right Lemma 4 gives $\tau_s\wedge\bar Z_{j,L_{j,s}}$. Both coefficients use only $R_0$ and $\tau_s$ is nonzero in $R_E$. Thus
$$
                B_s=-\bar Z_{j,L_{j,s}}.
$$
Apply Lemma 3 with $k=m-1$ and $d_i\ge a-p+m-1\ge2m\ge k+e-1$. For every $s$ we obtain the two exact identities
$$
 \begin{aligned}
     E_{\hat j}(s)(\iota_s H+Q_j(s,v_j) Z_{j,L_{j,s}})&=0,\\
                        E_{\hat j}(s)\iota_s Z_{j,L}&=0 .
 \end{aligned}                                                        \tag{8}
$$

These identities serve different purposes. First they give
$$
                 \iota_s H=-\sum_j Q_j(s,v_j) Z_{j,L_{j,s}}.         \tag{9}
$$
In fact the difference of the two sides has degree $a$ in $s$ and is killed by every $E_{\hat j}(s)$, since $E_i(s)$ kills $Q_i(s,v_i)$. At each fixed $s$, bases extending the $Q_i$ show that every word in the difference must use at least two of the powers. Transfer at all positions except $i,j$. The result must be divisible by $Q_iQ_j$ also as a polynomial in $s$, by working over $\mathbb C(s)$ and using primitivity of the brackets. But
$$
              a+m-2<2a-r_i-r_j=d_i+d_j
$$
since $r_i+r_j\le p-m+2$. Thus all products of $m-2$ transfers vanish on the difference. If $m>2$ each word must now use at least three powers. The same argument with one fewer transfer and one extra required power applies. Descending to zero transfers gives (9).

Second, for fixed $s\ne0$ choose $L$ with $L(s)\ne0$. Contract (7) at $s$ and apply $E_{\hat j}(s)$. The right side is a multiple of $\tau_s$ in the exterior algebra, by the second identity in (8). On the left we have $L(s)E_{\hat j}(s) H|_{v_j=s}$ minus $W_{j,L}E_{\hat j}(s)\iota_s H$. The latter term has exterior factor $L(x)Q_j(s,x)$ by (6). Therefore as a polynomial in the $h$ exterior arguments
$$
      E_{\hat j}(s) H|_{v_j=s}
          \ \in\ \big([s,x_1]^{d_j},\ldots,[s,x_h]^{d_j}\big).        \tag{10}
$$
The ideal in (10) is an ordinary polynomial ideal. In particular no multiple of the two-form $\omega$ needs to be retained in either (9) or (10).

## 7. Separating several polynomial identities

We give a lemma on binary forms with labelled positions. A polynomial of degree $A$ in $x$ with active degrees $e_i$ has a **decomposition at $x$** if it can be written
$$
              \sum_{i=1}^k [x,v_i]^{e_i} P_i(x;\widehat v_i),        \tag{11}
$$
where each $P_i$ has degree $A-e_i$ in $x$ and is independent of $v_i$. All coefficients are polynomial. Other variables can be spectators.

**Uniqueness.** Such a decomposition is unique if
$$
                        e_i+e_l\ge A+k-1 \qquad (i\ne l).           \tag{12}
$$
In a zero expression apply the product of $E_l(x)$ over $l\ne i$. This kills every other term. It is injective on $P_i$ by (3), since the largest receiver degree before a step is $A-e_i+k-2$. This argument also works over any spectator coefficient space, including a quotient. At $k=1$ uniqueness is immediate.

**Undoing a single transfer.** We will need a test for the image of $E_i(s)$ from degrees $(b,d)$ to $(b+1,d-1)$ in $s,v_i$, for $d\ge b+2$. Set
$$
       \delta=\partial_{s_1}\partial_{v_{i,2}}
                           -\partial_{s_2}\partial_{v_{i,1}} .
$$
The image is exactly the kernel of $\delta^{b+1}$ there. The operators commute, so the image is killed. The dimension difference is $d-b-1$ by (3), and the test onto degree $d-b-2$ in $v_i$ is surjective by the formula
$$
   \delta^{b+1}\left([x,v_i]^{d-1} C(s)\right)
             =c_{b,d}[x,v_i]^{d-b-2} C(x),\qquad
              c_{b,d}=(b+1)!\frac{(d-1)!}{(d-b-2)!} .               \tag{13}
$$
Here $C$ is independent of $v_i$ and homogeneous of degree $b+1$ in $s$, and can depend on $x$. Indeed each derivative in $v_i$ leaves the corresponding directional derivative in $s$ along $x$. For surjectivity take fixed $x$ in the formula and vary that point.

**Lemma 5.** Suppose $H$ has $h=m-1$ exterior arguments of degree $a$ and active degrees $d_i$ as in (4), and admits a decomposition (11) at each exterior argument separately. Assume $a\ge2p+1$. Then $H$ is a sum over injections $\sigma$ from its exterior positions to its active positions,
$$
 H=\sum_\sigma\left(\prod_{u=1}^h
                [x_u,v_{\sigma(u)}]^{d_{\sigma(u)}}\right)
                P_\sigma(x_1,\ldots,x_h;v_{j(\sigma)}),             \tag{14}
$$
where $j(\sigma)$ is the one unused position. The coefficient has degree $r_{\sigma(u)}$ in $x_u$ and degree $d_{j(\sigma)}$ in its active variable.

**Proof.** We will not need alternation here. We prove the claim for any subset of $n$ active positions with $n-1$ other labelled arguments by induction on $n$, using the original $m,p$ throughout. The sizes on the subset are unchanged. Extra variables are spectators. With zero arguments there is nothing to prove. The case of a single argument is the hypothesis.

Use two of the remaining exterior arguments $s,x$. Expand at $s$,
$$
                         H=\sum_i Q_i(s,v_i) L_i(s;x,\ldots).
$$
Now $L_i$ has degree $r_i$ in $s$. The product of the $n$ transfers at $x$ kills $H$ by its expansion at $x$. Apply it to the expansion at $s$ and divide by $[s,x]$. We obtain
$$
            \sum_i d_i [s,v_i]^{d_i-1} E_{\hat i}(x)L_i=0,
$$
where hats refer only to the remaining positions. By (12) at degree $a-1$ with exponents $d_i-1$, every coefficient is zero, since $a\ge r_i+r_l+n$ by (4).

Fix $i$ and apply $E_{\hat i}(s)$ to the two original expansions of $H$. On the $s$ side only the $i$ term remains. On the $x$ side the $i$ term is zero by the preceding calculation with $x,s$ exchanged. Thus
$$
  Q_i(s,v_i) E_{\hat i}(s)L_i
         =\sum_{l\ne i} [x,v_l]^{d_l-1}[x,s]\,C_l .
$$
The factor $Q_i(s,v_i)$ divides each $C_l$. Indeed divide first by the common scalar $[x,s]$ on the right, which is relatively prime to $Q_i$. Use (12) at degree $a-1$ over the field $\mathbb C(s)$ with the $v_i$ coefficient space taken modulo the line of $Q_i$. The left side after division belongs to that line because its coefficients are polynomial and $Q_i$ is independent of $x$. Uniqueness puts each $C_l$ in the line and primitivity of $Q_i$ gives polynomial division. It follows that $E_{\hat i}(s)L_i$ admits a decomposition at $x$ with $k=n-1$ active positions, exponents $d_l-1$, and every coefficient divisible by $[x,s]$.

We undo these $k$ transfers one at a time, preserving a decomposition at $x$. At a step undoing the transfer from $v_j$, write $b$ for the $s$-degree before that transfer. Thus the current degree is $b+1$ and $b\le r_i+k-1$. The current exponent in slot $j$ is $d_j-1$, with $d_j\ge b+2$. Other exponents $e_l$ are $d_l-1$ or $d_l$. Apply (13) at $j$ to the current decomposition. Its sum maps to zero, since the tensor is in the image of the transfer.

* On the **first** step the $j$ term maps to zero on its own by $[x,s]\mid C$, where $C$ is its coefficient. The other terms remain a decomposition on $k-1$ positions and are independent by (12).
* On any later step, $b\le r_i+k-2$. The $j$ term now has exponent $d_j-b-2$ and the others keep theirs. They satisfy (12) with $A=a$ and $k$ positions. The only new inequality to check is
$$
        (d_j-b-2)+(d_l-1)\ge a+k-1.
$$
It follows from $a\ge r_i+r_j+r_l+2k$, since $r_i+r_j+r_l\le p-m+3$, $k\le m-1$ and $a\ge2p+1$. Pairs of unchanged exponents use $a\ge r_l+r_t+k+1$. This last bound also suffices on the first step. Thus again each term maps to zero.

By (13) the coefficient of the $j$ term vanishes at $s=x$ and hence is divisible by $[x,s]$, by bihomogeneity. Divide by $d_j[x,s]$ and raise its bracket exponent from $d_j-1$ to $d_j$ to recover this term. Each other term has a coefficient killed by $\delta^{b+1}$, so we invert the transfer on that coefficient alone. This is a fixed linear inverse on its image, so polynomial coefficients in the spectator variables are retained. By (3) the sum of the recovered terms is the original tensor before this transfer.

We have now obtained a decomposition of $L_i$ at $x$, and the same argument works at each other exterior position. Induction on the remaining $k$ active positions, with $s$ treated as a spectator, proves (14). All operations respect degrees. $\square$

## 8. Using the one unused position

Equation (9) and alternation give the decomposition required by Lemma 5 in every exterior position. Fix an injection in (14) and write $i_u=\sigma(u)$ and $j=j(\sigma)$. Apply (10) with this $j$. The terms of (14) in which $j$ occurs in an assigned pair already vanish modulo the ideal of (10) since $v_j=s$. In every remaining term each assigned power is differentiated once at $s$, replacing $[x_u,v_i]^{d_i}$ by $d_i [x_u,s][x_u,v_i]^{d_i-1}$.

Apply one more product of transfers,
$$
                     \prod_{1\le u<w\le h} E_{i_u}(x_w).
$$
These preserve the ideal in (10). Any other bijection to the positions different from $j$ assigns some $i_u$ to a later exterior position $w>u$, so one of these derivatives kills it. For the desired bijection the result, up to a nonzero scalar, is
$$
  \left(\prod_{u<w}[x_u,x_w]\right)
  \left(\prod_u [x_u,s]\right)
  P_\sigma(x_1,\ldots,x_h;s)
  \prod_u [x_u,v_{i_u}]^{d_{i_u}-1-(h-u)} .                          \tag{15}
$$
All exponents are nonnegative. Take $s=(1,0)$ in coordinates adapted to any fixed nonzero $s$, and write $x_u=(1,t_u)$. Modulo $(t_1^{d_j},\ldots,t_h^{d_j})$ the last product is a unit over the rational function field of the active variables, since it has nonzero constant term. Cancel it. The remaining polynomial has degree in $t_u$ at most
$$
                (h-1)+1+r_{i_u}=h+r_{i_u}<d_j ,
$$
using $r_{i_u}+r_j\le p-m+2$ and $a>2p$. Thus it must be identically zero before reduction. The first two products are nonzero polynomials. We conclude that $P_\sigma$ vanishes at the chosen $s$, hence at every nonzero $s$. This eliminates every injection and proves $H=0$.

This contradicts the choice of a nonzero maximal profile. Together with Section 4 this proves Theorem 1. $\square$

## 9. Limits of the argument

The estimates count factors as well as letters. The even argument needs $m+2$ directions and the simultaneous tests in Section 6 need at most $m+2$. The cost of recovering a single direction in Lemma 3 grows with $m$. In Section 7 the first undo has a prescribed factor $[x,s]$. Without it, the stated use of uniqueness at that step could require a larger degree. These are sufficient conditions on the method. They give no obstruction to ordinary Foulkes outside (1).

There is an exact obstruction to using (5) by itself at equality. Let $a=2m$, $p=m$, and use only singleton blocks. In the original profile, before exterior complement, choose a nonzero binary linear form $L$ and take
$$
        F_0(X_1,\ldots,X_m;v_1,\ldots,v_m)
           =\left(\prod_{q=1}^m L(X_q)\right)
                    \det\left([X_q,v_i]^{a-1}\right)_{q,i=1}^m .
$$
This tensor is nonzero, since the powers at distinct projective points are independent. Applying $\mathcal D_s$ gives a factor $[X_q,s]$ in every row of the determinant. Thus evaluating one binary argument at $s$ gives zero even after the derivatives at the other binary arguments. The derivative at the evaluated argument itself only contributes the Euler factor $a$ there. Taking exterior complement as in Section 2, this says precisely (5), since evaluation of the resulting binary wedge at $s$ gives exterior multiplication by the pulled-back evaluation covector, proportional to $\tau_s$.

There is no conclusion of failure of the ordinary inequality. This single profile by itself cannot be a lost input. In fact replacing the first outside letter by $L$ gives a nonzero lower-degree component. Up to nonzero constants this is the wedge of
$$
                        L(X)L(Y)[X,Y]^{a-1}
$$
with the other $m-1$ factors $L(X)[X,v_i]^{a-1}$ for $i\ge2$. The two-form is nondegenerate on $L U_{a-1}$ of dimension $2m$, and the other factors have nonzero wedge for generic $v_i$. Exterior injectivity in degree $m-1$ applies. But a lost input must be killed by this substitution by (2) at outside degree $m-1$. Thus further equations genuinely matter at this boundary.
