# A linear area bound for ordinary Foulkes multiplicities

Research draft of 21 December 2026. The argument and the earlier results it uses await independent mathematical review. The unrestricted conjecture remains open in this work.

We count all the boxes below the first two rows. We propose the ordinary comparison when this number is at most a small absolute constant times the smaller degree. The height, the width and the gap can all grow. The new argument interpolates the two characters while keeping their column coefficients fixed. This lets us remove two alternating factors without estimating the two multiplicities separately.

## 1. Results

Let $b\ge a$ be positive integers. For a partition $\lambda=(ab-B-p,B,\nu)$ of $ab$ put
$$
 p=|\nu|,\qquad d=b-a,\qquad
 c_\lambda=[s_\lambda]\big(h_b[h_a]-h_a[h_b]\big).
$$
Missing parts are zero and logarithms are natural. We work in characteristic zero.

**Theorem 1.** There are absolute constants $\epsilon>0$ and $a_0$ such that
$$
        \boxed{\quad b\ge a\ge a_0,\quad p\le\epsilon a
                         \quad\Longrightarrow\quad c_\lambda\ge0 .\quad}         \tag{1}
$$
The diagonal and the cases $\nu_1\le1$ give equality. For $a<b\le a^2$ and $\nu_1\ge2$ in (1), the following rule determines strictness.

Use the alphabet $X$ and write $H=\sum_{i\ge0}h_i(X)$, $H_+=H-1$, $H_2=H_+-h_1(X)$. For each $m\ge1$ and list $\rho=(\rho_i)_{i\ge1}$ of partitions take
$$
 \begin{aligned}
 M_{\rho,m}&=[s_\nu]h_m[H_2]\prod_{i\ge1}s_{\rho_i}[h_i(X)],\\
 E_\rho&=|\rho_1|+\sum_i n(\rho_i),\qquad n(\alpha)=\sum_j(j-1)\alpha_j,\\
 B_0&=a+1+\min_{M_{\rho,m}>0}(E_\rho-m).
 \end{aligned}                                                                 \tag{2}
$$
Only $\sum_i i|\rho_i|+2m\le p$ occurs. There is a positive multiplicity by taking one $h_2$ and using the remaining singleton shape after removing a horizontal two-strip. Then
$$
             c_\lambda>0\quad\Longleftrightarrow\quad B\ge B_0,                 \tag{3}
$$
except for equality at $\nu=(2)$, $d=1$, $B=B_0+1$. At $B=B_0$ the difference is the sum of the multiplicities at the minimum.

**Theorem 2.** Along every sequence with $a\to\infty$, $b>a$, $p\le a/64$ and $B=o(a^2)$ the comparison and the rule (2)–(3) hold eventually, with the same exception and no upper bound on $b$. Section 8 gives a relative asymptotic formula valid also at exact zeros.

For example let $a=64t$, $b=a+1$ and $\nu=(4^{t/4})$ with $4\mid t$. For every $B=o(a^2)$ the second theorem applies eventually. Here $B_0=a+1-t/2$. Indeed in general if all parts of $\nu$ are even, $h_{p/2}[h_2]$ contains $s_\nu$ once by the symmetric square identity. This is the only possible contribution with $E_\rho-m=-p/2$. In particular the first difference is one.

The [partition estimate](../binary-asymptotics/Partition-shift.md) and [logarithmic comparison](../binary-asymptotics/Connected.md) previously gave (1) with $a/\log a$ in place of $a$. The latter draft already handles $p$ small compared with $\min(a,\sqrt B)$. The first draft treats $B\le (a/(200\log a))^2$ at linear area. Our argument covers the intervening range, even when $a/\sqrt B$ tends to infinity arbitrarily slowly. For instance take $t$ divisible by four, $a=64t\lceil\log\log t\rceil$, $b=a+1$, $\nu=(4^{t/4})$ and $B=t^2$. In this example $p=o(a)$, $p=\sqrt B$ and $p\log a/a\to\infty$.

Neither $\epsilon$ nor $a_0$ in (1) is made numerical. The factor $1/64$ in Theorem 2 is explicit but the onset depends on the approach of $B/a^2$ to zero. Sections 9–10 give finite bounds with no unknown onset. In particular, for $A_0=a-3p-1\ge256$ and $p\le a/4$, Theorem 3 proves the comparison and the same strictness rule through $B_0+\lfloor A_0^2/(25\log^2 A_0)\rfloor$ at every positive gap for noncolumn tails. These statements concern multiplicities and make no assertion about the kernel of a particular map.

## 2. Interpolation with fixed columns

We prove Theorem 2 first. Work through transverse degree $p$ in $X$, assume $p\ge2$ and let $q$ record the second row. Set
$$
 \begin{gathered}
 Y=X/q,\quad E(X)=H(X)^{-1},\quad \mathcal S[F]=\sum_{j\ge0}h_j[F],
 \quad U=q^a,\quad V=q^b,\quad W=UV,\\
 x=(1-s)V+sU,\quad 0\le s\le1,\qquad
 G=\prod_{i=1}^a\frac{1-q^{b+i}}{1-q^i},\qquad
 (u)_j^-=\prod_{i=0}^{j-1}(1-uq^{-i}).
 \end{gathered}
$$
Treat $x$ as one letter in plethysms and substitute its value afterwards. In particular its $k$th power sum is $x^k$. Define
$$
 \begin{aligned}
 P(z)&=\mathcal S\left[z\frac{H_+(X)-x q H_+(Y)}{1-q}\right],
 &A(z)&=P(z)/H(zX),\\
 L(z^j)&=L_j=\frac{(U)_j^-(V)_j^-}{(W)_j^-(x)_j^-},
 &\mathcal E(z)&=\mathcal S[z q^{-1}H_2(X)].
 \end{aligned}                                                                 \tag{4}
$$
The linear functional $L$ acts only on $z$. Here $H(zX)$ scales each box by $z$, while $z$ in $\mathcal S$ counts entire generators. All formulas can first be read at small positive $q$.

At $x=U$, $G L_j$ is the Gaussian polynomial for a rectangle of sides $a,b-j$. Indeed the nonempty transverse part of $h_a(1,q,X)$ is $(H_+(X)-UqH_+(Y))/(1-q)$ and $b-j$ pure binary factors remain. At $x=V$ the sides are $b,a-j$. Thus $(1-q)GE(X)E(Y)$ times the endpoint difference of $L[P]$ gives $c_\lambda$ upon extracting $q^B s_\nu$. The three exterior factors are exactly the cross terms of the Weyl denominator with first letter 1 and second letter $q$. See also [binary extraction](../binary-asymptotics/Growing-tails.md#3-binary-extraction-for-the-remaining-range).

Write $Y^k$ for the alphabet of $k$th powers. Logarithmic differentiation in $x$ gives
$$
 \begin{aligned}
 c_\lambda&=[q^B s_\nu]q^{a+1}(1-q^d)G
                \int_0^1 E(X)E(Y)L[P(z)C(z)]\,ds,\\
 C(z)&=\sum_{k\ge1} f_k x^{k-1}
       \left(S_k(z)-1-z^k H_+(Y^k)\right),\qquad
 f_k=\frac{q^{k-1}(1-q)}{1-q^k},\\
 S_k(z)&=\frac{P(z/q^k)}{P(z)}
     =\prod_{i=1}^k
       \mathcal S[zq^{-i}H_+(X)]\,\mathcal S[-zxq^{1-i}H_+(Y)] .
 \end{aligned}                                                                 \tag{5}
$$
The minus in the last alphabet denotes a virtual negative. Indeed the derivative of $\log L_j$ is $\sum_{k\ge1}x^{k-1}q^k(q^{-kj}-1)/(1-q^k)$. Differentiating $P$ gives the last term in the parentheses. The ratio is obtained by canceling $k$ consecutive levels.

Let $\pi$ extract the column components, retaining $e_j=s_{(1^j)}$ in degree $j$, including the constant. Reading $e_j$ as $v^j$ gives a ring homomorphism by Pieri. At this specialization
$$
               P(z)\longmapsto
      \sum_{j\ge0}(vz)^j q^{\binom j2}\frac{(x)_j^-}{\prod_{i=1}^j(1-q^i)} .
$$
For $x=q^c$ with $c\ge p$ this is the finite elementary specialization of the singleton alphabet. Generators of larger size cannot contribute to a column. Polynomial continuation gives the formula in $x$. The denominator $(x)_j^-$ of $L_j$ cancels it exactly. In fact the derivative vanishes for each $z^j$ before summation. Since $P$ is a unit and $L_j\ne0$, (5) gives
$$
                               \pi C(z)=0                                       \tag{6}
$$
identically in $x,z$. This is the reason for the choice of $L$.

## 3. Removing the exterior factors

We show how to keep the cancellation (6) when removing $E(X)$ and $E(Y)$. Put
$$
 \begin{gathered}
 R_k(z)=S_k(z)/H(zY),\qquad T_k(z)=S_k(z)/H(z q^{-k}X),\qquad
 J_k=H(Y^k)/H(Y),\\
 \Delta_Z(z)=\frac{H(zZ)-H(Z)}{z-1}=\sum_{j\ge1}[j]_z h_j(Z),
                \qquad [j]_z=1+\cdots+z^{j-1}.
 \end{gathered}
$$
In $R_k,T_k$ just omit the singleton factor of the first or last positive level in (5). Define
$$
 \begin{aligned}
 D(z)&=\sum_{k\ge1} f_k x^{k-1}(R_k(z)-J_k),\\
 N(z)&=\sum_{k\ge1} f_k x^{k-1}
      \big(\Delta_Y(z) J_k-[k]_z H_+(Y^k)\big),\\
 D_0(z)&=D(z)-\pi D(z),\qquad
 N_0(z)=N(z)+H(zY)\frac{\pi D(z)}{z-1}.
 \end{aligned}                                                                 \tag{7}
$$
Then
$$
        C(z)=H(zY)D_0(z)+(z-1)N_0(z),\qquad
                      \pi D_0=\pi N_0=0 .                                       \tag{8}
$$
Indeed before correction this is the identity with $D,N$. At $z=1$ equation (6) gives $\pi D(1)=0$, so the division in (7) is polynomial in each transverse degree and each power of $x$. Equation (6) again proves the second cancellation. At $x=0$ we have $D_0(z)=\mathcal E(z)-1$.

Define $\gamma_h$ by
$$
       1-\frac{(1-Uw)(1-Vw)}{(1-Ww)(1-xw)}
                                  =\sum_{h\ge1}\gamma_h w^h .
$$
Evaluation at $w=q^{-j}$ gives for any polynomial $F$
$$
             L[(1-z)F(z)]=\sum_{h\ge1}\gamma_h L[F(z/q^h)].                    \tag{9}
$$
Each $\gamma_h$ is a sum of at most $4(h+1)$ signed monomials divisible by $q^{ah}$ after substitution, with the sum of absolute coefficients at most $4(h+1)$. This follows by expanding the two inverse factors and using $W=q^{a+b}$ and $x=(1-s)V+sU$.

For an auxiliary factor $F(z)$ write
$$
   \mathcal Y(F)=E(Y)L[P(z)H(zY)F(z)],\qquad
   \mathcal X(F)=E(X)L[P(z)F(z)] .
$$
All shifted arguments on the next lines are $v_h=z/q^h$. Equations (8)–(9) give
$$
 \begin{aligned}
 E(Y)L[PC]&=\mathcal Y(D_0)-
          \sum_{h\ge1}\gamma_h\mathcal Y\big(R_h(z)N_0(v_h)\big),\\
 \mathcal Y(F)&=L[P F]-
          \sum_{h\ge1}\gamma_h\mathcal Y\big(R_h(z)\Delta_Y(v_h)F(v_h)\big),\\
 \mathcal X(F)&=L[A F]-
          \sum_{h\ge1}\gamma_h\mathcal X\big(T_h(z)\Delta_X(v_h)F(v_h)\big).
 \end{aligned}                                                                 \tag{10}
$$
For the second line expand $H(zY)=H(Y)+(z-1)\Delta_Y(z)$. For the third write $P=A H(zX)$ and use $A(v_h)=P(z)T_h(z)$. Each repetition in the last two lines raises the minimum transverse degree. Hence we finish the second line, multiply by $E(X)$ and finish the third. Convergence of the shift sums at the radii used below follows also from the bounds in Sections 4–5.

The term with no shift and the constant coefficient of $D_0$ in $x$ is
$$
                             L[A(z)(\mathcal E(z)-1)].                          \tag{11}
$$
Here $A$ and $L$ retain their full dependence on $x$. Losing this dependence would cost a factor growing exponentially in the number of generators in some of our ranges.

## 4. The terms used for comparison

Use $u_1=1$, $u_i=0$ for $i\ge2$, and write
$$
 Z_i=\frac{q^{u_i}-xq^{1-i}}{1-q},\qquad
 F_\rho=\prod_i s_{\rho_i}[Z_i],\qquad j_\rho=\sum_i|\rho_i|.
$$
The Cauchy identity applied to $A$ gives the factors $s_{\rho_i}[h_i(X)]$ from (2) with scalar $z^{j_\rho}F_\rho$. The [principal specialization formula](https://www.symmetricfunctions.com/schur.htm) gives
$$
 F_\rho=q^{E_\rho}D_\rho\,Q_\rho,\qquad
 D_\rho=\prod_{i,\square\in\rho_i}(1-q^{h(\square)})^{-1},\qquad
 Q_\rho=\prod_{i,\square\in\rho_i}(1-xq^{1-i-u_i+c(\square)}).                  \tag{12}
$$
Here $h,c$ denote hook length and content (column minus row). Specialize first at $x=q^c$ for arbitrarily large integers $c$ and continue polynomially. In particular every factor in $F_\rho$ is positive for real $0<q<1$ in our range. Write
$$
 \begin{gathered}
 \Pi=\prod_{i\ge1}(1-q^i)^{-1},\qquad
 G=\Pi\,Q_G,\qquad Q_G=\prod_{i>a}(1-q^i)\prod_{i=1}^a(1-q^{b+i}),\\
 K=B-a-1+m-E_\rho,\qquad J=j_\rho+m,\qquad
 Z_{\rho,m}=\Pi D_\rho\,Q_G Q_\rho L_J .
 \end{gathered}
$$
The contribution of (11) with indices $(\rho,m)$ before integration in $s$ is
$$
                    M_{\rho,m}[q^K]\,(1-q^d) Z_{\rho,m}.                         \tag{13}
$$
Only the terms $m=1$ will be needed to bound the errors. The following accounting describes how each error can be assigned to such a term. It is important that no power of $p$ is lost per shift.

**Counting the additional factors.** Expand (10), leaving the final $L$ and $A$ untouched. In (7) use $x$ as an indeterminate until after the column correction. Give an error the integer
$$
          r=k-1+\sum h+\sum l\ \ge1,                                           \tag{14}
$$
where $k$ comes from (7), $h$ runs over every shift in (10), and $l$ runs over the exterior degrees of the virtual negative levels in $R,T$, including those of $R_k$ in (7). When using the correction, perform the division by $z-1$ at fixed $x$ degree using $(z^j-1)/(z-1)=[j]_z$ on each monomial. All monomials being combined at this step have the same $k-1+\sum l$.

The following bounds concern absolute Schur coefficients. Domination holds on each multiplicity space. Factors with signed traces can therefore be replaced by their bounds before taking a tensor product. We keep track of the powers of $q,z$ separately.

* Apart from $A,L$ and the common outside factors in (5), each term has one scalar $f_k$. The powers of $x$ and the $\gamma_h$ supply a polynomial supported in degrees at least $ra$ with absolute coefficient sum at most $C^r$. There are at most $C^r$ choices of the shift and exterior indices of cost $r$, with $C$ an absolute constant which can increase. Indeed the shifts form compositions with a cut between the two recursions, and the number of virtual levels is at most $k+\sum h\le r+1$. Weak compositions of the exterior degrees among them have the same exponential bound.
* In a positive level the singleton part gives one copy of $H$ and the other generators give one copy of $\mathcal S[H_2]$. We refer to the latter as a level of generators of sizes at least two. Each occurrence of a generator in such a level counts one in the exponent of $z$. An exterior degree $l$ on a virtual level is bounded by $H_+^l$ by inclusion in a tensor power. Likewise $H_+(Y^k)$ in absolute Schur coefficients is bounded, after ignoring the $q$ shifts, by $H^k$. Indeed the Adams operation is the trace of a $k$-cycle on a tensor power.
* The quotient $J_k$ is bounded by $H^{k-1}$. Realize $H(Y)^k$ on polynomials in $k$ vector variables. The trace of the cyclic permutation is $H(Y^k)$. Splitting off the mean of the variables divides its trace by $H(Y)$ and leaves the trace on polynomials on $k-1$ copies of the vector space. Its absolute value on each multiplicity space is bounded by dimension. This step avoids an unsigned exterior series of unbounded length.
* Ignoring powers of $z$, the sum of the coefficients of $\Delta_Z$ costs at most $H^2$ because $j h_j\le\sum_{i=0}^j h_i h_{j-i}$ by Pieri, with $q$ shifts removed. The factor $[k]_z$ costs at most $k$. A column in $R_k$ can only come from the $k-1$ surviving singleton levels and at most $\sum l$ single rows from the negative levels. Each such row has at most one box on a column. The level $\mathcal S[H_2]$ must be constant there. Thus the column projection in (7) has degree at most $k-1+\sum l$ and the same upper bound on its $z$ degree. The column bound for $J_k$ follows from the preceding point. There are at most $C^r$ choices on this projection, including the division by $z-1$, and a projected $e_j$ is bounded by $h_1^j$.


Combining these bounds, outside the final $A$ we need at most $2r$ levels of generators of sizes at least two and $10r$ single-row factors $H$. Indeed there are at most $r+1$ positive levels, at most $r$ virtual letters, at most $r$ shifted differences $\Delta$ in the two repeated lines, at most two rows for the initial $\Delta$, and at most $k$ rows for the initial trace. The column correction uses at most $r+1$ rows in place of those initial factors. These are upper bounds on alternative branches of (7). A scalar power $q^v$ from these additional factors has $|v|\le 4rp$. A box is shifted by at most $k$ initial levels, one substitution of $Y$, and the sum of later shifts. This also applies to a box of a projected column, since division in $z$ does not change $q$.

**Keeping a generator of size at least two.** We may delete every column component from the product of the additional factors. Indeed $D_0,N_0$ are in the kernel of the column homomorphism in each $x$ and $z$ degree, and this persists under shifts and multiplication. Perform the deletion before taking bounds and before multiplying by $A$. For the bounds, delete the column in each majorant separately. This is legitimate by the triangle inequality in the remaining Schur coordinates.

We can now retain one distinguished $h_i$ with $i\ge2$ at a cost of $C^r$. If any additional level has positive occupation $n$, polarize once using the inclusion $h_n[H_2]\subset H_2 h_{n-1}[H_2]$. If a single row has size at least two it can serve directly. Take the sum over the at most $12r$ possible places for this choice. Otherwise we have a tensor of $l\le10r$ singletons. Its noncolumn part is bounded by $(l-1) h_2 h_1^{l-2}$ for $l\ge2$, since the orthogonal complement of the adjacent symmetric pair spaces is the alternating power. For $l\le1$ nothing survives. Allowing the choice of which rows are singletons costs at most $2^{10r}$.

The result uses one $H_2$, at most $16r$ further levels, each with a singleton part and generators of sizes at least two, and the unchanged $A$. Place each extra single row $h_j$ with $j>0$ in its own level as one generator of size $j$. In particular it adds one generator even if $j$ is large. The level has character $\mathcal S[H_+]$, which contains this choice. The constant uses the empty choice. This convention matters when an old factor has no $z$ power recording the size of that row. If the term inside $L$ has exponent $j'$ and the resulting list including the distinguished generator has count $J$, then
$$
                        J-16r\le j'\le p.                                      \tag{15}
$$
Indeed all the unbounded occupations on positive levels carry one $z$ per generator. Only the bounded number of row factors and the distinguished generator can be undercounted. The upper bound follows from (7)–(10) since $z$ degree never exceeds transverse degree. These facts concern each monomial used in the bound. In particular dividing by $z-1$ in the column correction never drops an unbounded number of marks at a fixed cost.

## 5. Assigning the errors to lists

Take $l=16r$. Fill unused levels with constants. For size $i$ place the further levels at
$$
                 q^{u_i-l},\ldots,q^{u_i-1}
$$
in a prescribed order. Use $q^{-1}$ for the distinguished factor. The cost in powers of $q$ of replacing the actual additional factors by these levels is bounded in absolute value by $24rp$, including the $4rp$ above. In estimates at $q=e^{-t}$ this costs at most $e^{24rpt}$. For formal series retain the possible shifts in $[-24rp,24rp]$. We have deliberately left slack in this bound.

Here are details of the assignment, to address the dependence of a later coefficient estimate on its list. In a term from the final $A$ let its shapes be $\alpha_i$. For a fixed occupancy of the added levels the product of $s_{\alpha_i}[h_i]$ with the added symmetric powers of $h_i$ decomposes by Pieri into $s_{\rho_i}[h_i]$. Split the estimate according to this decomposition. For a signed coefficient that is only bounded by this sum, allocate it proportionally to the nonnegative multiplicities, with zero assigned when the sum vanishes. Split on transverse Schur coefficients before any scalar specialization. All allocations are constant with respect to $q$. Summing over the choices for one resulting list gives the branching identity
$$
       \sum_{\alpha_i\subseteq\rho_i}
       s_{\alpha_i}[Z_i]\,
       s_{\rho_i/\alpha_i}(q^{u_i-l},\ldots,q^{u_i-1})
       =s_{\rho_i}\left[\frac{q^{u_i-l}-xq^{1-i}}{1-q}\right].                   \tag{16}
$$
Indeed one can apply Pieri one level at a time. The sum for each $i$ includes all possible occupations, so dropping constraints gives an upper bound when all weights in (16) are positive. The multiplicity of the remaining transverse product, including the single $H_2$, is $M_{\rho,1}$. This procedure bounds the sum assigned to each list without multiplying by the number of subshapes. It also works with $x=0$ as an identity of nonnegative Laurent series. In that case the product of the right sides is $q^{-l j_\rho} q^{E_\rho}D_\rho$.

We give two versions of the estimates. The first handles small values of the remaining index $K$. In the second we retain the finite upper limits in (16).

**Formal bound.** Write $\preceq$ for coefficientwise domination after taking absolute values. Put
$$
       T=\sum_{v\ge a-3p}q^v,\qquad
       \mathcal B=(1-T)^{-10a}.
$$
The factor $Q_G Q_\alpha L_{j'}$ differs from 1 in absolute coefficients by at most $\mathcal B-1$, uniformly for all lists used. Each factor $1-xq^v$ or its reciprocal is bounded term by term by a geometric series in $T$, with all exponents of the nonconstant letter at least $a-3p$. The same holds for $U,V,W$ with the shifts in $L$. For $Q_G$ the two products of excluded parts cost at most $(1-T)^{-2}$ by recording their subsets as ordered lists. The remaining number of factors is at most $5p$. The argument applies also to the multiplicative correction in (13).

After division by the common $q^{a+1}$, the absolute series assigned to $(\rho,1)$ from all errors is bounded by
$$
 \begin{aligned}
       &M_{\rho,1} q^{E_\rho-1}\Pi D_\rho\,\mathcal B\,\mathcal R,\\
 \mathcal R={}&\frac{2(1+q^d)}{1-q}
       \sum_{r\ge1} C^r
       \left(\sum_{v\ge ra}q^v\right)
       \left(\sum_{|i|\le24rp} q^i\right)q^{-16r j_\rho}.
 \end{aligned}                                                                 \tag{17}
$$
Here $|f_k|$ in coefficientwise norm is bounded by $2/(1-q)$. Use the formal bound on the upper corrections, then (16) at $x=0$. The replacement of any possible shift by the sum over its entire interval is only used in (17). The least exponent of a term at cost $r$ in $\mathcal R$ is at least $r(a-40p)$. This proves formal convergence as well as the absence of any errors at a negative $K$.

**Real bound.** Suppose $t>0$, $t\to0$, $at\to\infty$. Write $q_0=e^{-t}$ and $M=1/t$. For real $q=q_0$ the quotient of the product in (16) by $F_\rho$ is at most
$$
 q_0^{-l j_\rho}
       \prod_{i,\square\in\rho_i}
       \frac{1-xq_0^{v+l}}{1-xq_0^v}
       \ \le\ e^{(1+o(1))lpt},\qquad v=1-i-u_i+c(\square).                      \tag{18}
$$
Indeed $xq_0^v\le e^{-(a-3p)t}$ and $1-q_0^l\le lt$. Also $L_j$ is decreasing for $0\le j\le p$. In the consecutive ratio pair $1-Uq_0^{-j}$ with $1-xq_0^{-j}$ and $1-Vq_0^{-j}$ with $1-Wq_0^{-j}$. By (15)
$$
                          L_{j'}\le L_J \exp(O(r e^{-(a-3p)t})).
$$
Combining (18) with the factor $q_0^{ra}e^{24rpt}$ from the extra levels gives
$$
      \sum_{r\ge1} C^r e^{-rat+(40+o(1))rpt+o(r)}
                                  =O(e^{-at/4}).                               \tag{19}
$$
The little-oh bounds are uniform in $r$ and $s$. Thus before the multiplier $1-q^d$, the absolute estimate for all errors assigned to $(\rho,1)$ at this radius is at most $O(e^{-at/4})$ times $M_{\rho,1}Z_{\rho,1}(q_0)$, after factoring out $q^{a+E_\rho}$. We used $|f_k(q_0)|\le1$. Section 7 extends the estimate to the coefficient integral.

## 6. Small remaining indices

For $K\le a^{19/10}$ we claim that (13), with all errors assigned to it, equals
$$
          (1+o(1))M_{\rho,m}\, [q^K]\,(1-q^d)\Pi D_\rho .                         \tag{20}
$$
Equality is exact if the coefficient on the right vanishes. This includes negative $K$. For $m>1$ there are only the upper corrections in (13).

Put $\xi=\exp(-a^{-19/20})$. Then $T(\xi)=O(a^{19/20}\exp(-0.9a^{1/20}))$ for large $a$. Hence both $\mathcal B(\xi)-1$ and $\mathcal R(\xi)$ are $O(\exp(-c a^{1/20}))$ for some $c>0$. For the second estimate the factor at cost $r$ apart from fixed powers of $a$ and $C^r$ is at most $(48rp+1)\exp(-3r a^{1/20}/8)$ by (17). The total error is bounded after normalization as in (13) by the coefficient at $K$ of
$$
        M_{\rho,m}\Pi D_\rho\big((1+q^d)(\mathcal B-1)+\mathcal B\mathcal R\big).
$$
We can omit $\mathcal B\mathcal R$ for $m>1$. Every exponent in the parentheses is at least $3a/8$.

For each monomial of $D_\rho$ let $X$ be the remaining index. Only $X\ge3a/8$ can cost anything. Write $\mathsf p(X)=[q^X]\Pi$. For $X\ge2$ we have
$$
             [q^X]\,(1-q^d)\Pi\ge \mathsf p(X)/(X+1).
$$
It suffices to take $d=1$. Partitions without ones are nondecreasing in number from two onwards by increasing the largest part. The counts at zero and one are at most the count at two. Sum up to $X$ to obtain the inequality. For $0\le v\le X\le a^{19/10}$ the [Hardy–Ramanujan estimate](https://dlmf.nist.gov/27.14.E8) gives
$$
             \mathsf p(X-v)/\mathsf p(X)
                \le C(X+1)e^{-\pi\sqrt{2/3}\,v/(2\sqrt X)}
                \le C(X+1)\xi^v
$$
when $X>0$. Thus even after the polynomial losses, the error is uniformly negligible for each contributing monomial. This proves (20).

## 7. Large remaining indices

Suppose $a^{19/10}<K=o(a^2)$. We prove uniformly, with $Z=Z_{\rho,m}$, that (13) including its assigned errors is asymptotic to
$$
        M_{\rho,m}\frac{e^{tK}(1-e^{-td})Z(e^{-t})}{\sqrt{2\pi\,\sigma^2}},
 \qquad
       -\frac{d}{dt}\log Z(e^{-t})=K,\quad
       \sigma^2=\frac{d^2}{dt^2}\log Z(e^{-t}) .                                 \tag{21}
$$
The positive solution used here is specified below. We use a separate circle for every list and every value of $s$ in (5). This avoids presuming concentration among lists.

**Derivatives.** Write $M=1/t$. On the region $t=o(1)$, $at\to\infty$, the logarithms of $Q_G$, $Q_\alpha$, $L_{j'}$, for arbitrary lists and counts of size at most $p$, are analytic on $|w-t|\le t/2$ with $q=e^{-w}$ and have absolute value
$$
              O\big((M+p)e^{-(a-3p)t/2}\big)=o(M).                              \tag{22}
$$
Indeed expand each logarithm at 1 and sum the geometric tail from $a+1$ for $Q_G$. This estimate allows $b$ arbitrarily large. Use Cauchy's estimate on the smaller disk of radius $t/4$ to get derivatives of order $j=1,2,3$ bounded by $o(M^{j+1})$.

For $\Pi$ the negative first derivative of its logarithm has order $M^2$ and its second derivative has order $M^3$. For the third derivative an absolute upper bound on the smaller disk is $O(M^4)$. These follow by differentiating the geometric logarithms. For example the order-$j$ bound for a factor at index $h$ is $O_j(M^j e^{-ht/4})$ by summing $h^j\sum_{l\ge1}l^{j-1}e^{-3lht/4}$. For lower bounds use $M\le h\le 2M$ at the real argument. The inverse hooks in $D_\rho$ have the same signs for the first two real derivatives and cost at most $O(p M^j)$ in order $j$.

Consequently a solution of (21) exists in the range
$$
           c K/(p+\sqrt K)\le M\le C\sqrt K,
                    \qquad M\gtrsim a^{9/10},\quad M=o(a).                       \tag{23}
$$
At the smaller $M$ the negative first derivative is below $K$ by the upper estimates for sufficiently small $c$. At the larger it is above $K$ by the lower bound for $\Pi$ with sufficiently large $C$. The second derivative is positive throughout, giving uniqueness there. We have $\sigma^2\gtrsim M^3$ and the third derivative divided by $\sigma^3$ tends to zero since $(M+p)/M^{3/2}\to0$. On every bounded interval of $\sigma\theta$, the normalized integrand for (13) including $e^{-iK\theta}$ thus equals
$$
                        e^{-\sigma^2\theta^2/2}+o(1)
$$
at $q=q_0 e^{i\theta}$ with $q_0=e^{-t}$. The factor $1-q^d$ divided by $1-q_0^d$ tends to 1 there since $d/(e^{td}-1)\le M$.

**The whole circle.** For the main integral we use the full variance of the list. In the error integral it will suffice to retain the variance from ordinary partitions alone.

For any factor $(1-q^h)^{-1}$ its normalized modulus is
$$
       \left(1+\frac{2e^{-ht}(1-\cos h\theta)}{(1-e^{-ht})^2}\right)^{-1/2}.
$$
For $\Pi$ alone one obtains
$$
 \frac{|\Pi(q)|}{\Pi(q_0)}\le
          \exp(-c M\min(1,M^2\theta^2)),\qquad |\theta|\le\pi.                   \tag{24}
$$
For $|\theta|\le1/M$ use the indices $M\le h\le2M$. For $1/M\le|\theta|\le10/M$ the sum of $1-\cos(h\theta)$ there is bounded below by $c M$ by uniform Riemann sums on the compact range of $M|\theta|$. Above $10/M$ use the geometric sum bound $\pi/|\theta|$. For the correction factors in (22), the ratio of the moduli to the real values is at most $\exp(o(M))$ globally, using the same absolute series on the circle. For $|\theta|\le t/4$ it is at most $\exp(o(M^3)\theta^2)$, since the first derivative at the real point contributes only an imaginary term. All these estimates hold equally for $Q_\alpha L_{j'}$ in the errors.

For $|\theta|\le1/(20M\log a)$ use also the hook factors with $h\le 20M\log a$. Their normalized product is bounded by
$$
          \exp\left(-c\theta^2\sum_h
                  h^2 e^{-ht}/(1-e^{-ht})^2\right),                             \tag{25}
$$
summing over these hooks with repetitions. This follows from the modulus formula by $|h\theta|\le1$ and the uniform upper bound $O(M^2\theta^2)$ on the increment inside the parentheses. The other hooks contribute $o(M^3)$ to the variance by exponential decay. Combining (22), (24) and (25) gives $C e^{-c\sigma^2\theta^2}$ on this arc. Here
$$
           \left|\frac{1-q^d}{1-q_0^d}\right|\le 1+M|\theta|
$$
by the same elementary bound as before. On the rest of the circle (24) and (22) give $O((1+M)e^{-c M/\log^2 a})$, since every hook ratio is at most one. The Gaussian integral with measure $d\theta/(2\pi)$ now proves (21) for the main term.

**Integrating the errors.** Apply (24) and the correction estimates to every original list $\alpha$ and count $j'$ in (16), bounding its normalized hook factors by one. After this step all the terms for branching are evaluated at the positive radius as in (18). Monomial shifts have the same modulus on the circle. On $|\theta|\le t/4$ we have $|f_k|\le C$ from $|1-q|\le Ct$ and $|1-q^k|\ge1-e^{-kt}$. Elsewhere $|f_k|\le C M$. The expansion converges absolutely on the circle by (19) and these bounds. In particular coefficient extraction on this circle agrees with the formal expansion, by the same convergence on smaller radii. Indeed for smaller radii the denominators in $L$ stay bounded away from zero, $x$ has modulus at most $|q|^a$ and the estimate by levels only gains in its net exponential decay.

After division by $M_{\rho,1}e^{tK}(1-q_0^d) Z_{\rho,1}(q_0)$ the absolute contribution in the integral is at most
$$
       C e^{-at/4}
       \left(\int_{-t/4}^{t/4}e^{-c M^3\theta^2}d\theta+
                              M^2 e^{-c M}\right)=O(e^{-at/4}M^{-3/2}).
$$
Its ratio to the main answer is $O(e^{-at/4}\sqrt{1+p/M})=o(1)$, since $p/M\le at$ and $at\to\infty$. This proves (21).

## 8. The formula and the strict rows

For $p\le a/64$, $B=o(a^2)$ and $d>0$, with the definitions (2), (12)–(13), the answer is
$$
  \begin{aligned}
   c_\lambda&=(1+o(1))\sum_{\rho,m} M_{\rho,m}
                                \int_0^1 F_{\rho,m}(s)\,ds,\\
 F_{\rho,m}(s)&=
 \begin{cases}
 [q^K]\,(1-q^d)\Pi D_\rho,&K\le a^{19/10},\\[3pt]
 \displaystyle\frac{e^{tK}(1-e^{-td})Z_{\rho,m}(e^{-t})}{\sqrt{2\pi\,\sigma^2}},
                                          &K>a^{19/10},
 \end{cases}
 \end{aligned}                                                                 \tag{26}
$$
where the second line of the case distinction uses (21)–(23). The $s$ dependence there enters through $x$. We sum only over positive multiplicities. This follows by (20) and (21) because all estimates are uniform and the main contributions are nonnegative. The condition $K=o(a^2)$ in Section 7 holds since $K\le B+p/2$. A zero on the right gives exact equality to zero.

For a fixed list the first case in (26) counts partitions into parts other than $d$, together with the independent hook denominators. The coefficient at zero is one and every $K\ge2$ gives a positive coefficient. For $K=1$ it is positive unless $d=1$ and the list has no hook. The second case in (26) is positive.

Thus only $B=B_0+1$, $d=1$ needs discussion. Take a minimizing list. If it has any hook it has a hook of length one. Otherwise the only factor is $h_m[H_2]$. For $m\ge2$ polarize to $H_2 h_{m-1}[H_2]$, keeping a degree $i\ge2$ from $H_2$ in the ordinary list with shape $(1)$ at $i$. The new index starts exactly one later and so contributes. If $m=1$, the shape is a row of size $p$. For $p\ge3$ take a marked $h_{p-1}$ and an ordinary singleton, which also starts one later. For $p=2$ there is just the single marked $h_2$, giving the stated exception.

At the first index all higher corrections vanish by the minimum powers in (17) and in $\mathcal B-1$. This proves the exact assertion about the first value. For $\nu_1\le1$ equality follows already from (6), or from [column cancellation](../binary-asymptotics/Growing-tails.md#3-binary-extraction-for-the-remaining-range), which holds without an area restriction. This proves Theorem 2.

**Proof of Theorem 1.** Failure of the uniform claim, including strictness in its stated range, would give a sequence $a\to\infty$ with $p=o(a)$. Remove equality cases. If $B/a^2$ tends to zero on a subsequence, apply Theorem 2. Otherwise $B\gtrsim a^2$ and $p=o(\min(a,\sqrt B))$. Apply the [logarithmic comparison](../binary-asymptotics/Connected.md) for $B>3a/2$. It gives strictness for $a<b\le a^2$ and $\nu_1\ge2$. For larger $b$ use [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L99-L103), which gives comparison from $b=a(a-1)$. Here $B>B_0+1$ eventually since using one $h_2$ and the residual singleton shape in (2) gives $B_0\le a+p+\binom p2$. This excludes the remaining failures. In particular, if (1) and the earlier [fixed relative gap result](../relative-gap/Ratio.md) hold, any sequence of failures with $a\to\infty$ has $b-a=o(a)$ and $p\gtrsim a$.

## 9. A finite interval

For comparison we include a threshold-free consequence of the earlier [partition expansion](../binary-asymptotics/Partition-shift.md#1-positive-terms-of-a-signed-expansion). For $b>a$, $p\le a/4$ and $B<2a+1-2p$ we have exactly
$$
         c_\lambda=\sum_{\rho,m} M_{\rho,m}
                 [q^{B-a-1+m-E_\rho}]\,(1-q^d)\Pi D_\rho .                        \tag{27}
$$
Thus the entire strictness rule and first value hold in this interval whenever the indices concerned are legal. The interval comes from the earlier [positive comparison series](../binary-absorption/Comparison.md#1-positive-comparison-series). We verify the cutoff directly.

In the notation of the partition expansion, its degree $i+h=1$ gives precisely (27) by Cauchy. For $i+h\ge2$ the indices $i=h$ cancel. In that expansion let $k$ count the factors of positive transverse degree in the exterior term and let $j$ count the occupied generators in the symmetric term before cancellation. We have $j+k\le p$. The exponent is at least
$$
         (i+h)a+i+\binom{h-k-i+1}{2}-(i-1)k-ij-p .
$$
This follows from (1a)–(1b) of the cited expansion. For $i+h\ge3$ the rougher bound $(i+h)a-ip-p$ suffices. For $(i,h)=(2,0)$ the bound displayed gives $2a+3-3p$, which alone can fall short. In this case the positive expression after cancellation has singleton levels $-2,1,2,\ldots$ and all other levels start at $-2$. Its shift before these levels is $2a+3$, and all transverse degree $p$ costs at most $2p$ negative powers. For $(i,h)=(0,2)$ the displayed bound is at least $2a-p$, which suffices for $p\ge1$. The empty case is equality. This proves (27).

As a numerical example take $a=32$, $b=33$ and $\nu=(4,4)$. The first index is $29$. Equality holds below it and strictness follows for $29\le B\le48$ just from (27). The formula at the first index gives one. The [finite computations](support.txt) also compare predicted first indices and strict rows with direct Weyl extraction beyond the interval. They do not supply a numerical onset for either asymptotic theorem.


**A larger computable interval.** For $p\le P\le a/4$, put
$$
 \begin{gathered}
 A_0=a-3P-1,\qquad D=a-2P,\qquad Q=(1-q)\Pi,\qquad R=q^D/(1-q),\\
 C_{a,P}=\sum_{r\ge2}\frac{4(r+1)q^{A_0+(r-2)D}Q}{(1-q)^{r+3}}
        =\frac{4q^{A_0}Q}{(1-q)^5}\frac{3-2R}{(1-R)^2}.
 \end{gathered}                                                                \tag{28}
$$
Write $Q_n,C_n$ for the two coefficient sequences. Suppose $A_0\ge2$ and $C_n<Q_n$ for $2\le n\le N$. Then for **every** $b>a$ and every noncolumn tail of size at most $P$ the strictness rule (2)–(3), including the first value, holds through $B=B_0+N$.

Indeed the [absolute bound (4) in the partition estimate](../binary-asymptotics/Partition-shift.md#3-absorbing-all-remaining-terms) applies to each $r\ge2$. For each monomial $q^v$ in
$$
                       \sum_{\rho,m} M_{\rho,m} q^{E_\rho-m} D_\rho
$$
the first contribution at $n=B-a-1-v$ is $[q^n]\,(1+\cdots+q^{d-1})Q$, and the absolute cost at that monomial is bounded in the summed majorant by $C_n$. The replacement of $p$ by $P$ moves each shift earlier and can only increase the bound since $Q/(1-q)^{r+3}$ has nondecreasing coefficients. Every such $n$ is at most $B-B_0$. At $n<2$ the cost is zero. Thus the difference has the same positivity and zeros as the leading formula. This proves the assertion by Section 8.

The [integer calculation](finite.txt) gives, for example,
$$
 \begin{array}{c|r|r|r}
 a & P & N & a+1-\lfloor P/2\rfloor+N\\ \hline
 512&64&730&1211\\
 1024&128&2019&2980\\
 2048&256&5866&7787\\
 4096&512&17774&21615\\
 4096&64&35513&39578
 \end{array}
$$
The last column is a common upper endpoint in $B$, since $B_0\ge a+1-\lfloor P/2\rfloor$. A row remains valid at any larger $a$ with $P,N$ fixed and the last column increased by the change in $a$. More generally increasing $A_0$ and $D$ preserves the certificate. The first failure of this scalar test gives no evidence of a failure of the conjecture.

## 10. An explicit bound without computation

**Theorem 3.** Take $p\le P\le a/4$ and $A_0=a-3P-1\ge256$. In Section 9 one may take every positive integer $N$ such that
$$
       \boxed{\qquad
          \sqrt N\, (5\log\sqrt N+\log144)<\tfrac65 A_0 .\qquad}                  \tag{29}
$$
In particular one can take $N=\lfloor A_0^2/(25\log^2 A_0)\rfloor$. This conclusion requires no large-degree convention. It concerns all $b>a$ and all tail shapes subject to the stated size conditions.

Here is a proof with constants. For $n\ge256$ and $0\le v\le n$,
$$
        \mathsf p(n-v)\le 3e^{-6v/(5\sqrt n)}\mathsf p(n),\qquad
        Q_n\ge\mathsf p(n)/(3\sqrt n).                                          \tag{30}
$$
To verify the first, use the two partition bounds at the start of the [proof of Theorem 2.1 of Bessenrodt and Ono](https://arxiv.org/pdf/1403.3352#page=2). They bound $\mathsf p(j)$ for $j\ge1$ by
$$
     \frac{\sqrt3}{12j}(1\pm j^{-1/2})
                   \exp\left(\pi\sqrt{2/3}\sqrt{j-1/24}\right).
$$
For $n-v>0$ put $y=\sqrt{(n-v)/n}$. The quotient of the factors $1\pm j^{-1/2}$ is at most $32/15$. The exponent decreases by at least $2.56\sqrt n(1-y)$. To absorb the remaining $y^{-2}$ it suffices that
$$
          \frac{-2\log y}{1-y}\le \sqrt n(2.56-1.2(1+y)).
$$
For $y\ge0.8$ the left side is at most $2.5$ and the right side at least $2.56$, with the limiting interpretation at one. For smaller $y$ the left side is at most $2\log\sqrt n/(1-1/\sqrt n)$ by monotonicity, which is below $0.4\sqrt n$ for $\sqrt n\ge16$. For $v=n$ use $\mathsf p(0)=1$ and the same lower bound at $n$, which exceeds $e^{1.2\sqrt n}$ there. For the second estimate in (30) let $k=\lceil2\sqrt n\rceil$. Monotonicity from Section 6 gives
$$
            k Q_n\ge\mathsf p(n)-\mathsf p(n-k)
                           \ge (1-3e^{-2.4})\mathsf p(n).
$$
This proves (30).

It remains to consider $A_0\le n\le N$. Set $t=\sqrt n$, $\xi=e^{-1.2/t}$, and $\eta=\xi^D/(1-\xi)$. Apply (30) after writing $Q=(1-q)\Pi$ in (28). Then
$$
   \frac{C_n}{Q_n}\le 36 t\,\xi^{A_0}(1-\xi)^{-4}
                              \sum_{j\ge0}(j+3)\eta^j .
$$
We have $(1-\xi)^{-1}\le1+t/1.2\le t$. Condition (29) implies $\xi^{A_0}<1/(144 t^5)$ and $\eta<1/(144t^4)$ since $D\ge A_0$. The sum is less than four, proving $C_n<Q_n$. Finally $A_0>144$ and $\sqrt N\le A_0/(5\log A_0)$ imply (29).
