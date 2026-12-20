# A recursive transfer for Foulkes multiplicities

Research draft of 20 December 2026. For any fixed $L\ge2$ missing rows we give a region of quadratic residual area at every fixed limiting degree ratio between one and two. A local induction permits different powers on the outside positions. The area constant decreases rapidly with $L$. The general conjecture remains open.

## 1. The result

Write $b=a+g$ with $1\le g<a$ and use symmetric powers $S^j$ over $\mathbb C$. Consider the ordinary comparison map
$$
 M:S^a(S^b V)\longrightarrow S^b(S^a V),\qquad
 M=\operatorname{Av}_{\mathfrak S_b}
                \prod_{i=1}^a\prod_{j=1}^g(u_j\cdot\partial_{v_i}).
$$
Each new position receives one letter from each old one before averaging.

Choose an integer $L\ge2$ and define constants depending only on $L$,
$$
 \begin{aligned}
 C&=L(L+1),\qquad N_1=4L+2,\\
 N_p&=C+L\left(C+\sum_{j=1}^{p-1}(2C+N_j)\right)
                                      &&(2\le p\le L),\\
 D&=C+N_L .
 \end{aligned}                                                       \tag{1}
$$
Let $\lambda\vdash ab$ have at most $a$ rows, padded by zeros. Cut after $t$ columns with $1\le t<a$. Put
$$
 \begin{aligned}
    \theta_i&=\min(t,\lambda_i),&\mu_i&=\lambda_i-\theta_i,
                &P_j&=\sum_{i=2}^{j+1}\mu_i,\\
    d&=b-t,&I&=a-t-C+1-L,
                &\delta&=\lceil g/L\rceil,\quad u=\lceil g/(2L)\rceil .
 \end{aligned}
$$

**Theorem 1.** Assume
$$
 \begin{gathered}
 a\ge16L^3(4L+1),\qquad a\ge N_L+(L-1)\delta+u+2L,\\
 \sum_{i=a-l+1}^a\theta_i>l^2\qquad(L<l\le\min(a,L+g)).
 \end{gathered}                                                       \tag{2}
$$
Suppose both tests hold, possibly at different indices,
$$
 \boxed{\begin{aligned}
  P_k&< kI-\binom{k}{2}-L && (1\le k\le\min(I,a-L)),\\
  P_h&< h(d+1)-D\binom{h+1}{2}-L^2 && (1\le h\le a-L,\ hD\le d).
 \end{aligned}}                                                      \tag{3}
$$
Then $M$ is injective on type $\lambda$, giving $[S^a(S^b V)]_\lambda\le[S^b(S^a V)]_\lambda$.

**Corollary 2.** Suppose $L$ is fixed, $a\to\infty$ and $g/a\to\alpha$ with $0<\alpha<1$. Set $t=g+2C$ and suppose $\lambda_{a-L}\ge t$. The ordinary multiplicity comparison holds eventually if
$$
             \limsup\frac{\sum_{i=2}^a(\lambda_i-t)_+}{a^2}
                <\min\left\{\frac{(1-\alpha)^2}{2},\frac1{2D}\right\}.
                                                                         \tag{4}
$$

**Proof.** For $l=L+j$ the column sum is at least $jt$ and $jt-l^2=j(g-j)+(2j-1)L^2>0$. The second degree bound in (2) follows eventually from
$$
              (L-1)\delta+u+2L\le(1-1/(2L))g+3L .
$$
Taking $k=I$ and $h=\lfloor d/D\rfloor$ in (3) gives the two limiting coefficients in (4), since $d=a-2C$. The residual area bounds both prefixes.

**A finite bound near two.** The following version also works for moving ratios. Put $z=2a-b$ and take the same $t=g+2C$, $\lambda_{a-L}\ge t$. Suppose
$$
       a\ge\max(16L^3(4L+1),\,2L(N_L+3L),\,4D),\qquad
                                  z\ge 2(3C+L).
$$
It suffices that
$$
         \sum_{i=2}^a\mu_i<\min\left(\frac{z^2}{8}-L,\,
                                           \frac{a^2}{4D}-L^2\right).
$$
Indeed the preceding estimate gives (2) uniformly in $g$. We have $I\ge z/2$. For $h=\lfloor d/D\rfloor$, writing $d=hD+r$ with $0\le r<D$ gives
$$
         h(d+1)-D\binom{h+1}{2}
            =\frac{d(d-D)}{2D}+h+\frac{r(D-r)}{2D}
            \ge\frac{a^2}{4D},
$$
since $d\ge7a/8$ and $D\le a/4$. In particular the distance $2a-b$ can stay fixed as $a$ grows, with the stated restriction on residual area.

**What changes.** We use $M$ for ordinary multiplicities. This is distinct from the canonical Foulkes--Howe map. The preceding draft [Splitting the receivers](../split-receivers/Split.md), abbreviated SR, holds some receiving tests fixed in one direction. Each time it returns a marked position to the other group, it still pays for the entire free group, except at the last position. Here a new call of the argument on fewer active positions allows us to pay for just the increase in the free group. Equally important, the returned positions start with different powers of the fixed direction. We keep those powers as individual parameters.

The price appears in (1). At $L=3,4,5$ the constants $D$ are $732,9280,140370$. For large $L$ this is a restriction on area, even though the ratio endpoint stays at two. The finite theorem can still apply beyond the area test by using shorter prefixes.

## 2. Input from the column argument

We describe the reduction to local equations. We use [SR, Sections 2 and 3](../split-receivers/Split.md#2-reduction-to-a-smaller-average) and the extraction bound of [Several missing rows, Lemma 2](../several-free-slots/Several.md#2-a-receiver-that-already-contains-letters). None of their main theorems is assumed.

Suppose $M$ loses a nonzero highest vector. Separate the first $t$ columns from the rest, using the Cartan inclusion on slot labels and independent alphabets $\mathcal E,V$. Identifying the alphabets takes the leading product of minors to the leading product of type $\lambda$ and is an isomorphism on that copy. The transfers respect this identification. In each monomial any $l$ old positions carry at least the last $l$ parts of $\theta$ in letters of $\mathcal E$, and each position carries at most $t$ of them.

Choose $m\le L$ maximal such that some monomial has at most $m^2$ letters of $\mathcal E$ on $m$ old positions. Minimize that total $e$ for this $m$. Group these marks with the receivers and take output $\mathcal E$-degree $e$ inside the group. If $j>0$ receivers were outside, the $m+j$ old roles inside started with at most $e+j(m+j)\le(m+j)^2$ letters of $\mathcal E$. This violates maximality or (2). Minimality now excludes incoming letters of $\mathcal E$. A nonzero outside coefficient gives
$$
           F\in S^m(S^b W)\otimes\bigotimes_{i=1}^{a-m} S^{d_i}V,
       \quad W=\mathcal E\oplus V,\quad d_i\ge d,\quad F\ne0.         \tag{5}
$$
It has type $\mu$ on $V$, total $\mathcal E$-degree $e\le m^2$, and is killed by the transfers followed by averaging just the inside roles.

The cited extraction bound says that if donors of degrees at least $d_0$ each give $q$ letters to a receiver starting with $v$, any type $\gamma$ in the kernel has
$$
       \sum_{i=2}^{j+1}\gamma_i\ge j(d_0+1-v)-q\binom{j+1}{2}
                                                                         \tag{6}
$$
when there are at least $j$ donors and $v+(j-1)q\le d_0$. It follows by bounding the $i$th smallest first-letter exponent by $v+iq-1$ in the indicated range and using Pieri on the remaining letters. We also use the two-position rule. Taking one letter from a donor of strictly larger degree than the receiver is injective by the lengths of the two-slot $\mathfrak{sl}_2$ strings.

**Use of the first prefix.** In the initial projection argument below, one transposes restrictions to add one letter per ordinary position to each of $g+c$ receivers starting in degree $m$, where $0\le c\le m$. Each donor starts in degree $d_i-C+c$. At a first failed receiver the minimum degree is at least $d-C-g+1=I+L$. The remaining $V$ types of the donors are contained in $\mu$ by splitting off the other letters before contraction and using Littlewood--Richardson. The receiver adds at most $m$ boxes to their prefix. But (6) with $q=1$ requires a prefix at least $kI-\binom{k}{2}>P_k+m$. This proves that the restrictions can be removed. The same estimate directly on the original transfers excludes $m=0$.

## 3. The local assertion

Consider any $1\le p\le L$ active symmetric positions $z_i$ of degree $b$ and $a-p$ outside points $v_i$ of degrees $d_i$. All active points are in $W$. Each outside point can have its own fixed subspace of $W$. Write $U=\prod_i v_i$ and $Z=\prod_i z_i$ in the symmetric algebra. For a test $P$, write $P\equiv0$ when all products with multipliers completing the degrees pair to zero with the given tensor. This notation applies to polynomials and is preserved by multiplication within the remaining degrees.

Choose a linear form $x$ nonzero on each outside space. Write
$$
       X=x(U),\quad w_i=x(z_i),\qquad
              \Phi=\prod_i x(v_i)^{c_i},\qquad c_i\ge C .
$$
The $c_i$ can be different. For a degree-$a$ form $P$ let $P_U(Z)=P(UZ)$ by polarization. Use the section of [SR, Section 3](../split-receivers/Split.md#3-fixed-and-free-tests),
$$
       \widetilde{J_U(G)}
          =[\widetilde G/\widetilde U]_{\le p},\qquad
          H^U_R=R\circ J_U,\qquad Q_P^U=P-H^U_{P_U}.               \tag{7}
$$
Set a generator with $x$-coordinate one equal to the scalar one, keeping the generators of $\ker x$. This is the tilde operation. The division is a truncated power series with constant denominator $X$. Thus $(H^U_R)_U=R$, $(Q_P^U)_U=0$ and $X^{p+1}$ clears the coefficients. For constant $R,P$ the degrees of $H,Q$ at each outside point are $-1,0$. An old evaluation $H_R^U(z^a)$ is divisible by $x(z)^{a-p}$ after clearing. In particular $H_{x^p}^U=x^a/X$. These hold by truncation at transverse degree $p$.

For a list of $p+g$ degree-$a$ forms use the sum
$$
 \mathcal A_p^U(P_1,\ldots,P_{p+g})
    =\sum_{\sigma:[p]\hookrightarrow[p+g]}
       \prod_{i=1}^pP_{\sigma(i)}(z_i^a)
       \prod_{j\notin\operatorname{im}\sigma}P_j(UZ).                \tag{8}
$$
Let $0\le f\le g$, $r=g-f$, $s\ge0$. Our hypothesis, for every $x$ as above and every $0\le j\le p$, is
$$
 \boxed{\ \Phi\,\mathcal A_p^U\big(P_1,\ldots,P_j,
               H^U_{R_1},\ldots,H^U_{R_{p+f-j}},
                      (H^U_{x^p})^{[r]}\big)\equiv0 .\ }            \tag{9}
$$
Here $[r]$ indicates $r$ copies, $R_i$ are arbitrary degree-$p$ forms, and each $P_i$ is any degree-$a$ form divisible by $x^s$. The outside degrees are $c_i+j-p$. Only old evaluations of lifts require denominators, and $p(p+1)\le C$. Reducing $f$ is always allowed by specializing extra arguments to $x^p$.

**Lemma 3.** Assume (9) and
$$
       d_i-c_i\ge N_p\quad\text{for each }i,\qquad
              a-s\ge N_p+(p-1)\delta+u+2L .                         \tag{10}
$$
Under $1\le g<a$ and $a\ge16L^3(4L+1)$ we have
$$
                       \Phi X^{N_p}\prod_{i=1}^p w_i^{s+r+N_p}
                                  \equiv0 .                         \tag{11}
$$
No type restriction is used within this lemma.

**Initial use.** For (5) take $p=m$, $\Phi=X^C$, $s=0$, $f=g$. On pure powers the inside transfer equation is $\mathcal A_m^U\equiv0$. As in SR, first prescribe $j$ projections $Q_P^U$ and multiply by $X^C$, allowed since $C+g\le d$ by (3). Descend in $j$ from $m$, expanding each other test $G=Q_G^U+H^U_{G_U}$. More than $m$ projections give zero since none can be a receiver. Terms with more than $j$ projections vanish by induction with the other arguments specialized to $G_U$. Section 2 removes those restrictions from the remaining term with $c=m-j$. Expansion of the protected forms into projection and lift now gives (9). Condition (10) follows from (2) and $d\ge D$.

## 4. Starting the recursion

**One active position.** Write $w=x(z)$ when $p=1$. With all tests fixed at the first letter, (9) gives
$$
                             (\Phi/X) w^b\equiv0.
$$
Differentiate in $x$ along an arbitrary linear form $y$, holding all completion polynomials fixed. With $X_i=\prod_{j\ne i}x(v_j)$ this gives the polynomial identity
$$
 X\partial_{x,y}\big((\Phi/X)w^b\big)
      -\left(\sum_i(c_i-1)y(v_i)X_i\right)(\Phi/X)w^b
                       = b\Phi w^{b-1}y(z).
$$
Both terms on the left vanish in the pairing, so $\Phi w^{b-1}\equiv0$. Multiplication by $X$ here permits any outside exponents $c_i$.

For an allowed form $P$, subtract from (9) at $j=1$ the version at $j=0$ with one free argument set to $P_U$. This uses polynomial coefficients. The projection must occupy the old role. The free receiving factors span degree $f$ and the fixed ones give $w^r$. Thus
$$
                         \Phi w^r Q_P^U(z^a)\equiv0 .
$$
Suppose $\Phi X^k w^{b-e}\equiv0$, initially with $k=0$ and $e=1$. Choose $j=\min(f,e-1)$. Complete the projected equation with $w^{f-j}$ and arbitrary degree-$j$ forms at $z$, multiplying also by $X^{k+2}$. The two extra powers clear the denominator of $H^U_{P_U}$. The lifted term has at least $a-1+g-j\ge b-e$ first letters and hence vanishes. Varying the raw $P$ and the completion gives the update
$$
                    (k,e)\longmapsto(k+2,\min(e+a-s-1,a-s+f)).
$$
This is the interval argument of [SR, Section 6](../split-receivers/Split.md#6-recovering-an-interval-at-the-last-position). After $1+\lceil f/(a-s-1)\rceil\le 1+2L$ updates, $b-e=s+r$. The outside cost is at most $N_1$. Increasing all the indicated powers as in (11) proves the base case.

**Several active positions.** For $p\ge2$ we first obtain
$$
                       \Phi X^C\prod_i w_i^{s+g+C}\equiv0 .          \tag{12}
$$
We use the list argument of [SR, Lemma 3](../split-receivers/Split.md#4-extracting-in-a-fixed-direction) with two changes. We give the details of both since $Lg$ can now exceed $3a$.

First, in the small calculation on $l\le p$ symmetric donors the scale of a nonempty transverse list of size $i$ is $1/(\omega\binom ai)$ with $\omega=16L^2$. Each receiver has $a-l$ first letters supplied from outside. Test total transverse size at most $l^2$, retaining outputs with at least $g$ pure positions. After removing $g$ pure positions the input and retained output bases agree. Use normalized orbit averages and divide by the coefficient of moving only first letters. With output weights over input weights the sum from each retained array of transverse transfers is
$$
                       \omega^{v-c}\prod_j\binom a{h_j}^{-1},
$$
where $v$ initially nonempty donor lists were emptied, $c$ receivers are nonempty and their list sizes are $h_j$. This is the [falling factorial cancellation](../several-free-slots/Several.md#6-counting-exchanges-among-the-movable-slots) with the new scale.

Arrays whose columns are empty or move only one singleton list contribute a diagonal term $T_0$. After fixing all other columns these simple choices contribute at most $T_0$. Charge each emptied singleton a factor $\omega$ and an emptied longer list at most $4L$ per edge. With $\rho=l/a$, the remaining choices per receiver have sum bounded by
$$
 \frac{\rho}{4L}+\sum_{j=2}^l\omega^{j-1}\frac{\binom lj}{\binom aj}
       \le\frac{\rho}{4L}+\frac{\omega\rho^2}{1-\omega\rho}
       \le\frac{\rho}{2L}.
$$
The last inequality follows from $a\ge16L^3(4L+1)$. The total column sum is at most $T_0\exp(g\rho/(2L))\le T_0\exp(1/2)<2T_0$. Strict column diagonal dominance gives injectivity. The case $l=0$ is immediate.

Second, the initial outside powers can differ. Take $j=p$ in (9) and make all remaining tests fixed. This gives (8) with $g$ copies of $x^a$ and the prefactor $\Phi X^{-g}$, interpreted by (9). As in SR, designate $l$ marked lists of total transverse size $v\le l^2$ and write
$$
                     B_l(v)=p(p+1)-l(l+1)+v .
$$
The list induction gives vanishing with prefactor $\Phi X^{B_l(v)}$ when the other lists have sizes at most $a-s-B_l(v)$. Indeed, test the other lists outside and total size $v$ with at least $g$ pure positions inside. If $j$ receivers move outside, put $h=l+j$. Count transverse letters from inside marks to outside receivers by $c_1$, from outside marks to inside receivers by $c_2$, and from $U$ to inside receivers by $c_3$. Then
$$
     v'=v+c_1-c_2-c_3\le h^2,\qquad
                 B_l(v)-B_h(v')\ge j+c_2+c_3
$$
because $c_1\le jh$. This covers both the increase of at most $j+c_2$ in an outside list and the loss of at most $j+c_3$ entire products $X$. No factor of $\Phi$ is lost. Any positive right side gives an earlier pair in decreasing $l$, increasing $v$ order. At zero the outside lists are fixed and the small calculation above applies. At $l=v=0$ increase $p(p+1)$ to $C$ to obtain (12).

## 5. Passing to a smaller group

We now prove the induction step of Lemma 3. Fix $p\ge2$ and assume the lemma for all smaller positive sizes. Use $L$ rounds with
$$
                f_i=\lfloor if/L\rfloor,\qquad r_i=g-f_i
                          \quad(0\le i\le L).
$$
At the start of a round the previous uniform marked exponent is $s+r_{i-1}+E$, initially with $E=C$ by (12). The previous outside factor is $\Phi X^E$. In round $i$ put $q=f_i$, $r'=r_i$ and $\Delta=f_i-f_{i-1}\le\delta$. Since $r_{i-1}=r'+\Delta$, we have the following assertion at $j=p$,
$$
 \mathcal V_j(E):\qquad
       \Phi X^E\prod_{k\in J}w_k^{s+r'+E+\Delta}
                 \prod_{k\notin J}w_k^{s+r'+E}\equiv0
                              \quad (|J|=j).                         \tag{13}
$$
All choices of $J$ are allowed by marked symmetry. We claim that for $1\le j<p$,
$$
                  \mathcal V_{j+1}(E)\ \Longrightarrow\
                                  \mathcal V_j(E+2C+N_j).           \tag{14}
$$
At each step we use the original $p$-position equations, specializing extra tests so just $q$ receiving tests are free.

**Forcing the assignments.** Write $T$ for the product of $p-j$ marks to be returned to the outside, $Y=x(T)$ and $B=UT$. Put
$$
                       K=E+C,\qquad s'=s+K+\Delta .
$$
Choose $p-j$ exterior tests divisible by $x^{s+K}$. Take $h\le j$ tests divisible by $x^{s'}$, then $j+q-h$ arbitrary lifts $H_G^U$ and $r'$ fixed lifts $H_{x^p}^U$. Multiply (9) by $X^K$.

At least $\max(0,r'-p)$ fixed lifts reach receivers and each contributes $x(Z)$. If an exterior test reaches a receiver, at least $j+1$ old marks get one of the other tests, each contributing at least $s'$ first letters since $a-p\ge s'$. All marks get at least $s+K$ from their old tests. With $C\ge p$ these counts meet (13) at $j+1$. The factor $X^C$ clears denominators before applying that assertion. Thus every exterior test must occupy an old role.

Their assignments are equal in the pairing by symmetry. Fix them on $T$. Their free quotients by $x^{s+K}$ give arbitrary multipliers there. With $P_1,\ldots,P_h$ denoting the other raw tests, we have
$$
  \Phi X^K Y^{s+K}
         \mathcal A_j^B(P_1,\ldots,P_h,H_{G_1}^U,\ldots,
             H_{G_{j+q-h}}^U,(H^U_{x^p})^{[r']})\equiv0 .           \tag{15}
$$
The degree at each point of $T$ is $s+K+g$. By successive truncation in (7),
$$
          H_{H_R^T}^U=H_R^B,\quad Q_{H_G^U}^B=H_{Q_G^T}^U,\quad
                              H^U_{x^p}=YH^B_{x^j}.
$$
Here $H^T$ goes from degree $j$ to degree $p$.

**Independent tests at the smaller size.** We verify that the new data for (9) are
$$
       \boxed{\ p'=j,\quad U'=B,\quad f'=q,\quad
          s'=s+K+\Delta,\quad \Phi'=\Phi X^K Y^{s+K+C+r'} .\ }       \tag{16}
$$
Factor $Y^{r'}$ from the fixed lifts in (15) and multiply by $Y^C$. First prescribe $h$ projections $Q_D^B$, where $D$ is a raw test divisible by $x^{s'}$ or an old lift $H_G^U$. Indeed expand
$$
                         Q_D^B=D-H^U_{H^T_{D_B}} .
$$
The restriction $D_B$ has polynomial coefficients, linear in each outside point for constant $D$ and equal to $G_T$ for an old lift. The $Y^C$ clears all $h$ new denominators since $h(j+1)\le C$. The resulting degrees are within the limits checked in Section 6.

Descend in $h$ as in [SR, Lemma 4](../split-receivers/Split.md#5-returning-one-position). Split each other free lift $H_G^U=Q_{H_G^U}^B+H^B_{G_T}$. More than $j$ projections give zero and the terms with more than $h$ vanish by induction, with the free arguments specialized to $G_T$. The remaining projected equation has $j+q-h$ restrictions to remove. Transposing them, each point of $T$ starts with degree $b-s-K-C-r'+j-h$. Even at the last receiver it still has
$$
               b-s-K-C-r'+j-h-(j+q-h-1)=a-s-K-C+1
$$
letters, at least $p$. Each receiver starts with $j$ letters and has at most $p-1$ before each step. Thus the two-position rule removes the restrictions. When the number of restrictions is zero this step is empty. Expanding each allowed raw test as its projection plus its lift gives (16).

**Recursive use.** The $j$ active marks remain symmetric. Apply Lemma 3 at size $j$ with (16). The resulting identity is
$$
       \Phi X^{K+N_j} Y^{s+K+C+r'+N_j}
                \prod_{k\in J} w_k^{s+K+\Delta+r'+N_j}\equiv0 .
$$
Increase the powers on $U$ and the active marks by $C$. This is (14). In particular the difference $\Delta$ between the two marked exponents has stayed unchanged throughout the return.

## 6. Closing the induction

**End of one round.** After (14) down to $j=1$, put $K=E+C$ with the current $E$. In the original (9) take $p$ tests divisible by $x^{s+K}$, $q$ arbitrary lifts and $r'$ fixed lifts, and multiply by $X^K$. If any lift occupies an old position it gives at least $a-p$ first letters there. At least $\max(0,r'-p)$ fixed lifts occupy receivers. As $a-p\ge s+K+\Delta$, the term vanishes by $\mathcal V_1(E)$ after clearing denominators with $X^C$.

The remaining assignments are equal in the pairing. The fixed receivers contribute $x(Z)^{r'}$. Allowing arbitrary quotients of the raw tests gives
$$
                \Phi X^K\prod_{j=1}^p w_j^{s+K+r'}
                              \prod_{l=1}^q R_l(Z)\equiv0 .
$$
Transpose the $q$ restrictions. The donors start with $b-s-K-r'$ letters, leaving at least $a-s-K+1\ge p$ before the final empty receiver. This removes the free factors. The result is the uniform statement for the next round with $E$ increased by $C$.

**Degree check.** The initial $E$ was $C$. Each round increases it by
$$
                      C+\sum_{j=1}^{p-1}(2C+N_j) .
$$
The final $E$ is exactly $N_p$ by (1). In particular just before (14) at level $j$ we have $E+2C+N_j\le N_p$. At the end of a round $E+C\le N_p$ before the final increase. Thus every exponent used on the original outside points fits.

For the smaller call, $K=E+C$ and $\Delta\le\delta$ give
$$
 \begin{aligned}
  a-s'&\ge N_p-K+(p-2)\delta+u+2L\\
       &\ge N_j+(j-1)\delta+u+2L .
 \end{aligned}
$$
The original outside slack after increasing by $K$ is at least $N_j$. Each returned point has exponent $s+K+C+r'$ with slack $b-s-K-C-r'\ge N_j$. All outside exponents in (16) are at least $C$. This proves (10) for the smaller call. It also gives $a-s-K-C+1\ge p$ before (14).

For clarity, with $h$ protected projections, $v$ of them from old lifts, the outside degrees after projection in (16) are $c_i+K+h-j-v$ on $U$ and $s+K+C+r'+h-j$ on $T$. Substituting the $j+q-h$ restrictions adds only to $T$, bringing its degree to $s+K+C+g\le b$. Hence the substitutions and the preceding polynomial expansions fit. At the end of a round (10) gives $a-p\ge s+K+\Delta$ and $a-s-K+1\ge p$. These estimates justify each use of a preceding identity with multipliers. The increases in (14) fit since $E+2C+N_j\le N_p$ and $a-s\ge N_p+\Delta$.

The final round has $f_L=f$, so the uniform conclusion is (11). This finishes the induction.

**Proof of Theorem 1.** Apply Lemma 3 to the data at the end of Section 3. Since $D=C+N_L$ and $d\ge D$, increase the ordinary and marked exponents to $D$. This gives
$$
                          X^D\prod_{j=1}^m w_j^D\equiv0 .
$$
Polynomiality extends the identity to all $x$. It means precisely that extracting $D$ letters per position into one empty receiver kills $F$.

Include every outside space $V$ in $W$. Every type $\gamma$ in the $\mathrm{GL}(W)$ decomposition supporting $F$ restricts to type $\mu$ on $V$ with $\mathcal E$-degree $e$. Thus $\mu\subseteq\gamma$ and $|\gamma|-|\mu|=e\le L^2$ by Littlewood--Richardson. Its prefix below row one through row $h+1$ is at most $P_h+L^2$. Extraction is equivariant on the ambient product of symmetric powers. Applying (6) with $q=D$, $d_0=d$, $v=0$ and $j=h$ contradicts the second test of (3). Hence the lost vector cannot exist.

## 7. Families beyond the previous ratio bound

Here $L\ge4$. For integers $J\ge2$ and $K\ge1$ put
$$
 \begin{aligned}
 a&=32LDJK,& g&=a-16DJ,& b&=a+g,\\
 H&=a-L,& t&=g+2C,& S&=2DJ(J-1),\\
 \lambda&=\big(ab-(H-1)t-S,\ t+S,\ t^{H-2}\big).
 \end{aligned}                                                        \tag{17}
$$
Then
$$
                \frac ba=2-\frac1{2LK},\qquad
                \frac{S}{a^2}=\frac{J-1}{512L^2DJK^2} .
$$
For fixed $L,K$ the residual area grows quadratically in $a$. Taking $K=J$ gives a family approaching twice the smaller degree from below. In each case the source contains at least $J+1$ copies.

**Verification.** Since $D\ge3LC$ and $J\ge2$, the first bound of (2) holds. For the second use $N_L+3L<a/(2L)$ and the estimate in Corollary 2. The column calculation there applies, and $a(b-t)>2S$ ensures the parts are ordered. Here $I=16DJ-3C+1-L\ge12DJ$. The first threshold at $k=I$ exceeds $S$. For the second take $h=2J$. We have $d=a-2C\ge 32DJ$ and $2J(d+1)-DJ(2J+1)-L^2>S$.

Any smaller parameter $L'<L$ in SR fails the bottom-column test already at $l=L'+1$. For $L'\ge L$ we have $L'g>3a$. Thus the family misses that finite criterion at every cut. This compares two sufficient tests and makes no assertion about the sharpness of either.

**Multiplicity.** We recall the construction of [SR, Section 8](../split-receivers/Split.md#8-examples-with-positive-source). Set $c=D(J-1)-2$. The powers $c,t$ are positive even integers, $4J\le H$ and $t+c+4J\le b$. Take an initial minor of height $H$ to power $t$, multiply by binary brackets on $2J$ disjoint pairs to power $c$ and pad each slot to degree $b-4J$ with its first coordinate. Its average over the $a$ slots is a nonzero highest vector by evaluation at generic real points with positive first coordinates.

For the first two coordinates $x_i,y_i$ write $P_d=\sum_{i<j}(y_i/x_i-y_j/x_j)^d$. Multiply the common vector by the $J+1$ symmetric polynomials
$$
                      \left(\prod_i x_i^{4J}\right)
                          P_2^{2J-2l}P_4^l,\qquad 0\le l\le J .
$$
The denominators cancel. Translation invariance gives the highest equations and the second weight is $t+2Jc+4J=t+S$. Cancel the common nonzero polynomial to check independence. Set all $x_i=1$, exactly $j$ of the $y_i$ equal to one and the others zero. Then $P_2=P_4=j(a-j)$. The distinct values for $1\le j\le J+1$ give a Vandermonde matrix after row scaling and reversal of columns.

**Smaller example.** For $L=4$, take $a=100000$, $b=187500$ and the shape in (17) with $t=87540$, $H=99996$, $S=400000$. Use $J=4$ and $c=49998$ for the multiplicity calculation. The two thresholds at $k=12437$, $h=10$ are $77345699$ and $489194$. There are at least five source copies.

**Fixed distance from twice the smaller degree.** For every even $a\ge100000$ take $L=4$, $b=2a-128$. An explicit consequence is
$$
 \begin{gathered}
        \lambda=\big(a^2-35a-2480,\ a+1952,\ (a-88)^{a-6}\big),\\
        256\le [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda .
 \end{gathered}
$$
Indeed $C=20$, $D=9280$, $t=a-88$ and the residual area is $2040$. In the finite bound of Section 1, $z=128$ gives $z^2/8-L=2044$ and the other threshold is larger. The degree requirements hold throughout the indicated interval. The same highest-vector calculation works with $J=255$ and $c=2$, since $4J=1020\le a-4$ and $t+c+4J=a+934\le b$.

More generally, at every fixed $L\ge4$ put $z=2(3C+L)$ and $J=\lfloor(z^2/8-L-1)/8\rfloor$. Take the shape of (17) with $b=2a-z$, $t=a-z+2C$, $H=a-L$ and $S=8J$, dropping the formula for $a$ there. For all sufficiently large even $a$ the finite bound applies, and $c=2$ again gives at least $J+1$ source copies. The lower bound in this last construction is independent of $a$.

The [guide and checks](README.md) and [internal review](REVIEW.md) record the verification scope. The recursive degree cost grows rapidly with the number of missing rows. Extending the comparison to arbitrary diagrams, even at the ratios in (17), remains open here.
