# Separating one letter in the Foulkes transfer

Research draft of 20 December 2026. We work over $\mathbb C$. Independent review and formal verification are pending. The unrestricted ordinary comparison remains open.

## 1. The question of cancellation

Write $V_r=\operatorname{Sym}^r V$, $h=\dim V$, $a\ge3$, $d=a-1$, $B=V_d$ and $C=V_a$. Put
$$
                E=C\otimes\bigwedge^a B .
$$
An element $G$ is a polynomial in slots $u,v_1,\ldots,v_a\in V^*$ of degrees $a,d,\ldots,d$, alternating in the last $a$ slots. Call these the low slots. Work first with labeled slots and use the Fischer inner product, with orthogonal monomials of squared norm the product of their exponent factorials. Set
$$
  P_i=u\cdot\partial_{v_i},\qquad R_i=v_i\cdot\partial_u=P_i^*,
  \qquad A_i=P_i s_i,\qquad L=I+\sum_{i=1}^a A_i^{-1},                 \tag{1}
$$
where $s_i$ interchanges $u$ and $v_i$. Each $A_i$ is self-adjoint and invertible. Indeed $R_i$ exchanges the degrees $a,d$, injectively by $\|R_i G\|^2-\|P_i G\|^2=\|G\|^2$. The two spaces have equal dimension, and $A_i=s_i R_i$. The sum in (1) preserves $E$.

The operator $L$ occurs on both sides of the adjacent ordinary Foulkes comparison at last part one. Section 6 explains why its kernel matters. Our question is whether large sums of terms can cancel in (1). We prove two results about the entire space
$$
                  E(K)=C\otimes\bigwedge^a K,\qquad K\subseteq B ,
$$
with **no restriction on the first slot**. The operator may take this space out of itself.

**Theorem A.** Fix an orthonormal letter basis $x_1,\ldots,x_h$. Take $K$ spanned by the degree-$d$ monomials whose first nonzero exponent is even, together with $x_h^d$. Then
$$
                       \ker L\cap E(K)=0 .                            \tag{2}
$$
When $h=d=a-1$ and $a$ tends to infinity, $\dim K/\dim B\to 1/3$. The same injectivity holds for a general subspace of dimension $\dim K$. We give two more intrinsic tests for (2) in Section 2.

**Theorem B.** Let $0\le t\le\lfloor a/3\rfloor$. For every nonzero form $f\in V_{d-t}$, (2) holds with $K=fV_t$. More generally, replace $\bigwedge^a(fV_t)$ by
$$
                \Phi(v_1,\ldots,v_a)\,\bigwedge^a V_t ,
$$
where $\Phi$ is symmetric, of degree $d-t$ in every slot, and $\Phi(v,\ldots,v)$ is not identically zero. The proof gives the exact numbers of positive and negative eigenvalues of a compression of $L$.

Theorem A separates a letter by orthogonality. Theorem B allows extensive overlap between multiples of different letters. It separates two permutation symmetries by opposite signs. Neither result requires a bound on the number of summands of $G$.

## 2. What one low slot can see

Suppose $G\in E(K)$ and $LG=0$. Write $Q_i=A_i^{-1}G$. Then
$$
                 G+\sum_i Q_i=0,\qquad R_i Q_i=s_iG .                 \tag{3}
$$
All low slots of $Q_i$ other than $i$ still belong to $K$. At slot $i$ the first equality expresses $Q_i$ as a sum of terms which have that slot in $K$. Thus **every low slot of every $Q_i$ belongs to $K$**. The second equality now puts the first slot of $G$ in $VK$, the image of multiplication $m:V\otimes K\to C$.

For tensors of degree $d$ in every slot, alternating in the low slots, write $\mathcal A$ for orthogonal projection to full alternation. A decomposition into cosets gives
$$
                  \sum_{i=1}^a s_i=I-(a+1)\mathcal A .                 \tag{4}
$$
Only the sum is asserted to preserve alternation in the low slots.

**First test.** If $m$ is injective, then (2) holds.

Indeed there is a unique $V$-valued $T$ in $V\otimes K\otimes\bigwedge^a K$ with $G=\langle u,T\rangle$. Comparing the two expressions for $s_iG$ by injectivity of multiplication at site $i$ gives $\partial_u Q_i=s_iT$, where $\partial_u$ is the full gradient. Pair with $u$, apply Euler's identity, sum over $i$ and use injectivity now at the first slot. This gives
$$
                  \left(aI+\sum_i s_i\right)T=0 .
$$
By (4), $T$ is fully alternating. Differentiating (3) gives $\partial_uG=aT$. In polarized tensor notation this means that the extra letter of $T$ is symmetric with every letter of the first slot. By alternation it is symmetric with every letter in every slot. The corresponding transpositions generate the full symmetric group on the letters. Thus $T$ is symmetric under exchanging slots, forcing $T=0$.

**Second test.** Write $V=\mathbb C x\oplus W$ orthogonally with $x$ a unit vector. Suppose
$$
                             xK\perp WK .                              \tag{5}
$$
Then every $G\in\ker L\cap E(K)$ belongs to
$$
       \operatorname{Sym}^a W\otimes\bigwedge^a(K\cap\operatorname{Sym}^d W).
                                                                        \tag{6}
$$
Conversely the kernel computed there, using only $W$, embeds in the original kernel.

To prove this, split $G=x(u)F+G_W$ with first slots in $xK$ and $WK$ respectively. Here $F\in K\otimes\bigwedge^a K$. In $R_i Q_i=s_iG$ compare the parts in $xK$ at slot $i$. This gives $\partial_{x(u)}Q_i=s_i F$. Hence
$$
             \partial_{x(u)}G=-\sum_i s_i F .
$$
Project the first slot to $K$. The derivative of $G_W$ projects to zero by (5) and adjunction. If $M$ is the compression to $K$ of $I+x\partial_x$, then
$$
                 \left(M_0+I-(a+1)\mathcal A\right)F=0 ,              \tag{7}
$$
where the subscript means action at the first slot.

On $\ker\mathcal A$ the form in (7) is strictly positive. On $\operatorname{im}\mathcal A$ it is strictly negative. Indeed $I\le M\le aI$, and equality at the upper end requires the first slot to be a multiple of $x^d$. Full alternation would then put every slot on that line, giving zero. For a self-adjoint form with these signs, pairing a putative kernel vector $F_++F_-$ with $F_+-F_-$ and taking real parts cancels the cross terms and forces both components to vanish. Here $F_+\in\ker\mathcal A$ and $F_-\in\operatorname{im}\mathcal A$.

It follows that $F=0$ and $\partial_{x(u)}Q_i=0$ for all $i$. Thus $G$ is independent of $x(u)$, and so is $R_i Q_i$. Since $R_i Q_i=s_iG$, all the low slots of $G$ are independent of $x$ too. This proves (6). The converse follows because the two-site isomorphisms restrict to isomorphisms on $W$.

## 3. An explicit large subspace

For a monomial space, (5) holds if the allowed exponents of $x$ contain no consecutive integers. In Theorem A the exponents of $x_1$ are zero or positive even integers when $h>1$. Removing the $x_1$ terms leaves exactly the same rule on $x_2,\ldots,x_h$. Iterate (6). With just one letter left the exterior power is zero. This proves (2). Injectivity on a general space of the same dimension follows by openness of full column rank in a Grassmannian chart.

For the density assertion, a uniformly chosen monomial gives a uniform weak composition of $d$ into $h=d$ parts. For fixed $k$ and fixed initial parts with sum $s$, the probability of that prefix tends to $2^{-s-k}$ by the ratio
$$
        \frac{\binom{d-s+h-k-1}{h-k-1}}{\binom{d+h-1}{h-1}} .
$$
The probability of $k$ initial zeros tends to $2^{-k}$. Large exponents in the first $k$ positions have uniformly small probability by the mean one in each position. Thus we may take the limit at the first positive part. Its probability of being even is
$$
                    \sum_{j\ge0}2^{-j}\sum_{r\ge1}2^{-2r-1}
                    =\frac13 .
$$
The exceptional last monomial has vanishing density. For $h\ge3$ and $d\ge2$ there is no common nonconstant divisor, as witnessed by $x_h^d$ and $x_1^2x_2^{d-2}$.

## 4. The compression at a power of one letter

Keep $V=\mathbb C x\oplus W$. Call the degree in $W$ the transverse degree and write $N_i$ for its operator at slot $i$, with $u$ indexed by zero. Set
$$
 B_t=x^{d-t}V_t,\qquad \mathcal F_t=B_t\otimes\bigwedge^a B_t,
 \qquad UF=x(u)F .
$$
The space $B_t$ consists of all degree-$d$ forms of transverse degree at most $t$. Denote by $H$ the Hermitian form on $\mathcal F_t$ given by
$$
                  H(F,F')=\langle UF, LUF'\rangle .
$$

**Signature theorem.** If $3t\le a$, the form is positive definite on $\ker\mathcal A$ and negative definite on $\operatorname{im}\mathcal A$ in $\mathcal F_t$. With $m=\dim B_t$, its positive, negative and zero indices are
$$
                  \left(m\binom ma-\binom m{a+1},
                         \binom m{a+1},0\right).                       \tag{8}
$$
No orthogonality of these spaces for $H$ is required. The indices follow from their dimensions and the two strict signs.

**Why the compression suffices.** Suppose $G\in E(B_t)$ is in the kernel of $L$. By (3), all low slots of $Q_i$ belong to $B_t$ and the first slot of $G$ belongs to $VB_t$. Thus the first slot of $G$ has transverse degree at most $t+1$. The inverse $A_i^{-1}$ preserves the total transverse degree of its two slots. For $a\ge4$ the total transverse degree of the pair $u,v_i$ is at most $2t+1\le d$. In $R_i Q_i=s_iG$ the right side has first transverse degree at most $t$. The same holds on the left before applying $R_i$. Indeed, at fixed pair total at most $d$, the largest first transverse degree in $Q_i$ survives under $x(v_i)\partial_{x(u)}$, and all other contributions of $R_i$ decrease it. Hence $G=-\sum Q_i$ belongs to $U\mathcal F_t$.

For $a=3,t=1$ the extra possibility has pair total three. Use bidegrees in $W$ at $u,v_i$. Write $R_i=X_i+Y_i$, where $X_i=x(v_i)\partial_{x(u)}$ and $Y_i$ uses only $W$. The only components of $Q_i$ at this total have bidegrees $(3,0)$ and $(2,1)$. Therefore
$$
 X_i Q_i^{2,1}=-Y_i Q_i^{3,0},\qquad
                       (s_i G)^{1,2}=Y_i Q_i^{2,1}.
$$
Since $X_i$ only changes the powers of $x$, the first equality makes the three $W$ letters of $Q_i^{2,1}$ fully symmetric, by polarizing the cubic at $u$. Hence the two high $W$ letters of $G$ are symmetric with the $W$ letter at any low slot of transverse degree one. At most one low slot can have transverse degree zero, since those slots alternate and the zero-degree space is a line. Thus at least two of the low $W$ letters would be symmetric with each other, contrary to alternation. This eliminates first degree two in $G$. For $t=0$ there are no nonzero input wedges.

We conclude that $G=UF$ with $F\in\mathcal F_t$. Now $H(-,F)=0$ forces $F=0$ by (8).

### 4.1. Positivity by a triangular inverse

Use labeled slots with transverse degrees at most $t$. For a pair $u,v_i$ write $p,q$ for its transverse degrees and use $X_i,Y_i$ as above. The pair total $p+q$ is at most $2t\le d$. Put $Q=A_i^{-1}UF$ and $g=\partial_{x(u)}Q$. Since every term in $Q$ contains $x(u)$, we have $Q=U(a-N_0)^{-1}g$. Substituting in $R_i Q=x(v_i)s_i F$ gives
$$
       (I+Z_i)g=s_iF,\qquad
       Z_i=\frac{x(u)}{x(v_i)}Y_i(a-N_0)^{-1}.                         \tag{9}
$$
The division is polynomial on nonzero terms, since $p>0$ implies $q<d$. A step of $Z_i$ takes $(p,q)$ to $(p-1,q+1)$. A path starting inside the bounds and leaving them cannot return. Thus if $Z_{i,t}$ denotes the compression to the labeled bounds, the compression of $U^* A_i^{-1}U$ is exactly $(I+Z_{i,t})^{-1}s_i$, by the finite inverse series.

Take $t>0$ from now on. On a surviving step the squared norm of $Y_i$ as an operator is at most $p(q+1)$. Indeed, taking the gradient and multiplying by the receiving variables have norms $\sqrt p$ and $\sqrt{q+1}$ by adjunction and Euler's identity. The $x$ factors and the last inverse in (9) give
$$
            \|Z_{i,t}\|^2\le
          \max_{1\le p,q+1\le t}\frac{p(q+1)}{(a-p)(d-q)}
          \le \rho^2,\qquad \rho=\frac t{a-t}<1 .                      \tag{10}
$$
Distinct bidegrees have orthogonal images.

Write $S=(I+Z_{i,t})^{-1}$ and $c=(1-\rho^2)^{-1}$. Completing the square in $\|f-Sf\|\le\rho\|Sf\|$ gives $\|S-cI\|\le c\rho$. Since $U^*U=a-N_0$, the operator of $H$ differs from $a-N_0+c\sum_i s_i$ in norm by at most $ac\rho$. On $\ker\mathcal A$ its lower bound is
$$
             a-t+c-ac\rho=c+\frac{(a-t)(a-3t)}{a-2t}>0 ,
$$
using (4). This proves the positive sign.

### 4.2. Negativity by the two-slot spectrum

Let $F$ be fully alternating. For each $i$ we show
$$
             -\langle UF,A_i^{-1}UF\rangle>\frac1a\|UF\|^2
                         \qquad(F\ne0).                                \tag{11}
$$
Split by the total transverse degree $n$ of $u,v_i$. At $n=2t$ both degrees are $t$. In (9) every positive step leaves the bounds, so the left side equals $\|F\|^2$ on this component. The right side is $(a-t)\|F\|^2/a$.

For $n<2t$, use the action of $\mathrm{GL}_2$ by linear substitutions on this pair of slots. Split the equal-degree weight $(d,d)$ into the components $F_r$ belonging to types $(2d-r,r)$. On this weight the swap acts by $(-1)^r$, from the determinant factor, so only odd $r$ occur. We have $r\le n$ since the $2d-n$ copies of $x$ give a single symmetric power of the slot space. Tensoring it with the remaining $n$ letters adds at most $n$ boxes in the second row. We work in the full space at fixed $n$ here. Individual components may leave the original bounds at each slot.

Set $k=d-r>0$. Multiplication by $x(u)$ can only give second row $r$ or $r+1$, by tensoring with the two-dimensional slot representation. These alternatives are disjoint for distinct odd $r$, so the images are orthogonal. On a type $(2a-1-s,s)$ at degree $(a,d)$ the eigenvalue of $A_i$ is $(-1)^s(a-s)$. Indeed the swap contributes the determinant sign, and $P_i$ differentiates the ordinary power of degree $a-s$ in the model $\det^s\otimes\operatorname{Sym}^{2a-1-2s}\mathbb C^2$. The two possible eigenvalues on $UF_r$ are $-(k+1)$ and $k$. Consequently
$$
          A_i^{-1}UF_r=\frac{(A_i+I)UF_r}{k(k+1)}
                       =-\frac{x(v_i)P_iF_r}{k(k+1)} .                \tag{12}
$$
The second equality uses $s_i F_r=-F_r$ and the product rule.

Write $P_i=P_i^x+P_i^W$ for its letter components. By adjunction, twice the negative pairing in (12), multiplied by $k(k+1)$, is
$$
 \begin{aligned}
    2\operatorname{Re}\langle P_i^x F_r,P_i F_r\rangle
      &=\|P_i F_r\|^2+\|P_i^x F_r\|^2-\|P_i^W F_r\|^2\\
      &\ge \big(k(k+1)+a(d-n)\big)\|F_r\|^2 .
 \end{aligned}                                                        \tag{13}
$$
Indeed $R_iP_i$ acts by $k(k+1)$ at the middle weight in $\det^r\otimes\operatorname{Sym}^{2k}\mathbb C^2$. On bidegree $(p,q)$ the remaining squared norms have difference bounded below, per unit of squared norm, by
$$
              (d+1-p)(d-q)-(p+1)q=a(d-n)+p-q .
$$
The last two terms cancel on summing by swap symmetry. The same symmetry gives $\|UF_r\|^2=(a-n/2)\|F_r\|^2$.

Since $k\le a-2$ and $n\le 2a/3-1$, we have
$$
       a^2(d-n)-(a-n)(a-2)(a-1)
                =(3a-2)(a-n)-a^2>0 .
$$
Thus $\frac12(1+a(d-n)/(k(k+1)))>(a-n/2)/a$. This proves (11) after summation. Summing (11) over $i$ proves the negative sign and completes (8).

## 5. Changing the factor and testing the sign

Take any $\Phi$ as in Theorem B. Choose the first coordinate so that its diagonal evaluation at the covector dual to $x$ is nonzero. Scale all transverse letters by a parameter $z$. At $z=0$, $\Phi$ becomes a nonzero scalar times $\prod_i x(v_i)^{d-t}$. Multiplication by the varying factor defines a polynomial family of maps on $C\otimes\bigwedge^a V_t$. After applying $L$ this family is injective at zero by Section 4. A maximal minor stays nonzero for some $z\ne0$. All nonzero parameters have the same rank by equivariance of $L$ and stability of the domain. This proves Theorem B, including the product $\Phi=\prod_i f(v_i)$.

**A reversal of sign.** The negative sign of (11) cannot hold on the unrestricted alternating space. For every odd $a\ge5$, take $h=a-1$ and
$$
             0\ne F\in\bigwedge^{a+1}\operatorname{Sym}^d W .
$$
There is room even using just three transverse letters. Now $d$ is even and each odd $r$ in Section 4.2 is strictly smaller than $d$. Thus (12) remains valid. But $P_i^x F_r=0$ for every component. Consequently
$$
                 \langle UF,L UF\rangle=\|UF\|^2>0 .
$$
This failure concerns the sign test. In fact the displayed vectors are all detected by $L$.

## 6. How this bears on ordinary Foulkes

The ordinary question asks for an equivariant injection $\operatorname{Sym}^a(V_b)\to\operatorname{Sym}^b(V_a)$ for $a\le b$. For $b=a+1$, let $\lambda$ be a partition of $a(a+1)$ with $a$ rows and $\lambda_a=1$, and put $\mu=\lambda-(1^a)$. Define
$$
    X=\bigwedge^a C,\quad J=V\otimes\bigwedge^{a+1} B,\qquad
    D=\prod_{i=1}^a P_i:X\to E,\quad
    jT=\langle u,T\rangle:J\to E .
$$
Here $D$ starts with $u$ empty. By [the determinant reduction](../exterior-transfer/Exterior.md#2-removing-a-determinant), the ordinary output minus input multiplicity at $\lambda$ equals the multiplicity of $\mu$ in $E-X-J$. We may take $h=a-1$ after removing the determinant. The map $j$ is injective there because by alternation a tensor in its kernel pairs to zero with all slots and a generic tuple spans $V^*$. The commutator in Section 1, with the donor degree exceeding the receiver degree at each step, makes $D$ injective too.

We recall the identity
$$
                           D^*Lj=0 .                                  \tag{14}
$$
Indeed $R_i A_i^{-1}jT=s_i jT=-\langle v_i,T\rangle$. Applying $D^*=\prod_i R_i$ to $jT$ must differentiate the explicit $u$ exactly once, since $T$ has degree $a-1$ there. The product rule cancels the remaining terms of $D^*LjT$. Thus $Lj$ maps into $(DX)^\perp$ and $LD$ into $(jJ)^\perp$. Injectivity of either on a whole type suffices for the comparison there.

Write $\pi$ for passage to $E/jJ$.

**Two consequences for the maps.** For $K$ in Theorem A or B, $Lj$ is injective on $V\otimes\bigwedge^{a+1} K$. Also, with $3t\le a$, let $\Psi$ be symmetric of degree $a-t$ in each of the $a$ low slots and nonzero on the diagonal. Then
$$
                     \pi LD:\Psi\,\bigwedge^a V_t\longrightarrow E/jJ
$$
is injective. Indeed for $\Psi=\prod_i x(v_i)^{a-t}$ a single derivative per slot leaves at least $d-t$ copies of $x$ in each low slot. This gives injectivity by Theorem B, and (14) ensures that passage to the quotient preserves it. The specialization argument of Section 5 works for general $\Psi$.

**An application to a whole type.** For example, write $q=a^2-\mu_1$ and take $h=a-1$. If $q\le a+t$ with $3t\le a$, every weight-$\mu$ monomial of $J$ has all exterior factors in $B_t$. Indeed after setting one factor aside, the remaining $a$ distinct monomials require at least $a$ transverse letters, since there is one constant in transverse coordinates and only $a-2$ linear monomials. The coefficient in $V$ also has nonnegative transverse degree. The reverse injection therefore holds on every highest vector of this weight and proves the ordinary inequality there. This is an illustration in a long first row range already studied in the project.

**The remaining issue.** The spaces $E(K)$ in these theorems need not be $\mathrm{GL}(V)$-stable. Injectivity on each of many such spaces does not imply injectivity on their sum. A possible kernel vector could mix the different spaces. The sign reversal in Section 5 also prevents a proof by simply deleting the degree bound in (11). Even the full injectivity test in (14) would address only the adjacent problem with last part one.

## 7. One equation without inverses

There is an equivalent kernel test which uses neither the choice of $x$ nor a degree bound. Distinguish $v_1$ and let $P$ denote the orthogonal projection to alternation in all low slots. On $C\otimes B\otimes\bigwedge^{a-1}B$ the operator $A_1+aP$ is self-adjoint. For **every** subspace $K\subseteq B$ there is an isomorphism
$$
 \begin{aligned}
 \ker L\cap E(K)
      &\longrightarrow
       \ker(A_1+aP)\cap\left(C\otimes K\otimes\bigwedge^{a-1}K\right),\\
 G&\longmapsto Q=A_1^{-1}G,\qquad Q\longmapsto G=A_1 Q .
 \end{aligned}                                                        \tag{15}
$$
The equation on the right is imposed in the full target. For $G\in E$, low alternation gives $aP A_1^{-1}G=\sum_i A_i^{-1}G$ by conjugation with the low transpositions $(1\,i)$. In the kernel, $Q$ has its low slots in $K$ by (3). Conversely a solution has $A_1 Q=-aP Q\in E(K)$, so the same identity gives $LG=0$.

Decompose $Q$ as in Section 4.2 into two-slot components $Q_r$, now in degrees $(a,d)$ with second row $r$. Since $P$ is a projection, any solution of (15) satisfies $\|A_1 Q\|^2=-a\langle Q,A_1Q\rangle$. Hence
$$
       \sum_{r\ \mathrm{even}}(a-r)(2a-r)\|Q_r\|^2
            =\sum_{r\ \mathrm{odd}}r(a-r)\|Q_r\|^2 .                     \tag{16}
$$
In particular both parities must occur in a nonzero solution. For the reverse map the precise question is whether (15) with $K=B$ can hold for $Q\ne0$ and $P Q\in jJ$ in dimension $a-1$. The scalar balance (16) alone loses the projection equation.
