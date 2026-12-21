# Logarithmically many missing rows in the Foulkes comparison

Research draft of 20 December 2026. A transfer argument for ordinary Foulkes multiplicities has a cost that depends on the number $L$ of missing rows. We bound that cost by $8L\,5^L$ by choosing the size of each step from the remaining degree. This gives a comparison for a family with $L$ proportional to $\log a$, with growing residual area and source multiplicity. The unrestricted conjecture remains open.

## 1. An area bound

Work over $\mathbb C$, with $S^j$ denoting a symmetric power. Set $b=a+g$, $1\le g<a$. On a polynomial in $a$ vector arguments of degree $b$ each, send one letter from every old argument to each of $g$ new ones and then average,
$$
 M=\operatorname{Av}_{\mathfrak S_b}
         \prod_{i=1}^a\prod_{j=1}^g (u_j\cdot\partial_{v_i})
           : S^a(S^b V)\longrightarrow S^b(S^a V).
$$
This is the map for ordinary multiplicities used in [A recursive transfer](../nested-receivers/Nested.md), abbreviated RT. The canonical Foulkes--Howe map is a different map.

Let $L\ge2$ be an integer. For a partition $\lambda$ of $ab$ with at most $a$ rows, pad by zeros. Write
$$
 \begin{aligned}
 C&=L(L+1),& D&=8L\,5^L,& z&=2a-b,\\
 t&=g+2C,& P&=\sum_{i=2}^a(\lambda_i-t)_+ .
 \end{aligned}
$$
Thus $P$ counts the boxes below the first row after removing $t$ columns.

**Theorem 1.** Suppose
$$
 \begin{gathered}
    a\ge\max\{16L^3(4L+1),4D\},\qquad z\ge D+2L,\qquad
    \lambda_{a-L}\ge t,\\
           P<\min\left\{\frac{z^2}{8}-L,\ \frac{a^2}{4D}-L^2\right\}.
 \end{gathered}                                                       \tag{1}
$$
Then $M$ is injective on type $\lambda$. In particular
$$
              [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

**Growing height deficit.** Suppose $b/a$ has a limit strictly between one and two. For any fixed $0<\varepsilon<1$ we may take
$$
        2\le L\le(1-\varepsilon)\log_5 a .
$$
With the same column condition, the comparison holds eventually for
$P=o(a^{1+\varepsilon}/\log a)$. Indeed $D\le 8La^{1-\varepsilon}=o(a)$, and $z$ grows linearly. Section 6 gives a separate family where $b/a$ tends to two and the source multiplicity is at least $a/8+1$.

**Comparison with RT.** The earlier degree cost contains a factor $(L+1)^{L-2}$. Its sufficient degree requirement fails eventually when $L$ is proportional to $\log a$. The same transfer can use shorter sequences of steps on smaller groups. To choose them we keep track of two numbers at each stage, the amount still to be transferred and the degree available for it. The ratio of these numbers determines the next step. The resulting bound also has a version depending on the ratio of the original degrees.

## 2. The finite comparison

For $\rho>0$ put
$$
        F(\rho)=\frac{(1+\rho)^{1+\rho}}{\rho^\rho},
                \qquad R(\rho)=1+F(\rho).
$$
In particular $R(1)=5$. Choose $H>0$ real and an integer $D$ with
$$
  D\ge\lfloor 8L R(g/H)^L\rfloor,\qquad
  a\ge16L^3(4L+1),\qquad a\ge D+H+2L .                              \tag{2}
$$
Section 3 gives a second way of choosing $D$ from finite computations.

Use any cut $1\le t<a$. Set
$$
 \begin{aligned}
 \theta_i&=\min(t,\lambda_i),& \mu_i&=\lambda_i-\theta_i,
                   & P_j&=\sum_{i=2}^{j+1}\mu_i,\\
 d&=b-t,& I&=a-t-C+1-L .
 \end{aligned}
$$

**Theorem 2.** Suppose (2) holds and
$$
 \begin{aligned}
   \sum_{i=a-l+1}^a\theta_i&>l^2
                   &&(L<l\le\min(a,L+g)),\\
   P_k&<kI-\binom{k}{2}-L
                   &&\text{for some }1\le k\le \min(I,a-L),\\
   P_h&<h(d+1)-D\binom{h+1}{2}-L^2
                   &&\text{for some }1\le h\le a-L,\quad hD\le d .
 \end{aligned}                                                       \tag{3}
$$
Then the conclusion of Theorem 1 holds.

**Deduction of Theorem 1.** Set $H=g$. For $l=L+j$ the column sum is at least $jt$, which exceeds $l^2$ by $j(g-j)+(2j-1)L^2$. The choice $D=8L\,5^L$ gives $z\ge2(3C+L)$, so $I=z-3C+1-L\ge z/2$. Take $k=I$. The threshold is at least $z^2/8-L$.

For $h=\lfloor d/D\rfloor$ write $d=hD+r$ with $0\le r<D$. Here $d=a-2C\ge7a/8$ and $1\le h\le a-L$. Then
$$
 h(d+1)-D\binom{h+1}{2}
   =\frac{d(d-D)}{2D}+h+\frac{r(D-r)}{2D}\ge\frac{a^2}{4D}.
$$
Both prefixes are bounded by $P$, as required.

**Closer to twice the smaller degree.** A second form of (1) replaces $D$ by $D'=16L\,5^L$ throughout the area test. It suffices that
$$
    a\ge\max\{16L^3(4L+1),4LD'\},\qquad z\ge2(3C+L)
$$
with the same column condition. Indeed take $H=gL/(L+1)$. Then $a-H\ge a/(L+1)\ge D'+2L$. As shown in Section 3, $\log R$ is concave with derivative $(4/5)\log 2$ at one. Hence $8L R(1+1/L)^L\le 8L\,5^L 2^{4/5}<D'$. The same prefix calculations apply. In this version the required distance from twice the smaller degree is quadratic in $L$.

**Fixed ratios.** If $g/a\to\alpha\in(0,1)$ and $L$ is fixed, take any $\alpha<\beta\le1$ and $H=g/\beta$. With $D=\lfloor8L R(\beta)^L\rfloor$ and the column condition of Theorem 1, the choices $k=I$, $h=\lfloor d/D\rfloor$ suffice eventually whenever
$$
       \limsup P/a^2<\min\{(1-\alpha)^2/2,\ 1/(2D)\}.
$$
At small $L$, evaluating the finite costs can give much smaller values of $D$.

## 3. Choosing the steps

A stage with $p$ active positions has parameters $u,H>0$. It is to free $f=\lceil u\rceil$ of the receiving tests. The real number $H$ measures the degree reserved for changes in the number of free tests. Only the actual test counts and powers must be integers. Put $c_p=p(p+1)$.

At $p=1$ set
$$
            D_1(u,H)=4+2\lceil u/H\rceil .
$$
At $p\ge2$ choose numbers
$$
     0=u_0<u_1<\cdots<u_n=u,\qquad
     0<\delta_i=u_i-u_{i-1}<H .
$$
A round $i$ uses $q_i=\lceil u_i\rceil$ free tests and increases this count by $\Delta_i=q_i-q_{i-1}\le\delta_i+1$. Set $q_0=0$. A repeated ceiling is allowed. For each $1\le j<p$ use a smaller stage with parameters $(j,u_i,H-\delta_i)$. Its choices can be made independently. Define
$$
 \boxed{\quad D_p(u,H)=2c_p+
      \sum_{i=1}^n\left(p c_p+\sum_{j=1}^{p-1}D_j(u_i,H-\delta_i)\right).\quad}
                                                                         \tag{4}
$$
In (2) we may replace the lower bound on $D$ by $D\ge\max_{1\le p\le L}D_p(g,H)$ for any such choices. Sections 4 and 5 justify this assertion. We first give a uniform bound.

**Lemma 3.** There are choices with
$$
                 D_p(u,H)\le8p\,R(u/H)^p.                             \tag{5}
$$

**Proof.** Write $\rho=u/H$, $F=F(\rho)$, $R=R(\rho)$ and $w=\log(1+1/\rho)$. Choose
$$
       \eta=R/F,\qquad
       \delta=\frac{\eta H}{p-1+\eta},\qquad n=\lceil u/\delta\rceil .
$$
Work backwards from $u$, taking $u_{n-h}=u-h\delta$ for $0\le h<n$. The first step may be shorter. The ratio at the smaller stage reached $h$ steps from the end is at most
$$
             \frac{u-h\delta}{H-\delta}
                =\rho+\frac{\eta(\rho-h)}{p-1}.                      \tag{6}
$$

The choice of $\eta$ comes from the derivative of $\phi=\log R$. We have
$$
        \phi'(\rho)=w/\eta,\qquad
        \phi''(\rho)=\frac{F}{R}
                 \left(\frac{w^2}{R}-\frac1{\rho(1+\rho)}\right)<0 .
$$
Indeed $1/\sqrt{\rho(1+\rho)}=2\sinh(w/2)\ge w$. By concavity and (6), for each $1\le j<p$,
$$
 \begin{aligned}
    \sum_{i=1}^n R\left(\frac{u_i}{H-\delta_i}\right)^j
       &\le R^j\sum_{h\ge0}\exp\left(\frac{jw(\rho-h)}{p-1}\right)\\
       &\le R^j\,\frac{p-1}{j}\,\frac{\exp(w\rho)}{1-\exp(-w)}
        = R^j\,\frac{p-1}{j}\, F .
 \end{aligned}                                                       \tag{7}
$$
For the second inequality use $1-e^{-\tau w}\ge\tau(1-e^{-w})$ at $\tau=j/(p-1)$, along with $e^{\tau w\rho}\le e^{w\rho}$. Only the positive ratios in (6) enter the tangent estimate. The extension to an infinite series is made afterwards.

The bound (5) holds at $p=1$ since $R\ge2+2\rho$. This last inequality follows from $\log(1+1/\rho)\ge1/(1+\rho)$ and $e^v\ge1+v$. Induction and (7) bound the sum of all the smaller stages in (4) by
$$
       8(p-1)F\sum_{j=1}^{p-1}R^j=8(p-1)(R^p-R).
$$
Since $n\le1+p\rho$, the remaining cost is at most
$$
  c_p(2+p+p^2\rho)\le8\cdot2^p(1+p\rho)\le8R^p .
$$
For the middle inequality, $p(p+1)(p+2)\le8\cdot2^p$ follows by checking $p=2,3$ and using the successive ratio $(p+3)/p\le2$ thereafter. This proves (5). Since the costs are integers, rounding down the upper bound is valid.

## 4. The transfer and its degree requirements

We give the local induction, using two inputs from RT. This section records the degree requirements so that the choice of steps in (4) can be checked independently.

Let $p\le L$ positions $z_k$ be symmetric of degree $b$ and let $a-p$ outside points $v_i$ have degrees $d_i$. The $z_k$ lie in $W$ and each $v_i$ may lie in its own subspace. A polynomial $T$ satisfies $T\equiv0$ if all its multiples completing the degrees pair to zero with the tensor under study. Put $U=\prod_i v_i$ and $Z=\prod_k z_k$ in the symmetric algebra. Choose a linear form $x$ nonzero on each outside space. Write
$$
       X=x(U),\qquad w_k=x(z_k),\qquad
       \Phi=\prod_i x(v_i)^{e_i},\qquad e_i\ge c_p .
$$
For a form $P$ of degree $a$, $P_U$ denotes $Z\mapsto P(UZ)$ by polarization. Use the section $H_R^U$ of $P\mapsto P_U$ from [RT, Section 3](../nested-receivers/Nested.md#3-the-local-assertion). Its subscript $R$ here denotes an arbitrary degree-$p$ form. In coordinates dehomogenized along $x$, divide by $U$ and truncate at transverse degree $p$, then apply $R$. The constant term of the divisor is $X$. Consequently
$$
     (H_R^U)_U=R,\qquad H^U_{x^p}=x^a/X,\qquad
                X^{p+1}H_R^U(z^a)\text{ is divisible by }x(z)^{a-p}.
$$
A lift has degree $-1$ at each outside point. Only evaluations in an old position have denominators. The complementary projection is $Q_P^U=P-H^U_{P_U}$.

For $p+g$ forms of degree $a$ write
$$
 \mathcal A_p^U(P_1,\ldots,P_{p+g})
   =\sum_{\sigma:[p]\hookrightarrow[p+g]}
       \prod_{k=1}^p P_{\sigma(k)}(z_k^a)
       \prod_{l\notin\operatorname{im}\sigma} P_l(UZ).
$$
The hypothesis at a stage with $f=\lceil u\rceil\le g$, $r=g-f$, and an integer $s\ge0$ is
$$
 \Phi\,\mathcal A_p^U(P_1,\ldots,P_h,H_{R_1}^U,\ldots,
               H_{R_{p+f-h}}^U,(H_{x^p}^U)^{[r]})\equiv0
                            \qquad (0\le h\le p).                    \tag{8}
$$
Here $[r]$ indicates repeated arguments. Each $P_i$ is divisible by $x^s$, all $R_i$ are free, and (8) holds for every such $x$. At most $p$ lifts have old evaluations, so $c_p$ powers clear all denominators. Specializing some free tests to $x^p$ decreases $f$.

**Lemma 4.** Let $N=D_p(u,H)-c_p$. Assume (8), $a\ge16L^3(4L+1)$ and
$$
        d_i-e_i\ge N\quad\text{for every }i,\qquad a-s\ge N+H+2p .
                                                                         \tag{9}
$$
Then
$$
                 \Phi X^N\prod_{k=1}^p w_k^{s+r+N}\equiv0 .          \tag{10}
$$

**Initial identities.** For $p=1$ the derivative and interval calculation in [RT, Section 4](../nested-receivers/Nested.md#4-starting-the-recursion) uses $2(1+\lceil f/(a-s-1)\rceil)$ extra powers on the outside. Indeed the derivative starts with $\Phi w_1^{b-1}\equiv0$, and the projection with a single raw test increases the allowed number of other letters from $e$ to $\min(e+a-s-1,a-s+f)$ at a cost of two powers. Since $f\le u+1$ and $a-s-1\ge H+1$, this requires at most $2(1+\lceil u/H\rceil)=N$ powers. Increase exponents to (10).

For $p\ge2$ the list calculation in the same section gives
$$
                         \Phi X^{c_p}\prod_k w_k^{s+g+c_p}\equiv0 .  \tag{11}
$$
We take its exponent at the end of the list induction, before the increase to $C$ in RT. The list bound there is $p(p+1)-l(l+1)+v$ with $0\le v\le l^2$. Its largest value is $c_p$. The small symmetric calculation still uses the global scale $16L^2$ and the global lower bound on $a$. Thus the reduction in the power of $X$ does not change the diagonal dominance requirement.

## 5. Returning positions and completing the proof

**One round.** Use induction on $p$ in Lemma 4. For round $i$, put $q=q_i$, $r'=g-q$, $\Delta=\Delta_i$. At entry the current outside power $E$ is $c_p$ plus the cost of all preceding rounds in (4). By (11) or the preceding round we have the following statement at $j=p$,
$$
 \mathcal V_j(E):\qquad
   \Phi X^E\prod_{k\in J} w_k^{s+r'+E+\Delta}
                 \prod_{k\notin J} w_k^{s+r'+E}\equiv0
                                    \qquad (|J|=j).                  \tag{12}
$$
For $j=p-1,\ldots,1$ let $D'=D_j(u_i,H-\delta_i)$, $N'=D'-c_j$. We claim
$$
              \mathcal V_{j+1}(E)\ \Longrightarrow\
                                  \mathcal V_j(E+c_p+D').           \tag{13}
$$

Set $K=E+c_p$, $s'=s+K+\Delta$. Write $T$ for the product of the $p-j$ positions to be returned to the outside, $Y=x(T)$ and $B=UT$. We will use (8) on the remaining $j$ positions, with outside factor
$$
                \Phi'=\Phi X^K Y^{s+K+c_j+r'} .                     \tag{14}
$$

To see this, take $p-j$ exterior tests divisible by $x^{s+K}$ in (8), another $h\le j$ divisible by $x^{s'}$, then $j+q-h$ free lifts and $r'$ fixed lifts. Multiply by $X^K$. If an exterior test reaches a receiver, at least $j+1$ marks get tests that supply at least $s'$ first letters, since $a-p\ge s'$. All marks get at least $s+K$ and at least $\max(0,r'-p)$ additional first letters from fixed receivers. As $c_p\ge p$, (12) at $j+1$ kills this term after using $X^{c_p}$ to clear denominators. Thus all exterior tests occupy old positions. By symmetry fix them on $T$. Their arbitrary quotients by $x^{s+K}$ give all multipliers there, leaving the factor $\Phi X^K Y^{s+K}$.

We recall the conversion to (14) from [RT, Section 5](../nested-receivers/Nested.md#5-passing-to-a-smaller-group). Successive division gives $H^U_{H^T_R}=H^B_R$ and $H^U_{x^p}=YH^B_{x^j}$. Factor out $Y^{r'}$ and multiply by $Y^{c_j}$. Prescribe $h$ projections $Q_D^B=D-H^U_{H^T_{D_B}}$, with $D$ a raw test divisible by $x^{s'}$ or an old lift $H_G^U$. The new denominators require at most $h(j+1)\le c_j$ powers of $Y$. Here $D_B$ is polynomial in the outside points and equals $G_T$ for an old lift.

Descending in $h$, split the other free lifts as $Q_{H_G^U}^B+H^B_{G_T}$. More than $j$ projections give zero since each must occupy an old position. Terms with more than $h$ vanish by induction with the free arguments specialized to $G_T$. In the remaining term remove the $j+q-h$ restrictions $G_T$ by transposition. Each point of $T$ initially has $b-s-K-c_j-r'+j-h$ letters, leaving at least $a-s-K-c_j+1\ge p$ before the last receiver. Each receiver starts at $j$ and has at most $p-1$ letters before each transfer. Hence the two-position transfer is injective at each step. Expanding each raw test into its projection and lift gives (8) with (14), shift $s'$ and $q$ free tests.

**Degree verification.** At this step $K+c_j+N'\le N$ by (4). Every old outside point has at least $N'$ remaining degrees after adding $K$. Each returned point has $b-s-K-c_j-r'\ge N'$ remaining degrees. Both kinds have outside powers at least $c_j$. For the smaller stage,
$$
 \begin{aligned}
   a-s' &\ge N-K+H+2p-\Delta\\
         &\ge N'+(H-\delta_i)+2j .
 \end{aligned}
$$
Here $\Delta\le\delta_i+1$ and $j\le p-1$. These estimates also give $a-p\ge s'$ and $a-s-K-c_j+1\ge p$. With $v$ of the $h$ projections from old lifts, the degrees on $U$ and $T$ are respectively
$$
                  e_i+K+h-j-v,\qquad s+K+c_j+r'+h-j .
$$
Substitution of all the remaining restrictions raises only the second degree, to $s+K+c_j+g\le b$. The polynomial expansions are therefore permitted.

The smaller conclusion gives
$$
        \Phi X^{K+N'}Y^{s+K+c_j+r'+N'}
              \prod_{k\in J} w_k^{s+K+\Delta+r'+N'}\equiv0 .
$$
Increase the exponents on $U$ and the active marks by $c_j$ to obtain (13). The charges for the two groups are $c_p$ and $c_j$ respectively.

**End of a round.** After reaching $j=1$ put $K=E+c_p$ with the current $E$. Use $p$ raw tests divisible by $x^{s+K}$, $q$ free lifts and $r'$ fixed lifts, and multiply by $X^K$. Any lift on an old position gives at least $a-p\ge s+K+\Delta$ letters there. As above this term vanishes by $\mathcal V_1(E)$. The remaining assignments give
$$
        \Phi X^K\prod_k w_k^{s+K+r'}\prod_{l=1}^q R_l(Z)\equiv0.
$$
In transposing these $q$ restrictions each donor still has at least $a-s-K+1\ge p$ letters before the last empty receiver. This removes the free factors. The total increase in $E$ for the round was
$$
                 c_p+\sum_{j=1}^{p-1}(c_p+D_j(u_i,H-\delta_i)).
$$
In particular $K\le N$ at the end of each round. Equation (4) gives $E=N$ at the end of the last round, proving Lemma 4.

**Proof of Theorem 2.** We specify how the two prefix tests enter. Apply the [column separation and extraction estimate in RT](../nested-receivers/Nested.md#2-input-from-the-column-argument). A lost highest vector gives a nonzero tensor with $p\le L$ symmetric marks of degree $b$ on $W=\mathcal E\oplus V$ and outside degrees at least $d$ on $V$. It has $V$ type $\mu$ and total $\mathcal E$ degree at most $p^2$. The column condition in (3) prevents any receiver from moving outside in this smaller average.

The initial projection argument of [RT, Section 3](../nested-receivers/Nested.md#3-the-local-assertion) gives (8) with $s=0$, $f=g$, $\Phi=X^{c_p}$. Indeed $c_p\le C$ clears the old evaluations. At a first failed removal of an ordinary restriction the minimum remaining degree is at least $d-C-g+1=I+L$. The receiver starts with at most $p$ letters on $V$. The extraction estimate forces a prefix at least $kI-\binom{k}{2}$, contradicting the upper bound $P_k+p$ in (3). The same test directly excludes $p=0$.

Choose $u=g$. By Lemma 3, or by the finite choice following (4), we have $N+c_p\le D$. Since $d\ge D$, (9) holds. Increase the outside and marked powers in (10) to $D$. The result says that extracting $D$ letters from every position into one common receiver kills the tensor. Every supporting type on $W$ contains $\mu$ with at most $p^2$ extra boxes, by restriction to $V$ and the Littlewood--Richardson rule. Its prefix below row one through row $h+1$ is at most $P_h+p^2$. The extraction estimate with the empty receiver requires at least $h(d+1)-D\binom{h+1}{2}$. This contradicts the last test in (3).

## 6. A family of positive multiplicities

For every $L\ge2$ take
$$
 \begin{aligned}
  D&=8L\,5^L,& a&=4LD,& b&=2a-2D,& m&=a-L,\\
  t&=a-2D+2C,& S&=aL/2,&
  \lambda&=\big(ab-(m-1)t-S,\ t+S,\ t^{m-2}\big).
 \end{aligned}                                                       \tag{15}
$$
Then $L/\log a\to1/\log5$, $b/a=2-1/(2L)$ and
$$
                \frac a8+1\le [s_\lambda] h_a[h_b]
                                \le [s_\lambda]h_b[h_a].            \tag{16}
$$

Indeed $a=32L^2 5^L\ge16L^3(4L+1)$ for $L\ge2$, by induction. The parts are ordered since $a(b-t)>2S$. We have $P=S=2L^2D$, $z=2D$, and $D>4L^2+2$. Thus $S<D^2/2-L$ and $S<4L^2D-L^2$. Theorem 1 applies.

For the lower bound use the [highest vectors in RT, Section 7](../nested-receivers/Nested.md#7-families-beyond-the-previous-ratio-bound) with $J=a/8$, $c=2L-2$. Then $4J=a/2\le m$, $t+c+4J\le b$ and $2Jc+4J=S$. More explicitly take an initial minor of height $m$ to the even power $t$ and binary brackets on $2J$ disjoint pairs to the even power $c$. Pad each slot to degree $b-4J$ by its first coordinate and average. This highest vector is nonzero on generic real points with positive first coordinates.

Write $x_i,y_i$ for the first two coordinates and $P_d'=\sum_{i<j}(y_i/x_i-y_j/x_j)^d$. Multiply the common vector by
$$
            \left(\prod_i x_i^{4J}\right)
                 (P_2')^{2J-2l}(P_4')^l,\qquad 0\le l\le J .
$$
The denominators cancel. Translation invariance gives the highest equations and the second weight becomes $t+S$. Cancel the common nonzero polynomial to test independence. At $x_i=1$ with exactly $j$ ones among the $y_i$ and all other entries zero, $P_2'=P_4'=j(a-j)$. For $1\le j\le J+1$ these values are distinct. The evaluation matrix is Vandermonde after scaling and reversing columns.

**Separation from the preceding test.** For $L\ge8$ the family misses the finite test of RT at every cut. Any smaller deficit parameter $L'<L$ fails its column inequality at $l=L'+1$. For $L'\ge L$ the old required degree is at least
$$
           (L+1)^{L-2}\big(C+L(3C+4L+2)\big)>32L^2 5^L .
$$
The lower bound follows from the old recursion starting at its second term. The strict inequality holds at eight and persists because the left side grows by a factor exceeding $L+2$ and the right side by $5(1+1/L)^2$. This compares sufficient tests. It does not exclude other proofs for these partitions.

## 7. A finite calculation with four missing rows

For an exact calculation we may take $\eta=5/4$ at every stage of (4), keeping the same formula for $\delta$ as in Lemma 3. This is an admissible rational choice for every positive ratio. The proof of (5) uses the varying $\eta$ of Lemma 3. Only the directly computed costs enter the example here.

Take $H=g$. At $p=4$ the four endpoints divided by $g$ are $2/17,7/17,12/17,1$. The smaller costs in (4) depend only on the indicated ratio, by homogeneity of the steps. With the same rule at every smaller size, we obtain
$$
   \begin{array}{c|rrr|r}
    u_i/(H-\delta_i)&D_1&D_2&D_3& 4c_4+D_1+D_2+D_3\\ \hline
     2/15   &6&30&96&212\\
     7/12   &6&50&190&326\\
     1      &6&52&312&450\\
     17/12  &8&74&502&664
   \end{array}
$$
Adding $2c_4=40$ gives $1692$. The root costs for $p=1,2,3$ are $6,52,312$, so $D=1692$ suffices. The [finite computation](schedule.py) gives these values directly.

Set $a=100000$, $b=187500$, $t=87540$. For
$$
       \lambda=(9994437700,\ 2087540,\ 87540^{99994})
$$
the residual area is $2000000$. We have $D+H+2L=89200$ and the column test follows as in Section 2. At $k=12437$, $h=59$ the thresholds in (3) are $77345699$ and $2902843$. The construction of Section 6 with $J=20000$ and $c=48$ gives
$$
                      20001\le [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
$$

For comparison, a cut $t'$ passing the RT column test at $L=4$ has $gt'>(g+4)^2$, so $b-t'\le a$. With the old order $9280$, even $h(a+1)-9280\binom{h+1}{2}$ has maximum $489610$. The second part alone leaves more than this after any cut $t'<a$. Smaller deficit parameters fail the column condition, and the preceding degree requirement at $L'=5$ already exceeds $a$ and increases thereafter.

The [guide](README.md) and [internal review](REVIEW.md) give the calculations and their scope. The column requirement and residual area restriction remain substantive, including in the logarithmic range.
