# The first nonzero coefficient at a pair of equal arguments

Research draft of 27 December 2026, developed with OpenAI Codex. We work over $\mathbb C$. Independent review and formal verification of this argument and its project dependencies are pending.

## 1. A descent at every odd order above one

Let $a\ge4$, $d=a-1$, $m=a-2$, and $\dim V=d$. Write $V_j=\operatorname{Sym}^j V$. The adjacent ordinary Foulkes comparison at $\lambda\vdash a(a+1)$ with $\lambda_a=1$ and exactly $a$ rows uses the type $\mu=\lambda-(1^a)$ in the following spaces after [removal of one determinant](../exterior-transfer/Exterior.md#2-removing-a-determinant),
$$
       X=\bigwedge^a V_a,\qquad E=V_a\otimes\bigwedge^a V_d,
                        \qquad J=V\otimes\bigwedge^{a+1}V_d .
$$
Realize tensors as polynomials in covectors. With $v=(v_1,\ldots,v_a)$, an extra argument $u$ and $E_{pq}=p\cdot\partial_q$, put
$$
 \begin{aligned}
    DF&=\prod_{j=1}^a E_{u v_j} F(v),\\
    BF&=DF+\sum_{i=1}^a s_{u v_i}\prod_{j\ne i} E_{u v_j} F(v),\\
    jT&=\langle u,T(u,v)\rangle .
 \end{aligned}
$$
The swap $s_{u v_i}$ interchanges two arguments. Put $\pi:E\to E/jJ$ and $\mathcal L=\pi(D+\mathrm i B)$, with $\mathrm i^2=-1$. The [two-equation criterion](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction) gives
$$
              \mathcal L F=0\quad\Longleftrightarrow\quad
                         DF=jT\text{ for some }T,\qquad BF=0 .       \tag{1}
$$
The source and target multiplicities are $[X]_\mu$ and $[E/jJ]_\mu$. In particular a rank bound on $\mathcal L$ gives an ordinary multiplicity bound. We use both equations in (1).

For $F\ne0$ write its expansion at a pair in the form
$$
    F(x+t z/2,x-t z/2,Z)=t^r f(x,z;Z)+O(t^{r+2}),\qquad
                         Z=(z_1,\ldots,z_m).                         \tag{2}
$$
Alternation makes $r$ odd and the same at every pair. The leading coefficient has degrees $2a-r,r$ in $x,z$ and $a$ in each remaining slot. We call $r$ the order of $F$. Let
$$
            \delta_{z,Z}=\det(\partial_z,\partial_{z_1},\ldots,
                                                \partial_{z_m}).
$$
Use the same basis for all determinants. In invariant statements the corresponding determinant characters are understood.

**Theorem 1.** If $\mathcal L F=0$ and $r\ge3$ then
$$
                           \boxed{\ \delta_{z,Z}^{\,r} f=0.\ }         \tag{3}
$$
This holds without a condition on the penultimate row. At $r=1$ the [earlier first derivative result](../diagonal-descent/Descent.md#1-the-part-of-the-derivative-detected-by-a-smaller-comparison) gives the analogous conclusion for $\lambda_{a-1}\ge4$. The two choices of sign for the first derivative have the same kernel.

For example, at type $\mu$ the test in (3) rules out the portion of the leading coefficient having $d$ rows of length at least $r$ in the slots $z,Z$. Indeed the adjoint of $\delta_{z,Z}^r$ is multiplication by the $r$th power of a square determinant. By matrix Cauchy this reaches precisely the indicated components. The detector takes values, with $c=a-r$, in
$$
          (\det V)^r\otimes V_{2a-r}\otimes \operatorname{Sym}^{m} V_c .
                                                                         \tag{4}
$$
Since the type in (4) must have first row at least $2a$, this consequence by itself cannot settle the short first rows. Section 2 gives equations before the projection to (4), including on those types.

**Rank consequence.** Filter $X$ by the subspaces $X_{\ge r}$ of order at least $r$, including zero. The map $J_r$ on $X_{\ge r}$ takes the coefficient of $t^r$ in (2) and applies $\delta_{z,Z}^r$. Then
$$
            \operatorname{rank}(\mathcal L[\mu])\ \ge\
                          \sum_{3\le r<a,\ r\ {\rm odd}}
                                    \operatorname{rank}(J_r[\mu]).    \tag{5}
$$
One may add the $r=1$ rank under the preceding hypothesis. To see this choose at each order vectors with independent images under $J_r$ on the multiplicity space. In a linear dependence of their images under $\mathcal L$, the smallest order with a nonzero coefficient would violate (3) or its order-one counterpart.

In Section 5 the test gives rank at least $(a-1)/2$ on a single multiplicity space at each odd $a\ge5$. Starting at $a=7$ we exhibit a growing subspace where both the first derivative and the test at two equal arguments give zero, but $\mathcal L$ is injective. The ordinary inequality for that particular family was already obtained by the [one-short-row comparison](../one-deficit/Comparison.md). The unrestricted conjecture remains open in this work.

## 2. The equations before taking determinants

Use $Y=(y_0,\ldots,y_m)$ and let $\widehat i$ denote deleting $y_i$ in this list. Set $s=r-1$ and
$$
 \begin{aligned}
    f_i &=(-1)^i f(x,z;Y_{\widehat i}), &
    D_i&=\prod_{j\ne i}E_{y_i y_j}, &
    W_i&=D_i E_{y_i z} f_i,\\
    \alpha&=\frac{a-r+2}{2(a-r+1)}=\frac{c+2}{2(c+1)} .
 \end{aligned}
$$
The $W_i$ have degree $s$ in $z$ and $d$ at every site of $Y$.

We have $r\le a$ by the two-slot decomposition into types $(2a-k,k)$, $0\le k\le a$. Each summand has order exactly $k$ on its nonzero elements, since the filtration is equivariant and the highest vector is a $k$th power of a bracket times first letters. Equality $r=a$ would make $F$ transform by the $a$th determinant power on every pair. The resulting invariance under all shears and the individual degrees would give the determinant to power $a$ on $a$ arguments, impossible in $a-1$ letters. Hence $c\ge1$.

**Lemma 2.** If (1) holds and $r\ge3$, there is a $V$-valued polynomial $P$ of degree $r-2$ in $z$ such that
$$
              \langle y_i,P\rangle=-E_{y_i z} W_i,\qquad
                       \sum_i W_i=-\alpha\langle z,P\rangle .        \tag{6}
$$

**Proof.** Put $X_\pm=x\pm t z/2$. First consider $G=DF$ with two old slots equal to $X_+,X_-$ and receiver $y_i$. The two derivatives there combine to give
$$
             \tfrac14(y_i\cdot\partial_x)^2
                         -(y_i\cdot\partial_{\rm diff})^2,
$$
where the difference variable takes value $t z$. Their term of order $r-2$ comes from the second summand. Moving $y_i$ in the alternating $T$ from its place in $Y$ to the front gives sign $(-1)^i$. Consequently
$$
    \langle y_i,T(X_+,X_-,Y)\rangle
               =-t^{r-2}E_{y_i z}W_i+O(t^r).
$$
The $d$ entries of $Y$ generically span $V^*$. Thus $T(X_+,X_-,Y)=t^{r-2}P+O(t^r)$ as a polynomial identity, which gives the first equation.

Now take the receiver to be $X_+$ and the old slots to be $X_-,Y$. Let $Q$ be the swapped term of $BF$ interchanging the receiver and $X_-$. In independent variables $u,v_1$ we have $G=A Q$ with $A=E_{u v_1}s_{u v_1}$. On the pair of degrees $(a,d)$ and second row $k$ the scalar of $A$ is $(-1)^k(a-k)$, by applying it to a highest vector. This also verifies invertibility. Among the other swapped terms, the one interchanging the receiver and $y_i$ has initial expansion
$$
                          t^{r-1} W_i+O(t^r).
$$
Indeed the old arguments of $F$ now contain $X_-,X_+$ in that order after moving the latter past $i$ slots. The one differentiation at $X_-$ in direction $y_i$ gives a positive derivative of $f$ since $r-1$ is even. The other derivatives give $D_i$.

It follows from $BF=0$ that $(I+A^{-1})G$ has order at least $s$. The only possible zero of $I+A^{-1}$ is on the summand of index $d$, and $s\le d$. The order filtration for $(a,d)$ is again given by the second row. Thus $G$ has order at least $s$. In $G=\langle X_+,T(X_+,X_-,Y)\rangle$ the coefficient at order $r-2$ vanishes and the coefficient at order $s$ is $\langle z,P\rangle/2$. On this coefficient $I+A^{-1}$ acts by $1+1/(a-s)$. Adding the swapped terms gives the second equation in (6). $\square$

## 3. Retaining the choice of tangent direction

Put $z=\sum_{i=0}^m h_i y_i$ with scalar indeterminates $h_i$. Use brackets to indicate substitution. From (6) we get
$$
   \sum_i (1-\alpha h_i\partial_{h_i})[W_i]=0 .                       \tag{7}
$$
Indeed $h_i\partial_{h_i}[W_i]=h_i[E_{y_i z}W_i]$. This uses every direction expressible in the frame, and leaves the parameters independent.

Let $\delta$ be the derivative determinant on $Y$ in order, and $\delta_i$ the determinant replacing its $i$th column by $\partial_z$. Write $H=\delta_{z,Z}^r f$ and $H_{\widehat i}=H(x;Y_{\widehat i})$. By oddness of $r$, $\delta_i^r f_i=H_{\widehat i}$. This $H$ is symmetric in the $m$ remaining arguments since $f$ was alternating there. Its degree is $c$ at each. Use $D_{i,L}=\prod_{j\in L}E_{y_i y_j}$ when $i\notin L$.

**Lemma 3.** For $h_I=\prod_{j\in I}h_j$ and indices taken from $\{0,\ldots,m\}$,
$$
 \delta^r[W_i]=
       r!\sum_{\substack{I\subseteq\widehat i\\ |I|\le s}}
       \frac{(-1)^{|I|}h_i^{s-|I|}h_I}{(s-|I|)!}
                          D_{i,\widehat i\setminus I} H_{\widehat i}.             \tag{8}
$$

**Proof.** Differentiating after substitution is equivalent to first applying
$$
                         L=\delta+\sum_j h_j\delta_j
$$
and then substituting. Indeed each column acquires an additional $h_j\partial_z$, and any two replacements give equal derivative columns. The rule iterates. We have
$$
 [L,E_{y_i z}]=\delta_i,\qquad
 [L,E_{y_i y_j}]=-h_j\delta_i\quad (j\ne i),\qquad
                 L^k f_i=h_i^k\delta_i^k f_i.                         \tag{9}
$$
In the second commutator only the term with the replacement at $j$ survives. Its new column at $i$ is $\partial_{y_j}$, giving a transposition with the column at $j$ to put the determinant in the order of $\delta_i$. The last formula holds since $f_i$ has no $y_i$. Also $\delta_i$ commutes with all displayed transfers.

Move the $r$ copies of $L$ past the transfers in $W_i$. Each transfer can be hit at most once by a commutator. All terms acquire $r$ copies of $\delta_i$, including those from the last formula of (9). This consumes the entire $z$-degree of $f_i$, so the transfer $E_{y_i z}$ must be hit. If also the transfers from $I$ are hit, the assignments of these hits contribute $r!/(s-|I|)!$. The remaining copies of $L$ give $h_i^{s-|I|}$, proving (8). $\square$

## 4. Two coefficients force vanishing

The determinant operator $\delta^r$ commutes with the operators in (7). First take a monomial having exponent two at $i$ and exponent one at $s-2$ other positions. Only $W_i$ can contribute by (8). The factor $1-2\alpha$ is nonzero. Since $m-(s-2)=c+1$, this gives
$$
          D_{i,L}H_{\widehat i}=0
               \qquad(i\notin L,\quad |L|=c+1).                     \tag{10}
$$
Thus $H$ vanishes when any $c+1$ of its symmetric inputs have a common linear factor, by polarization. All other inputs and $x$ can be kept as coefficients. For odd $c\ge3$ this proves $H=0$ by [Four slots, Theorem 2](../four-slot-transfer/Four.md#1-statements), which excludes degree $c+1$ equations for forms of degree $c$ with a linear factor. For $c=1$ use polarization of a symmetric bilinear form on the diagonal.

Suppose $c$ is even. Partition the indices into $R,L$ of sizes $s,c$ respectively. The coefficient of $h_R$ in (7) after applying $\delta^r$ gives
$$
        (1-\alpha)\sum_{i\in R}D_{i,L}H_{\widehat i}
              =\sum_{j\in L}D_{j,L\setminus\{j\}}H_{\widehat j}.      \tag{11}
$$
Indeed $s$ is even. The coefficient in (8) divided by $r!$ is negative for $i\in R$, positive for $j\in L$.

Choose $i\in R$ and put $K=D_{i,L}H_{\widehat i}$. This assignment is injective on $H$ because the receiving degree starts at zero and before each step is strictly below the donor degree $c$. For the Fischer metric the difference of the squared norms under opposite transfers is the donor degree minus the receiving degree times the squared norm of the input.

For every other $k\in R$, (10) gives $E_{y_i y_k} K=0$. Both degrees are $c$, so the opposite transfer also kills $K$. Hence it transforms by the $c$th power of the determinant under changes in this pair and is fixed by its swap. It follows by symmetry of $H$ that every summand on the left of (11) equals $K$.

For $j\in L$ set $A_j=E_{y_i y_j}s_{y_i y_j}$ on degrees $(c,c-1)$. Undoing the last transfer from $j$ and swapping shows that the corresponding term on the right is $A_j^{-1}K$. Thus
$$
                 (1-\alpha)s K=\sum_{j\in L} A_j^{-1} K .            \tag{12}
$$
There exists $k\in R\setminus\{i\}$ since $s\ge2$. By the [compressed inverse sign](../four-slot-transfer/Four.md#8-the-sign-of-a-compressed-inverse) on the triple $y_i,y_k,y_j$, each $\langle K,A_j^{-1}K\rangle$ is nonpositive. The coefficient on the left is strictly positive. Therefore $K=0$ and $H=0$. This proves Theorem 1.

Only the two indicated monomial patterns of (8) were used. The repeated index supplies a kernel condition and the distinct indices supply the sign needed at even degree.

## 5. A growing subspace at one weight

Take odd $a\ge5$ and
$$
         \mu=(2a,a^{a-2}),\qquad
         \lambda=(2a+1,(a+1)^{a-2},1).
$$
The [first derivative examples](../diagonal-descent/Descent.md#6-what-is-left-at-the-same-weight) used signed cofactors and a power sum or a product. Use columns $v_1,\ldots,v_a$ in dimension $d$, first letter $\ell$, and put
$$
 p_i=(-1)^{i-1}\det(v_1,\ldots,\widehat v_i,\ldots,v_a),\qquad
                   q_i=\ell(v_i)p_i,\qquad \sum_i q_i=0 .
$$
For $1\le k\le (a-1)/2$ put $r=a-2k$ and form the polynomial
$$
        F_k=\sum_{i<j}q_i^k q_j^k
                     \sum_{\substack{S\subseteq [a]\setminus\{i,j\}\\|S|=r}}
                                \prod_{l\in S}q_l .                 \tag{13}
$$
For $k=1$ this is $\binom a2\prod_i q_i$. Each $q_i$ has degree one per slot. Permutations act by the common sign and permutation of the list, so $F_k$ is alternating. Every $F_k$ is highest of weight $\mu$ if nonzero.

**Proposition 4.** These $(a-1)/2$ vectors have independent images under $\mathcal L$. For $3\le k\le(a-3)/2$ they are killed both by the first derivative at a pair and by the collision test $(DF)|_{u=v_1}$. After one more linear combination, the latter two tests together miss exactly $(a-5)/2$ independent directions in this span for odd $a\ge7$. The full map detects all of them.

**Proof.** At a pair as in (2) all $q_j$ except the two on the colliding slots vanish to order at least one. Consequently $F_k$ has order at least $r$. To calculate its coefficient take $x$ to be the first coordinate covector, write the difference direction as $z=(z_0,y)$, and write $Z_j=(b_j,w_j)$. Set
$$
          D_0=\det(w_1,\ldots,w_m),\qquad
           D_j=\det(w_1,\ldots,w_{j-1},y,w_{j+1},\ldots,w_m).
$$
The first two $q$'s have constant coefficients $D_0,-D_0$. Each remaining $q$ has first coefficient $b_j D_j$ up to a common sign, by expanding in the first two columns and moving $y$ to position $j$. For $k>1$ both powers $k$ must occur at the colliding pair to reach order $r$, and $k=1$ only changes the overall multiplicity. Thus up to a nonzero constant the coefficient is
$$
                D_0^{2k}\sum_{|S|=r}\prod_{j\in S} b_jD_j .          \tag{14}
$$
Apply $\delta_{z,Z}^r$ and pair with $D_0^{2k}$ in the Fischer product. By adjunction we are pairing (14) with
$$
                   \left(z_0 D_0-\sum_j b_jD_j\right)^r D_0^{2k}.
$$
The term of degree zero in $z_0$ and squarefree in the $b_j$ is exactly $(-1)^r r!$ times (14). All remaining terms are orthogonal to it. Expression (14) is nonzero, for instance at the identity frame for the $w_j$ and generic $y,b$. Hence $F_k$ has exact order $r$ and $J_r F_k\ne0$. For $r=1$ the label satisfies $\lambda_{a-1}\ge4$ as required in (5). The independence follows by taking the smallest order in any proposed relation.

To check the collision, hold $v_1$ fixed and replace $v_i$ by $v_i+t_i v_1$ for $i>1$. Then $p_i$ is fixed for $i>1$, and $q_i$ is affine in $t_i$ with no other parameters. Also $q_1=-\sum_{i>1}q_i$ throughout. Up to the nonzero Euler factor $a$ the collision takes one derivative in each $t_i$. For $k\ge3$, every monomial of (13), even after eliminating $q_1$, has at least one exponent at least three among $q_2,\ldots,q_a$. Since the total degree is $a$, it cannot involve all $a-1$ of them. The mixed derivative is therefore zero. Finally $r\ge3$ in the stated subfamily, so its first derivative at coincidence also vanishes.

For the remaining combination write $L=\sum_{i>1}q_i$ and use $\partial=\prod_{i>1}\partial_{q_i}$ after eliminating $q_1$. The common factor from the $t_i$ derivatives is $\ell(v_1)^{a-1}\prod_{i>1}p_i$. Directly,
$$
           \partial F_1=-2\binom a2 L,\qquad
           \partial F_2= 4\binom{a-2}2 L .
$$
For the second formula a surviving term must have $q_1$ squared. Beside the other squared variable and the $a-4$ single variables there are two missing labels. In $L^2$ we must take their product with coefficient two. Differentiating the other square gives the other factor two. There are $\binom{a-2}2$ choices of the missing labels per retained square. Thus
$$
               F'_2=\binom a2 F_2+2\binom{a-2}2 F_1
$$
is killed by the collision and for $a\ge7$ its order $a-4$ is at least three. The collision on $F_1$ is nonzero on a generic frame. The first derivative on our span is supported exactly at $k=(a-1)/2$, where it is nonzero by (14). The two tests therefore have joint rank two for $a\ge7$. This proves the dimension assertion. $\square$

The result is a rank bound for the specified map. The dimensions of the complete multiplicity spaces are not determined here. One remaining problem is to use (6) or (7) before taking a determinant of order $r$, which discards the types with $\mu_1<2a$.
