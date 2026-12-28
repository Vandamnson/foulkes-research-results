# Successive orders in the ordinary Foulkes comparison

Research draft, 27 December 2026. Work in characteristic zero. The byline is blank for review. Independent mathematical review and formal verification are pending.

## 1. Statement

Take integers $b>a\ge2$ and fix a tail $(B,\nu)$, with $p=|\nu|$. Put
$$
 \lambda_n=(an-B-p,B,\nu),\qquad
 D_n=[s_{\lambda_n}]\big(h_n[h_a]-h_a[h_n]\big),\qquad
                         I_b=D_b-D_{b-1}.
$$
We require $\lambda_{b-1}$ to be a partition. Increasing the order from $b-1$ to $b$ puts exactly $a$ new boxes in the first row. We compare the **increments** of the two multiplicities. We impose no bound on $b-a$.

**Theorem 1.** Along every sequence with $a\to\infty$,
$$
          \boxed{\qquad p\le a/64,\qquad (B-b)_+=o(a^2)
                       \quad\Longrightarrow\quad I_b\ge0
                       \quad\text{eventually}.\qquad}                         \tag{1}
$$
This gives a proposed affirmative answer to the question about sublinear transverse area and growing gap in [Liu, Section 9](https://hexagonmath.org/pdf/2612.06971v1#page=26). There the assumptions include $p=o(a)$ and $a^2/(\log a)^2\le B=o(a^2)$. The argument for (1) does not require the five comparisons of that paper. It uses the methods of [Linear area](../linear-area/Area.md), denoted by **L**, and the signed expansion in [Partition estimate](../binary-asymptotics/Partition-shift.md), denoted by **P**. The separate estimate of $D_b$ in L does not give (1) by subtracting asymptotics. The unrestricted ordinary comparison is open in this work.

### 1.1. First support and finite statements

Use $X$ as a symmetric function alphabet, $H=\sum_{i\ge0}h_i(X)$, $H_+=H-1$, $H_2=H_+-h_1(X)$. For a list $\rho=(\rho_i)_{i\ge1}$ of partitions, zero eventually, and $m\ge1$, put
$$
 \begin{aligned}
 M_{\rho,m}&=[s_\nu]h_m[H_2]\prod_{i\ge1}s_{\rho_i}[h_i(X)],\\
 E_\rho&=|\rho_1|+\sum_{i\ge1} n(\rho_i),\qquad
 n(\alpha)=\sum_{j\ge1}(j-1)\alpha_j,\qquad
 D_\rho(q)=\prod_{i,\square\in\rho_i}\frac{1}{1-q^{h(\square)}},\\
 B_*&=b+\min_{M_{\rho,m}>0}(E_\rho-m).
 \end{aligned}                                                               \tag{2}
$$
Here $h(\square)$ is the hook length. Only lists with $2m+\sum i|\rho_i|\le p$ occur. The empty tail $\nu$ and columns have $I_b=0$ for all orders, by the binary and column identities recalled below. Otherwise $\nu_1\ge2$ and one can remove a horizontal two-strip, taking $m=1$ and using the remaining shape on singletons. Thus $B_*$ is defined.

**Strictness in Theorem 1.** For $\nu_1\ge2$, eventually
$$
                  I_b>0\quad\Longleftrightarrow\quad
               B\ge B_*\quad\text{and}\quad(\nu,B)\ne((2),b).                \tag{3}
$$
At $B=B_*$ the increment is the sum of the multiplicities in (2) attaining the minimum. For instance $\nu$ with all parts even has $B_*=b-p/2$ and first increment one, by the symmetric square identity for $h_{p/2}[h_2]$. In particular a long run of zero increments on the right of the support is permitted.

**Theorem 2.** Let $2\le p\le a$, and set
$$
       Q=\prod_{j\ge2}(1-q^j)^{-1},\qquad
       F_\nu(q)=\sum_{\rho,m} M_{\rho,m}q^{E_\rho-m} D_\rho(q),\qquad
       L_0=b+\min(b,2a)+1-2p .
$$
For all finite parameters with $B<L_0$ we have
$$
                   \boxed{\quad I_b=[q^{B-b}]\, Q F_\nu\ge0 .\quad}           \tag{4}
$$
At $B=L_0$ subtract $(1+\mathbf1_{b=2a})\mathbf1_{\nu=(p)}$ from the right side. The result is still nonnegative. Both statements concern legal labels. For noncolumns (3) and the first value hold within the strict interval in (4).

**Theorem 3.** Put $A=a-2p-1\ge256$. For $\nu_1\ge2$ the conclusions $I_b\ge0$, (3) and the first value hold whenever
$$
              B\le B_*+N,\qquad
           \sqrt N\,(5\log\sqrt N+\log288)<6A/5                             \tag{5}
$$
with $N$ a positive integer. One may use $N=\lfloor A^2/(25\log^2 A)\rfloor$. Section 3 gives a stronger integer test. Theorems 2 and 3 require no unknown onset. Summing from $a+1$ to $b$ gives the ordinary comparison whenever all the constituent increments satisfy a test. In particular this holds under the test (5) at $b=a+1$ for a fixed tail with legal starting label at $a$.

### 1.2. Why increments work

The two sides agree on columns. A normalized binary character lets us change a width by one while keeping every column coefficient fixed. The increment has one term from the new width and one from each previous width. In a previous width the *same* count variable is shifted down one level. This shift supplies a complete symmetric function that cancels one of the alternating factors in the coefficient extraction. It also leaves a signed term, whose evaluation at count variable one is positive on the open real interval. We keep this term in the main coefficient calculation.

The circle used for extracting a coefficient depends on the list in (2). We assign errors to individual lists before choosing any circles. A previous width can have a very small remaining coefficient index even if the total second row is large. In that case we estimate its entire contribution against the new width.

## 2. A signed expansion for the increment

Put $Y=X/q$, $E(X)=1/H(X)$ and $\mathcal S[F]=\sum_{j\ge0} h_j[F]$. A minus in a plethystic alphabet denotes virtual subtraction. Write $(q)_j=\prod_{v=1}^j(1-q^v)$. For $i,h\ge0$ define
$$
 \begin{aligned}
 P_i &= E(X)E(Y)\mathcal S[q^{-i}H_+/(1-q)],\qquad
 C_h=e_h[H(Y)/(1-q)],\\
 P &=\mathcal S[(q h_1(X)+H_2)/(1-q)],\qquad
 \alpha_{i,h}=\binom{i+1}{2}-ih+h .
 \end{aligned}
$$
The series $F_\nu$ is $[s_\nu]P(\mathcal S[q^{-1}H_2]-1)$ by Cauchy and the principal specialization of Schur functions. With
$$
       R_{i,h}=q^{i(b-1)+ha}(q^i-1)-q^{ia+h(b-1)}(q^h-1)
$$
we have
$$
             I_b=[q^B s_\nu] Q\sum_{i,h\ge0}
                (-1)^{i+h}q^{\alpha_{i,h}} R_{i,h}\frac{P_i C_h}{(q)_i}.       \tag{6}
$$
Indeed the Weyl coefficient is obtained at $q^B s_\nu(X)$ by multiplying the character at $(1,q,X)$ by $(1-q)E(X)E(Y)$. Homogeneity fixes the exponent of the first letter. The factor $h_c(1,q,X)$ through degree $p\le c$ is $(H(X)-q^{c+1}H(Y))/(1-q)$. Expand the excluded alphabet in exterior powers and sum the remaining pure binary factors. For $l$ sites with $h$ excluded factors and $j$ factors of positive transverse degree from the unbounded alphabet the pure contribution is
$$
  (q)_{l-h-j}^{-1}=\prod_{t\ge1}(1-q^t)^{-1}
     \sum_{i\ge0}\frac{(-1)^i q^{i(l-h-j)+\binom{i+1}2}}{(q)_i},
$$
with value zero for $l<h+j$, by expanding the product starting at $l-h-j+1$. This gives (6) as in [P, Section 1](../binary-asymptotics/Partition-shift.md#1-positive-terms-of-a-signed-expansion). The bounds below justify rearrangement even at $p=a$.

The terms with $i=h$ vanish. The terms with $i+h=1$ give $q^b Q F_\nu$, using $P_1=P\mathcal S[q^{-1}H_2]$ and $P_0C_1=P/(1-q)$. If $h=0$, $i\ge2$, the least possible exponent is at least
$$
                     i(b-1-p)+\binom{i+1}2 .
$$
Its minimum is $2b+1-2p$ at $i=2$. At that exponent all transverse letters must be singleton generators at level $-2$. This gives precisely $-h_p(X)$ in degree $p$. If $i=0$, $h\ge2$, the bound is $hb-p$, strictly above $2b+1-2p$.

Now suppose $i,h\ge1$ with $i\ne h$. In $C_h$ let $k$ factors have positive transverse degree. The $h-k$ scalar factors contribute a minimum of $\binom{h-k}2$. With $j$ as above, $j+k\le p$ and the negative shifts cost at most $ij+p-j$, including $E(Y)$. Use
$$
              \alpha_{i,h}+\binom{h-k}2
                   =i+\binom{h-k-i+1}2-(i-1)k .
$$
Thus the total exponent is at least
$$
                      b-1+(h-1)a+i(a+1-p).
$$
For $h=1$ this is at least $b+2a+1-2p$, with equality possible only at $i=2$. For $h\ge2$ it is at least $b+2a-p$, strictly larger. At $i=2,h=1$ equality at the lower bound requires $k=0$ and $j=p$, again giving $-h_p(X)$ at that exponent if $b> a+1$. For the first correction from this mixed term we need $b\ge2a$, so the two orders in $R_{2,1}$ do not tie. These bounds prove (4) and the endpoint assertion.

For (3), $Q$ has positive coefficients at zero and all integers at least two. Every nonempty list $\rho$ supplies a hook of length one. If a minimum is attained with $\rho$ empty and $m\ge2$, polarize one of the $m$ marked generators and put it in the unmarked list with shape $(1)$ at its size. This gives a contribution starting one later. If $m=1$ with empty list then $\nu=(p)$. For $p\ge3$ use a marked row of size $p-1$ and one singleton. For $p=2$ there is only the marked pair, giving the stated exception. This also proves the first value whenever only the leading expression contributes.

For the endpoint correction take $\nu=(p)$. Its least shift is $-\lfloor p/2\rfloor$, since $\lfloor p/2\rfloor$ marked rows of sizes two and possibly three can be multiplied in the one-row component. Thus at $L_0$ the index above first support is $n=\min(b,2a)+1-\lceil3p/2\rceil$. If $b\le2a$, legality gives $2b+1\ge3p$, so $n\ge0$. For $b\ge2a$ we have $n\ge2$. Hence the leading expression is at least one, apart from the possibility $p=2,b=3$, where $L_0$ is illegal. When $b=2a$ we need two. For $p\ge3$ the choice starting one later in the preceding paragraph supplies a second contribution with a hook of length one. For $p=2$ we have $n=2a-2$. When $a\ge3$ the partitions consisting of one part or all twos are distinct, and at $a=2$ the endpoint is illegal.

## 3. An effective comparison beyond the first correction

The symbol $\preceq$ below means coefficientwise comparison in Schur functions and powers of $q$. For $r=i+h\ge2$ and $\nu_1\ge2$ we claim
$$
      q^{\alpha_{i,h}}[s_\nu]\frac{P_i C_h}{(q)_i}
                \ \preceq\ 2q^{-2(r-1)p}\frac{F_\nu(q)}{(1-q)^{r+3}}.          \tag{7}
$$
All coefficients on the left are nonnegative. For $i\ge1$, $P_i$ is a symmetric algebra with levels starting at $-i$, omitting levels $0,-1$ on singletons. For $i=0$, $h>0$, the product $E(Y)C_h$ is genuine and bounded above by $H(Y)^{h-1}/(1-q)^h$. Indeed $C_h$ is the alternating part on $h$ vector sites, each also carrying a scalar variable of weight $q$. The polynomial algebra on the mean of the vectors factors out equivariantly with trivial permutation action. Bound the remaining alternating part by the whole polynomial algebra on the other $h-1$ vector variables and the $h$ scalar variables. This proves the assertion since $P_0=P E(Y)$.

We use the last estimate of [P, Section 2](../binary-asymptotics/Partition-shift.md#2-a-comparison-on-a-fixed-transverse-shape) in the form
$$
                         [s_\nu]P\ \preceq\ 2F_\nu/(1-q)^2 .                  \tag{8}
$$
Terms with at least one nonsingleton are bounded by $PH_2/(1-q)$ by polarizing one generator, which is bounded by the right side using $P q^{-1}H_2$. For all singletons we have $s_\nu[q/(1-q)]$. Remove a horizontal two-strip leaving $\eta$. Pieri twice bounds this specialization by $q^2 s_\eta[q/(1-q)]/(1-q)^2$. The term $q^{-1}s_\eta[q/(1-q)]$ is present in $F_\nu$.

To prove (7), it thus suffices to embed all level choices into $P$ at a rise in degree of at most $2(r-1)p$ from the original degree **including** the shift $\alpha_{i,h}$. One factor $(1-q)^{-1}$ records the unused part of this allowance. More explicitly a term at degree $d$ sent to degree $d'$ is counted on the shifted right side by the slack $d+2(r-1)p-d'\ge0$. The other $r$ geometric factors bound the scalar denominators, using $(q)_j^{-1}\preceq(1-q)^{-j}$. We give the injections.

* For $i=0$ move all levels in $P$ up by $h$. Put the $h-1$ extra rows of $H(Y)^{h-1}$ at levels $1,\ldots,h-1$, each nonempty row of size $v$ as one generator of size $v$. An empty row leaves that level empty. The cost is at most $h$ per box and $h\le2(r-1)$.
* For $i\ge1,r\ge3$ use
$$
           C_h=\sum_{k=0}^h
           \frac{q^{\binom{h-k}2}}{(q)_{h-k}}
                    e_k[H_+(Y)/(1-q)] .
$$
Bound the exterior factor by $H_+(Y)^k/(1-q)^k$. Move the levels of $P_i$ up by $r+1$, so all start at $h+1$ or higher. Put the $k$ positive rows in order at levels $1,\ldots,k$ as above. They determine $k$ and all old choices are recoverable. Each box on such a row costs at most $k+1$, saving at least $i$ per row from the budget $r+1$ per box. Thus the total rise after accounting for the shift is at most
$$
                 (r+1)p-ik-\alpha_{i,h}-\binom{h-k}2
                       \le (r+1)p\le2(r-1)p
$$
by the identity in Section 2.
* For $(i,h)=(2,0)$ the singleton generators occupy level $-2$ and the positive levels. Move all nonsingleton levels up by three and the positive singleton levels up by one. A population of $v\ge2$ singletons at $-2$ is the single representation $h_v$. Put it at level zero as one generator of size $v$. If $v=1$ put the singleton at level one. The new levels zero and one for these respective kinds of generators were free. The shift for a nonsingleton costs at most two per box. The rise is at most $2p+1$ before taking account of $\alpha_{2,0}=3$.

These operations preserve the represented factors. Together with (8) they prove (7).

In (6) the four monomials in $R_{i,h}$ have degrees at least $b-1+(r-1)a$, after discarding zero terms. With $A=a-2p-1$ the total absolute error beyond (4), coefficient by coefficient, is therefore at most
$$
              q^b F_\nu(q)\cdot
            \sum_{r\ge2}8(r+1)q^{(r-1)(A+1)-1}Q(1-q)^{-r-3}.                 \tag{9}
$$
An upward shift can be dropped in this bound since the scalar coefficients on the right after the shift are nondecreasing. Let $C_n$ denote the coefficient at $q^n$ in the sum in (9), and $Q_n=[q^n]Q$. If $A\ge2$ and
$$
                        C_n<Q_n\qquad (2\le n\le N),                          \tag{10}
$$
we have the conclusions of Theorem 3. Indeed each monomial $q^v$ of $F_\nu$ uses $n=B-b-v\le B-B_*$. The cost vanishes below two, so every zero is exact.

For (5) only $A\le n\le N$ remains. Use the [partition estimates of L, Section 10](../linear-area/Area.md#10-an-explicit-bound-without-computation), equation (30), from [Bessenrodt and Ono, proof of Theorem 2.1](https://arxiv.org/pdf/1403.3352#page=2). For $n\ge256$, $t=\sqrt n$ and $\xi=\exp(-6/(5t))$ they give $\mathsf p(n-v)\le3\xi^v\mathsf p(n)$ for $v\ge0$, and $Q_n\ge\mathsf p(n)/(3t)$, with $\mathsf p$ the ordinary partition function extended by zero at negative integers. Use $Q=(1-q)\sum\mathsf p(n)q^n$ to obtain
$$
      \frac{C_n}{Q_n}\le 72t\,\xi^A(1-\xi)^{-4}
                        \sum_{j\ge0}(j+3)\left(\frac{\xi^{A+1}}{1-\xi}\right)^j .
$$
We have $(1-\xi)^{-1}\le 1+5t/6\le t$. By (5), $\xi^A<1/(288t^5)$, so the sum is less than four. The simpler bound follows using $\log A>\log288$ for $A>288$, and for $256\le A\le288$ using $\log\sqrt N\le\log A-\log(5\log A)$ in the same substitution. This proves (5). The [integer test](intervals.txt) gives $N=11875$ at $a=4096,p=1024$, for example. Since $B_*\ge b-p/2$, it covers $B\le b+11363$ there.

## 4. Exact interpolation of the increment

For the rest of the proof of (1) take $2\le p\le a/64$. All operations in $X$ may be truncated after degree $p$. Set
$$
 \begin{gathered}
 (u)_j^-=\prod_{l=0}^{j-1}(1-uq^{-l}),\qquad
 G(s,t)=\frac{(q)_{s+t}}{(q)_s(q)_t},\qquad U=q^a,\quad V=q^b,\\
 \mathcal P_c(z)=\mathcal S\left[z\frac{H_+(X)-q^{c+1}H_+(Y)}{1-q}\right],
 \qquad
 \mathcal A_c(z)=\mathcal P_c(z)/H(zX),\qquad
 \mathcal E(z)=\mathcal S[zq^{-1}H_2(X)] .
 \end{gathered}
$$
Each marked generator contributes one $z$ regardless of its size. For $a\le c\le b$, interpolate by the character
$$
        \Phi_{b,c}=\sum_{j\ge0}G(a,b-j)\frac{(U)_j^-}{(q^c)_j^-}
                                         [z^j]\mathcal P_c(z).
$$
At $c=a$ and $c=b$ the Gaussian factor including its ratio is $G(a,b-j)$ and $G(b,a-j)$ respectively. This counts the pure binary factors left after $j$ others are specified. Thus the difference of the two ordinary multiplicities at order $b$ is
$$
                 D_b=[q^B s_\nu]\,(1-q)E(X)E(Y)(\Phi_{b,a}-\Phi_{b,b}).
$$
For a column specialization $s_{(1^u)}(X)\mapsto v^u$ and other nonconstant Schur functions sent to zero, the coefficient $[z^j]\mathcal P_c(z)$ becomes
$$
                     v^j q^{\binom j2}(q^c)_j^-/(q)_j .
$$
This is the choice of $j$ distinct singleton levels from $0,\ldots,c-1$. The specialization is multiplicative by Pieri. Hence the column coefficients of $\Phi_{b,c}$ are constant in $c$, even separately at each $j$. For unrestricted $p$ the same endpoint equality on columns follows since the two endpoint expressions are both zero at $j>a$ and agree through $a$. This also handles degree zero.

### 4.1. A finite difference at each width

Use $a+1\le c\le b$, $x=q^c$, and set
$$
 \begin{aligned}
 \mathcal B(z)&=\mathcal S[-z x H_+(Y)],\\
 C(z)&=H(zY)\mathcal E(z)\mathcal B(z)-\mathcal B(z)
                                       +(\mathcal B(z)-1)/x .
 \end{aligned}                                                               \tag{11}
$$
One has $\mathcal P_{c-1}(z)=\mathcal P_c(z)\mathcal B(z)$ and $\mathcal P_c(z/q)=\mathcal P_{c-1}(z)H(zY)\mathcal E(z)$, by dropping the top or adding the bottom levels. Also $(x/q)_j^-/(x)_j^-=(1-xq^{-j})/(1-x)$. It follows that
$$
      \Phi_{b,c-1}-\Phi_{b,c}
       =\frac{x}{1-x}\sum_j G(a,b-j)\frac{(U)_j^-}{(x/q)_j^-}
                                      [z^j]\mathcal P_c(z) C(z).              \tag{12}
$$
There is one new width $c=b$ in $D_b$. At all common widths the only change on the right of (12) is
$$
           G(a,b-j)-G(a,b-1-j)=q^{b-j}G(a-1,b-j).
$$
For $e=0$ at $c=b$ and $e=1$ at the common widths write
$$
  W=q^{a+b-e},\qquad G_e=G(a-e,b),\qquad
             L(z^j)=L_j=\frac{(U)_j^-(V)_j^-}{(W)_j^-(x/q)_j^-}.
$$
The dependence on $c,e$ in this linear functional is understood. In particular $G_e(V)_j^-/(W)_j^-=G(a-e,b-j)$. We have the exact identity
$$
 \boxed{\displaystyle
 I_b=[q^B s_\nu]\sum_{c=a+1}^b
         \frac{(1-q)q^{c+eb}G_e}{1-q^c}\,
             E(X)E(Y)L\left[\mathcal P_c(z/q^e) C(z/q^e)\right].}            \tag{13}
$$
The use of $W=q^{a+b-1}$ at the common widths matters.

### 4.2. Removing the alternating factors

Put
$$
 \begin{gathered}
 \Delta_Z(z)=\frac{H(zZ)-H(Z)}{z-1}
                      =\sum_{j\ge1}(1+\cdots+z^{j-1})h_j(Z),\\
 \frac{\mathcal P_c(z/q^h)}{\mathcal P_c(z)}
                  = H(zY)R_h(z)=H(zX/q^h)T_h(z)\qquad(h\ge1).
 \end{gathered}
$$
The quotient before removing either singleton series is
$$
          \prod_{l=1}^h
           \mathcal S[z q^{-l}H_+(X)]\,\mathcal S[-zx q^{1-l}H_+(Y)] .
$$
Thus $R_h,T_h$ omit just the first or last positive singleton series. In particular $R_1=\mathcal E\mathcal B$. Define
$$
 1-\frac{(1-Uw)(1-Vw)}{(1-Ww)(1-xw/q)}=\sum_{h\ge1}\gamma_h w^h,\qquad
 \mathcal R(F)=\sum_{h\ge1}\gamma_h R_h(z) F(z/q^h)
$$
and define $\mathcal T$ with $T_h$ in place of $R_h$. Each $\gamma_h$ has absolute coefficient sum at most $4(h+1)$ and minimum degree at least $ah$. The consecutive ratio of $L_j$ gives
$$
               L[(1-z)F(z)]=\sum_{h\ge1}\gamma_h L[F(z/q^h)].                 \tag{14}
$$

Write $\mathcal P=\mathcal P_c$ and $\mathcal A=\mathcal A_c$. Suppose the argument of $L$ in (13) has the form $\mathcal P(H(zY)D+(z-1)N)$. Use $F=D-\mathcal R(N)$. By (14), after multiplying by $E(Y)$ this gives $\mathcal Y(F)=E(Y)L[\mathcal P H(zY)F]$. With $\mathcal X(F)=E(X)L[\mathcal P F]$ we obtain
$$
 \begin{aligned}
 \mathcal Y(F)&= L[\mathcal P F]-\mathcal Y\big(\mathcal R(\Delta_Y F)\big),\\
 \mathcal X(F)&= L[\mathcal A F]-\mathcal X\big(\mathcal T(\Delta_X F)\big).
 \end{aligned}                                                               \tag{15}
$$
Indeed expand $H(zY)=H(Y)+(z-1)\Delta_Y$ in the first, then apply (14). In the second first write $\mathcal P=\mathcal A H(zX)$ and use $\mathcal A(z/q^h)=\mathcal P T_h(z)$. Finish the first recursion, multiply by $E(X)$ and finish the second. Each repetition raises the minimum transverse degree. All indices $j$ used by $L$ are bounded by the transverse degree, as is also checked below. We work first in formal series with finite coefficients by the estimates in Section 6.

## 5. The two main expressions

### 5.1. The new width

To put (11) into the required form set
$$
        R=\sum_{l\ge0}(-zx)^l\frac{e_{l+1}[H(Y)]}{H(Y)} .
$$
The quotient is the alternating subspace of polynomials on $l+1$ vector sites after removing their mean. In particular it is bounded by $H(Y)^l$ in Schur coefficients. The identity $(1-zx)\mathcal B(z)=1-zxH(Y)R$ gives
$$
 \begin{aligned}
   C(z)&=H(zY)D(z)+(z-1)N(z),\\
   D&=(\mathcal E-1)\mathcal B+z(\mathcal B-R),\\
   N&=z\Delta_Y R-(H(zY)-1)\mathcal B .
 \end{aligned}                                                               \tag{16}
$$
For clarity, in coefficient $(-zx)^l$ the difference $\mathcal B-R$ uses
$$
        e_l[H_+(Y)]-\frac{e_{l+1}[H(Y)]}{H(Y)}
          =\frac{H_+(Y)e_l[H_+(Y)]-e_{l+1}[H_+(Y)]}{H(Y)} .
$$
It has minimum transverse degree $l+1$ and zero column part, since the degree $l+1$ product in the alphabet $H_+$ after subtraction is a hook with first row two for $l\ge1$. Equivalently in the column specialization $H(Y)\mapsto 1+v/q$ and $e_l[H_+(Y)]\mapsto(v/q)^l$. For $l=0$ the difference is zero. It follows that both $D$ and $N$ have zero column part in each power of $x,z$. The $z$ degree does not exceed the transverse degree, using $\deg_z\Delta_Y\le j-1$ on $h_j(Y)$. Regard $x$ as an indeterminate in these assertions.

Keeping the term of $D$ constant in $x$ and making no shift (14) gives the main term
$$
                      L[\mathcal A(z)(\mathcal E(z)-1)].                     \tag{17}
$$
Here and below the full finite factors in $\mathcal A$ and $L$ are retained.

### 5.2. The common widths

Write $v=z/q$. Before removing $H(zY)$ the argument is $\mathcal P H(zY)R_1 C(v)$. Terms of positive $x$ degree in $R_1 C(v)$ will be errors. At $x=0$ this last product equals
$$
    \mathcal E(z)\left(H(vY)(\mathcal E(v)-1)
                     +\sum_{j\ge2}(v^j-v)h_j(Y)\right).
$$
Use
$$
    (v^j-v)h_j(Y)=
             z q^{-2j}(1-q^{j-1})h_j(X)
             +(z-1)z(1+\cdots+z^{j-2})q^{-2j}h_j(X).
$$
For the second term apply (14). Explicitly use $D=R_1 C(v)-(z-1)W_0$ and $N=H(zY)W_0$, with
$$
               W_0=\mathcal E(z)\sum_{j\ge2}
                          z(1+\cdots+z^{j-2})q^{-2j} h_j(X).
$$
The factor $H(zY)$ in $N$ is necessary. Both inputs have zero column part in each power of $x,z$, by (16) and $j\ge2$. Their $z$ degrees are bounded by transverse degree. The main term after (15) is
$$
     L\left[\mathcal A(z)\mathcal E(z)
           \left(H(vY)(\mathcal E(v)-1)
                +\sum_{j\ge2}z q^{-2j}(1-q^{j-1})h_j(X)\right)\right].        \tag{18}
$$
The last sum is positive on $0<q<1$ in each transverse Schur coefficient. Multiplication by $1-q$ in (13) can affect coefficient signs at small remaining indices. We account for them separately.

## 6. Assigning the errors before choosing a radius

Let $u_i=\mathbf1_{i=1}$, $j_\rho=\sum_i|\rho_i|$. By Cauchy, $\mathcal A$ has terms
$$
             z^{j_\rho} F_\rho(q)\prod_i s_{\rho_i}[h_i(X)],\qquad
 F_\rho=\prod_i s_{\rho_i}\left[\frac{q^{u_i}-q^{c+1-i}}{1-q}\right]
                    = q^{E_\rho}D_\rho Q_\rho,
$$
where $Q_\rho=\prod_{i,\square\in\rho_i}(1-q^{c+1-i-u_i+\mathrm{ct}(\square)})$ and content is column minus row. This is finite principal specialization. Define
$$
 \begin{aligned}
 \Pi &=Q/(1-q),\qquad
 Q_G=G_e/\Pi=\prod_{j>a-e}(1-q^j)\prod_{j=1}^{a-e}(1-q^{b+j}),\\
 Z_{\rho,J}&=\Pi D_\rho \frac{Q_G Q_\rho L_J}{1-q^c}.
 \end{aligned}                                                               \tag{19}
$$
All indices in factors $1-q^k$ of these corrections and their reciprocals have $k\ge a-3p$. In the common-width terms $c$ can differ from $b$.

The main terms in (17), (18) together with the prefactor in (13) have the form
$$
       M [q^K]\,(1-q)W_j(q) Z_{\rho,J},\qquad
               K=B-c-eb-E_\rho+\kappa .                                       \tag{20}
$$
Here $M$ is a nonnegative Schur multiplicity. The additional factor $W_j$ is one or $1-q^{j-1}$ with $j\ge2$. For (17) the indices are $M=M_{\rho,m}$, $J=j_\rho+m$, $\kappa=m$, $W_j=1$. In (18) expand the actual products. Each mark in $\mathcal E(z)$ contributes one to $\kappa$, each in $\mathcal E(v)$ contributes two, a row of size $l$ in $H(vY)$ contributes $2l$, and the final single row of size $j$ contributes $2j$ with $W_j=1-q^{j-1}$. The count $J$ is the actual $z$ exponent. In particular $0\le\kappa\le2p$.

**Reference terms.** At the new width use $m=1$ in (17). At a common width take the constant from $\mathcal E(z)H(vY)$ and a single marked generator from $\mathcal E(v)-1$ in the first part of (18). In both cases the data are
$$
       M=M_{\rho,1},\qquad J=j_\rho+1,\qquad \kappa=1+e,\qquad W_j=1 .          \tag{21}
$$
Write $K_e$ for the index in (20) for this reference at its width. Thus
$$
              K_0=B-b+1-E_\rho,\qquad K_1=K_0-c+1.                            \tag{22}
$$
Only errors will need assignment in the large-index estimate. No upper bound on the number of lists or on the number of common widths will be needed.

### 6.1. Bounds on the additional factors

An error is a term of (15)–(16) or Section 5.2 other than (17) or (18). Expand all the additional factors outside $\mathcal A,L$ in the initial $x$ and in the shifts. Give it cost
$$
         r=\sum h+\sum l ,
$$
where $h$ runs over all uses of (14), including the application to $N$, and $l$ records each explicit power of $x$ in the initial factors and the virtual levels of $R_h,T_h$. In $\gamma_h$ itself use only the cost $h$. The initial factors in (16) use the degree after division by $x$ where necessary. Thus $r\ge1$. We give details of the estimates to keep their constants independent of $p$.

The $\gamma_h$ and explicit powers of $x$ supply scalar polynomials supported at degrees at least $ra$, with total absolute coefficient sum at most $C^r$ including choices of the shift indices and degrees. Here $C$ is an absolute constant that can increase. Indeed these indices are compositions with a bounded number of cuts, and weak compositions among at most $r+O(1)$ virtual levels. The product of $4(h+1)$ is exponentially bounded in the sum of the $h$.

Take absolute values on each Schur coefficient before using a bound. Tensor products preserve such bounds by the Littlewood–Richardson rule. Omitting monomial shifts in $q,z$, the additional factors are bounded by a sum of at most $C^r$ products with at most $r+2$ copies of $\mathcal S[H_2]$ and $6r$ single-row series $H$. Here is the count.

* Each $R_h,T_h$ supplies $h$ positive levels of $\mathcal S[H_2]$ and $h-1$ singleton series. Each virtual degree $l$ is bounded by $H^l$ by inclusion in tensor powers. A repeated step in (15) supplies at most two more row series since $j h_j\preceq\sum_{v=0}^j h_v h_{j-v}$ by Pieri.
* At initial degree $l$ in $x$, the new-width $D,N$ use at most one positive level and $l+2$ row series, using the bound on $R$ in (16). At a common width use at most two positive levels and $l+1$ row series in $R_1 C(v)$, including the possible degree $l+1$ before division by $x$. The term with $W_0$ in $N$ uses at most one positive level and three row series. Together these give the stated allowances.
* Every initial product has zero column part before multiplying by $\mathcal A$, even in fixed $x$ degree. This property persists under substitution in $z$, multiplication and shifts. At each grouped product delete the column component before applying the triangle inequality to the majorants. If any positive level is occupied polarize one generator, using $h_n[H_2]\preceq H_2 h_{n-1}[H_2]$. A row of size at least two also serves as the distinguished $H_2$. If there are only $l$ singletons, their noncolumn part is bounded by $(l-1) h_2 h_1^{l-2}$ for $l\ge2$. Indeed the common orthogonal complement of the adjacent symmetric pair spaces is the alternating power. For $l=0,1$ nothing remains. The choices of which row factors are empty or singleton and where to distinguish a factor cost at most $C^r$.

We are left with one distinguished $H_2$ and at most $s=12r$ additional levels. Each level permits all generators $h_i$ for $i\ge1$. Each positive-level occupation keeps its original generator sizes. **An extra nonempty row of size $j$ can be placed as one generator $h_j$ in one separate level**, including when $j$ is large. This costs one in the new count. Use empty levels for padding. If $J'$ was the original exponent in $L$, and $J$ is the total count after placement including the distinguished generator, then
$$
                              J-12r\le J'\le p.                                \tag{23}
$$
Indeed the unchanged $\mathcal A$ and every unbounded positive-level occupation carry one $z$ per generator. Only the bounded number of extra row factors and the distinguished choice can cost a missing $z$. The upper estimate holds by the $z$-degree checks in Section 5 and the definitions in (15).

### 6.2. Assigning the shapes

Place the $s$ levels for size $i$ at consecutive weights
$$
                q^{u_i-s},\ldots,q^{u_i-1}
$$
and the distinguished generator at $q^{-1-e}$. The total difference from the old monomial shifts, after setting aside the powers of degree at least $ra$, is bounded by $20rp$ in absolute value. Indeed each old transverse box is shifted at most $r+2$ levels in total, using the initial shift of at most two and the successive costs $h$. In the new levels it is shifted by at most $s+2$.

Let $\alpha_i$ be the original shapes of $\mathcal A$. After adjoining the extra levels decompose by successive horizontal strips in each size $i$, obtaining shapes $\rho_i\supseteq\alpha_i$. The new count is $J=j_\rho+1$. This assigns errors to reference lists (21) at the same width. For each original signed scalar term the bound is a sum of nonnegative integer multiplicities. Allocate its absolute mass among the terms of that bound proportionally to the multiplicities, with no assignment when their sum vanishes. Do this before choosing any radius. When a bound for several monomials is joint, split their total absolute mass in this way and distribute each monomial in the same proportions. This is permitted because the shift bound and (23) hold throughout the bound. In particular the factors counting $z$ powers in $\Delta$ are included before using the bound by two rows.

The sum for any **one** resulting list is bounded by the full horizontal branching sum. In each size $i$, with $Z_i=(q^{u_i}-q^{c+1-i})/(1-q)$, this is
$$
        \sum_{\alpha_i\subseteq\rho_i}
             s_{\alpha_i}[Z_i]s_{\rho_i/\alpha_i}(q^{u_i-s},\ldots,q^{u_i-1})
                       =s_{\rho_i}[q^{u_i-s}+\cdots+q^{u_i-1}+Z_i].            \tag{24}
$$
On the transverse representation the remaining multiplicity is $M_{\rho,1}$. This procedure costs no factor counting subshapes. Two versions of the bound follow.

**Formal bound.** Replace each finite $Z_i$ by its infinite continuation. Equation (24) gives $q^{-sj_\rho}q^{E_\rho}D_\rho$ after multiplication over $i$. To bound all corrections outside those alphabets, take
$$
              T=\frac{q^{a-3p}}{1-q},\qquad \mathcal B_*=(1-T)^{-10a}.
$$
Products of the finite factors $L_{J'}$, $(1-q^c)^{-1}$ and $Q_G$ are bounded in absolute series by $\mathcal B_*$. The infinite product in $Q_G$ is bounded by $(1-T)^{-1}$ by counting subsets as ordered lists. The same bound holds for the corrections in $Z_{\rho,J}$, including $Q_\rho$, and the difference of their product from 1 is bounded by $\mathcal B_*-1$ by expanding around the constant terms. After extracting the indicated monomial $q^{c+eb+E_\rho-1-e}$ of the reference, the sum of absolute errors assigned to it is bounded by
$$
 M_{\rho,1}\Pi D_\rho\mathcal B_* \sum_{r\ge1}
       C^r(1+q)\left(\sum_{v\ge ra}q^v\right)
                  \left(\sum_{|u|\le20rp}q^u\right)q^{-12rj_\rho}.             \tag{25}
$$
Every term starts at degree at least $r(a-32p)\ge ra/2$. This proves the necessary formal convergence.

**Real bound.** At $q_0=e^{-t}$ with $t=o(1)$ and $at\to\infty$ the ratio of the product in (24) to $F_\rho$ is at most
$$
    q_0^{-sj_\rho}
       \prod_{i,\square\in\rho_i}\frac{1-q_0^{w+s}}{1-q_0^w}
                  \le \exp\big((1+o(1))spt\big),
          \qquad w=c+1-i-u_i+\mathrm{ct}(\square).
$$
Here $w\ge a-3p$, $1-q_0^s\le st$. The $L_j$ decrease in $j$ by pairing $U$ with $x/q$ and $V$ with $W$. By (23), $L_{J'}\le L_J\exp(O(r e^{-(a-3p)t}))$. Thus the absolute bound at the radius for all assigned errors relative to the reference expression, including the common scalar factors, is at most
$$
            \sum_{r\ge1}C^r \exp\big(-rat+(32+o(1))rpt+o(r)\big)
                                      =O(e^{-at/4}).                         \tag{26}
$$
Here $1-q$ is kept as a common factor, and the comparison concerns the values before coefficient extraction. For absolute values of the individual evaluated terms away from the real point we retain the decay from $\Pi$ as in Section 8.

## 7. Small indices and the use of the new width

Put $T_0=a^{19/10}$. We use the following rules.

1. At the new width retain all main terms. At a common width retain main terms with $K>T_0$ in (20).
2. For the errors of a common width use the reference at that width if $K_1>T_0$. Otherwise charge them to the reference at the new width, with the same $\rho$.
3. Also charge every main term of a common width with $K\le T_0$ to the new width. To do so use Section 6.1 on the additional factors in (18), with one unit of allowance in place of $r$. They have no column term and use at most two positive levels and one single-row series. Use (24) with $s=12$ and distinguish one $H_2$. Denote the original list in $\mathcal A$ by $\alpha$ and the enlarged list by $\rho$.

In rule 3 the $q$ shifts from $1-q^{j-1}$ are included in the cost of replacing the levels. The elementary bound $20p$ suffices, since old shifts are at most two per box, the new at most $12$ per box and $j-1\le p$. After the common monomial of the new-width reference is removed, the analogue of (25) uses
$$
                      C(1+q)q^{c-1}
                         \left(\sum_{|u|\le20p} q^u\right)q^{-12j_\rho}       \tag{27}
$$
in place of its sum. Indeed we can first place the distinguished generator at $q^{-2}$ as for a common-width reference. Rule 2 uses (25) times $q^{c-1}$. The widths are distinct and $c\ge a+1$. Thus their combined contribution in either bound uses at most the additional geometric factor $\sum_{c\ge a+1}q^{c-1}=q^a/(1-q)$. In particular all these charges begin at least $a/2$ beyond the corresponding reference monomial.

For a main term of the new width with $K\le 2T_0$, the answer including its assigned terms is
$$
                      (1+o(1)) M [q^K]\, Q D_\rho.                            \tag{28}
$$
This means exact zero when the displayed coefficient vanishes. To check it, after factoring off the reference monomial bound the errors by (25), (27) and their summed versions. The main correction is bounded by $M(1+q)\Pi D_\rho(\mathcal B_*-1)$. For main terms other than (21) only this last bound is needed. After removing $M\Pi D_\rho$, the remaining nonnegative majorants start at $a/2$ or later. At $\xi=\exp(-a^{-19/20}/2)$ their sum is $O(\exp(-c_0 a^{1/20}))$ for an absolute $c_0>0$. Indeed $T(\xi)=O(a^{19/20}\exp(-(1-3/64)a^{1/20}/2))$, and in (25) the cost-$r$ geometric tail has net delay at least $ra/2$, with only polynomial losses in $a,r$ beyond $C^r$. The same estimate covers (27) including the sum over widths.

For each monomial in $D_\rho$ let $n\le 2T_0$ be the remaining index. An error needs $n\ge a/2$. The partition inequalities used in Section 3 give $\mathsf p(n-v)\le3\xi^v\mathsf p(n)$ for $v\ge0$ and $Q_n\ge\mathsf p(n)/(3\sqrt n)$ in this range for large $a$. Thus all error bounds are uniformly negligible compared with the leading coefficient wherever they contribute. This proves (28).

There is one more possibility, since $b$ may be arbitrarily large. A charge from rule 2 or 3 can reach a new-width reference with $K_0>2T_0$. We record that every such charge uses
$$
                                     c\ge K_0/3 .                              \tag{29}
$$
For rule 2 use (22) and $K_1\le T_0$. For rule 3 use $K=B-c-b-E_\alpha+\kappa\le T_0$, $\kappa\ge0$ and $E_\rho\ge E_\alpha$ by containment. These give $K_0\le T_0+c+1$. The estimate below uses (29) before summing over these widths.

## 8. Large indices

For each retained main term of index $K>T_0$ (use (28) where it applies), put $Z=Z_{\rho,J}$ from (19). We claim that its contribution including assigned errors is
$$
 (1+o(1))\frac{M e^{tK}(1-e^{-t}) W_j(e^{-t}) Z(e^{-t})}
                       {\sqrt{2\pi}\,\sigma},\qquad
    -\frac{d}{dt}\log Z(e^{-t})=K,\qquad
            \sigma^2=\frac{d^2}{dt^2}\log Z(e^{-t}).                            \tag{30}
$$
Here only references have assigned errors. The solution is taken on the interval below. Every factor on the right is positive for $M>0$. All estimates are uniform along the sequences of (1). We give the details of the coefficient estimate, following [L, Section 7](../linear-area/Area.md#7-large-remaining-indices).

### 8.1. The circle of a list

We have $T_0<K\le B-b+2p=o(a^2)$ in the range of interest. With $u=1/t$ the solution of (30) lies in
$$
          c_1 K/(p+\sqrt K)\le u\le C_1\sqrt K,\qquad
                         u\gtrsim a^{9/10},\qquad u=o(a).                       \tag{31}
$$
Indeed on the whole interval for fixed $c_1,C_1>0$, $t=o(1)$ and $at\to\infty$. At $q=e^{-w}$ on $|w-t|\le t/2$ the logarithm of the correction factor $Z/(\Pi D_\rho)$ is analytic and bounded by
$$
                             O((u+p)e^{-(a-3p)t/2})=o(u).
$$
Expand each logarithm at one and sum the two geometric tails in $Q_G$. The same bound applies to arbitrary $\alpha,J'$ in the errors. Cauchy's estimates bound derivatives of orders $l=1,2,3$ by $o(u^{l+1})$ on the disk of radius $t/4$. Each inverse factor of index $h$ in $\Pi$ or $D_\rho$ costs at most $C_l u^l e^{-ht/4}$ in the corresponding log derivative, by the geometric logarithm. The negative first derivative and the second derivative at $t$ are positive, with contributions from $\Pi$ comparable to $u^2,u^3$ respectively, using $u\le h\le2u$ for lower bounds. The first derivative estimate gives existence for small $c_1$ and large $C_1$, and positivity of the second derivative gives uniqueness in this interval. We have
$$
              c_2 u^3\le\sigma^2\le C_2(u+p)u^2,\qquad
         \frac{(u+p)u^3}{\sigma^3}=o(1).
$$
The last assertion uses $p\le a/64$ and (31).

On $q=e^{-t+i\theta}$ Taylor expansion of $\log Z$ including the coefficient phase now gives a normalized Gaussian $e^{-\sigma^2\theta^2/2}+o(1)$ on bounded intervals of $\sigma\theta$. The other factors have the same limit as their values at $q_0=e^{-t}$ after normalization, since for every integer $l\ge1$,
$$
                \left|\frac{1-q^l}{1-q_0^l}-1\right|\le u|\theta| .
$$
For each inverse factor the normalized modulus is
$$
            \left(1+\frac{2q_0^h(1-\cos h\theta)}{(1-q_0^h)^2}\right)^{-1/2}.
$$
In particular the normalized $\Pi$ is bounded by $\exp(-c_3 u\min(1,u^2\theta^2))$ for $|\theta|\le\pi$. Use $u\le h\le2u$, first by the quadratic cosine estimate for $|\theta|\le1/u$, then uniform Riemann sums up to $10/u$, and finally the geometric sum bound $\pi/|\theta|$. The correction factors have relative modulus bounded by $\exp(o(u))$ by absolute logarithms, and by $\exp(o(u^3)\theta^2)$ on $|\theta|\le t/4$ since the first derivative is imaginary in the angular direction.

To retain the full variance for the main term, on $|\theta|\le t/(20\log a)$ include the hook factors with $h\le20u\log a$. In the modulus formula the increment inside the parentheses is $O(u^2\theta^2)$ and bounded below by a constant times $h^2q_0^h\theta^2/(1-q_0^h)^2$. The remaining hook variance is $o(u^3)$ by exponential decay. This gives the integrable bound $C\exp(-c_4\sigma^2\theta^2)$ on this arc including the at most two finite differences. Outside it the normalized integral is $O((1+u)^2\exp(-c_5u/\log^2 a))$. Fourier inversion proves (30) before the assigned errors.

### 8.2. Uniform bounds after assignment

For the errors compared with their own width, use the decay of $\Pi$ and the correction estimates at the **original** shapes $\alpha$ and counts $J'$. Their normalized hook modulus is at most one. Now apply the real branching bound (24) at $q_0$, and (26). After division by the reference value $M e^{tK}(1-q_0) Z(q_0)$ the absolute integral is bounded by
$$
      C e^{-at/4}\left(\int_{-t/4}^{t/4}(1+u|\theta|)
                    e^{-c_6 u^3\theta^2}\,d\theta+(1+u)e^{-c_7u}\right)
                           =O(e^{-at/4}u^{-3/2}).
$$
The ratio to the main integral is $O(e^{-at/4}\sqrt{1+p/u})=o(1)$. All expansions converge absolutely on this circle after keeping finite corrections intact. The level shifts at cost $r$ leave geometric decay by $a-32p>0$, also on smaller radii since the corrections with positive exponents remain bounded there at fixed parameters. Thus the estimates apply to the assigned formal coefficients.

Finally consider (29), on the circle for the receiving reference of index $K_0$. We may drop the angular decay altogether. Use the infinite continuation in (24), bounding every original correction and the inverse correction of the reference by $\exp(o(u))$ from the absolute logarithm estimate. Do not expand $\mathcal B_*$ at this radius. In rule 2 the explicit powers and the placement loss give a sum at most
$$
           \sum_{r\ge1} C^r e^{-r(a-32p)t}
$$
apart from $q_0^{c-1}$. In rule 3 the loss is at most $C\exp(32pt)$ apart from the same factor, by (27) using the maximum monomial shift. These estimates also follow by evaluating the bounded products before summing their monomial shifts. Even a factor polynomial in $a$ here is harmless. Summing $q_0^{c-1}$ over (29) costs $O((1+u)e^{-K_0t/3})$. Since $K_0/u\gtrsim u$ and $p/u=o(u)$, the resulting error, including polynomial factors for normalization by the reference integral, is exponentially small in $u$. This proves (30) with all the assigned errors.

## 9. Conclusion

The sum of (28) over the new-width main terms in its range and (30) over all remaining retained main terms gives a relative formula for $I_b$. Each displayed value is nonnegative, with zero interpreted exactly. The estimates are uniform after assignment to a list, so they may be summed even when the list count varies. In particular this proves (1).

For a noncolumn, the new width alone has positive leading expression under (3), by the argument for (4). For $B<B_*$, and for the stated exceptional value, every new-width leading expression vanishes. No retained common-width term can then have positive index. Indeed select one marked row and assign the others to levels as in rule 3, regardless of index. Its new list has $M_{\rho,1}>0$. The least extra cost from the common width is at least $a-32p$ by the same placement in (27) and the infinite continuation in (24). Thus a nonzero such contribution requires $B\ge B_*+a-32p$. Equivalently this follows directly by taking lowest degrees on both sides of the formal majorant. The same observation gives the exact first value since the correction factors in (19) and (25) start later. This proves (3) and completes Theorem 1. $\square$

These arguments control successive differences in the stated ranges. They leave the unrestricted conjecture and effective control of the asymptotic onset in (1) unresolved. No rank assertion about a canonical map is used.
