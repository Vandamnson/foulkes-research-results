# The multiplicity of a near-rectangular transfer kernel

Research draft of 29 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

## 1. Statement and reduction to a plane

Work over $\mathbb C$. Put $a=b-1$ with $b$ even, and write
$$
 M=\operatorname{Av}_b\prod_{i=1}^a(v_b\cdot\partial_{v_i}):
       \operatorname{Sym}^a(\operatorname{Sym}^b V)
          \longrightarrow\operatorname{Sym}^b(\operatorname{Sym}^a V).
$$

**Theorem 1.** For every even $b\ge4$ and $\dim V\ge b-2$, the multiplicity of $\lambda=(2b,b^{a-2},0)$ in $\ker M$ is exactly one.

The [cofactor construction](../adjacent-kernel/Proof.md#1-what-fails) already gives the lower bound for even $b\ge4$. We determine the loss on this particular multiplicity space. For $b\ge30$ we use polynomial identities on a plane. For $4\le b\le28$ there is a finite rank certificate in Section 10. A single copy of an irreducible module can of course have high dimension. The assertion concerns the multiplicity of this type alone.

For the plane reduction retain the first $b-2$ coordinates of the slot vectors and write $x_i$ for the first one. On the $a$ input slots let $D_i$ be the signed maximal minor omitting $i$, with the cofactor signs so that $\sum_i x_i D_i=0$. The source highest vectors of type $\lambda$ are
$$
                           F_f=f((x_iD_i)_{i=1}^a)
$$
for symmetric polynomials $f$ homogeneous of degree $b$ on $\sum t_i=0$. Indeed the formula has the required highest weight and multidegree, and symmetry since $b$ is even. For a nonzero centered row $t$ extend it to a basis of the centered hyperplane. Taking these basis elements as the rows of the matrix makes all $D_i$ the same nonzero constant.

Thus the formula is injective, and the dimensions agree by the [centered source calculation](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices).

On $b$ output slots the signed complementary minors $P_{ir}$ of the matrix of the first $b-2$ coordinates can be written $[u_i,u_r]$, using brackets for planar determinants. The sign of $P_{ir}$ lists $i,r$ first, followed by the remaining columns in increasing order. Here the two rows of the $u$ matrix are a basis of the kernel on the full-rank open set. Indeed the complementary cofactors form the exterior dual of the wedge of the matrix rows and one can adjust the common scalar in choosing the basis. Set $w_i=x_i u_i$, so $\sum_i w_i=0$.

For each label $r$, put
$$
 W_r=\sum_{i\ne r}w_i,\qquad
 Q_r=f\big(([w_i,W_r])_{i\ne r}\big),\qquad E_i=w_i\cdot\partial_{w_i}.
$$
We claim
$$
           MF_f=0\quad\Longleftrightarrow\quad
        \Phi(f)=\sum_r\left(\prod_{i\ne r} E_i\right)Q_r=0
                        \quad\text{on }\sum_i w_i=0.                    \tag{1}
$$
The Euler operators act before restriction. For fixed receiver $r$ replace $v_i$ by $v_i+s_i v_r$ for $i\ne r$ and extract $\prod_{i\ne r}s_i$. The input cofactor $P_{ir}$ becomes $P_{ir}-\sum_{j\ne r}s_j P_{ij}$ by column replacement, with $P_{ii}=0$. Thus on putting $q_i=s_i x_r/x_i$, its product with the new first coordinate becomes
$$
          x_r^{-1}(1+q_i)[w_i,w_r-\sum_{j\ne r}q_j w_j].
$$
A common cofactor sign is harmless. The second bracket argument is $-\sum_{j\ne r}(1+q_j)w_j$.

Thus $MF_f=\Phi(f)/(b\prod_i x_i)$ on this open set. Conversely, any centered planar tuple of rank two gives such an evaluation up to an invertible planar basis change. Form the matrix of original columns by taking a basis of the annihilator of the two planar rows starting with the all-ones row, so $x_i=1$. Changing the planar basis multiplies $\Phi$ by a nonzero determinant power. Density proves (1).

We choose a symmetric representative of $f$ with no variable occurring to exponent one in any monomial. Such a representative exists by eliminating a degree-one factor in an orbit sum via $\sum t_i=0$, inducting on the number of occupied indices. Among these representatives there is exactly one relation up to scalar,
$$
                 [z^b]\prod_{i=1}^a N(zt_i),\qquad N(z)=(1-z)e^z.       \tag{2}
$$
On the centered hyperplane it vanishes since $a<b$. It has no ones and is nonzero before restriction. Uniqueness follows by comparing $p_{\ge2}(b)$ with the dimension of the polynomial ring in elementary symmetric functions of degrees $2,\ldots,a$ at degree $b$. Write $u_\mu$ for the coefficient of an ordered monomial with exponent list $\mu$ multiplied by the product of its exponent factorials. Suppress zero entries and put
$$
                 v_\mu=u_\mu/\prod_i(1-\mu_i)
$$
for lists with no ones. The relation has $v_\mu=1$ throughout. The power sum $p_b=\sum_i t_i^b$ gives exactly the known kernel vector. Our goal is to show that the only solutions before imposing (2) are its span and the relation.

## 2. Graph pairings and two fourth differences

Use the bilinear factorial pairing on polynomials in the indicated variables, so $\langle x^\alpha,x^\beta\rangle=\delta_{\alpha\beta}\alpha!$. Distinguish one of the $b$ labels, denoted $0$. For a directed multigraph $G$ with $b$ edges on the other $a$ vertices take
$$
                     H_G=\prod_{ij\in G}[w_i-w_0,w_j-w_0].
$$
Every translation-invariant polynomial in the $w_i$ annihilates, under this pairing, the ideal generated by the two coordinates of $\sum_i w_i$. Indeed the adjoint of each coordinate sum is a simultaneous translation derivative. Thus every $H_G$ pairs to zero with the expression in (1) for an input in the kernel.

### 2.1. Evaluating a deletion

Call the summand at $r$ in (1) deletion of $r$. Set $w_r=0$ in $H_G$ since that summand does not use $w_r$. Move the Euler operators across by adjunction and set $w_i=(x_i,1)$ on the other labels. The resulting polynomial is paired with $f$ and multiplied by $(b+1)!$. In particular deletion of $0$ gives
$$
          (b+1)!\left(\prod_{i\ne0}\deg_G(i)\right)
              \left\langle f(x),\prod_{ij\in G}(x_i-x_j)\right\rangle .       \tag{3}
$$
The degrees here ignore orientation.

To justify the rule let $P$ be a linear combination of products of $b$ brackets on the remaining columns. Change the label coordinates by a real orthogonal matrix whose first row is the all-ones row divided by $\sqrt a$, so the first column in the new notation is $V=W_r/\sqrt a$. Each bracket now either involves $V$ or uses two transverse columns. The polynomial $Q_r$ has degree $b$ in $V$. Therefore only terms using $V$ in every bracket can pair with it. The other terms also vanish in the evaluation $w_i=(x_i,1)$ since the transverse columns then have second coordinate zero.

For transverse linear combinations $U,U'$ with label coefficient vectors $p,q$, direct expansion gives
$$
            \langle[U,V]^b,[U',V]^b\rangle=(b+1)(b!)^2(p\cdot q)^b.
$$
The scalar power pairing is $b!(p\cdot q)^b$. By polarization the ratio is always $(b+1)!$. The factors $(\sqrt a)^b$ on the two sides match since $W_r=\sqrt a V$ and $V$ has second coordinate $\sqrt a$ in the evaluation. This proves the rule. Euler operators preserve the class of such linear combinations.

For any deletion, application of all Euler operators and the evaluation can equivalently be performed by putting $w_i=(1+s_i)(x_i,1)$ for the remaining labels and extracting $\prod_{i\ne r}s_i$. For $r\ne0$, an edge avoiding $r$ contributes a factor with zero constant term and involving only $s_0,s_i,s_j$. **Four copies of such an edge kill the entire deletion**, since only three squarefree variables are available.

### 2.2. The splitting relation

Suppose $\Phi(f)=0$. For $p,q,r,s\ge2$ and a partition $\rho$ with $t\ge3$ parts, all at least two, and $p+q+r+s+|\rho|=b$, we claim
$$
 v_{p,q,r,s,\rho}-v_{p+q,r,s,\rho}-v_{p,q,r+s,\rho}
             +v_{p+q,r+s,\rho}=0 .                                          \tag{4}
$$

Take four copies each of the edges $(1,2)$ and $(3,4)$. Each deletion except $0$ is killed. On these four vertices and $t$ additional ones put $t-3$ arbitrary further edges. Attach the remaining $a-4-t$ vertices as leaves to these $4+t$ centers, giving at least one leaf to every additional center. There are enough leaves since $b\ge8+2t$. The total edge count is $8+t-3+a-4-t=b$.

In (3) each leaf variable has degree at most one, so only the term independent of it pairs with $f$. Orienting edges toward leaves, each leaf therefore supplies its center variable. Write $f_m$ for the restriction to $m$ variables by setting all others to zero. Varying the remaining leaf attachments gives all monomials of degree $a-4-2t$. Thus
$$
           \left(\prod_{h=5}^{4+t}\partial_h\right)
               (\partial_1-\partial_2)^4(\partial_3-\partial_4)^4 f_{4+t}
$$
is killed by all products of $t-3$ derivatives along directions with coordinate sum zero. Indeed the arbitrary extra edges supply differences spanning those directions. This polynomial is divisible by $\prod_{h=5}^{4+t}x_h$ since the original exponents avoid one. If it were nonzero, its restriction to a generic line with direction of coordinate sum zero would have degree at least $t$, impossible. This argument also covers $t=3$ when the product of extra derivatives is the identity.

Fixing the exponents $\rho$ now gives vanishing of the joint fourth differences on the divided-power coefficients $u$. For one pair of total degree $d\ge4$ the kernel of the fourth difference consists of sequences polynomial in the first exponent $j$ of degree at most three. Symmetry under $j\leftrightarrow d-j$ reduces this to degree at most two. Vanishing at $j=1$ leaves precisely the span of $(1-j)(1-d+j)$. Apply this to the first pair after differencing the second. After dividing by this factor, the difference between the split first pair and its endpoint lies in the kernel of the fourth difference on the second pair. Repeating the normalization gives (4).

## 3. The coefficients at large support

Assume $b\ge30$ through Section 9. The support of a monomial is the set of variables that occur in it. For $p,q\ge2$ with $p+q\le b-10$, put
$$
                    d(p,q)=v_{p,q,\tau}-v_{p+q,\tau}
$$
where $\tau$ partitions $b-p-q$ into at least five parts, each at least two. By (4) the difference is unchanged under a split or merge in $\tau$ leaving at least four parts. The admissible partitions communicate by splitting down to twos and threes, then changing two threes to three twos through a six. The intermediate partition may have four parts. Every mass at least ten admits a starting partition. Thus $d(p,q)$ is well defined.

Joining three parts in the two possible orders, with the same remainder, gives
$$
             d(p,q)+d(p+q,r)=d(p,q+r)+d(q,r)
             \qquad(p+q+r\le b-10).
$$
Together with symmetry this implies $d(p,q)=h_p+h_q-h_{p+q}$. Indeed take $h_2=0$, define $h_{j+2}=h_j-d(2,j)$ first on even $j$, choose $2h_3=h_6+d(3,3)$ and then use the recurrence on odd $j$. Subtract the proposed formula. The residual satisfies the same rule and vanishes at $(3,3)$ and any pair involving two. Moving two units between arguments using the rule reduces every pair to those cases.

It follows that $v_\mu-\sum_i h_{\mu_i}$ is constant over all partitions of $b$ with at least six parts and no ones. A split leaves at least five other parts, and the final conversion among twos and threes has ample room since $b\ge30$. Subtract a multiple of (2) to remove the constant. Define
$$
              A(z)=e^{-z}\sum_{j\ge2}(1-j)h_j\frac{z^j}{j!}
$$
with undefined $h_j$ arbitrary. We have written $f$ as the degree-$b$ component of
$$
                   \sum_i e^{x_i} A(x_i)\prod_{j\ne i} N(x_j)                  \tag{5}
$$
plus a symmetric remainder supported on at most five variables per monomial and having no exponent one. Here $A(0)=A'(0)=0$. Call (5) the additive part since its $v_\mu$ are sums over individual parts. Subtracting any expression (5) of this kind preserves relation (4) on the remainder.

## 4. A triangle identity

Restrict to $s$ arguments $X,Y,Z_1,\ldots,Z_{s-2}$, writing $Z$ for the last list and $E_X=X\partial_X$ and likewise for the other variables. Set $k=s+1\ge4$, $\sigma=(-1)^k$. Put
$$
      T(X,Y,Z)=(k+E_X)(k+E_Y)
                  \left(\prod_j E_{Z_j}\right)(\partial_X-\partial_Y)^k f_s.
$$
We claim
$$
      T(X,Y,Z)+T(Y,W,Z)+T(W,X,Z)=0,\qquad W=-X-Y-\sum_j Z_j.                 \tag{6}
$$
Use $k$ copies of the triangle $[w_X-w_0,w_Y-w_0]$ and attach $a-s$ leaves arbitrarily to the $s$ vertices with the same root $0$. The number of factors is $k+a-s=b$. By Section 2 only the deletions of $0,X,Y$ can contribute.

For each of these deletions write the remaining columns as $(z_i x_i,z_i)$ and differentiate once per $z_i$ at $z_i=1$. Each leaf variable $x_i$ can again be set to zero in the pairing. Differentiation at that leaf then gives the scaled coordinate of its center minus the scaled coordinate of the root.

At deletion of $0$ the triangle power is $(X-Y)^k z_X^k z_Y^k$. The leaves give an arbitrary monomial $P$ of degree $a-s$ in the scaled center coordinates. Differentiating in the scale factors and moving operators across the pairing gives precisely $\langle T,P\rangle$. At deletion of $X$, exchange $X$ and $0$ using symmetry of $f$. The triangle changes sign, giving $\sigma$. In $P$ the scaled $X$ becomes its negative and the scaled $X$ is subtracted from every other coordinate. In the factorial pairing the adjoint of a linear substitution is the transposed substitution. Thus the dual variable $X$ becomes $W$, giving $\sigma T(W,Y,Z)$. Deleting $Y$ is the reflected calculation. Since $T(Y,X,Z)=\sigma T(X,Y,Z)$, this proves (6).

For (5), the additive contribution to $T$ is the component of degree $b-k$ in
$$
 \begin{aligned}
    &(-1)^{s-2}e^{X+Y+\sum_j Z_j}\left(\prod_j Z_j^2\right)\Psi_k(X,Y),\\
    \Psi_k(X,Y)
       &=(k+X+E_X)(k+Y+E_Y)\big(B_k(X,Y)+\sigma B_k(Y,X)\big),\\
    B_k(X,Y)&=(1-Y)A^{(k)}(X)+kA^{(k-1)}(X).
 \end{aligned}                                                                \tag{7}
$$
Indeed $\partial_X-\partial_Y$ kills the common exponential, and the terms distinguished at labels other than $X,Y$ have degree at most two along this direction after its removal. Finally $E_z N(z)=-z^2 e^z$.

## 5. Reducing the additive part to a polynomial

For $s=6,7$ the remainder from Section 3 contributes zero to the cyclic sum (6). All the $Z$ labels and at least one of $X,Y$ have to occur. For $s=7$ this is impossible, and for $s=6$ the contribution has the form $U(X,Z)-U(Y,Z)$ since $k=7$ is odd. Divide (6) by the common $\prod Z_j^2$. Since the only dependence on the $Z_j$ left in the identity is through their sum, we get a relation in independent variables $X,Y,W$. Writing $[\,\cdot\,]_d$ for the homogeneous component of degree $d=b-3s+3$, it reads
$$
 \left[e^{-W}\Psi_k(X,Y)+e^{-X}\Psi_k(Y,W)+e^{-Y}\Psi_k(W,X)\right]_d=0.       \tag{8}
$$

Put $a_n=(-1)^n n![z^n]A(z)$. The part of $\Psi_k$ before swapping variables has the form
$$
 \begin{aligned}
   R(X)(k-kY-Y^2)+U(X)(k+Y),\qquad
   R&=(k+X+E_X)A^{(k)},\\
   U&=k(k+X+E_X)A^{(k-1)} .
 \end{aligned}
$$
Use the same signed factorial coefficients $r_i,u_i$ for $R,U$ in this paragraph. For $i,j\ge3$ and $e=0,1,2$ with $i+j+e=d$, taking the coefficient of $X^i Y^j W^e$ in (8) gives
$$
 \begin{aligned}
       B_e(r_i+\sigma r_j)+C_e(u_i+\sigma u_j)&=0,\\
           (B_0,B_1,B_2)=(k,k,-2),\qquad
           (C_0,C_1,C_2)&=(k,-1,0).
 \end{aligned}
$$

Take $5\le i\le d-3$, $j=d-i$. Combining the three equations at $(i,j,0),(i-1,j,1),(i-2,j,2)$ eliminates $r_j,u_j$ and gives
$$
            u_i-u_{i-1}=-r_i-k r_{i-1}+(k+1)r_{i-2}.
$$
Thus $u_i+r_i+(k+1)r_{i-1}$ is constant for $4\le i\le d-3$. Substituting the definitions and writing $n=k+i$ shows
$$
        n a_n-a_{n-1}+(2k+1-n)a_{n-2}
                  \text{ is constant for } k+4\le n\le b-2k+3 .
$$
Subtract the identities for $k=7,8$. We obtain a common value of $a_j$ for $10\le j\le b-15$. It is zero. Indeed at $k=8$, $i=j=(b-20)/2$, $e=2$ we have $r_i=0$ by symmetry, while $r_i=(i+8)a_{i+8}-i a_{i+7}$ is eight times that value.

We can therefore truncate $A$ at degree nine by increasing the allowed support size of the remainder to eight. Every removed monomial has some exponent at least $b-14$, leaving room for at most seven other labels. In particular **at support sizes six to eight the remainder has an exponent at least $b-14$**. It still has no exponent one and satisfies (4).

## 6. Descent on support size

For $\ell=8,7,\ldots,2$ suppose that (5) has $\deg A\le\ell+1$ and the remainder has support at most $\ell$, with the preceding large-exponent condition still in force. Write $F_\ell$ for the part with exactly $\ell$ specified labels, each occurring. We will remove it and reduce $\deg A$ to at most $\ell$.

At $\ell\ge5$, any nonzero coefficient of $F_\ell$ has at most one part at least four. Otherwise split two such parts in (4). There are at least three parts left over and all the terms with larger support vanish in the remainder.

Use $s=\ell+1$ and $k=\ell+2$. Since the $\ell-1$ labels $Z$ are forced, the remainder contributes to $T$ in (6) exactly
$$
 U(X,Z)+\sigma U(Y,Z),\qquad
 U(X,Z)=k(k+E_X)\left(\prod_j E_{Z_j}\right)\partial_X^k F_\ell(X,Z).
$$
Apply the operator
$$
             \mathcal D=(\partial_X-\partial_Y)(\partial_Y-\partial_W)
                                (\partial_W-\partial_X)
$$
to (6). Each factor is tangent to the defining linear constraint, so we may differentiate before substituting for $W$. This kills the terms in just one of $X,Y,W$. Divide by $\prod Z_j^2$. The resulting identity is again in independent variables $X,Y,W$.

As $\deg A\le k-1$, the bracketed sum of the two $B_k$ terms in (7) is constant. Hence $\deg\Psi_k\le2$. In $\mathcal D(e^{-W}\Psi_k)$ at least one derivative hits the polynomial. The remaining polynomial has degree at most one and is independent of $W$. The homogeneous degree under consideration is $b-3\ell-3\ge3$. Every monomial from this summand therefore has $W$ exponent at least two, while the other two summands have $W$ exponent at most one. Since all Taylor coefficients of $e^{-W}$ are nonzero, we obtain
$$
                 (\partial_X-\partial_Y)(1+\partial_X)(1+\partial_Y)\Psi_k=0.
$$
The two factors with constant term one are invertible on polynomials of bounded degree. Thus $\Psi_k$ depends only on $X+Y$. If the sum of the two $B_k$ terms were a nonzero constant, the top term in $\Psi_k$ would be a nonzero multiple of $XY$. Consequently the sum is zero.

We record a useful degree test. The sum in question is
$$
        (\partial_X-\partial_Y)^k\big(A(X)(1-Y)+A(Y)(1-X)\big).
$$
Hold $S=X+Y$ fixed. If $A$ has degree $n\ge2$ and leading coefficient $c$, the expression inside the derivative has degree $n+1$ in $X$ for odd $n$, with leading coefficient $2c$. For even $n$ it has degree $n$ since the coefficient of $X^n$ has nonzero term $(n-1)cS$. Thus vanishing of the derivative implies $\deg A\le k-2$ for even $k$, and $\deg A\le k-1$ for odd $k$.

If $\ell$ is even, $k$ is even and (6) now gives
$$
                        U(X,Z)+U(Y,Z)+U(W,Z)=0.
$$
After substituting $W$ take a mixed derivative in $X,Y$. We get $U''(W,Z)=0$, so $U$ is affine in its first variable. Its explicit formula and symmetry of $F_\ell$ bound every exponent of $F_\ell$ by $k+1$. For $\ell=2,4$ we have $b>\ell(k+1)$. For $\ell=6,8$ the exponent of size at least $b-14$ exceeds $k+1$. Hence $F_\ell=0$ in every even step. The large-exponent condition remains available since we have only proved vanishing of coefficients already in the decomposition.

## 7. A second triangle test for odd support

Let $\ell=3,5,7$. We have $\deg A\le\ell+1$. Now use $s=\ell+1$ and **reset $k=\ell+1$**, which is even. Use variables $X,Y,Z$ and the list $T=(T_1,\ldots,T_{\ell-2})$. Set $W=-X-Y-Z-\sum_j T_j$. Use $k$ copies of the triangle on $0,X,Y$, one on $0,X,Z$ and arbitrary leaves as in Section 4.

For distinct $P,Q$ among $X,Y,Z$ define
$$
 V_{PQ}(X,Y)=\left(\prod_{i=X,Y,Z}
     (E_i+k\,1_{i\in\{X,Y\}}+1_{i\in\{P,Q\}})\right)
       \left(\prod_j E_{T_j}\right)
        (\partial_X-\partial_Y)^k(\partial_P-\partial_Q)f_s.
$$
The notation suppresses the common arguments $Z,T$. As in Section 4 we obtain
$$
          V_{XZ}(X,Y)-V_{XZ}(W,Y)+(V_{XZ}-V_{XY}-V_{YZ})(X,W)=0 .             \tag{9}
$$
Indeed deletion of $X$ reverses the extra triangle. Upon deletion of $Y$ and exchanging it with the root, the extra triangle expands as
$[x-y,z-y]=[x,z]-[x,y]-[y,z]$. The Euler factors in each term use the degrees of the two endpoints actually present.

Apply
$$
             \mathcal D_Z=(\partial_Z-\partial_X)(\partial_Z-\partial_Y)
                                  (\partial_Z-\partial_W),
$$
also tangent to the constraint. A term from a monomial missing $Z$ is killed because it is also missing at least one of $X,Y,W$ before substitution. All $T$ labels must be present. The surviving terms of the remainder thus use $Z,T$ with precisely one of $X,Y$ before the substitutions in (9). Write
$$
                 H(X,Z,T)=\left(\prod_j E_{T_j}\right)\partial_X^k F_\ell(X,Z,T).
$$
According as $X$ or $Y$ occurs in the remainder, the contributions to $V_{XZ}$ are $P(X)$ or $R(Y)$, to $V_{XY}$ they are $Q(X)$ or $-Q(Y)$, and to $V_{YZ}$ they are $R(X)$ or $P(Y)$, where

$$
 \begin{aligned}
 P(X)&=k(k+1+E_X)(1+E_Z)(\partial_X-\partial_Z)H,\\
 Q(X)&=(k+1)(k+1+E_X)E_Z\partial_X H,\\
 R(X)&=-(k+1)(k+E_X)(1+E_Z)\partial_Z H .
 \end{aligned}
$$
Substituting into (9) gives $J(X)-J(W)$ before the differentiation, with
$$
 \begin{aligned}
 J&=2P-Q-R\\
  &=(k+1+E_X)(2k+(k-1)E_Z)\partial_X H\\
  &\quad -(1+E_Z)(k(k+1)+(k-1)E_X)\partial_Z H .
 \end{aligned}
$$
Thus the remainder after $\mathcal D_Z$ contributes $L(X)-L(W)$, with $L=\partial_Z^2(\partial_Z-\partial_X)J$.

### 7.1. Separating the additive contribution

Since $\deg A\le k$, the sum $B_k(X,Y)+B_k(Y,X)$ in (7) has the form $B=C_0+C_1(X+Y)$. The contribution from (5) to $V_{XY}$ is zero. That to $V_{XZ}$ is the appropriate homogeneous part of
$$
 \begin{aligned}
     &(-1)^{\ell-2}\left(\prod_j T_j^2\right)e^{-W}\psi(X,Y,Z),\\
 \psi&=(k+1+X+E_X)(k+Y+E_Y)(1+Z+E_Z)
                         \big(C_1(1-Z)+B\big).
 \end{aligned}
$$
Indeed before the last difference derivative the $Z$ factor, after removing the exponential, is $1-Z$. Applying $\partial_X-\partial_Z$ gives $C_1(1-Z)+B$. For $V_{YZ}$ interchange $X,Y$.

Apply $\mathcal D$ of Section 6 after $\mathcal D_Z$, killing $L(X)-L(W)$. Divide by $\prod T_j^2$ and again use the free sum of the $T_j$ to get an identity in four independent variables $X,Y,W,Z$. At least three differentiations must hit the polynomial multiplying $e^{-W}$, since three of the six factors do not differentiate $W$. Its degree was at most four. The remaining homogeneous degree is $b-3\ell-4\ge5$, so the term with $e^{-W}$ vanishes separately by the same exponent separation as in Section 6. The linear part of its polynomial factor, ignoring the common sign, is
$$
       -C_1(\partial_X-\partial_Y)(\partial_Z-\partial_X)(\partial_Z-\partial_Y)
                  \big(XYZ(X+Y-Z)\big)=-4C_1(X-Y).
$$
Here $C_1XYZ(X+Y-Z)$ is the degree-four part of $\psi$. Thus $C_1=0$.

For the constant $C_0$ part one has
$$
 \mathcal D_Z\left(e^{-W}(k+1+X)(k+Y)(1+Z)\right)
                          =e^{-W}(1+Z-X-Y-2k).
$$
This is symmetric in $X,Y$. Thus the last two nonzero additive terms at $(X,W)$ cancel after $\mathcal D_Z$. In (9) after $\mathcal D_Z$ substitute $Y=-X-W-Z-\sum_jT_j$ and put
$$
                 M=b-2(\ell-1)-k,\qquad C=(-1)^{\ell-2}C_0 .
$$
The identity in independent variables $X,W,Z,T$ becomes
$$
 \begin{aligned}
 L(X)-L(W)=C\left(\prod_j T_j^2\right)
 \bigg[&e^{-X}\left(2Z+X+\sum_jT_j+1-2k\right)\\
       &-e^{-W}\left(2Z+W+\sum_jT_j+1-2k\right)\bigg]_{M-2}.
 \end{aligned}                                                           \tag{10}
$$

## 8. The possible coefficients at odd support

Use $u$ now for the divided-power coefficients of $F_\ell$ alone. For a fixed multi-index $\tau$ on the $T$ variables with entries at least two take divided-power coefficients of $J$ at $X^i Z^d T^\tau$ and divide out $\prod_j\tau_j$. These numbers are
$$
 \begin{aligned}
  J_{i,d}
      &=(k+1+i)c(d)u_{k+i+1,d,\tau}
                     -(d+1)c(k+i)u_{k+i,d+1,\tau},\\
  c(p)&=(k-1)p+2k .
 \end{aligned}
$$
For $i\ge1,d\ge2$ the coefficient of $L$ at $X^i Z^{d-2}T^\tau$ in the same convention is $J_{i,d+1}-J_{i+1,d}$. By (10) it vanishes except possibly in the following situations.

* $d=2,3$ and $\tau$ consists of twos.
* $d=2$ and $\tau$ consists of twos apart from one three.

Set $B_*=b-2\ell+2$. Apart from the two shapes
$$
            (B_*,2^{\ell-1}),\qquad (B_*-1,3,2^{\ell-2}) ,                  \tag{11}
$$
we claim that
$$
         u_\mu=A_*\prod_i q_{\mu_i},\qquad
         q_2=1,\qquad q_{j+1}/q_j=c(j)/(j+1)\quad(j\ge2),                 \tag{12}
$$
where $A_*=0$ for $\ell=5,7$.

For $\ell=5,7$ only one entry $x$ can exceed three by (4). It is at least $b-12$ for $\ell=5$ and at least $b-14$ for $\ell=7$ by Section 5. Outside (11) at least two of the remaining entries are threes. Choose one as $d$ and put $i=x-k-1\ge2$. Since $\tau$ still has a three, $J_{i,3}=J_{i-1,4}$. Both terms on the right and the second term on the left have two entries at least four. All vanish, so the selected coefficient is zero.

For $\ell=3$ we have $k=4$. Write $p=k+i$. We have $J_{i,d}=0$ for $p\ge5$, $d\ge2$, $p+d\ge10$, outside the two situations for $(d,\tau)$ listed above. Equivalently, with the single remaining exponent denoted by $\tau$, we require $d+\tau\ge6$. In fact if $p>d$, move one unit at a time from $p$ to $d$ to approach the middle. The equalities between consecutive $J$ entries apply since $i-1\ge1$ for the moves up to the middle, including the central interchange at odd total. An exceptional $(d,\tau)$ cannot arise as $d$ increases from an allowed value. These central entries are zero by antisymmetry under $p\leftrightarrow d$. If $d>p$ interchange first.

The identity $J_{i,d}=0$ equates the quotients $u_\mu/\prod_jq_{\mu_j}$ for the shapes $(p,d+1,\tau)$ and $(p+1,d,\tau)$. Choose a largest part as $p$, initially at least ten. Move units into it from the other two parts while they have more than two units of total excess above twos. Each move ends outside (11), precisely avoiding the exceptional $(d,\tau)$. At the end the other two parts are $(4,2)$ or $(3,3)$. These communicate through the pair $(4,3)$ by first taking a unit from the large part, then sending one back to it from the four. This proves (12).

### 8.1. The two remaining shapes

The product in (12), extended to all shapes, has $J_{i,d}=0$ for $d\ge2$ and contributes zero to $L$. The two possible corrections supported on (11) contribute to $H$ exactly
$$
    \left(\prod_jT_j^2\right)
       \left(\theta_0\frac{X^M}{M!}\frac{Z^2}{2}
        +\theta_1\frac{X^{M-1}}{(M-1)!}
              \left(\frac{Z^3}{6}+\frac{Z^2\sum_j T_j}{4}\right)\right).
$$
Here $\theta_0,\theta_1$ absorb common nonzero coefficients, and the $1/4$ accounts for the Euler factor at a three instead of a two among the $T$ labels.

Divide (10) by $\prod T_j^2$ and take the coefficients of $X^{M-3}/(M-3)!$ multiplied by $Z$ or a single $T_j$, respectively. On the left these are
$$
             -(k+M-1)c(3)\theta_1,\qquad
             -(k+M-1)c(2)\theta_1/2 .
$$
On the right the first coefficient is twice the second. Since $c(3)\ne c(2)$ this gives $\theta_1=0$ and then $C=0$. The coefficient at $X^{M-2}/(M-2)!$ now gives $-(k+M)c(2)\theta_0=0$. This eliminates both corrections. We have $B=0$ in Section 7.1, so the degree test in Section 6 gives $\deg A\le k-2=\ell-1$.

Only the potential product solution at support three remains before we can complete the descent.

## 9. Excluding the product at support three

Take $s=\ell=3$ and $k=4$ in (6) and apply $\mathcal D$. The additive contribution vanishes since $\deg A\le2$. Smaller supports are killed by $\mathcal D$ as in Section 6. Put
$$
             \alpha=8/3,\quad \rho_j=\frac{(\alpha)_j}{j!},\qquad
             G(z)=\sum_{j\ge2}\rho_j\frac{z^j}{j!},
$$
where $(z)_j=z(z+1)\cdots(z+j-1)$ is the rising factorial. By (12), $q_j$ is proportional to $3^j\rho_j$ and the total degree is fixed. If $A_*\ne0$, the term for $X,Y$ in (6) is therefore a nonzero scalar times the appropriate homogeneous component of
$$
 \begin{aligned}
                  &R(X,Y) E_Z G(Z),\\
             R(X,Y)&=(4+E_X)(4+E_Y)(\partial_X-\partial_Y)^4
                                    \big(G(X)G(Y)\big).
 \end{aligned}
$$

Divide the differentiated identity by $Z^2$, set $Z=0$ and take $X=x,Y=-x,W=0$. The factor $E_Z G(Z)/Z^2$ has nonzero constant term. Put
$$
         D(X,Y)=(\partial_X-\partial_Y)\partial_X\partial_Y R,\qquad
         N=b-9,\qquad n=N+1=b-8\ge22 .
$$
Up to a common sign the three summands involve $D(x,-x)+D(-x,0)+D(0,x)$. As $D$ is antisymmetric and $N$ is odd, the necessary identity is
$$
                         [x^N](D(x,-x)-2D(x,0))=0 .                         \tag{13}
$$
In computing this difference we can replace $G$ by $H(z)=\sum_{j\ge0}\rho_j z^j/j!$. The mixed derivative kills terms from the constant in either factor. Terms from a linear monomial change $D$ by a difference of two univariate functions, which cancels in (13) at every odd degree.

### 9.1. The coefficient on the axis

Write $\langle m\rangle U=m![x^m]U(x)$. Using the full series $H$ we have
$$
\begin{aligned}
 P_n=\langle N\rangle D(x,0)
  &=5(n+5)\sum_{j=0}^4(-1)^j\binom4j\rho_{n+5-j}\rho_{1+j}\\
  &\quad -6(n+4)\sum_{j=0}^4(-1)^j\binom4j\rho_{n+4-j}\rho_{2+j}\\
  &=\frac{8\rho_n(n-1)(n+5)}{2187(n+1)_5}
               (4n^4+145n^3+1705n^2+9880n+22176).
\end{aligned}
$$

The first equality follows by differentiating and the second by using $\rho_{n+i}/\rho_n=(\alpha+n)_i/(n+1)_i$ in the five-term sums. Therefore
$$
               2P_n\ge (n+5)\frac{32\rho_n}{2187}.
$$
Indeed $(n-1)(4n^4+145n^3+1705n^2+9880n+22176)-2(n+1)_5$ has positive coefficients in $n-2$. Also $\rho_n\ge n+1$ since $\alpha>2$.

### 9.2. The coefficient on the opposite line

On $X=x,Y=-x$, the operator $\partial_X-\partial_Y$ differentiates in $x$. Thus $D(x,-x)$ is the derivative on this line of
$$
            (5+E_X)(5+E_Y)(\partial_X-\partial_Y)^4
                             \big(H'(X)H'(Y)\big).
$$
Set $C_t=\langle t\rangle(H'(x)H'(-x))$ and $C'_t=\langle t\rangle(H''(x)H''(-x))$. The operator $E_X+E_Y$ acts by $n$ in degree $n$, and $E_X E_Y$ gives $-x^2\partial_X\partial_Y$ on the line. It follows that
$$
                 \langle N\rangle D(x,-x)=5(n+5) C_{n+4}-n(n-1) C'_{n+2}.
$$
For $U=H^{(j)}$, $j=1,2$, write $a_0=\alpha+j$, $c_0=1+j$. The series gives $xU''=(x-c_0)U'+a_0U$. With $V=U(-x)$ put $g=UV$, $d=U'V-UV'$, $h=U'V'$. Differentiating gives
$$
      xg''=xd-c_0g'+2xh,\quad
      xd'=xg'-c_0 d+2a_0g,\quad
      xh'=-2c_0h-a_0d .
$$

Taking divided coefficients and eliminating those of $d,h$ gives for $c_t=\langle t\rangle g$ and even $t$
$$
           \frac{c_{t+2}}{c_t}
            =\frac{(t+1)(t+2(c_0-a_0))(t+2a_0)}
                    {(t+c_0+1)(t+2c_0)(t+c_0)} .
$$
The ratios at $t=0,2$ are negative. For even $t\ge4$ they lie strictly between zero and one by multiplication. Hence $C'_{n+2}>0$ and $C_{n+4}\le C_{10}=613088/14348907<1/20$. In particular
$$
        \langle N\rangle D(x,-x)<(n+5)/4<2P_n,
$$
where the last inequality uses $32\cdot23/2187>1/4$. This contradicts (13), excluding the product solution.

We may now finish the descent in Section 6, including $\ell=2$. The remaining expression has $\deg A\le2$ and a remainder on at most one label. For $A(z)=c z^2$ the degree-$b$ term of (5) on the centered hyperplane is
$$
                    c(-1)^{a-1}\left(\prod_i x_i\right)\sum_i x_i=0 .
$$
Thus only $p_b$ remains, proving the theorem for $b\ge30$.

## 10. Finite ranks through degree 28

For the remaining even degrees use one variable $v_\mu$ per partition of $b$ with no ones. All equations are necessary and have integer coefficients. The [first calculation](certificate.py) works modulo $1000003$. Its achieved ranks are

| $b$ | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Variables | 2 | 4 | 7 | 12 | 21 | 34 | 55 | 88 | 137 | 210 | 320 | 478 | 708 |
| Rank | 0 | 2 | 5 | 10 | 19 | 32 | 53 | 86 | 135 | 208 | 318 | 476 | 706 |

For $b=4$ the two known directions suffice. At $b=6,8$ use the seven graphs in the list SMALL in the calculation. For each deletion expand every triangle as $[w_i,w_j]+[w_j,w_0]+[w_0,w_i]$, with brackets at the deleted label set to zero. For each resulting graph multiply by the product of the remaining vertex degrees and expand each bracket as $x_i-x_j$. Pair each monomial against $u_\mu=\prod_i(1-\mu_i)v_\mu$, or zero at an exponent one.

For $b\ge10$ use (4) and graphs as in Section 4 with four copies of the triangle on $0,X,Y$ and $s-3$ more triangles on $s$ labels with the same root, $3\le s\le6$. The other factors are leaves. Only deletions of $0,X,Y$ can contribute. After interchanging a deleted non-root label with the root and expanding the triangles, a term of degree vector $d$ on the $s$ labels gives the operator
$$
                   \left(\prod_i(d_i+E_i)\right)
                   \prod_{(i,j)\in\mathrm{edges}}(\partial_i-\partial_j) f_s.
$$

The calculation forms its divided coefficients and transposes the leaf substitution as in Section 4. When the argument $r$ is replaced by the negative sum, the term of exponent vector $e$ contributes to exponent vector $q$ of the same total degree with factor
$$
                         (-1)^{e_r}\prod_{i\ne r}\binom{q_i}{e_i}.
$$
This follows by multinomial expansion in the divided-power basis.

A [second implementation](verify.py) starts from the planar graphs, independently constructs the splitting equations, and uses separate elimination modulo both $1000003$ and $1000033$. The [recorded verification](verify.txt) also compares the 832 selected triangle equations and the seven small-graph equations to the first calculation at the common prime.

A nonzero minor modulo a prime is nonzero in characteristic zero. Each rank is two below the number of variables, and the relation (2) and the vector $p_b$ are independent null directions. After quotienting by (2) only the line spanned by $p_b$ remains. Together with Section 9 this proves Theorem 1.
