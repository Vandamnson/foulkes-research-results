# How the cubic equation excludes a first derivative

Research draft of 27 December 2026, developed with OpenAI Codex. Independent review and formal verification are pending. We work over $\mathbb C$.

## 1. Result

Use the adjacent ordinary comparison at $b=a+1$ and let $\lambda$ have size $a(a+1)$, exactly $a$ rows and $\lambda_a=1$. Put
$$
       d=a-1,\qquad m=a-2,\qquad
       \mu=\lambda-(1^a),\qquad
       g=\sum_{j<a}(a+1-\lambda_j)_+ .
$$
In $d$ letters take the [two-operator lift](../leading-collision/Proof.md#1-a-descent-at-every-odd-order-above-one) $\mathcal L=\pi(D+\mathrm i B)$ on $X=\bigwedge^a\operatorname{Sym}^a V$. Its source and target multiplicities at $\mu$ are the ordinary Foulkes multiplicities at $\lambda$ for the source and target respectively. Use $[\mu]$ for highest vectors at that weight. Write $X_{\ge r}$ for vanishing to at least order $r$ at a pair of equal arguments. In the expansion
$$
       F(x+\epsilon z/2,x-\epsilon z/2,Z)
                 =\epsilon f(x,z;Z)+\epsilon^3 k(x,z;Z)+O(\epsilon^5),
                 \qquad Z=(v_1,\ldots,v_m),                         \tag{1}
$$
the coefficient $f$ is the first derivative with the indicated convention.

**Theorem 1.** The following two bounds on the full kernel hold.

* If $a\ge7$ and $g\le1$, then $\ker\mathcal L[\mu]\subseteq X_{\ge5}[\mu]$.
* For any odd $R\ge3$, if $a\ge 2^{17}(R+g)^4$, then
$$
                \boxed{\ \ker\mathcal L[\mu]\subseteq X_{\ge R+2}[\mu].\ }     \tag{2}
$$

In the second case the map has rank at least $\dim(X/X_{\ge R+2})[\mu]$. In particular if $S,T$ are the ordinary multiplicities, $S-T\le\dim X_{\ge R+2}[\mu]$. There is no first-row restriction. For the key step we exclude a first derivative that is invisible to the [earlier diagonal equation](../diagonal-descent/Descent.md#5-shorter-types-can-lie-in-the-marked-kernel). We use a term of order two in the output to constrain the term of order one in the input.

The theorem gives information on this map. The ordinary comparison in the first range also follows from the [penultimate-row result](../hook-projection/Proof.md), and the second range is eventually covered for the inequality by the [moved mass bound](../first-coordinates/Proof.md). The high orders remain uncontrolled. The unrestricted conjecture is open here.

## 2. The residual first derivative

Write $V_j=\operatorname{Sym}^j V$, $E_{uv}=u\cdot\partial_v$, and let $s_{uv}$ interchange arguments. The map uses
$$
 D=\prod_{j=1}^a E_{u v_j},\qquad
 B=D+\sum_{i=1}^a s_{u v_i}\prod_{j\ne i} E_{u v_j}.
$$
The quotient $\pi$ kills the polynomials $\langle u,T_0(u,v_1,\ldots,v_a)\rangle$ with $T_0$ vector-valued and alternating on its $a+1$ arguments of degree $d$ each. By the [joint kernel identity](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction), loss of $F$ implies
$$
                     DF=\langle u,T_0\rangle,\qquad BF=0 .           \tag{3}
$$

Use $Y=(y_0,\ldots,y_m)$ and define
$$
 \begin{aligned}
   L_i H&=(-1)^i\prod_{j\ne i} E_{y_i y_j}\,
                               H(x,z;Y_{\widehat i}),\\
   K_i H&=\left.L_iH\right|_{z=\sum h_j y_j},\\
   \mathcal E_s H&=\sum_i(\partial_{h_i}-\alpha_s h_i\partial_{h_i}^2)K_i H,
             \qquad \alpha_s=\frac{a-s+2}{2(a-s+1)} .
 \end{aligned}
$$
The $y_j$ are independent of $x,z$ in $L_i$. In $\mathcal E_s$ the variable $z$ has degree $s$ before substitution. By the diagonal equation, or the constant term in the calculation of Section 3 below,
$$
                             \mathcal E_1 f=0 .                       \tag{4}
$$

**Lemma 2.** In either range of Theorem 1, $f$ must vanish for even $a$. For odd $a$ the only possible residual type in $z,Z$ is
$$
                     \nu_*=(a+1,a^{m-1},0).
$$
This component has multiplicity one in $V_1\otimes\bigwedge^m V_a$.

**Proof.** For any residual type $\nu$, use
$$
              t=\nu_{m+1}\le1,\qquad p=\sum_{j\le m}(a-\nu_j)_+\le g.
$$
These bounds follow by Pieri as in [the reduction to moments](../fixed-order/Proof.md#3-a-bounded-number-of-letters). That reduction uses the $z$-degree for its degrees and signs and applies unchanged with $r=1$. The necessary equation in this degree is (4). The vector degree of a formal input is $P=1-t+p$, the auxiliary degree is $p$ and the scalar degree is $1-t$. The degree-one moments are $Z_*=[Xw]$, with $[Xb]=0$ in the notation of [the uniform estimate](../growing-order/Proof.md#2-coefficients-as-independent-variables). Square brackets sum a monomial over all $d$ sites. At even $a$, $m>P+1$ in both ranges and the required alternation on $m$ sites is impossible.

At odd $a$ and $p=t=0$ the only input is linear in $Z_*$. Equivalently the residual highest vector in the original slots is a first coordinate of $z$ times the $a$th power of the maximal initial minor on $Z$. This follows by (4) of the fixed-order calculation, with $C C^{-1} z'=z'$. It is nonzero and unique up to scalar. It has type $\nu_*$. Its image in (4) vanishes by the signed cofactor relation. If $t=1,p=0$, the formal expression is constant. Its normalized output is $2d/a$ times that constant by the single derivative on $M_i$ in the [exact formula](../growing-order/Proof.md#3-the-exact-operator).

For $p=1,t=1$ only the omitted first moment $[Xb]$ is available. For $p=1,t=0$ the sole polarized possibility is $[XYbw]$ with $X,Y$ two vector coordinates and $b$ one auxiliary coordinate. In the normalized output the coefficient of $[b][XY]$ is $2/a$. Here are the details. The derivative on the scalar factor gives $-1$. If the auxiliary factor supplies $-b_i$ and neither vector moves, the contribution is $2/(a(a-1))$. For the auxiliary choice $\sum_{\ell\ne i}u_\ell b_\ell$ and no move, the two labels for $XY$ and $b$ both avoid $i$, giving $d-2$ times that contribution after expansion. If one vector moves, the two vector labels must be identified to form $[XY]$. With the auxiliary label separate, the signed identification has coefficient $-1$. The two possible moves together give one more copy by (4) of the uniform estimate. All other choices either put an auxiliary letter on a vector site or retain separate vector letters. Thus the coefficient is $2(1+d-2+1)/(a(a-1))$. The indicated moments are independent after (2) of the uniform estimate since $d\ge6$. This proves the assertion for $g\le1$.

For the growing range it remains to treat $p\ge2$. Apply the [norm estimates, Lemmas 2 and 3](../growing-order/Proof.md#4-the-part-of-the-operator-to-invert) with $n=1+p\ge3$. We detail the change at degree one. For $t=1$ the observation is still $2tH$ in the limit. For $t=0$ there are no terms with two $Z_*$ factors. Each monomial with one $Z_*$ has at least one higher moment, since the remaining auxiliary degree is positive. Thus the same recovery gives $\|H_1\|\le12c_1$. Without $Z_*$ the scalar degree is one. The third observation gives $2\|H_0\|\le c_0+8\|H_1\|$ by the crude bound there. We need a smaller constant. In (7) of that calculation the factor $2q!/(q+2)!$ is at most one, so the product of the two binomial sums is at most $(1+1/(2n))^{2n}<3$. Thus
$$
              \|H_0\|+\|H_1\|\le c_0/2+30c_1 .
$$
The error estimate uses $n\ge3$, $r\le n$ and the exact row formula. These continue to hold and the second derivative is zero here. The factor $30/32$ still excludes a kernel. $\square$

## 3. Keeping both orders

Take $a$ odd. Use the hyperplane $U$ of covectors with last coordinate zero. For $z,Z$ in $U$, Lemma 2 implies
$$
             f(x,z;Z)=\det_U(Z)^a\,P(x,z),                           \tag{5}
$$
where $P$ is linear in $z$ and $x$ is still unrestricted. Indeed the residual module is generated by translates of the displayed highest vector in Lemma 2. Every maximal minor on $Z$ restricts to a multiple of $\det_U(Z)$.

Choose $Y$ in $U$ summing to zero, spanning $U$. Let $\Delta$ be the common signed maximal minor $(-1)^i\det_U(Y_{\widehat i})$. Perturbing each $y_j$ for $j\ne i$ by $u_j y_i$ multiplies that minor by $1-\sum_{j\ne i}u_j$. Consequently
$$
                 L_i f=C P(x,z),\qquad C=\Delta^a(-1)^m a!/2          \tag{6}
$$
on this frame for every $i$, including after differentiations in $x$ or in directions of $U$ at $z$.

**Lemma 3.** On these frames, with $z=\sum h_i y_i$,
$$
          C^{-1}\mathcal E_3 k
             =-\frac{\alpha_3}{4}\sum_i h_i E_{y_i x}^2 P(x,z).        \tag{7}
$$

**Proof.** Put $X_\pm=x\pm\epsilon z/2$ and
$$
                   T_0(X_+,X_-,Y)=\epsilon P_1+O(\epsilon^3).
$$
Only odd powers occur by alternation. First use (3) with receiver $y_i$ and old arguments $X_+,X_-,Y_{\widehat i}$. The two derivatives on the pair act by one fourth of the second derivative in the mean minus the second derivative in the difference. Moving $y_i$ to the front of the list in $T_0$ gives $(-1)^i$. Thus
$$
         \langle y_i,P_1\rangle=
                 \tfrac14 E_{y_i x}^2 L_i f-E_{y_i z}^2 L_i k .        \tag{8}
$$

Now use receiver $X_+$ and old arguments $X_-,Y$. Put $G=DF$ in these positions. The term of $BF$ swapping the two distinguished positions is $A^{-1}G$, with $A=E_{u v_1}s_{u v_1}$ on degrees $(a,a-1)$. On two-row index $j$ this has eigenvalue $(-1)^j(a-j)$ as in [the earlier calculation](../leading-collision/Proof.md#2-the-equations-before-taking-determinants). In particular $I+A^{-1}$ acts on the first nonzero order $j$ of a polynomial by $1+(-1)^j/(a-j)$. This follows because order at least $j$ is the direct sum of the summands with second row at least $j$. We use this filtration on the full pair with the other arguments fixed.

The swapped term corresponding to $y_i$ has expansion
$$
       E_{y_i z}L_i f -\tfrac{\epsilon}{2} E_{y_i x}L_i f
                             +\epsilon^2 E_{y_i z}L_i k+O(\epsilon^3).
$$
Indeed its pair is in the order $X_-,X_+$ after moving the second member past $i$ slots. Differentiation on the first member is half a mean derivative plus a difference derivative, evaluated at difference $-\epsilon z$. In general $G$ vanishes at order zero by alternation of $T_0$, giving (4) from the constant term of $BF$.

On our frames the sum of the terms of order one just displayed vanishes by (6) and $\sum_i y_i=0$. To use the pair filtration for $G$ with no restriction on the difference direction, note that (5) and (6) also hold for arbitrary $z$ after extending $P$ to all $z$ by the same minor expansion. Hence the coefficient at order one of $(I+A^{-1})G$ vanishes for all $x,z$. Its eigenvalue there is $1-1/(a-1)\ne0$, so $G$ has order at least two. In $G=\langle X_+,T_0\rangle$ the order-two coefficient is $\langle z,P_1\rangle/2$. Therefore
$$
                  \alpha_3\langle z,P_1\rangle
                                 +\sum_i E_{y_i z}L_i k=0 .
$$
Substituting $z=\sum h_i y_i$ and using (8) gives (7). $\square$

## 4. A symmetry forced by the cubic terms

Fix $x$ and regard
$$
               S(v,w,z)=E_{v x}E_{w x}P(x,z)
$$
as a trilinear form on $U$. It is symmetric in its first two arguments. We claim (7) forces **full symmetry**.

Here it is useful to take $Y$ as an $m$ by $d$ matrix of coordinates in $U$. Label its coordinate rows by letters $X,Y',Z'$ or by subscripts. Use $[X_i X_j]=\sum_s X_{is}X_{js}$ and $[X_i h^q]=\sum_s X_{is}h_s^q$. Thus $z_i=[X_i h]$. The expression on the right of (7), up to its nonzero scalar, is
$$
                      \sum_{ijk} S_{ijk}[X_i X_j h][X_k h].           \tag{9}
$$
These products distinguish all tensors symmetric in the first two places. Indeed the only constraints are the vanishing moments $[X_i]$. The triangular orbit argument of [the uniform estimate](../growing-order/Proof.md#2-coefficients-as-independent-variables) applies through degree five since $d\ge6$. It suffices here to eliminate the last vector to see that the centering ideal is radical. The spanning frames used above are dense.

We can project in the letter group on $U$ before division by $C$. The test $\mathcal E_3$ with $Y$ centered is equivariant. Its right side before division has the determinant twist of power $a$ times a tensor in $\operatorname{Sym}^2\otimes\operatorname{Sym}^1$. Hence retain in the cubic input on $z,Z\in U$ only the types obtained by adding either $(3)$ or $(2,1)$ to $(a^m)$. Complete reducibility justifies the projection. For these types the normalized test is exactly the $t=p=0$ moment expression of [the fixed-order calculation](../fixed-order/Proof.md#4-an-explicit-limit-of-the-equations), now on $m$ letters. Indeed on a basis of old columns $C_0$ in $U$, the input is a sum of
$$
                    \det(C_0)^a H\big((C_0)_j,(C_0^{-1}z)_j\big)
$$
with $H$ symmetric, balanced of vector degree three. This follows from the same initial minors argument on $m$ rows, and then its letter translates. From $Y$ centered the coordinates of $z$ in the perturbed basis omitting $i$ are $h_j-M_i/T$, where
$$
                M_i=h_i-\sum_{j\ne i}u_j h_j,\qquad
                T=1-\sum_{j\ne i}u_j .
$$
In particular the normalized test is polynomial in the moments after division. Its three kinds of inputs are
$$
             [Xh][Y'h][Z'h],\qquad [XY'h^2][Z'h],\qquad [XY'Z'h^3].
$$
Only the middle kind can carry a summand $(2,1)$. For that product the output coefficient on
$$
                         [Xh^2][Y'Z']
$$
is
$$
                   c=-\frac13-\frac{2}{3a}
                             -\frac{2}{3a(a-1)}
                    =-\frac{a+1}{3(a-1)} .                          \tag{10}
$$
The output with $Y'$ isolated instead of $X$ has the same coefficient. The one isolating $Z'$ has coefficient zero.

Here are details of (10). Take three distinct coordinate letters. The first moment becomes $T[Z'h]$ in the numerator. It must be differentiated to supply $Z'_i$, since otherwise the moment $[Z'h]$ persists. To pair $Y'$ with $Z'$ and keep $X$ separate, move the $Y'$ at site $j$ by selecting $u_jY'_i$. Without a move both $X$ and $Y'$ stay together. No other vector moves are possible. Each of the two scalar factors is $h_j T-h_i+\sum_{\ell\ne i}u_\ell h_\ell$. Any explicit $h_i$ spoils purity of the desired pair, excluding also the second derivative term with that prefactor. If $e$ scalar factors use separate $u$ labels, all must join $j$ in the signed expansion into moments. This identification has coefficient $(-1)^e e!$ and leaves $i$ separate. The normalized multiplier for $q=1+e$ specified labels is $2(-1)^{1+e}/(3!(a)_e)$ by [the exact extraction formula](../growing-order/Proof.md#3-the-exact-operator). Summing with multiplicity $\binom2e$ proves (10).

Consequently the projection of the middle kind to these output coefficients takes $XY'\otimes Z'$ to $c$ times
$$
                     X\otimes Y'Z'+Y'\otimes XZ' .
$$
The formula for repeated letters follows by identifying letters. On multilinear tensors the matrix after matching rows and columns by the single letter is $c$ times the three by three matrix with diagonal zero and off-diagonal one. It is invertible and acts by $-c$ on the sum-zero plane. In particular the map is injective on type $(2,1)$, by Pieri and equivariance. Neither the other two input kinds nor the right side of (7) can cancel this component in these coefficients. The other two kinds have only type $(3)$ and (9) contains no such moment products. Thus the $(2,1)$ part of (9) is zero. Since (9) is injective in $S$, this proves the claim.

## 5. The symmetry forces the first derivative to vanish

For any $m$ old columns in $d=m+1$ coordinates, write $q$ for the column of signed minors given by
$$
                            q^\mathsf{T}v=\det(Z,v).
$$
As $Z$ varies it takes every value. For the residual type in Lemma 2 write
$$
                             f=\sum_{j=1}^d z_j A_j(x,q).
$$
Here the $A_j$ are homogeneous of degrees $2a-1,a$ in $x,q$. They satisfy the two identities
$$
                         \sum_j\partial_{q_j} A_j=0,\qquad
                         \sum_j x_j A_j=0 .                          \tag{11}
$$
For the first, the residual highest generator $z_1 q_d^a$ has zero contraction, and the contraction is equivariant with the determinant twist since the cofactor column transforms by the determinant times the inverse transpose. For the second, putting $z=x$ in (1) makes the two arguments proportional. Alternation and equal degrees give zero.

Suppose $F$ is a highest vector of type $\mu$. Then $f$ is highest of the same weight if nonzero. To evaluate on $U$, set $q=e_d$ and write $P_j(x)=A_j(x,e_d)$, so $P(x,z)=\sum z_j P_j(x)$. For $i<d$ use the raising equation
$$
               (x_i\partial_{x_d}+z_i\partial_{z_d}
                              -q_d\partial_{q_i})f=0 .
$$
Taking the coefficient of $z_i$ at $q=e_d$ gives
$$
                 \partial_{q_i} A_i(x,e_d)
                              =x_i\partial_{x_d} P_i+P_d .
$$
Euler in $q$ gives $\partial_{q_d} A_d(x,e_d)=aP_d$. Now (11) implies
$$
    0=\sum_{i<d}x_i\partial_{x_d}P_i+(m+a)P_d
                       =(m+a-1)P_d-x_d\partial_{x_d}P_d .
$$
At $q=e_d$ the minor is independent of the last coordinate of the old columns. Weight therefore gives degree $\mu_d-1$ in $x_d$ for $P_d$ if it is nonzero. Since $\mu_d\le a^2/(a-1)<m+a$, we obtain $P_d=0$.

It follows that $\sum_{i<d} x_i P_i=0$. The components $P_i$ for $i<d$ have degree $N=2a-1-\mu_d\ge2$ in the first $m$ coordinates of $x$. By Section 4 all derivatives in those coordinates of
$$
                           \partial_{x_i}P_j-\partial_{x_j}P_i
$$
vanish for $i,j<d$. This polynomial has positive degree $N-1$, hence is zero. Differentiating $\sum_{i<d} x_i P_i=0$ and using symmetry of the derivatives and Euler gives $(N+1)P_j=0$. This proves $A(x,e_d)=0$.

Finally the same raising equations exponentiate to shears of the last coordinate by the first $m$. These send $q=e_d$ to any $q$ with last coordinate one and make invertible changes in $x,z$. By homogeneity and density $f=0$ everywhere.

We have excluded order one in both ranges of Theorem 1. For $g\le1$ the [cubic certificate](../fixed-order/Proof.md#6-a-finite-certificate-for-order-three) excludes order three for every odd $a\ge7$. At even $a\ge8$ the alternating input in that reduction is impossible since $m>3+p+1$ and $m\ge3+2p$. This proves the first statement. In the second range the [fourth-power estimate](../growing-order/Proof.md#1-a-fourth-power-bound) excludes every odd order from three through $R$. This proves (2). $\square$

The argument uses only a specific part of the cubic equation. Its use of the derivative in the mean is necessary because a nonzero linear term of (1) would contribute to (8). The assertion concerns the two-operator lift only.
