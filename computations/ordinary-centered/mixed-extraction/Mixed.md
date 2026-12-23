# Two independent extractions in the adjacent Foulkes comparison

Research draft of 22 December 2026. Work over $\mathbb C$. The argument awaits independent review. The unrestricted ordinary conjecture remains open.

## 1. A test on labelled tensors

Write $V_j=S^jV$ for a symmetric power of a finite dimensional vector space. Use covector arguments $v_1,\ldots,v_a$ with $a\ge2$ and put $d=a-1$. An input $F\in V_a^{\otimes a}$ is homogeneous of degree $a$ in each argument. We impose no permutation symmetry for now. Introduce two more arguments $u,w$. Write
$$
 E_{pq}=p\cdot\partial_q,\qquad s_{pq}=\text{interchange of }p,q,
 \qquad D_p=\prod_{i=1}^a E_{p i},\qquad D_{p,\hat i}=\prod_{j\ne i} E_{p j}.
$$
An index denotes the corresponding $v_i$. The two operators under consideration are
$$
 BF=D_u F+\sum_{i=1}^a s_{ui}D_{u,\hat i}F,\qquad
 KF=D_w D_u F.                                                       \tag{1}
$$
The first is the [adjacent correction](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction). The second gives, up to the constant $(a(a-1))^a$, the values of the multilinear form $F$ on
$$
                   (uw P_1,\ldots,uw P_a),\qquad P_i\in S^{a-2}V^* .
$$
Indeed the pure powers $P_i=v_i^{a-2}$ span, also when $a=2$.

**Theorem 1.** The joint map $(B,K)$ is injective. More precisely, in the Fischer product with squared monomial norms given by exponent factorials, if $KF=0$ then
$$
 \boxed{\displaystyle
        \sum_i\|D_{w,\hat i} BF\|^2\ \ge\
        \sum_i\|D_{w,\hat i}D_u F\|^2.}                             \tag{2}
$$
The right hand side is positive for every nonzero input.

For the [ordinary comparison](#5-the-ordinary-comparison) one takes alternating $F$. The earlier simultaneous test implies that a lost vector vanishes on all tuples $(u^2 P_i)_i$. Theorem 1 forces any such nonzero vector to survive on tuples $(uw P_i)_i$. At $a=4$ in three letters, the [ranks](ranks.txt) on weight $(6,5,5)$ are $13$ with one repeated factor and $38$ with the two arguments free, out of $43$ input dimensions.

## 2. A cancellation using all omissions

The adjoint of $E_{pq}$ is $E_{qp}$. On fixed degrees this gives
$$
             \|E_{pq}H\|^2-\|E_{qp}H\|^2=(\deg_q-\deg_p)\|H\|^2.    \tag{3}
$$
Thus $D_u$ is injective on the indicated inputs, since each step has donor degree $a$ and receiver degree at most $a-1$. Each $D_{w,\hat i}$ is injective on the result since each donor has degree $d$ and the receiver has degree at most $d-1$.

Put $G=D_u F$, $Q_i=s_{ui}D_{u,\hat i}F$ and
$$
       Y_i=D_{w,\hat i}G,\qquad R_i=D_{w,\hat i}Q_i,\qquad
       A_i=E_{ui}s_{ui}.
$$
On degrees $(a,d)$ at $u,i$, $A_i$ is self-adjoint and invertible. This follows by commuting the swap through the adjoint and applying (3) after the swap. Since $A_iQ_i=G$ and $A_i$ commutes with $D_{w,\hat i}$,
$$
            R_i=A_i^{-1}Y_i,\qquad s_{wi}R_i=R_i .                  \tag{4}
$$
For the second identity write $R_i$ as the product of all $E_{wj} E_{ij}$ for $j\ne i$ on $s_{ui}F$. Here the two receiving arguments start empty and enter identically.

Assume $KF=0$. Then $E_{wi}Y_i=0$. Both degrees are $d$, so (3) gives $E_{iw}Y_i=0$ as well. Equivalently $Y_i$ transforms by the $d$th power of the determinant under changes of $w,i$. The two shears generate the special linear group, and scaling either argument gives the character.

**Lemma 2.** Under this assumption,
$$
       \sum_i\langle Y_i,D_{w,\hat i}BF\rangle
            =\sum_i\left(\|Y_i\|^2+a\langle Y_i,R_i\rangle\right). \tag{5}
$$

**Proof.** For distinct $i,j$ denote omission of both labels by $\widehat{ij}$. Set $S_{ij}=D_{w,\widehat{ij}}Q_j$. In the term indexed by $i$ on the left of (5), $Q_j$ contributes through
$$
 D_{w,\hat i}Q_j=E_{wj} S_{ij}
       =E_{wi}E_{ij}S_{ij}-E_{ij}R_j .                               \tag{6}
$$
This uses $[E_{wi},E_{ij}]=E_{wj}$ and $E_{wi}S_{ij}=R_j$. Pairing with $Y_i$ kills the first term by $E_{iw}Y_i=0$.

For fixed $j$ put $H_{ij}=D_{w,\widehat{ij}}G$. Commuting in the other direction gives
$$
 \sum_{i\ne j}E_{ji}Y_i
    =\sum_{i\ne j}E_{ji}E_{wj}H_{ij}
    =E_{wj}\sum_{i\ne j} E_{ji}H_{ij}-dY_j
    =E_{wj}E_{jw}Y_j-dY_j=-dY_j.                                   \tag{7}
$$
The penultimate step differentiates the $d$ coefficients of $w$ in $D_{w,\hat j}$ by the product rule. The term $-Y_j$ at each index comes from $[E_{ji},E_{wj}]=-E_{wi}$. Thus the minus terms in (6), after adjunction and summation over $i\ne j$, supply $d\langle Y_j,R_j\rangle$. The index $i=j$ supplies one further copy. This proves (5). $\square$

For use away from the kernel, the exact remainder to add to the right of (5) is
$$
       \sum_i\left\langle E_{iw}Y_i,\
                      \sum_{j\ne i}E_{ij}S_{ij}-E_{iw}R_i\right\rangle .
                                                                         \tag{8}
$$
Indeed these are the discarded terms in (6) and (7). Also $\|E_{iw}Y_i\|=\|KF\|$ by (3).

## 3. The sign with a larger third degree

For odd $d$, (4) and $s_{wi}Y_i=-Y_i$ give $\langle Y_i,R_i\rangle=0$. For even $d$ we need the following version of the [three-slot compression](../four-slot-transfer/Four.md#8-the-sign-of-a-compressed-inverse). The third slot now has degree $d+1$.

**Lemma 3.** Let $\Pi$ be orthogonal projection onto the determinant subspace for $i,w$, each of degree $d$. Write $x=v_i$. On this subspace in the three slots $u,x,w$, the compression of $A_i^{-1}$ is scalar on the type $(2d+1-t,d,t)$, $0\le t\le d$, with value
$$
      \frac{2(-1)^t}{(m+1)(m+2)}\sum_{j=0}^{m}(-1)^j,\qquad m=d-t .    \tag{9}
$$
In particular the compression is positive semidefinite for even $d$.

**Proof.** Extra slots are spectators. We may increase the alphabet to at least three letters. The projection is averaging over the special unitary group mixing $x,w$, since that group preserves the Fischer product and its complexified Lie algebra gives special linear invariance. By matrix Cauchy and Pieri the subspace is
$$
            \mathbf S_{(d,d)}V\otimes V_{d+1}
                 =\bigoplus_{t=0}^d \mathbf S_{(2d+1-t,d,t)}V .
$$
The operator commutes with the letter group, so it suffices to evaluate on a highest vector. Write $J$ for the determinant of $u,x,w$ in the first three coordinates and $[x,w]=x_1w_2-x_2w_1$. Use
$$
                            J^t[x,w]^m u_1^{m+1}.
$$
The group average commutes with multiplication by $J^t$. The transfer kills $J$, and swapping $u,x$ negates $J$. Thus taking the inverse after multiplication by $J^t$ gives $(-1)^t J^t$ times the inverse on degrees $m+1,m$ at $u,x$. This removes the determinant without making any assumption on how it scales the metric.

It remains to work in two letters. The normalized vector $[x,w]^m$ has equal absolute coefficients $1/\sqrt{m+1}$ on paired orthonormal monomials, by the binomial expansion. Contracting against it on both sides of the inverse therefore gives $1/(m+1)$ times the partial trace over the $x$ factor. This partial trace is scalar on the irreducible $u$ factor by unitary equivariance, so the scalar of the compression is the full trace divided by $(m+1)(m+2)$.

In the pair of degrees $m+1,m$ the summand with second row $j$ has dimension $2(m+1-j)$. The transfer after the swap acts by $(-1)^j(m+1-j)$, by applying it to $[u,x]^j u_1^{m+1-j}x_1^{m-j}$. Summing dimensions times the reciprocal eigenvalues and restoring the sign gives (9). A nonzero sum requires $m$ even, hence $t$ even if $d$ is even. $\square$

**Conclusion of Theorem 1.** Both parities give $\langle Y_i,R_i\rangle\ge0$ under $KF=0$. By (5) the left side there is at least $\sum_i\|Y_i\|^2$. Cauchy–Schwarz on the direct sum over the omissions gives (2). Injectivity follows from (3).

## 4. What an alternating vector can lose

Suppose $F$ alternates in its $a$ slots. Put $X=\bigwedge^a V_a$ and $E=V_a\otimes\bigwedge^a V_d$. Both $B,D_u$ map $X$ to $E$. For $J_0=V\otimes\bigwedge^{a+1}V_d$ set
$$
    jT(u;v)=\langle u,T(u,v_1,\ldots,v_a)\rangle,\qquad
    \pi:E\to E/jJ_0,\qquad
    N=\ker\pi(D_u+\mathrm i B),\quad \mathrm i^2=-1 .
$$
The [two-equation test](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction) gives
$$
                  N=\{F\in X:D_u F\in jJ_0,\ BF=0\}.                 \tag{10}
$$
Indeed $\partial_u BF=\sum_i(1+s_{ui})\partial_{v_i}D_{u,\hat i}F$ has zero full alternation, hence $BF\perp jJ_0$. Also $\langle D_uF,BF\rangle$ is real since $BF=(I+\sum_i A_i^{-1})D_u F$. Pairing the kernel equation with $BF$ proves (10).

For $F\in N$ the polynomial $G=D_u F$ vanishes at $v_i=u$ by alternation of $T$. Hence
$$
                    F(u^a,uP_2,\ldots,uP_a)=0
                           \qquad(P_i\in S^d V^*) .                  \tag{11}
$$
Apply $D_w$ to $BF=0$ and put $w=u$ after the transfers. Each $D_{w,\hat i}Q_i$ then vanishes by (11), since it is obtained from $F$ with argument $u^a$ in position $i$ and with a factor $w$ at every other position. The additional $E_{wi}$ differentiates only $v_i$ and commutes with setting $w=u$. Thus $(KF)(u,u;v)=0$.

Theorem 1 now shows that $K$ embeds $N$ into
$$
 \boxed{\displaystyle
  Z=\left(\bigoplus_{\substack{2\le s\le a\\s\ {\rm even}}}
                    \mathbf S_{(2a-s,s)}V\right)
                        \otimes\bigwedge^a V_{a-2}.}                  \tag{12}
$$
Indeed $K$ is symmetric in $u,w$ and alternating in the remaining slots. In degrees $a,a$, the swap acts by $(-1)^s$ on second row $s$ and the diagonal detects precisely the summand $s=0$. This follows by testing the highest polynomials $[u,w]^s u_1^{a-s}w_1^{a-s}$.

**Orders at coincidences.** There is a refinement of (12). Suppose $F\ne0$ is alternating of order $r$ at a pair of original slots. Order means the least exponent of $t$ in the substitution $v_i=v_j+t z$ with free arguments. Alternation makes $r$ odd and $r\le a$. If $BF=0$, then $G$ has order at least $r-1$ at $u=v_i$ for every $i$.

In fact $G+Q_i=(I+A_i^{-1})G$ equals $-\sum_{j\ne i}Q_j$. In $Q_j$ with $j\ne i$, the original index $j$ is now evaluated at $u$, and just one derivative acted on the original slot $i$. This lowers the order at that pair by at most one. On the pair $u,v_i$ of degrees $a,d$, the summand with second row $k$ has order precisely $k$ for every nonzero vector in it. The order filtration is equivariant and these summands occur once each, with highest polynomials $[u,v_i]^k u_1^{a-k}v_{i,1}^{d-k}$. The eigenvalue of $A_i$ there is $(-1)^k(a-k)$. Consequently $I+A_i^{-1}$ can vanish only at $k=d$, and $d\ge r-1$. This proves the assertion.

The same lower bound on the order holds for $R_i$ at $u=v_i$, since $D_{w,\hat i}$ preserves the vanishing and $A_i^{-1}$ preserves the filtration. By (4) it holds at $u=w$ as well. From $BF=0$ we have
$$
                       KF=-\sum_i E_{wi}R_i .
$$
No derivative on the right acts on $u,w$. Hence the order at $u=w$ is at least $r-1$. On the subspace of $N$ with original order at least $r$, we can require $s\ge\max(2,r-1)$ in (12). Each mixed pair consisting of one new and one old argument has order at least $r-2$, by applying $D_w$ to $G$ and using symmetry. Each pair of original arguments retains order at least $r-4$ by the number of derivatives. These lower bounds are vacuous when nonpositive.

## 5. The ordinary comparison

Let $\lambda\vdash a(a+1)$ have $a$ rows and $\lambda_a=1$. Set $\mu=\lambda-(1^a)$. Write $[U]_\mu$ for Schur multiplicity. By [removing one determinant](../alternating-recovery/Recovery.md#4-returning-to-the-ordinary-multiplicities), in stable dimension
$$
 \begin{aligned}
 S&=[S^a V_{a+1}]_\lambda=[X]_\mu,\\
 T&=[S^{a+1} V_a]_\lambda=[E/jJ_0]_\mu .
 \end{aligned}
$$
Here the right hand sides may be calculated in $a-1$ letters, where $j$ is injective. Indeed vanishing of the pairing with one slot implies vanishing at all slots by alternation, and generic arguments span. The reduction uses the determinant to identify the source and the signed maximal minors to lift the target. The relations among those minors are exactly the images of $j$.

To state a smaller bound, put $L=I+\sum_i A_i^{-1}$, let $s_{uw}$ exchange the two new variables, and define
$$
 \begin{aligned}
     M&=D_w j:J_0\longrightarrow V_a\otimes V_a\otimes
                                      \bigwedge^a V_{a-2},\\
     C(T_0)&=\big((I-s_{uw})M T_0,\ (M T_0)|_{w=u}\big).
 \end{aligned}
$$
Use the same letter space throughout these maps.

**Corollary 4.** The following are upper bounds on the possible loss.
$$
 \boxed{\displaystyle
   S-T\le [N]_\mu
       \le [M(\ker C\cap\ker(Lj))]_\mu
       \le [M(\ker C)]_\mu
       \le \min\{ [Z]_\mu,\ [\ker C]_\mu\}.}                        \tag{13}
$$
In particular, if the symmetry and diagonal tests on $M T_0$ force $M T_0=0$ on this type, then the ordinary comparison holds. It suffices to impose them on $\ker(Lj)$.

**Proof.** The first bound is rank-nullity for (10). Write $D_u F=jT_0$ there. We have $LjT_0=BF=0$, $KF=M T_0$ and $C(T_0)=0$ by Section 4. Theorem 1 makes $F\mapsto KF$ injective on $N$. Finally $M(\ker C)$ is contained in $Z$. All maps commute with letter changes, proving (13). $\square$

At $a=4$ in three letters the [exact test](relations.txt) has rank $36$ on all $36$ columns of $J_0$ in weight $(6,5,5)$. This weight occurs in every polynomial irreducible of degree $16$ in three letters by dominance and the tableau weight criterion. Thus (13) suffices at this order. At $a=5$ in three letters the corresponding rank is at least $369$ out of $384$ at weight $(9,8,8)$. This bounds the dimension of the loss in that weight by $15$. The next section shows why the two tests in $C$ alone leave a genuine residual space.

These numbers illustrate the test. The [earlier rank calculation](../alternating-recovery/operators.txt) already detects these small orders in three letters.

## 6. Exactly one letter beyond a binary alphabet

Work in three letters $x,y,z$, and take $a\ge4$. Write $U=\langle x,y\rangle$, $p_i=x^{d-i}y^i$, $0\le i\le d$, and $q_i=x^{d-1-i}y^i$, $0\le i\le d-1$. Use unnormalized alternating determinants for wedges. We describe the entire subspace of $J_0$ with $z$-degree one. It has the form
$$
      T_0=\sum_{\ell=x,y} \ell\otimes
          (p_0\wedge\cdots\wedge p_d\wedge zf_\ell),
                               \qquad f_\ell\in S^{d-1}U .            \tag{14}
$$
Indeed $S^d U$ has dimension $a$, so all $a$ binary factors must appear, and the marked letter cannot use $z$.

**Proposition 5.** On (14), $M$ is injective. The kernel of $C$ is zero if $a$ is even. For odd $a$ it consists of the pairs
$$
                  (f_x,f_y)=(\partial_x f,\partial_y f),
                                     \qquad f\in S^d U .              \tag{15}
$$
Its dimension is $d+1$. The map $Lj$ is injective on this residual space.

**Proof.** With $[u,w]=x(u)y(w)-y(u)x(w)$ and $\partial_w$ binary directional differentiation, we have
$$
 M T_0=d!\,[u,w]^d
      \left(q_0\wedge\cdots\wedge q_{d-1}\wedge
                 z\sum_{\ell=x,y}\ell(u)\partial_w f_\ell\right).     \tag{16}
$$
If the factor containing $z$ goes to $u$, or if its $z$ is differentiated, the remaining $a$ factors would lie in the binary space of dimension $d$, giving zero. Otherwise expand at $u$ along the $p_i$. The determinant obtained from $p_i(u)$ in the first column and the coefficients of $\partial_w p_i$ in the remaining columns equals $d![u,w]^d$. Indeed deleting row $i$ from the derivative matrix gives the product
$$
                   d!\binom di x(w)^i y(w)^{d-i},
$$
by the two diagonals in $\partial_w p_j=(d-j)x(w)q_j+j y(w)q_{j-1}$, omitting zero terms. Expansion including the sign $(-1)^i$ proves the formula.

Since $d-1>0$, (16) proves injectivity. The diagonal is zero. Symmetry requires the matrix $(\partial_k f_\ell)_{\ell,k=x,y}$ to be symmetric for even $d$ and skew-symmetric for odd $d$. In the first case take $f=(xf_x+yf_y)/d$ and differentiate to obtain (15). In the second case $f_x$ is a multiple of $y^{d-1}$ and $f_y$ a multiple of $x^{d-1}$. The off-diagonal equation forces both to vanish because $d\ge3$.

Finally, for even $d\ge4$ the space (15) is irreducible under binary letter changes. The exterior product of the $p_i$ supplies a fixed determinant character, and the gradient inclusion is the polarization $S^d U\hookrightarrow U\otimes S^{d-1} U$. It suffices to check $f=x^d/d$. At the first coordinate covector in the $u$ slot, take the coefficient of $p_1\wedge\cdots\wedge p_d\wedge zx^{d-1}$ in $LjT_0$. By the [pair formula for the reverse transfer](../exterior-transfer/Exterior.md#4-a-coefficient-of-the-reverse-map), with $b_i=(-1)^i/((d+1)\binom di)$, it is
$$
       1+\sum_{i=1}^d(b_i-b_0)+(b_1-b_0)
                      =\frac{d-2}{d(d+2)}\ne0 .                     \tag{17}
$$
Only pairs containing $p_0$ can remove that factor from the wedge. The two signs for moving the other factor to the front and back cancel. To evaluate the sum, integrate $\sum_{i=0}^d (-t)^i(1-t)^{d-i}$ from zero to one. The terms integrate to $b_i$ and the geometric sum is $(1-t)^{d+1}+t^{d+1}$ for even $d$. This proves the last assertion. $\square$

For example, the vector in (17) has highest weight $(ad/2+d,ad/2,1)$. Raising $z$ to $x$ or $y$ repeats a binary exterior factor, and raising $y$ to $x$ kills the binary determinant. For every odd $a\ge5$ this gives a nonzero $M T_0$ of the symmetry and diagonal required in (12) within the letter range of the ordinary problem. It violates $LjT_0=0$.

This distinction is the reason for retaining both tests in (13). The [earlier support bound](../exterior-transfer/Exterior.md#1-an-obstruction-measured-by-the-support-of-a-relation) already gives the comparison throughout (14), since at most $a+2$ forms occur. The new calculation identifies the failure of the symmetry and diagonal criterion there. In general, it remains to control the image of $M$ on the joint kernel in (13), or to exclude its occurrence from actual vectors $D_uF=jT_0$.
