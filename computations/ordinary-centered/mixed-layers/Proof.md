# Mixed differences and the ordinary Foulkes comparison

Research draft, 28 December 2026. Work over $\mathbb C$, with the usual characteristic-zero interpretation. Byline left blank for review. Independent mathematical review and formal verification are pending.

## 1. Two increments

Fix the rows $(B,\nu)$ below the first and put $p=|\nu|$. When $(mn-B-p,B,\nu)$ is a partition, define
$$
        f(m,n)=[s_{(mn-B-p,B,\nu)}]\,h_m[h_n],
         \qquad D(a,b)=f(b,a)-f(a,b).
$$
Set each coefficient to zero for an illegal label. Use zero on either axis for nonempty $(B,\nu)$. For $b>a$ consider the mixed difference
$$
 \begin{aligned}
        I(a,b)&=D(a,b)-D(a,b-1),\\
        M(a,b)&=I(a,b)-I(a-1,b).
 \end{aligned}
$$
Each change of order changes only the first row of the label. In the terminology of [adding sites](../polarized-quotient/Comparison.md#1-two-increasing-bounds), $M$ is the difference of the two mixed quotients. For any nonempty fixed tail we have
$$
        D(a,b)=\sum_{i=a+1}^b \sum_{j=1}^{a} M(j,i).                         \tag{1}
$$
Thus a proof of the mixed inequality for all parameters would imply the ordinary conjecture. Positivity of $D$ alone does not give the mixed inequality.

**Theorem 1.** There exist absolute constants $\epsilon>0,a_0$ such that
$$
              \boxed{\quad b>a\ge a_0,\qquad p\le\epsilon a
                           \quad\Longrightarrow\quad M(a,b)\ge0.\quad}         \tag{2}
$$
The second row and the gap have no upper bounds beyond legality for the largest label. In particular the gain $I(a,b)$ is nondecreasing in $a$ for fixed $b,B,\nu$ in this range. The result also holds eventually along every sequence
$$
            a\to\infty,\qquad p\le a/128,\qquad
                           (B-2a-b)_+=o(a^2).                                 \tag{3}
$$
We give an exact strictness rule, including the first value, below. Neither constant in (2) is explicit. For finite orders Theorem 2 gives a separate result up to and including a first correction, with $p\le a$.

The argument has two parts. With a short second row, a change of both orders leaves a positive leading character built from relations among multisymmetric generators. With a long second row, one must control cancellation among the four terms of $M$, including when part of a pair is absent. We use two previous drafts, [successive orders](../successive-orders/Proof.md) and [all second rows](../all-second-rows/Proof.md), called **S** and **A**. They compare $I$ with zero. They do not compare two successive values of $I$ at fixed $b$.

### 1.1. Support

Use a symmetric function alphabet $X$ and write
$$
 \begin{gathered}
 H=H(X)=\sum_{j\ge0}h_j(X),\quad H_+=H-1,\quad H_2=H_+-h_1(X),
 \qquad E(X)=1/H(X),\qquad \mathcal S[T]=\sum_{j\ge0}h_j[T],\\
 (q)_n=\prod_{i=1}^n(1-q^i),\quad
 Q=\prod_{i\ge2}(1-q^i)^{-1},\quad [g]_q=(1-q^g)/(1-q),\quad g=b-a,\\
 P=\mathcal S[(q h_1(X)+H_2)/(1-q)],\qquad S_j=\mathcal S[q^{-j}H_+],\\
 W=S_2-\sum_{r\ge0} q^{-2\lceil r/2\rceil}h_r(X),\qquad
 F_\nu(q)=[s_\nu]\,P S_1 W.
 \end{gathered}                                                              \tag{4}
$$
The weight $q^{-j}$ is applied to each generator of $S_j$, regardless of its size. All series are used in fixed transverse degree. A positive character has nonnegative Schur coefficients, with zero allowed. The order on Laurent series of characters is coefficientwise.

The series $W$ is positive. In transverse degree $2l$ remove one row from $h_l[h_2]$, and in degree $2l+1$ remove one from $h_1 h_l[h_2]$, using multiplication of forms. At degree zero remove the constant. All column parts disappear, since only singletons could form a column and their symmetric powers are rows. For $\nu_1\ge2$ define
$$
                 B_\dagger=2a+b-1+\operatorname{ord}_q F_\nu .                 \tag{5}
$$
A horizontal two-strip in $\nu$ can use $q^{-4}h_2$ from $W$ and the rest can use singleton levels in $P$. Hence $F_\nu\ne0$ and
$$
        -2p\le\operatorname{ord}_q F_\nu\le p+\binom p2 .
$$

**Strictness in Theorem 1.** For the empty shape or a column $\nu$ the difference $M$ is always zero. For noncolumns and legal $(ab-B-p,B,\nu)$ we have in (2), and eventually in (3),
$$
        M(a,b)>0\quad\Longleftrightarrow\quad B\ge B_\dagger
                   \quad\text{and}\quad
                 (\nu,g,B)\ne((2),1,B_\dagger+1).                             \tag{6}
$$
At $B=B_\dagger$ the difference is the first coefficient of $F_\nu$. For instance $\nu=(p)$ with $p\ge2$ gives $B_\dagger=2a+b-1-2p$ and first value one. All $p$ boxes then occupy the singleton generator at level $-2$. Taking $\nu=(2,2)$ instead gives $B_\dagger=2a+b-7$ and first value two.

**Theorem 2.** Assume $b>a\ge2$, $2\le p\le a$, $B\ge\nu_1$ and $2B+p\le(a-1)(b-1)$. Set $L=3a+b-3p$. Then for $B\le L$,
$$
 \boxed{\qquad
       M(a,b)=[q^{B-2a-b+1}]\,Q[g]_q F_\nu
                               -\mathbf 1_{B=L,\ \nu=(p)}\ge0.\qquad}          \tag{7}
$$
For $B<L$ the strictness and first-value rules hold in this finite range.

We prove a further comparison in [Section 2](#2-the-centered-coinvariant-algebras) without any restriction on $p$. It gives a sign for each pair in a signed expansion after the scalar denominators are included. The signs still alternate between pairs. The unrestricted ordinary conjecture remains open in this work.

## 2. The centered coinvariant algebras

Write $Y=X/q$. For $i\ge1$ let $R_i$ denote the coinvariant algebra of the symmetric group on the scalar variables $t_1,\ldots,t_i$, the quotient by the elementary symmetric polynomials of positive degree. Give each scalar weight $q^{-1}$. Let $\mathrm{Std}_i$ be the sum-zero representation. Use the character
$$
         Z_i=\operatorname{ch}\left(R_i\otimes
             \operatorname{Sym}(Y\otimes\mathrm{Std}_i)\right)^{\mathfrak S_i},
                  \qquad L_i=\prod_{j=2}^i S_j .                              \tag{8}
$$
Here characters also denote their corresponding vector spaces in tensor products. $Z_1=L_1=1$. The generators of the second algebra are $i$ copies of the vector alphabet $Y$ with zero sum. We call them $y_1,\ldots,y_i$ and use monomials in their individual coordinates.

We recall two elementary facts about $R_i$. The scalar polynomial ring is free over its symmetric subring with a homogeneous basis of degrees enumerated by $\prod_{j=1}^i [j]_q$ when the scalar degree is counted by $q$. For a proof, adjoining the last variable to the symmetric subring gives the subring symmetric in the first $i-1$ variables by the elementary symmetric recursion. This is free with basis $1,t_i,\ldots,t_i^{i-1}$. The characteristic polynomial of the $i$ variables gives the relation, and no shorter relation exists since each $t_j$ would be a root by symmetry. Continue with the other variables. Thus quotienting by $e_j(t)-c_j$ for fixed constants $c_j$ has associated graded $R_i$ for scalar degree. Indeed the homogeneous relations give a surjection and both spaces have dimension $i!$. When the constants are the elementary symmetrics of $i$ distinct numbers, evaluation identifies the quotient with functions on their permutation orbit, by interpolation and the same dimension count.

The generating function for the sign spaces is
$$
 C_i=e_i[H(Y)/(1-q)]
           =\frac{q^{\binom i2}}{(q)_i} H(Y) Z_i .                            \tag{9}
$$
On the left the scalar variables have weight $q$. Taking the alternating part of polynomial functions on the $i$ sites gives this exterior power. Remove the mean of the vector variables to obtain the factor $H(Y)$. On a permutation of cycle lengths $d_j$, the graded trace on the scalar coinvariants in degree variable $q$ is
$$
                         (q)_i/\prod_j(1-q^{d_j}),
$$
since the symmetric polynomial parameters are a regular sequence by freeness. Inverting $q$ multiplies this trace by the sign times $q^{-\binom i2}$. Averaging the traces gives (9).

The free algebra of character $L_i$ maps onto the algebra of character $Z_i$. On the generator of size $r$ at level $-j$ use the polarized power sum
$$
                         \sum_{\ell=1}^i t_\ell^{j-r} y_\ell^\alpha,
                 \qquad |\alpha|=r\le j ,
$$
and send the generators with $r>j$ to zero. To verify surjectivity, invariant polynomials before the scalar and mean quotients are generated by sums of one-site monomials. Multiply such sums and subtract terms using fewer distinct sites to obtain the orbit sums by induction. Only total degrees through $i$ are needed. Polarize the ordinary Newton identities in one linear form on each site, using the same coefficients on all sites. This expresses higher-degree power sums in the lower ones, since the characteristic is zero. Invariants pass onto invariants in the quotient by averaging. Degree-one sums and pure scalar sums vanish. This proves the assertion and explains the weights $q^{-j}$. In particular at $i=2$ the sum-zero space is sign and the coinvariant degrees are zero and one, giving
$$
                      Z_2=\sum_{r\ge0}q^{-2\lceil r/2\rceil} h_r(X),
                  \qquad W=L_2-Z_2 .
$$

### 2.1. Comparing successive filtrations

For Laurent polynomials of characters in each transverse degree write $A\preceq_* B$ when $(B-A)/(1-q)$ is positive as a series at zero. This sums coefficients from the smallest power up to every given power. The order is preserved by multiplying by any positive Laurent polynomial.

**Proposition 3.** In every transverse degree and for every $i\ge2$,
$$
 Z_{i-1}H(Y)\ \preceq_*\
        Z_i\ \preceq_*\ Z_{i-1}\big(1+q^{1-i}H_+(Y)\big)
                   \ \preceq_* Z_{i-1} H(X/q^i).                              \tag{10}
$$
Consequently for all $i>h\ge1$,
$$
              \boxed{\quad
        \frac{L_i Z_h-L_h Z_i}{1-q}
        \ \succeq\
          \frac{L_h Z_h}{1-q}
                 \left(\prod_{j=h+1}^i S_j-\prod_{j=h+1}^i H(X/q^j)\right)
        \ \succeq\ 0.\quad}                                                   \tag{11}
$$
Here $\succeq$ is the ordinary coefficient order. In particular the right side by itself counts all choices with a nonsingleton in the extra levels.

**Proof.** Use $i$ distinct scalar values and the filtration by scalar degree from the orbit model of $R_i$. Take invariants also in the presence of the vector variables $y$. The associated graded has character $Z_i$ because averaging is exact. At one ordered tuple of scalars an invariant function is an arbitrary polynomial on the sum-zero vector space. Indeed the scalar orbit is free and transitive. Use the same model at $i-1$ with the last scalar value omitted. Write $w=y_i$ and $u_j=y_j+w/(i-1)$ for $j<i$. Then $\sum_{j<i}u_j=0$ and the unfiltered polynomial algebra is the tensor product of the old one in $u$ and the free one in $w$.

Restriction to the fiber where the last scalar has its specified value cannot increase scalar degree. It maps the filtered space of degree at most $k$ into the corresponding old space tensored with the full polynomial algebra in $w$, with no cost for $w$. On each fixed transverse degree the total character agrees. The coefficient at $q^{-p-l}$ records scalar degree $l$ in degree $p$ of $X$. Thus comparison of the low scalar degrees gives the first inequality of (10) by taking complements.

Conversely, every old invariant of scalar degree at most $k$ has a lift of scalar degree at most $k$ whose restriction at $w=0$ gives the prescribed polynomial. For this, use an invariant polynomial representative obtained by averaging and write it using sums of one-site monomials, retaining the scalar degree bound. The orbit-sum induction above is homogeneous in each degree. Extend each sum to the extra site. When $w=0$, any sum involving vector letters keeps its value. For a pure scalar sum subtract the power of the last specified scalar. This constructs the lift, with the old variables equal to $u$ at $w=0$.

For a nonconstant monomial $w^\alpha$ a single scalar interpolation of degree at most $i-1$ supplies its value on this fiber. Use $\sum_j l(t_j)y_j^\alpha$ where $l$ is one at the last scalar value and zero at all others. Multiply by the preceding lift. On the fiber the leading term in increasing $w$ degree is the desired product. Terms of larger $w$ degree do not affect independence. Thus in each transverse degree and for every scalar degree cutoff $k$ the new filtered space contains, in character, the old space through $k$ in $w$ degree zero, and the old space through $k-i+1$ in each positive $w$ degree tensored with the corresponding row. Formally, filter the image by powers of the ideal of $w=0$ and read these inclusions on its successive quotients. All filtrations are equivariant in $X$. Taking complements proves the second inequality. The last one follows from $i-1+r\le ir$ for $r\ge1$.

Iterate and multiply by $L_h$. The singleton generators alone give $H(X/q^j)$ inside $S_j$. This proves (11). $\square$

The cumulative qualification matters. For instance the coefficient of $s_{(2)}$ in $S_3 Z_2-Z_3$ is
$$
                            -q^{-4}+q^{-5}+q^{-6}.
$$
Indeed the symmetric square of $\mathrm{Std}_3$ is trivial plus standard, with scalar coinvariant degrees $0$ and $1,2$ respectively. In the product the four exponents are $-2,-3,-5,-6$. The two characters agree through transverse degree one. Thus even multiplication by $L_2$ leaves the negative coefficient at $-4$.

## 3. A signed expansion and the first correction

Throughout this section suppose all four labels are legal. We first allow
$$
                       \nu_1\le a,\qquad p<a+b-1 .
$$
Write $d=i-h$ in a sum over $i>h\ge1$. Then
$$
 \begin{aligned}
 M(a,b)=[q^B s_\nu]\ Q P S_1
    \sum_{i>h\ge1} &(-1)^{d+1}
       q^{i a+h(b-1)+\binom d2}\,
       \frac{1-q^{dg}}{(q)_{i-1}(q)_{h-1}}\,
                  (L_i Z_h-L_h Z_i).                                        \tag{12}
 \end{aligned}
$$
Each summand before its sign is positive as a Laurent series. For $h=1$ use the quotient in Section 2 and cancel one factor $1-q$ with $1-q^{dg}$. For $h\ge2$ one more denominator $1-q$ remains, so (11) applies.

**Derivation.** In the Weyl extraction use the alphabet $(1,q,X)$ and the multiplier $(1-q)E(X)E(Y)$. For inner degree $c\ge a-1$ we can use
$$
                   h_c(1,q,X)=\frac{H(X)-q^{c+1}H(Y)}{1-q}
$$
in the required transverse types. The formula is exact through degree $c+1$ in $X$, including the zero at $c+1$. Higher individual generators are rows of length greater than $\nu_1$, so they cannot contribute. This holds also for the excluded alphabet, by expanding virtual powers into ordinary symmetric and exterior powers and using containment in tensor powers.

For outer order $n$, take $h$ factors from the excluded alphabet in the exterior expansion, $j$ positive transverse factors from the unrestricted one and the remaining factors from the binary series. The last contribution is
$$
       \frac1{(q)_{n-h-j}}=\frac1{(q)_\infty}
        \sum_{i\ge0}\frac{(-1)^i q^{i(n-h-j)+\binom{i+1}2}}{(q)_i}
$$
with value zero if the subscript is negative, by expanding $\prod_{k\ge n-h-j+1}(1-q^k)$. This is the calculation of [the partition estimate, Section 1](../binary-asymptotics/Partition-shift.md#1-positive-terms-of-a-signed-expansion). After summing $j$, the transverse factor is
$$
          E(X)E(Y)\mathcal S[q^{-i}H_+/(1-q)] C_h
                     = P E(Y) S_1 L_i C_h\qquad(i\ge1).
$$
Taking the mixed difference multiplies by $(1-q^i)(1-q^h)$ with both order exponents lowered by one. The terms with either index zero vanish. Use (9). The extra exponent becomes
$$
              \binom{i+1}2-ih+h+\binom h2
                       =\frac{(i-h)^2+i+h}{2},
$$
which is symmetric. Pairing the two orientations proves (12).

For convergence one can first keep the $j$ terms separate. A transverse box in the unrestricted positive factors or cross terms costs at most $\max(i,1)$ negative powers, and in $Z_h$ at most $h$ per box in total, by (10) iterated from $Z_1$. The mean character costs one per box. Thus after ordering the two indices as $i\ge h\ge1$ the least possible exponent is at least
$$
                i(a-p)+h(b-1)+\binom{i-h}2
           = h(a+b-1-p)+(i-h)(a-p)+\binom{i-h}2 .                            \tag{13}
$$
This tends to infinity with $i+h$. The axes are controlled by the quadratic exponent alone. Hence the regrouping is valid even when $p>a$ under the stated conditions.

A grouping by the smaller index alone would be insufficient. At $a=14$, $b=15$, $B=86$, $\nu=(2)$ the signed contribution of $h=1$ to (12) is $-44$. The contribution of $h=2$ is $2709$, and higher $h$ give zero. The full value $2665$ also follows by direct Weyl extraction. See the [exact reconstruction](signed.txt).

### 3.1. Finite boundary

Now take $p\le a$. At $(i,h)=(2,1)$ the summand gives $q^{2a+b-1}Q[g]_q P S_1 W$. The pair $(3,1)$ starts no earlier than $L=3a+b-3p$. All other pairs start later by (13). Indeed for $h\ge2$ the excess over $L$ is at least $b-2$, and for $h=1$, $i\ge4$ the extra binomial already adds at least two beyond the one for $i=3$.

At $(3,1)$ equality in (13) on the free side needs all $p$ boxes to be singletons of weight $q^{-3}$ in $S_3$. This gives one row. The other side $Z_3$ has scalar degree at most three. Its total negative degree is at most $p+3<3p$ since $p\ge2$. The sign is negative, so the correction is exactly the one in (7).

### 3.2. The first two powers

We verify the support of $Q[g]_qF_\nu$. From now on let $\nu_1\ge2$. Since $Q$ is positive at zero and at every index at least two, it suffices to check the index one above first support when $g=1$. If $p=2$, $F_{(2)}=q^{-4}$ and the extra zero follows. We show that for $p\ge3$ the next coefficient of $F_\nu$ is positive.

Choose a term at the minimum in (4). If it uses a generator from $P$, there is a hook of length one in its principal specialization and hence a term one step later. Explicitly for a nonempty partition $\rho$ at size $j$, Cauchy's formula gives $s_\rho[q^{\mathbf1_{j=1}}/(1-q)]$ times $s_\rho[h_j]$, with hook product as in Section 5. Assume therefore that the minimum uses only $S_1 W$.

Write $W_{m,k}$ for the degree $m$ part at weight $q^{-2k}$ in $W$. It is $h_k[H_+]_m$ with one row removed when $k=\lceil m/2\rceil$. We can use ordinary polarizations in $h_k[H_+]_m$, since $W_{m,k}$ embeds in it. All arguments that follow preserve occurrence of the desired type by Pieri and complete reducibility.

* If $S_1$ has a nonsingleton generator, polarize one and put it in $P$ at level zero. If it uses at least two singletons and no other generators, merge two into a single size-two generator at $-1$. The full row of the original singleton population still occurs. Both moves increase the exponent by one.
* Otherwise $S_1$ supplies either nothing or one singleton. If $W$ uses one generator, it supplies a row of size $m\ge3$. Using all $m$ singletons in $W$ retains that row at an earlier exponent, contradicting minimality. We can thus assume $k\ge2$.
* When $S_1$ is empty, move one generator of $W$ to $S_1$, choosing it so that the other generators have total degree $l\ge2$. This is possible since $p\ge3$. When $S_1$ has one singleton, make the same move with a nonsingleton if the remaining degree $l$ is at least two. The transferred generator of size $r$ can coexist with the singleton because $r\ne1$. Polarizing the chosen size in a contributing product gives the old type inside the new product before the row removal in $W_{l,k-1}$. If a required row is lost there, $k-1=\lceil l/2\rceil$. Use that row from all $l$ singletons in $W$ instead. The saving is $2(l-\lceil l/2\rceil)\ge2$, exceeding the cost one of the move, a contradiction to minimality. Thus the exponent one later is available.
* It remains that $S_1$ has one singleton. If $W$ uses only singletons, the product is $h_k h_1$. Both of its types occur in $h_2 h_{k-1}$ by Pieri. Use a pair and $k-1$ singletons in $W$ alone, at exponent $-2k$. The only possible loss is the row when $k=2$. That row has an earlier occurrence from $k+1$ singletons. In the last case $W$ uses a size $r\ge2$ and just one singleton. The type occurs in $h_r h_1 h_1$ at exponent $-5$. Take $r$ singletons in $W$ and put the other two singletons at levels $-1$ and $1$. The exponent becomes $-2r$, one later if $r=2$ and earlier otherwise.

This proves the support rule for the leading expression. For the correction in (7) only the row matters. Its index above first support at $L$ is $a+1-p\ge1$. If this index is one and $p=2$, then $a=2$, $L=b$ and legality fails. Otherwise the leading expression is at least one. This proves Theorem 2. $\square$

## 4. Interpolation after taking both differences

We turn to (3). Eventually all four labels are legal since $B\le 2a+b+o(a^2)$. The problem with using (12) directly is the sum of the later pairs. We take the two differences first, then change the width inside the resulting character. This leaves just one alternating factor to eliminate by a recursion.

Write $m=a-1$, $n=b-1$, $U=q^m$, $V=q^n$, and set
$$
 \begin{gathered}
 G(r,s)=(q)_{r+s}/((q)_r(q)_s),\qquad
 (t)_j^-=\prod_{l=0}^{j-1}(1-tq^{-l}),\\
 \mathcal P_c(z)=\mathcal S\left[z\frac{H_+(X)-q^{c+1}H_+(Y)}{1-q}\right],
 \qquad
 \mathcal A_c(z)=\mathcal P_c(z)/H(zX),\qquad
 \mathcal D_x(z)=1+\sum_{k\ge1}(zx)^{k-1}h_k[H_+(Y)],\\
 L^c(z^j)=\frac{(U)_j^-(V)_j^-}{(UV)_j^- (q^c)_j^-},\qquad
       \Phi_c=L^c\left[\mathcal P_c(z/q)\mathcal D_{q^c}(z)\right].
 \end{gathered}                                                              \tag{14}
$$
Here $L^c$ denotes a functional on $z$ and is separate from the product $L_i$ in Section 2. Use $m\le c\le n$, and through this section only $p\le m$ is needed for the algebra. Then $j\le p$ throughout. Set $G(r,s)=0$ for a negative second argument when the first is nonnegative.

**Endpoint identity.** We have
$$
        M(a,b)=[q^B s_\nu]\,(1-q)q^{a+b-1}G(m,n)E(X)E(Y)
                                           (\Phi_m-\Phi_n).                  \tag{15}
$$
To see it, the outer difference of $h_b[h_a]$ removes the empty generator in the alphabet $(1,q,X)$. Its pure binary weights become $q,\ldots,q^a$, so at $j$ occupied transverse factors the binary polynomial is $q^{b-j}G(a-1,b-j)$. The factor for cap $a-1$ is $q^{b-j}G(a-2,b-j)$. Use
$$
 \begin{aligned}
 G(a-1,b-j)-G(a-2,b-j)&=q^{a-1}G(a-1,b-1-j),\\
    \mathcal P_a(z/q)&=\mathcal P_{a-1}(z/q)\mathcal S[zq^{a-1}H_+(Y)] .
 \end{aligned}
$$
Take the Gaussian difference times the old transverse product, then the new Gaussian times the transverse difference. In the latter divide the new positive part by $zq^{a-1}$. This changes the index by one and leaves the same binary polynomial $G(m,n-j)$ in both sums after removing $q^{a+b-1}$. The product left over is $\mathcal P_m(z/q)\mathcal D_U(z)$. Finally $G(m,n)L^m(z^j)=G(m,n-j)$ and $G(m,n)L^n(z^j)=G(n,m-j)$. Subtracting the swapped expression proves (15).

### 4.1. A single width

For $a\le c\le b-1$ set $x=q^c$, $v=z/q$ and
$$
 \begin{aligned}
 \mathcal B_x(z)&=\mathcal S[-zxH_+(Y)],\qquad
             G_2(z)=\mathcal S[zq^{-2}H_+(X)],\\
       D_x(z)&=E(Y)\mathcal D_x(z),&
       T_x(z)&=\mathcal B_x(v)D_{x/q}(z),\\
       K_x(z)&=(G_2(z)-1)T_x(z)+(T_x(z)-D_x(z))/x .
 \end{aligned}
$$
The virtual negative in $\mathcal B_x$ gives reciprocal series. Use $\mathcal L=L^{c-1}$. The consecutive ratio of the two functionals gives, for any input $B(z)$ in the stated range,
$$
          L^c[B(z)]=\mathcal L[(B(z)-xB(z/q))/(1-x)] .
$$
We have $\mathcal P_{c-1}(v)=\mathcal P_c(v)\mathcal B_x(v)$ and $\mathcal P_c(v/q)=\mathcal P_{c-1}(v)G_2(z)$. Thus
$$
       E(Y)(\Phi_{c-1}-\Phi_c)
              =\frac{x}{1-x}\mathcal L[\mathcal P_c(v)K_x(z)].               \tag{16}
$$
In particular the difference in $\mathcal D$ is essential. When the count changes from $z$ to $z/q$, its parameter changes to $x/q$.

Here are expansions that respect columns. Define
$$
       C'_j=\frac{h_j[H(Y)]}{H(Y)},\qquad
       T'_j=\frac{e_j[H(Y)]}{H(Y)}\qquad(j\ge1).
$$
They are characters of the invariant and alternating parts on the sum-zero subspace of $j$ sites, by factoring out the mean. Both are bounded by $H(Y)^{j-1}$ in Schur coefficients. Then
$$
 \begin{aligned}
 D_x(z)&=1+\sum_{l\ge1}(zx)^l(C'_{l+1}-C'_l),\\
 T_x(z)&=\sum_{l\ge0}(-vx)^l T'_{l+1}.                                     \tag{17}
 \end{aligned}
$$
Indeed $h_{l+1}[H_+]=h_{l+1}[H]-h_l[H]$. For the second identity multiply $\mathcal D_{x/q}$ by $\mathcal B_x(v)$, obtaining $\mathcal B_x(v)+(1-\mathcal B_x(v))/(vx)$. Thus division by $x$ in $K_x$ is exact. Under the column specialization sending columns of size $j$ in $Y$ to $t^j$ and other nonconstant Schur functions to zero, the two expressions in (17) become $1$ and $1/(1+vxt)$, and $G_2$ becomes $1+vt$. This multiplicative specialization vanishes on $K_x$ in each $z,x$ degree.

At $x=0$ the formula for $K_x$ is
$$
        K_0=G_2-1-z\sum_{r\ge1}q^{-2\lceil r/2\rceil}h_r(X).
$$
Indeed $C'_2$ and $T'_2$ give the even and odd rows in $Y$. Define
$$
 \begin{aligned}
  \mathcal W(z)&=G_2(z)-\sum_{r\ge0} z^{\lceil r/2\rceil}
                                     q^{-2\lceil r/2\rceil}h_r(X),\\
  N(z)&=\sum_{r\ge3} (z+\cdots+z^{\lceil r/2\rceil-1})
                                     q^{-2\lceil r/2\rceil}h_r(X).
 \end{aligned}
$$
Then $K_0=\mathcal W(z)+(z-1)N(z)$. The row removal proving positivity of $W$ proves it also for $\mathcal W$ in each count. Both $\mathcal W$ and $N$ have zero column part. This replaces the single count on an entire row by the number actually used to form that row.

### 4.2. Removing the last alternating factor

Let
$$
 \begin{gathered}
  J_h(z)=\mathcal P_c(z/q^h)/\mathcal P_c(z)
      =\prod_{l=1}^h\mathcal S[zq^{-l}H_+(X)]\,\mathcal S[-zxq^{1-l}H_+(Y)],
       \qquad \widehat J_h=J_h/H(zX/q^h),\\
  J_0^*(z)=\mathcal S[zq^{-1}H_+(X)],\qquad
      \Delta_X(z)=(H(zX)-H(X))/(z-1),\\
  1-\frac{(1-Uw)(1-Vw)}{(1-UVw)(1-xw/q)}
               =\sum_{h\ge1}\gamma_h w^h,\qquad
  \mathcal R(F)=\sum_{h\ge1}\gamma_h J_h(z)F(z/q^h).
 \end{gathered}
$$
Use $\widehat{\mathcal R}$ for the same operator with $\widehat J_h$, which omits the last singleton series from $J_h$. Here $J_0^*$ is the constant term in $x$ of $J_1$.

The consecutive ratio in (14) gives
$$
        \mathcal L[(1-z)F]=\sum_{h\ge1}\gamma_h\mathcal L[F(z/q^h)] .         \tag{18}
$$
Applied first to the explicit $(z-1)$ in $J_0^* K_0$, this replaces $J_1K_x$ inside $\mathcal L[\mathcal P_c(z)\,\cdot\,]$ by
$$
             F=J_1K_x-(z-1)J_0^*N-\mathcal R(J_0^*N).
$$
Next set $\mathcal X(F)=E(X)\mathcal L[\mathcal P_c(z) F]$. Exactly as in [S, Section 4.2](../successive-orders/Proof.md#42-removing-the-alternating-factors), we have
$$
         \mathcal X(F)=\mathcal L[\mathcal A_c(z)F]
                           -\mathcal X(\widehat{\mathcal R}(\Delta_X F)).
$$
Indeed write $H(zX)=H(X)+(z-1)\Delta_X$ and use $\mathcal A_c(z/q^h)=\mathcal P_c(z)\widehat J_h(z)$. Iterate. Each repetition increases transverse degree. Every term used has count at most its transverse degree. This follows from the series definitions, (17), and the count at most $l-1$ on the row of size $l$ in $\Delta_X$. The latter bound also justifies the extra $z$ on the left of (18). The infinite shift sums converge as formal series under (3) by the estimates below.

Combining (15) and (16), the main term at width $c$ is
$$
 [q^B s_\nu]\,q^{a+b-1+c} \frac{(1-q)G(m,n)}{1-q^c}
                  \mathcal L[\mathcal A_c(z) J_0^*(z)\mathcal W(z)] .        \tag{19}
$$
Everything else has positive degree in the cap parameters or uses (18) at least once. We keep the factors depending on $c,m,n$ in (19) exactly. The main term with all high-degree corrections omitted is $[q^{B-a-b+1-c}]\,Q F_\nu$. The sum over $c$ of these simplified expressions is the leading term in (7).

## 5. Subquadratic distance from the first possible terms

Assume (3). We prove eventual positivity at each width $c$ up to a relative estimate, with the same support as the simplified expression at that width. In particular, unlike the decomposition of $I$ in S, there is a single kind of main term.

### 5.1. The lists to which errors will be assigned

Set $u_i=\mathbf1_{i=1}$. Expand $\mathcal A_c$ by Cauchy using lists of shapes $\rho_i$ on the generators of size $i$, and let $j_\rho=\sum_i|\rho_i|$. A term is
$$
 z^{j_\rho} F_\rho(q)\prod_i s_{\rho_i}[h_i(X)],\qquad
 \begin{aligned}
 F_\rho&=\prod_i s_{\rho_i}[(q^{u_i}-q^{c+1-i})/(1-q)]
              =q^{E_\rho}D_\rho Q_\rho,\\
 E_\rho&=\sum_i\left(u_i|\rho_i|+\sum_l(l-1)(\rho_i)_l\right),\\
 D_\rho&=\prod_{i,\square\in\rho_i}(1-q^{h(\square)})^{-1},\qquad
 Q_\rho=\prod_{i,\square\in\rho_i}(1-q^{c+1-i-u_i+\mathrm{ct}(\square)}).
 \end{aligned}
$$
Here $h(\square)$ and $\mathrm{ct}(\square)$ are hook length and column minus row. This is finite principal specialization. With $\Pi=Q/(1-q)$, put
$$
 Q_G=\frac{G(m,n)}{\Pi}
     =\prod_{j>m}(1-q^j)\prod_{j=1}^{m}(1-q^{n+j}),\qquad
 Z_{\rho,J}=\Pi D_\rho\frac{Q_G Q_\rho\mathcal L(z^J)}{1-q^c}.                 \tag{20}
$$
In (20) all indices on the corrections to $\Pi D_\rho$ are at least $m-3p$. The notation $Z_{\rho,J}$ is local to this section and distinct from the coinvariant characters in (8).

Each main term (19) is a sum of expressions
$$
     A_0 [q^K]\,(1-q) Z_{\rho,J},\qquad
             K=B-a-b+1-c-E_\rho+\kappa,                                      \tag{21}
$$
where $A_0$ is a nonnegative integer multiplicity. Indeed a term $z^l q^{-\kappa}$ of $J_0^*\mathcal W$ has $l$ factors, each marked once or twice in $\kappa$, and $J=j_\rho+l\le p$, $\kappa\le2p$. The coefficient $A_0$ is the multiplicity after combining the transverse character at this term with the one for $\rho$. One can keep the two counts separate.

For every size $v\ge2$, reserve one row $h_v$ from $\mathcal W$ and the constant from $J_0^*$ as a reference. At $v=2$ take the two singletons, so $l=2$ and $\kappa=4$. At $v\ge3$ use a single generator, so $l=1$ and $\kappa=2$. These occur by the construction of $\mathcal W$. References are among the summands in (21). The following assignment is made separately at each width.

### 5.2. Error bounds before choosing a radius

We detail the changes to [S, Sections 6.1–6.2](../successive-orders/Proof.md#61-bounds-on-the-additional-factors). An error has cost $r\ge1$ equal to the sum of the indices $h$ used in (18) and all explicit powers of $x$ in (17), $K_x$, and the virtual factors of $J_h$ or $\widehat J_h$. Count powers in $K_x$ after division by $x$ and count only $h$ for the entire factor $\gamma_h$. These scalar factors supply degrees at least $rm$ with total absolute coefficient sum bounded by $C^r$, apart from the transverse monomial shifts. Indeed the coefficients of $\gamma_h$ have absolute sum at most $4(h+1)$, with each degree at least $hm$. The indices used are compositions, with the remaining virtual powers distributed among at most $r+O(1)$ factors.

In the remaining transverse factors outside $\mathcal A_c$ the sum of absolute Schur multiplicities, forgetting monomials, is bounded by $C^r$ products of at most $r+2$ copies of $\mathcal S[H_2]$ and at most $8r$ additional row series $H$. Here and below such a bound means a sum of that many products.

* The initial $J_1K_x$ supplies at most two full positive levels, each splitting into a singleton series and $\mathcal S[H_2]$. At explicit degree $l$, (17) and division by $x$ require at most $l+1$ rows. A virtual power of degree $k$ needs at most $k$ rows, by inclusion in a tensor power. The other initial possibility uses $J_0^*N$ with the first shift in $\mathcal R$. The sum of the absolute coefficients of $N$ on a row of size $v$ is at most $v$, bounded in character by two row series since $h_i h_{v-i}$ contains $h_v$ for every $0\le i\le v$.
* Each shift $h$ supplies at most $h$ more positive levels. Each use of $\Delta_X$ is bounded by two row series as with $N$. Thus the full row count is at most $(r+2)+(r+1)+2+2r\le 8r$ for $r\ge2$, and for $r=1$ either the initial positive cap degree or the shift alone is used, giving at most eight. The omitted singleton in $\widehat J_h$ only decreases the count.
* The grouped additional factors have zero column component. For positive $x$ degree this follows from the calculation for $K_x$ in Section 4.1 before taking absolute values, and at zero from $\mathcal W,N$. It persists under the shifts, products and recursions. We may thus discard the column part in the majorant. Polarize one nonsingleton generator from an occupied $\mathcal S[H_2]$, or take a row of size at least two from an extra row series. If only $l$ singletons occur, use $(l-1) h_2 h_1^{l-2}$ to bound their noncolumn part. Indeed the sum of the symmetric spaces on adjacent pairs has orthogonal complement the alternating space. Empty or one-letter choices have no noncolumn part. The choices cost at most $C^r$.

We now have one distinguished row $h_v$ of size $v\ge2$ and at most $s=16r$ other levels. Pad with empty levels. A level can accommodate all generator sizes. Keep the sizes in each positive level. Place every remaining separate row of size $j$ as **one** size-$j$ generator on a separate level. Assign the distinguished row to the reference of its size. If $J'$ is the input count and $J$ the reference count after placement, then
$$
                             J-16r\le J'\le p .                               \tag{22}
$$
Indeed every unbounded positive level retains one $z$ per generator, and the separate row series and the two possible counts on the distinguished row cost at most $8r+2$ missing marks. Place the added levels of each size $i$ at $q^{u_i-s},\ldots,q^{u_i-1}$. Apart from the scalar powers of degree at least $rm$, the difference between old and new monomial shifts is at most $32rp$. Each old box is shifted by at most $r+3$ in absolute value, from the start at levels $-1,-2$, the weights $Y$ and $v=z/q$ in (17), and the shifts (18). Each new box uses at most $s+2$.

Let $\alpha_i$ be the original list at $\mathcal A_c$ and $\rho_i\supseteq\alpha_i$ the enlarged shapes obtained by horizontal branching at these extra levels. Allocate the absolute coefficient mass under each character bound to its resulting summands proportionally to their nonnegative multiplicities. When a joint bound was used on several monomials, use the same proportions on each. All count and shift bounds above hold for the entire bound in question. This assigns each error before the radius for (21) is chosen. At any one receiving list $\rho$, writing $Y_i=(q^{u_i}-q^{c+1-i})/(1-q)$, the bound sums over old shapes by
$$
 \sum_{\alpha_i\subseteq\rho_i} s_{\alpha_i}[Y_i]\,
      s_{\rho_i/\alpha_i}(q^{u_i-s},\ldots,q^{u_i-1})
         =s_{\rho_i}[q^{u_i-s}+\cdots+q^{u_i-1}+Y_i].                        \tag{23}
$$
Indeed Cauchy decomposition of the added levels gives exactly these branching factors, with transverse character $s_{\rho_i}[h_i]$ after multiplication. The distinguished row supplies the remaining factor $h_v$ of the reference. Hence no independent count of subshapes or sizes $v$ multiplies a given reference.

For the formal bound, extend $Y_i$ to all larger levels in (23). The product over sizes is then $q^{-s j_\rho}q^{E_\rho}D_\rho$. Define
$$
                   \mathcal B_*=(1-q^{m-3p}/(1-q))^{-10m}.
$$
As in S, (25), expansions of the scalar corrections in (20) are bounded in absolute series by $\mathcal B_*$, and their difference from one by $\mathcal B_*-1$. The infinite tail of $Q_G$ uses just one geometric factor by bounding subsets by lists. The other factors number at most $m+5p+1$. For an original error use its own $J'$ and keep the finite alphabets in (23) until extending them. After removing the monomial $q^{a+b-1+c+E_\rho-\kappa}$ the resulting bound per reference is
$$
 A_0 \Pi D_\rho\,\mathcal B_*
     \sum_{r\ge1} C^r(1+q)
           \Big(\sum_{d\ge rm}q^d\Big)
           \Big(\sum_{|j|\le32rp}q^j\Big) q^{-16r j_\rho}.                   \tag{24}
$$
The first possible degree is at least $r(m-48p)\ge ra/2$ for large $a$. This also proves formal convergence.

For a real radius $q_0=e^{-t}$ with $t=o(1)$ and $at\to\infty$, keep the alphabets finite. Relative to $F_\rho(q_0)$, (23) costs at most
$$
     q_0^{-s j_\rho}\prod_{i,\square\in\rho_i}
          \frac{1-q_0^{w+s}}{1-q_0^w}\le \exp((1+o(1))spt),
                 \qquad w=c+1-i-u_i+\mathrm{ct}(\square).
$$
Here $w\ge m-3p$ and $1-q_0^s\le st$. The values $\mathcal L(z^j)$ decrease with $j$, by pairing $U$ with $x/q$ and $V$ with $UV$. By (22) the ratio at $J'$ to that at $J$ is at most $\exp(O(r e^{-(m-3p)t}))$. Thus at the real point, before the common factor $1-q$, the sum of the absolute values of the assigned terms relative to the reference is at most
$$
             \sum_{r\ge1} C^r
                  \exp(-rmt+(48+o(1))rpt+o(r))=O(e^{-at/4}).                 \tag{25}
$$
This uses the values of the scalar corrections themselves, with absolute coefficients only on the extra factors and their shifts.

### 5.3. Taking coefficients

We give the precise use of the estimates for individual lists in S. Each main term and its assigned errors have a nonnegative coefficient eventually, uniformly over lists and widths. Put $T_0=a^{19/10}$. For $K\le T_0$ the result is
$$
                    (1+o(1)) A_0 [q^K]\, QD_\rho ,                            \tag{26}
$$
including exact zero. To see this, the error from replacing the corrections in (20) by one is bounded by $A_0(1+q)\Pi D_\rho(\mathcal B_*-1)$. Together with (24), after dropping the common $A_0\Pi D_\rho$, the majorants start at $a/2$ or later. Evaluated at $\xi=\exp(-a^{-19/20}/2)$ they are $O(\exp(-c_1 a^{1/20}))$. Indeed the factor $q^{m-3p}/(1-q)$ is exponentially small in $a^{1/20}$ there, even after a polynomial loss in $a$. The term at cost $r$ has a delay at least $ra/2$ and apart from $C^r$ loses only polynomial factors in $a,r$. For any monomial of $D_\rho$ let $l$ be the remaining index. Only $a/2\le l\le T_0$ can see any error. In this range, for large $a$, the [partition inequalities used in S, Section 3](../successive-orders/Proof.md#3-an-effective-comparison-beyond-the-first-correction) give
$$
       \mathsf p(l-j)\le3\xi^j\mathsf p(l)\ (j\ge0),\qquad
          [q^l]Q\ge\mathsf p(l)/(3\sqrt l),
                 \qquad \mathsf p(l)=[q^l]\Pi .
$$
Thus the majorants are negligible, proving (26).

For $K>T_0$, (3) gives $K\le B-2a-b+1+2p=o(a^2)$. The result is
$$
    (1+o(1))\,\frac{A_0 e^{tK}(1-e^{-t}) Z_{\rho,J}(e^{-t})}
                                  {\sqrt{2\pi}\,\sigma},
      \qquad K=-\partial_t\log Z_{\rho,J},\qquad
                         \sigma^2=\partial_t^2\log Z_{\rho,J}.                 \tag{27}
$$
Here the real logarithm is evaluated at $e^{-t}$. We specify the transfer from [S, Section 8](../successive-orders/Proof.md#8-large-indices) to check uniformity. The scalar function in (20) is precisely the new-width form there with degrees $m,n$, apart from allowing $m+1\le c\le n$ in its finite alphabet, count and scalar denominator. All correction indices are at least $m-3p$. For $u=1/t$ in the interval
$$
                  c_2 K/(p+\sqrt K)\le u\le C_2\sqrt K
$$
we have $u\gtrsim a^{9/10}$ and $u=o(a)$. The logarithm of the correction to $\Pi D_\rho$ on $|w-t|\le t/2$ at $q=e^{-w}$ is $O((u+p)e^{-(m-3p)t/2})=o(u)$ by summing the two geometric tails and the remaining $O(p+1)$ terms. Its derivatives through order three on a smaller disk are $o(u^{j+1})$ in order $j$. The variance, third derivative and circle estimates of S, Section 8.1 therefore apply without a change of constants other than absolute factors. In detail, the first derivative of the negative logarithm lies between $c_3u^2$ and $C_3(u+p)u$, and the variance between $c_3u^3$ and $C_3(u+p)u^2$. These give a unique solution in this interval with the constants chosen sufficiently far apart. The third derivative is $O((u+p)u^3)=o(\sigma^3)$.

For clarity, the normalized modulus of $\Pi$ is bounded by $\exp(-c_4 u\min(1,u^2\theta^2))$ on $q=e^{-t+i\theta}$, $|\theta|\le\pi$, by using the factors with indices between $u$ and $2u$. The corrections have relative modulus at most $\exp(o(u))$, improving to $\exp(o(u^3)\theta^2)$ on $|\theta|\le t/4$ by the imaginary linear term. For the main term, as in S, keep all hooks of length at most $20u\log a$ on $|\theta|\le t/(20\log a)$. The omitted variance is $o(u^3)$, and the kept factors together with $\Pi$ bound the normalized modulus by $C\exp(-c_5\sigma^2\theta^2)$ on this arc. Outside it the partition factors give exponential decay in $u/\log^2 a$. Taylor expansion and $|1-q|/(1-q_0)\le1+u|\theta|$ prove (27) for the main term.

For the assigned errors use the partition decay and correction estimates on the original lists, bounding the original hook moduli by their real values. Then (25) bounds the normalized absolute integral by $O(e^{-at/4}u^{-3/2})$ as in S, Section 8.2. Its ratio to the main integral is $O(e^{-at/4}\sqrt{1+p/u})=o(1)$. Absolute convergence at the chosen radius follows from (25) since the scalar corrections are retained in their analytic form, and the same geometric decay in the cost holds for smaller radii. This proves (27) for each assigned group.

Consequently a given width contributes a positive result precisely if its simplified coefficient is positive. In fact $K>T_0$ implies $[q^K] QD_\rho>0$, while (26) is exact on zeros. The simplified coefficients sum to the leading term in (7), so Section 3.2 proves (6) in (3). At its first index the correction terms vanish exactly, by (24) and the correction indices in (20). This proves all claims in (3).

## 6. Second rows at quadratic distance and beyond

If (2) with its support rule fails for all choices of constants, select a sequence of failures with $a\to\infty$, $p=o(a)$ and the largest label legal. The empty and column cases are zero by [binary column cancellation](../binary-asymptotics/Growing-tails.md#3-binary-extraction-for-the-remaining-range). By (3) we can pass to a subsequence with
$$
            \nu_1\ge2,\qquad K=B-b\ge c_* a^2 .                              \tag{28}
$$
The first index (5) is then strictly below $B-1$. We must show strict positivity. The analysis uses A with its estimates uniform even for unbounded $b/a$. We give the argument for the extra difference, since subtracting two positive asymptotic equivalents can lose the sign.

### 6.1. The four local amplitudes

We use double subscripts on the functions of [A, Section 2](../all-second-rows/Proof.md#2-binary-characters-and-the-small-arc) and recall their definitions here.
$$
 \begin{aligned}
 U_{a,b}(q)&=[s_\nu]\, E(X)E(X/q)h_b[h_a]\, (1,q,X),\\
 A_{a,b}&=U_{a,b}-U_{b,a},\qquad
            D(a,b)=[q^B]\,(1-q)A_{a,b}
                       \quad\text{for legal labels},\\
 H_{a,b}&=q^{-b}(1-A_{a,b-1}/A_{a,b}).
 \end{aligned}
$$
Write $N=a+b$, $r=e^{-t}$, $q=e^{-w}$, $M_0=\min(N,1/t)$ with $1/0=\infty$, and
$$
   0\le t\le C_*/\sqrt K,\qquad |w-t|\le c_0/M_0,\qquad
   u=q^a,\quad v=q^b,\quad \alpha=1-u,\quad\beta=1-v,\quad\gamma=1-uv .
$$
Ratios at $w=0$ are removable. Choose $C_*$ large and then $c_0$ small as in A. We use the disk uniformly at all four corners of the unit square of orders, shrinking it by a constant factor if necessary. The local estimates in A require $t=O(1/a)$, $p=o(a)$ and $b\ge a$ in the unswapped orientation. The diagonal difference is zero.

For the mixed amplitude use
$$
 \begin{aligned}
 R(q)&=H_{a,b}(q)-\frac{A_{a-1,b}(q)}{A_{a,b}(q)} H_{a-1,b}(q),\\
 q^{-b}(A_{a,b}-A_{a,b-1}-A_{a-1,b}+A_{a-1,b-1})&= A_{a,b} R(q).
 \end{aligned}                                                               \tag{29}
$$
We claim that
$$
              |R(q)|\lesssim a/M_0,\qquad R(r)\gtrsim a/M_0 .                 \tag{30}
$$
First, on the disk, the ratio $U_{a-1,b}/U_{a,b}$ is $\alpha/\gamma$ times $1+o(1)$, and decreasing $b$ instead gives $\beta/\gamma$ times $1+o(1)$. The second statement is [A, (9)](../all-second-rows/Proof.md#32-the-size-and-sign-of-the-step). For the first, vary $u$ to $u/q$ on radius a small constant times $|\alpha|$ in [A, Section 3.1](../all-second-rows/Proof.md#31-parameter-bounds-on-the-normalized-logarithms). The block and scalar bounds are symmetric in the two choices of variable there. The parameter displacement divided by the radius is $O(1/a)$. Thus the normalized log changes by $O(p^2/a^2)$ and the log of the geometric factor to power $p$ by $O(p/a)$. The remaining Gaussian ratio is $\alpha/\gamma$. Both assertions also apply after decreasing the other index once, with relative change $1+O(1/a)$ in the Gaussian ratios.

For the factors $F_{a,b}=A_{a,b}/U_{a,b}$ the local comparison [A, (4)–(5)](../all-second-rows/Proof.md#2-binary-characters-and-the-small-arc) gives, for $i,j\in\{0,1\}$,
$$
               \frac{F_{a-i,b-j}}{F_{a,b}}
                         =1+\frac{i-j}{g}+o(1).                              \tag{31}
$$
Here $i=j=0$ is exact. To see this, use
$$
         F_{a,b}=1-e^{-\Delta_{a,b}},\qquad
         \Delta_{a,b}=J\frac{(1-q)q^a(1-q^g)}{(1-q^a)(1-q^b)}
                                           (1+O(p/a))
$$
with the same positive $J=O(p^2)$ at all corners. When $g$ is bounded, $\Delta_{a,b}=O(p^2/a^2)=o(1)$ and the changed gap gives the displayed factor, including zero at a diagonal. When $g\to\infty$ the ratio of the gap factors tends uniformly to one since $\min(g,1/t)\to\infty$. Then the log differences have ratio tending to one. The same holds for $F$ by the exponential formula, using the positive real-part bound of A when the logs grow. These two subsequence arguments prove (31).

If $b\ge2a$, [A, (7)](../all-second-rows/Proof.md#3-varying-one-order) gives $H_{a,b},H_{a-1,b}=(\alpha/\gamma)(1+o(1))$ on this disk. Thus
$$
                 R(q)=(\alpha/\gamma)\left(1-\alpha/\gamma+o(1)\right).
$$
At $r$, $1-\alpha/\gamma=u\beta/\gamma\gtrsim1$ by $at=O(1)$. This proves (30) in this case. If $a<b<2a$, use the four ratios separately, writing $l=\alpha/\gamma$ and $k=\beta/\gamma$. Then
$$
          v R(q)=1-l(1+1/g)-k(1-1/g)+lk+o(1)
                      =(1-l)(1-k)+(k-l)/g+o(1).
$$
Here $|v|\gtrsim1$, and at $r$ both $1-l$ and $1-k$ are bounded below, while $k\ge l$. Since $M_0\asymp a$, (30) follows.

### 6.2. Off center

Put
$$
 x=(ab-p)/2-B,\qquad
 \mu=-\partial_t\log U_{a,b}(r),\qquad
 \sigma^2=\partial_t^2\log U_{a,b}(r),\quad S=\sigma(0)\asymp\sqrt a\,N .
$$
If $x>S/3$, all four labels are legal for large $a$. Choose $t>0$ with $\mu(t)=K$. As in [A, Section 5](../all-second-rows/Proof.md#5-extracting-the-increment-off-center), (28) gives a unique solution in the stated interval, $\sigma^2\asymp aM_0^2$ and $t\sigma\gtrsim1$. The proof uses only a positive constant times $S$ for the lower bound on $x$. The amplitude $R(q)/R(r)$ stays bounded on the disk and is $1+o(1)$ on bounded $\sigma\theta$ for $w=t-i\theta$, by (30) and Cauchy. The small-arc calculation of A thus applies to (29). On the remaining arc use [A, Lemma 3](../all-second-rows/Proof.md#4-keeping-the-small-step-on-the-rest-of-the-circle) twice, once for each successive difference with $q^{-b}$ already removed. Since $U_{a-1,b}(r)\lesssim U_{a,b}(r)$ and the scales $M_0$ are comparable, the integral is negligible by the same bound as in A. We obtain
$$
      M(a,b)=(1+o(1))\frac{r^{-K}(1-r)A_{a,b}(r) R(r)}
                                      {\sqrt{2\pi}\,\sigma}>0 .               \tag{32}
$$

### 6.3. Center and the first legal labels

Take $0\le x\le S/3$, $z=x+1/2$. Define
$$
        d_{ij}=(ib+ja-ij)/2,\qquad
        C=\frac{e^{-(z/S)^2/2}}{\sqrt{2\pi}\, S^3}.
$$
The single-character calculation in [A, Sections 6–7](../all-second-rows/Proof.md#6-at-the-moving-center) gives
$$
             D(a-i,b-j)=C A_{a-i,b-j}(1)(z-d_{ij})_+(1+o(1)).                \tag{33}
$$
Indeed for a legal label use the sine factor with argument $(z-d_{ij})\theta$ and the first limit in A, (17), at the appropriate corner. The scaled argument stays in a compact interval, so the Gaussian factor is bounded below and the relative estimate holds down to $z-d_{ij}=1/2$. The variance at each corner is asymptotic to $ab(N+1)/12$ by the Gaussian formula and $p=o(a)$. Also $d_{ij}/S=o(1)$, so the common $C$ is valid. A diagonal or illegal label gives exactly zero, since illegality forces $z-d_{ij}\le0$ by half-integrality.

If $b/a$ stays bounded, let $l=a/N$, $k=b/N$. Divide (33) by $C A_{a,b}(1)$. By (31) the mixed result is
$$
     z-l(1+1/g)(z-b/2)_+ -k(1-1/g)(z-a/2)_+
                       +lk(z-(N-1)/2)_+ +o(z).
$$
The two subtracted coefficients sum to $1+(l-k)/g\le1$. For $z\le N$ the first three terms leave at least $\min(z,a/2)\gtrsim z$. For $z\ge N$ the last term contributes at least $lkz/2\gtrsim z$. Thus the full expression is strictly positive.

If $b/a\to\infty$, we must keep the difference at the scale $a/N$. When $x<b/2$, the two terms with first order $a-1$ are absent, and strict positivity follows from A, (18) or Section 7. Otherwise $x\ge b/2$. By [A, (18)](../all-second-rows/Proof.md#6-at-the-moving-center), with its two positive terms and $H_{a,b}(1)\asymp a/N$,
$$
     I(a,b)\asymp C A_{a,b}(1)\big((a/N)z+a\big),\qquad
     I(a-1,b)\lesssim C A_{a-1,b}(1)\big((a/N)z+a\big).
$$
For the second estimate the new center distance is $x-b/2$. If the old label of this pair is illegal, (33) gives the same upper bound since then $z-b/2=O(a)$. Both pairs are in the central range of A by $x\le S/3$ and the variance comparison. But $A_{a-1,b}(1)/A_{a,b}(1)\sim a/N\to0$. Hence $I(a,b)>I(a-1,b)$ eventually.

Every sequence has a subsequence of one of the last two kinds. This proves strictness in (28) and finishes Theorem 1. $\square$

The restriction on $p$ still enters twice. In Section 5 the cost of making extra levels is paid by their distance from the leading term. In Section 6 one needs local control of the two character logarithms. Proposition 3 has no analogous restriction on $p$, but it controls only the paired terms of (12), whose signs alternate with $i-h$.
