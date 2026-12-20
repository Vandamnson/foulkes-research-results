# Splitting the receivers in the Foulkes comparison

Research draft of 20 December 2026. For diagrams with three missing rows we give a region of quadratic residual area at every fixed limiting degree ratio strictly between one and two. For any fixed number $L\ge3$ of missing rows, our upper endpoint for the gap divided by the smaller degree is $\min(1,1/(L-2)+1/L)$. The proof separates the receiving tests into two groups and changes their sizes over successive rounds. The ordinary conjecture for general diagrams remains open.

## 1. A comparison of multiplicities

Let $b=a+g$ with $g\ge1$. Work in characteristic zero, using complex vector spaces and stable Schur multiplicities. For $\lambda\vdash ab$ with at most $a$ rows, pad by zeros and cut after $t$ columns with $1\le t<a$. Write
$$
 \theta_i=\min(t,\lambda_i),\qquad \mu_i=\lambda_i-\theta_i,\qquad
                     P_j=\sum_{i=2}^{j+1}\mu_i .
$$
Choose integers $L\ge3$, $0\le q\le g$ and $n,u\ge1$. Set
$$
 \begin{aligned}
   C&=L(L+1),& R&=1+\lceil q/u\rceil,& D&=2C+n(3LC+2R),\\
   d&=b-t,& I&=a-t-C+1-L,& A&=d-L(D+g-q).
 \end{aligned}
$$

**Theorem 1.** Suppose
$$
 \begin{gathered}
     a\ge684L,\qquad Lg\le3a,\\
     \lceil q/n\rceil+(L-2)q+D+\max(2L,u+1)\le a,\\
     \sum_{i=a-l+1}^a\theta_i>l^2 \qquad (L<l\le\min(a,L+g)).
 \end{gathered}                                                        \tag{1}
$$
Assume both tests below hold, possibly at different indices,
$$
 \boxed{\begin{aligned}
     P_k&<kI-\binom{k}{2}-L &&(1\le k\le\min(I,a-L)),\\
     P_h&<h(A+1)-D\binom{h+1}{2} &&(1\le h\le a-L,\ hD\le A).
 \end{aligned}}                                                        \tag{2}
$$
Then the map $M:S^a(S^b V)\longrightarrow S^b(S^a V)$ given by
$$
 M=\operatorname{Av}_{\mathfrak S_b}
                     \prod_{i=1}^a\prod_{j=1}^g(u_j\cdot\partial_{v_i})
$$
is injective on type $\lambda$. Consequently
$$
             [S^a(S^b V)]_\lambda\le[S^b(S^a V)]_\lambda .
$$

Here $S^j$ denotes symmetric power. Each old position $v_i$ gives one letter to each new position $u_j$ before averaging over all $b$ positions. This is a map for the ordinary comparison, distinct from the canonical Foulkes--Howe map.

**Corollary 2.** Fix $L\ge3$. Suppose $a\to\infty$, $g/a\to\alpha$ with
$$
                   0<\alpha<\min\left(1,\frac{1}{L-2}+\frac1L\right).
                                                                         \tag{3}
$$
Take $t=g+2C$ and $\lambda_{a-L}\ge t$. There exists a constant $c>0$ depending only on $L,\alpha$ such that the comparison holds eventually if $\sum_{i=2}^a\mu_i<c a^2$.

**Proof.** For $l=L+j$ the column sum is at least $jt$, and $jt-l^2=j(g-j)+(2j-1)L^2>0$. Also $L\alpha<3$. Choose
$$
        \max(0,\alpha-1/L)<\eta<\min(\alpha,1/(L-2)).
$$
Take $n$ large and $\delta>0$ small so that $\eta/n+(L-2)\eta+\delta<1$. Put $q=\lfloor\eta a\rfloor$ and $u=\lceil\delta a\rceil$. Then $D$ is bounded above by a constant $D_0$, and (1) holds eventually. With $k=I$ and $h=\lfloor A/D\rfloor$ the thresholds divided by $a^2$ have lower limits at least
$$
                  \frac{(1-\alpha)^2}{2},\qquad
                  \frac{(1-L(\alpha-\eta))^2}{2D_0}
$$
respectively. Both are positive. Take $c$ strictly below both.

**Why split the receivers?** In the earlier [receiver argument](../receiver-descent/Descent.md), abbreviated Dsc, the gap contributes to the required degree $L-1$ times. Here only $q$ receiving tests remain free at the end, while $g-q$ tests share a fixed direction. One part of the proof costs about $(L-2)q$ and another costs about $L(g-q)$, against separate bounds of order $a$. The first round would still charge $q$ once more. Iteration divides that extra cost among $n$ rounds. A projected equation at the last position allows a whole interval of degrees to be recovered in one step. Keeping this step inexpensive is what makes $D$ bounded in the corollary.

## 2. Reduction to a smaller average

We record exactly what is used from Dsc and [Several missing rows](../several-free-slots/Several.md), abbreviated S. Their main theorems have more restrictive gap hypotheses. The reduction here uses the column condition and the first prefix test, and we recheck the estimate involving $Lg$ in Section 4.

**Extraction.** By [S, Lemma 2](../several-free-slots/Several.md#2-a-receiver-that-already-contains-letters), suppose donors of degrees at least $d_0$ each transfer $c$ letters to a common receiver of initial degree $v$. On any irreducible type $\gamma$ in the kernel,
$$
          \sum_{i=2}^{j+1}\gamma_i\ge j(d_0+1-v)-c\binom{j+1}{2}
                                                                        \tag{4}
$$
provided there are at least $j$ donors and $v+(j-1)c\le d_0$. The estimate uses the ordered first-letter exponents in a highest vector. The $i$th smallest exponent is at most $v+ic-1$ in this range, by making the first $i-1$ extractions before specializing the receiver. Pieri gives (4) from the remaining letters. We also use the two-position transfer rule. Moving $c$ letters from a donor to a receiver is injective when their degree difference is at least $c$, by the lengths of the $\mathfrak{sl}_2$ strings.

**Choice of positions.** Suppose $M$ loses a nonzero highest vector of type $\lambda$. By the [column separation in S](../several-free-slots/Several.md#3-selecting-the-movable-positions), use independent alphabets $\mathcal E,V$ for the columns of $\theta,\mu$ via the Cartan inclusion on slot labels. Identifying alphabets is an isomorphism on this copy by the product of the leading bideterminants. The transfers and averaging respect the identification. Every $l$ initial positions have at least $\sum_{i=a-l+1}^a\theta_i$ letters of $\mathcal E$, with at most $t$ per position, by the minor expansion.

Take $m\le L$ maximal such that some monomial has at most $m^2$ letters of $\mathcal E$ on $m$ positions, and minimize that total $e$ for this $m$. Group these marked positions with the $g$ receivers. In the output take total $\mathcal E$-degree $e$ in the group. If $j>0$ receivers moved outside, the $m+j$ old roles inside originally had at most $e+j(m+j)\le(m+j)^2$ such letters, impossible by maximality or (1). Minimality now excludes incoming letters of $\mathcal E$. Taking a nonzero exterior $\mathcal E$ coefficient leaves
$$
  0\ne F\in S^m(S^b W)\otimes\bigotimes_{i=1}^{a-m}S^{d_i}V,\qquad
                   W=\mathcal E\oplus V,\quad d_i\ge d .                       \tag{5}
$$
This tensor has type $\mu$ on $V$. Its transfers vanish after averaging just the $m+g$ inside roles. Its marks are symmetric. The other positions, called ordinary, can have different degrees.

**Test convention.** Write $v_i\in V$ and $z_i\in W$ for points defining pure powers at the ordinary and marked positions. Put $U=\prod_i v_i$ and $Z=\prod_i z_i$ in the symmetric algebra. A polynomial test satisfies $P\equiv0$ if each of its products with arbitrary multipliers completing the degrees pairs to zero with $F$. Thus a known identity may be multiplied within the remaining degrees. In expressions such as $P(UZ)$, evaluate a homogeneous form by polarization. Write $P_U(T)=P(UT)$.

**Removal of ordinary products.** A test of full marked degrees, degree $C-c$ on each ordinary point, multilinear in $g+c$ independent degree-$m$ forms, may be tested just on forms $(P_i)_U$ of this kind, for $0\le c\le m$. Indeed transpose the substitutions to transfer one letter per ordinary position to each receiver, starting with degree $m$. At a first failed receiver the donor degrees are at least
$$
                    d-C-g+1=I+L .
$$
After splitting off the other letters by Littlewood--Richardson, the ordinary types are contained in $\mu$. Including the receiver adds at most $m$ boxes to the prefix on $V$. But (4) requires at least $kI-\binom{k}{2}>P_k+m$. This proves the removal, as in [Dsc, Section 2](../receiver-descent/Descent.md#2-three-ingredients-from-the-earlier-argument). The same bound directly excludes $m=0$.

## 3. Fixed and free tests

Fix a linear form $x$ on $W$ nonzero on $V$. Keep $p$ of the $m$ marks active and denote the other marks by $t_i$. For this section and the local calculations put
$$
 T=\prod_{i=1}^{m-p}t_i,\quad B=UT,\quad Z_p=\prod_{i=1}^p z_i,\qquad
           X=x(U),\quad Y=x(T),\quad \Omega=XY .
$$
The products $T,Y$ are one for $p=m$. We use the sections of [Dsc, Section 3](../receiver-descent/Descent.md#3-sections-that-compose). For a product $B$ of $a-p$ points, set
$$
 \widetilde{J_B(G)}=\left[\frac{\widetilde G}{\widetilde B}\right]_{\le p},
             \qquad H_R^B=R\circ J_B,\qquad Q_P^B=P-H^B_{P_B}.       \tag{6}
$$
The tilde sets $e_0=1$ in the symmetric algebra for a choice $x(e_0)=1$, retaining the other generators in $\ker x$. This identifies degree $j$ with polynomials of degree at most $j$. The quotient is a truncated power series with constant denominator $\Omega$. Thus $(H^B_R)_B=R$ and $(Q^B_P)_B=0$. Indeed the reciprocal series is $\sum_{j=0}^p(\Omega-\widetilde B)^j/\Omega^{j+1}$ through degree $p$. Thus $\Omega^{p+1}$ clears either denominator. For constant $R,P$ the degrees on each point of $B$ are $-1,0$, respectively. An old evaluation $H_R^B(z^a)$ is divisible by $x(z)^{a-p}$ after clearing. In particular $H_{x^p}^B=x^a/\Omega$.

Successive truncations give
$$
       H_{H_R^T}^U=H_R^{UT},\qquad Q_{H_G^U}^{UT}=H_{Q_G^T}^U,
                 \qquad H_{x^m}^U=Y H_{x^p}^{UT}.                  \tag{7}
$$
Here $H^T$ takes degree $p$ to degree $m$. Dividing first through degree $m$ does not change the coefficients through degree $p$ in the second division.

For degree-$a$ tests define
$$
 \mathcal A_p^B(P_1,\ldots,P_{p+g})=
 \sum_{\sigma:[p]\hookrightarrow[p+g]}
        \prod_{i=1}^pP_{\sigma(i)}(z_i^a)
        \prod_{j\notin\operatorname{im}\sigma}P_j(BZ_p).             \tag{8}
$$
In (5) each receiver gets $UZ$ on pure powers and an old mark retains its own $a$th power. Normalizations are constant over assignments. Thus $\mathcal A_m^U\equiv0$.

**Definition.** In a single round let $f$ denote the number of free receiving tests and put $r=g-f$. We say that the equations at $(p,\beta,s)$ hold in this round if for every $0\le j\le p$,
$$
 \boxed{\ X^\beta Y^{\beta+r}
 \mathcal A_p^B\big(P_1,\ldots,P_j,H^B_{R_1},\ldots,H^B_{R_{p+f-j}},
                         (H^B_{x^p})^{[r]}\big)\equiv0.\ }           \tag{9}
$$
The notation $[r]$ means a list of $r$ copies. The $P_i$ are arbitrary degree-$a$ forms divisible by $x^s$, called allowed forms. The $R_i$ are arbitrary degree-$p$ forms. Every test, including each fixed copy, can still occupy an old position. At most $p$ old evaluations need denominators. We always have $\beta\ge C$. The degrees on $U$ and $T$ are respectively $\beta+j-p$ and $\beta+r+j-p$.

**Initial equations.** For $p=m,\ \beta=C,\ s=0$ the equations hold for all $f$. In fact take $f=g$ and follow [Dsc, Section 4](../receiver-descent/Descent.md#4-keeping-independent-receiving-tests). First prescribe $j$ projections $Q^U_{P_i}$ and leave the other tests arbitrary in $X^C\mathcal A_m^U$. This is permitted by $m(m+1)\le C$ and $C+g\le d$. Descend in $j$ from $m$. Expand each remaining $G=Q^U_G+H^U_{G_U}$. More than $m$ projections give zero since no projection can be a receiver. Terms with more than $j$ projections vanish by induction after the free arguments have been specialized to $G_U$. What remains has $g+m-j$ free arguments so restricted. Section 2 removes the restrictions with $c=m-j$. This proves the projected equations. Expanding arbitrary $P_i$ into the two summands proves (9). Finally specialize $r$ of the free arguments to $x^m$.

## 4. Extracting in a fixed direction

**Lemma 3.** Suppose (9) holds with $p\ge2$, $a-s\ge C$, $\beta+C\le d$ and $\beta+C+r\le b$. Then
$$
       X^{\beta+C}Y^{\beta+C+r}
                   \prod_{i=1}^p x(z_i)^{s+g+C}\equiv0 .            \tag{10}
$$

**Proof.** Take $j=p$ and all $f$ free arguments equal to $x^p$. This gives $g$ identical lifts. The identity is (8) with $p$ allowed tests and $g$ copies of $x^a$, multiplied by $X^{\beta-g}Y^{\beta+r-g}$. Any negative powers here are interpreted by the polynomial (9). The factor $Y^r$ is retained throughout. We give the counting details to justify the larger range $Lg\le3a$.

Consider $l\le p$ symmetric donors of degree $b$. Give $g$ receivers $a-l$ first letters each and transfer one letter from every donor to each receiver. Average over the $l+g$ positions. On inputs of total transverse degree at most $l^2$, the outputs with at least $g$ pure first-letter positions determine the input.

To see this, take normalized orbit averages of monomials, using $x$ as the first letter. Removing $g$ pure positions identifies the retained output basis with the input basis. Divide each column by the positive coefficient of moving only first letters, and scale each transverse list of size $i>0$ by $1/(36\binom ai)$, with weight one at zero. Use output weights over input weights. By the [count in S, Lemma 4](../several-free-slots/Several.md#6-counting-exchanges-among-the-movable-slots), the contribution of a retained zero-one array of transverse transfers to the scaled column sum is
$$
                 36^{v-c}\prod_j\binom a{h_j}^{-1}.
$$
Here $v$ nonempty donor lists were emptied, $c$ receiving lists are nonempty and $h_j$ transverse letters reach receiver $j$. In a donor of initial transverse size $i$ sending $k$ such letters, the relative assignment count $(i)_{\underline k}/(a-i+k)_{\underline k}$ cancels the change of binomial weights.

Call an array column plain if it is empty or moves a single previously singleton list. All-plain arrays preserve the multiset and give a diagonal contribution $T_0$. For fixed other columns the remaining plain columns contribute at most $T_0$. Charge an emptied singleton a factor $36$ on its edge and an emptied longer list at most six per edge. For $\rho=l/a\le1/684$ the other choices per receiver have sum bounded by
$$
          \frac{\rho}{6}+\sum_{i=2}^l36^{i-1}\frac{\binom li}{\binom ai}
             \le\frac{\rho}{6}+\frac{36\rho^2}{1-36\rho}
             \le\frac{2\rho}{9}.
$$
Since $lg\le3a$, the total is at most $T_0\exp(2/3)<2T_0$. This proves strict column diagonal dominance. The case $l=0$ is immediate.

Now use the list induction of [Dsc, Section 5](../receiver-descent/Descent.md#5-what-one-stage-recovers). A list of transverse letters at a position is padded by $x$ to the required degree. Designate $l$ marks with total list size $v\le l^2$, and set
$$
                    D_l(v)=p(p+1)-l(l+1)+v .
$$
We claim that their marked input tests with any other lists of size at most $a-s-D_l(v)$ vanish after multiplication by $X^{\beta+D_l(v)}Y^{\beta+r+D_l(v)}$. Use decreasing $l$ and increasing $v$. Fix the other lists outside the $l+g$ inside outputs. Test all inside lists of total size $v$ with at least $g$ pure positions. They are allowed since $v\le C\le a-s$.

If $j$ receivers are outside, $h=l+j$ old marked roles are inside. Let $c_1$ count transverse letters from inside marks to outside receivers, $c_2$ those from outside marks to inside receivers and $c_3$ those from $B$ to inside receivers. Then
$$
 \begin{aligned}
   v'&=v+c_1-c_2-c_3\le h^2,\\
   D_l(v)-D_h(v')&=j(h+l+1)-c_1+c_2+c_3\ge j+c_2+c_3 ,
 \end{aligned}
$$
since $c_1\le jh$. The allowance covers both the increase of at most $j+c_2$ in each outside marked list and the loss of at most $j+c_3$ full factors $\Omega$ from the receivers. If $j+c_2+c_3>0$ we can use the earlier pair $(h,v')$. Otherwise the outside lists are fixed, and each receiver gets $a-l$ first letters from outside the $l$ marks. For fixed ordinary multipliers the inside pairings give precisely the symmetric calculation above. This proves the claim. With $l=v=0$ we obtain (10) by increasing $p(p+1)$ to $C$.

## 5. Returning one position

For the current round let $\mathcal V_j(E,S)$ denote the following assertion for every set $J$ of $j$ marks among the original $m$,
$$
      X^E\prod_{i\in J} x(z_i)^{r+S}
                 \prod_{i\notin J}x(z_i)^{r+E}\equiv0 .             \tag{11}
$$
We take $S\ge E$. In (11) all $m$ original marks are denoted by $z_i$.

**Lemma 4.** Let $1\le p<m$. If $\mathcal V_{p+1}(E,S)$ holds, set
$$
           K=E+C,\qquad \beta=E+2C,\qquad s=S+C .
$$
Assume $\beta\le d$, $a-\beta+1\ge m$ and $a-m\ge s$. Then (9) holds at $(p,\beta,s)$. For $p\ge2$, if Lemma 3 applies and $a-s\ge2C$, this gives
$$
                       \mathcal V_p(E+3C,S+f+3C).                  \tag{12}
$$

**Proof.** In the initial equations at $m$ use $m-p$ exterior tests divisible by $x^K$. Use $j\le p$ allowed forms, $p+f-j$ arbitrary lifts $H_G^U$ and $r$ fixed lifts $H^U_{x^m}$ for the other positions. Multiply by $X^K$.

At least $\max(0,r-m)$ fixed tests occupy receivers. Each contributes the entire factor $x(Z)$, hence one first letter on every mark. If an exterior test occupies a receiver, at least $p+1$ old positions get an allowed form or a lift. Such an old evaluation has first-letter power at least $s$ since $a-m\ge s$. Every other mark gets at least $K$. Together with the fixed receiving tests these give at least $r+S$ on the first $p+1$ marks and $r+E$ on the rest, since $C\ge m$. The initial $X^C$ clears the denominators and $X^K$ supplies $X^E$. Thus (11) kills every such assignment.

The exterior tests therefore occupy old roles. Their assignments have equal pairings by symmetry. Fix them at $T$ and allow their arbitrary degree-$(a-K)$ quotients as multipliers there. With $B=UT$, this leaves
$$
 X^{K+C}Y^K\mathcal A_p^B\big(P_1,\ldots,P_j,
               H_{G_1}^U,\ldots,H_{G_{p+f-j}}^U,(H^U_{x^m})^{[r]}\big)
                \equiv0 .                                           \tag{13}
$$
The $G_i$ here have degree $m$. The degree at each point of $T$ is $K+g$. The last identity in (7) converts all fixed tests into $H^B_{x^p}$, leaving $Y^r$ outside the sum. This step is valid also when fixed tests occupy old roles.

**Removing the restrictions on the free tests.** We supply details because the factor $Y^r$ affects the degrees available for transposition. First prove (9) with the $j$ protected tests replaced by $Q_D^B$, where $D$ can be an allowed form or a previous lift $H_G^U$. Both choices are needed in one induction. With $v$ previous lifts among the $j$ projections the degrees in the projected equation are
$$
                  \beta+j-p-v\quad\text{on }U,\qquad
                  \beta+r+j-p\quad\text{on }T .                      \tag{14}
$$
Each old evaluation has denominator at worst $X^{m+1}Y^{p+1}$ by (6) and (7). At most $p$ such evaluations survive.

Multiply (13) by $Y^C$ and prescribe these projections by expanding
$$
                    Q_D^B=D-H^U_{H^T_{D_B}} .
$$
For constant $D$, the coefficients of $D_B$ are linear in each point of $U,T$. If $D=H_G^U$, then $D_B=G_T$ is independent of $U$. The new denominators require at most $p(p+1)$ powers of $Y$. Once cleared, the expansions use ordinary multipliers within the degree limits $\beta\le d$, $\beta+g\le b$. The other $p+f-j$ tests still have the form $H_G^U$.

Proceed by decreasing $j$. Expand each of these other tests as
$$
                  H_G^U=Q^B_{H_G^U}+H^B_{G_T}.
$$
More than $p$ projections give zero. Terms with more than $j$ projections vanish by induction, using the free arguments restricted to $G_T$. These substitutions use ordinary polynomial multipliers on $T$. The remaining term is the projected equation with all free arguments restricted in this way.

Transpose these $p+f-j$ restrictions. Each point of $T$ starts with degree $b-\beta-r+p-j$. Before the final receiver it still has
$$
                 b-\beta-r+p-j-(p+f-j-1)=a-\beta+1
$$
letters. This is at least $m$ by hypothesis. Each receiver starts with $p$ letters and has at most $m-1$ before each transfer. Thus the two-position rule removes the restrictions. If there are no restrictions the conclusion is immediate. Finally expand the allowed $P$ as $Q_P^B+H^B_{P_B}$ to conclude (9).

For (12), apply (10). The exponent on $U$ is $E+3C$, and that on $T$ is $r+E+3C$. The active exponent is $s+g+C=r+S+f+2C$. Increasing it by $C$ proves (12), since $S+3C=s+2C\le a$.

## 6. Recovering an interval at the last position

**Lemma 5.** Assume (9) for $p=1$, with $a-s\ge u+1$ and $\beta\ge2$. Put
$$
                     l=1+\lceil f/(a-s-1)\rceil,\qquad J=\beta+2l .
$$
Suppose $J\le d$ and $J+r\le b$. For the last active point $z$ write $w=x(z)$. Then
$$
                     X^J Y^{J+r}w^{s+r}\equiv0 .                    \tag{15}
$$

**Proof.** We first recover just one arbitrary letter at $z$. Write
$$
 \bar v=\sum_{v\mid U}v/x(v),\qquad
 \bar t=\sum_{t\mid T}t/x(t),\qquad \bar b=\bar v+\bar t ,
$$
counting points by position. For linear $R_0$, formula (6) becomes
$$
            H^B_{R_0}(z^a)=\Omega^{-1}w^{a-1}
                          \big(aR_0(z)-wR_0(\bar b)\big).
$$
For a linear form $y$, put
$$
 D_0=X^{\beta-1}Y^{\beta-1+r}w^b,\qquad
 D_1=X^{\beta-1}Y^{\beta-1+r}w^{b-1}y(z).
$$
In (9) with $j=0$ take all arguments $x$, then change one of the $1+f$ free arguments to $y$. Summing over the old role gives
$$
                (g+1)D_0\equiv0,\qquad bD_1-y(\bar b)D_0\equiv0 .
$$
These are polynomial expressions with the displayed powers included. Differentiate $D_0$ in the parameter $x$ along $y$, keeping completion polynomials fixed. The two groups of points have different exponents, and consequently
$$
 Y\partial_{x,y}D_0+(\beta-1)Y\big(bD_1-y(\bar b)D_0\big)
                     -r(\partial_{x,y}Y)D_0=\beta b YD_1 .          \tag{16}
$$
All three terms on the left vanish in the pairing. In particular the unequal powers cost one factor $Y$. By varying $y$ and multiplying by $X$ we obtain
$$
                         X^\beta Y^{\beta+r}w^{b-1}\equiv0 .
$$

**The projected test.** For any allowed $P$ subtract from (9) at $j=1$ its $j=0$ version with a free argument set to $P_B$. This uses polynomial coefficients. The projection $Q_P^B$ can only occupy the old role. The fixed tests contribute $w^r$ and the other $f$ factors span their entire degree. Hence
$$
                 X^\beta Y^{\beta+r} w^r Q_P^B(z^a)\equiv0 .        \tag{17}
$$

Suppose we know
$$
                     X^k Y^{k+r} w^{b-e}\equiv0
$$
with $k\ge\beta$ and $e\ge1$. Initially $k=\beta$ and $e=1$. Put $j=\min(f,e-1)$. In (17) choose completions $w^{f-j}$ times arbitrary forms of degree $j$, and increase the outside exponents to $k+2,k+2+r$. The lifted term in $Q_P^B=P-H^B_{P_B}$ vanishes by the known identity. Indeed $\Omega^2$ clears the denominator and the remaining power at $z$ is at least
$$
                       a-1+r+f-j=b-1-j\ge b-e .
$$
The raw term ranges over $x^s$ times all degree-$(a-s)$ forms multiplied by the chosen completions and $w^r$. Products span the sum of the degrees. We have therefore made the update
$$
                    (k,e)\longmapsto
                        (k+2,\ a-s+\min(f,e-1)).                   \tag{18}
$$
Equivalently, $e$ increases to $\min(e+a-s-1,a-s+f)$. Starting at one requires exactly $l$ steps. There $b-e=s+r$, proving (15). In the iteration below $f\le q$, so the cost per round is at most $2R$.

## 7. Repeating the argument

For $0\le i\le n$ set
$$
      f_i=\lfloor iq/n\rfloor,\qquad r_i=g-f_i,\qquad
                    B_i=2C+i(3LC+2R).
$$
We prove for $m\ge2$ and every $i$ that
$$
                        X^{B_i}\prod_{j=1}^m x(z_j)^{B_i+r_i}
                                      \equiv0 .                     \tag{19}
$$
In particular the last ordinary exponent is $D$. The option to take several rounds reduces the largest increment in $f_i$ to $\lceil q/n\rceil$.

**Initial step.** Apply Lemma 3 to the initial equations at $p=m,\beta=C,s=0$, with $f=g$ and no fixed tests. This gives ordinary exponent $2C$ and marked exponent $g+C$. Increasing the latter to $g+2C$ gives (19) for $i=0$.

**Moving from one round to the next.** Suppose $i\ge1$. Abbreviate $f=f_i$, $r=r_i$, $\Delta=f_i-f_{i-1}$ and $B_0'=B_{i-1}$. For the new round the preceding conclusion is exactly
$$
                     \mathcal V_m(B_0',B_0'+\Delta),
$$
since $r_{i-1}=r+\Delta$. The first step of the round therefore uses only the increment in the number of free tests.

Apply Lemma 4 first at $p=m-1$ and successively down to $p=1$, using (12) for $p\ge2$. Just before the application at $p$ the pair in (11) is
$$
       E=B_0'+3(m-1-p)C,\qquad S=E+\Delta+(m-1-p)f .
$$
Thus $\beta=E+2C$ and $s=S+C$ satisfy
$$
       \beta+C\le B_i,\qquad
       s+2C\le D+\lceil q/n\rceil+(L-2)q .
$$
By (1) we have $a-s\ge\max(2C,2L,u+1)$, $a-\beta\ge2L$. Since $d\ge D$ and $b\ge D+r$, all the ordinary and returned degrees fit. At $p=1$ Lemma 5 applies. Its exponent $J$ satisfies
$$
            J+C\le B_0'+3(m-1)C+2R\le B_i .
$$
For any one of the $m$ marks, (15) therefore gives vanishing with exponent $s+r$ on that mark, $J+r$ on the others and $J$ on the original ordinary positions.

**Restoring symmetry.** Use the initial equations (9) at $p=m$, with $m$ tests divisible by $x^{J+C}$, with $f$ arbitrary lifts and $r$ fixed lifts. Multiply by $X^J$. Whenever a lift occupies an old role, that mark has at least $a-m+\max(0,r-m)\ge s+r$ first letters. All other marks get at least $J+r$ because $C\ge m$ and $a-J\ge2m$. The original $X^C$ clears every denominator. Thus (15) kills all such assignments.

The remaining assignments are equal in the pairing. The fixed receiving tests contribute $x(Z)^r$. Allowing all quotients of the $m$ old tests by $x^{J+C}$ gives
$$
               X^{J+C}\prod_{j=1}^m x(z_j)^{J+C+r}
                               \prod_{l=1}^f R_l(Z)\equiv0 .
$$
Transpose the $f$ substitutions at $Z$. The marked donors start with $b-J-C-r$ letters, so even the final empty receiver finds each with $a-J-C+1\ge m$. The transfers are injective one at a time. Omit the $R_l(Z)$ and increase $J+C$ to $B_i$. This proves (19).

**The case of one mark.** For $m=1$ apply Lemma 5 directly to the initial equations with $\beta=C$, $s=0$, $r=0$ and $f=g$. We have $L+g<a$, since otherwise the column condition at $l=a$ would require more than $a^2$ boxes in the first $t<a$ columns. Thus $l=2$ in Lemma 5. It gives $X^{C+4}\equiv0$ with all completions, which implies (19) at $i=n$.

**Final extraction.** As $x$ varies, (19) at $i=n$ is the vanishing of an extraction into one common receiver. Polynomiality extends it to all $x$. Take first $D+g-q$ letters from each mark. This is injective since
$$
                    m(D+g-q)\le L(D+g-q)\le d\le b .
$$
The remaining extraction takes $D$ letters per ordinary position. Split the receiver according to its two alphabets. The $V$ part has degree at most $L(D+g-q)$. Together with the ordinary positions its types are contained in $\mu$ by Littlewood--Richardson. Here the receiver was filled from $F$ itself, so its letters are already included in the bound by $\mu$.

Apply (4) with $d_0=d$, $j=h$ and $c=D$. Since $hD\le A$, any kernel would require prefix at least $h(A+1)-D\binom{h+1}{2}>P_h$. This is impossible. It contradicts (5) and proves Theorem 1.

## 8. Examples with positive source

We use the shape and highest vectors of [Dsc, Section 8](../receiver-descent/Descent.md#8-two-families-with-growing-multiplicity). Put $H=a-L$, $t=g+2C$ and use a residual area $S$,
$$
               \lambda=(ab-(H-1)t-S,\ t+S,\ t^{H-2}) .             \tag{20}
$$
Every positive prefix in (2) equals $S$. All examples below have $(L-1)g>a$, beyond the previous gap condition. A smaller parameter $L'<L$ fails the column condition at $l=L'+1$ since all those bottom rows are empty.

**One finite example.** Take
$$
          L=3,\quad a=6912,\quad b=11520,\quad
                    q=3456,\quad n=2,\quad u=864 .
$$
Then $D=260$. With $S=12000$ the partition is
$$
                    (47616384,16632,4632^{6907}).
$$
The indices $k=2266$ and $h=10$ give thresholds $2568508$ and $12230$. The source contains at least thirteen copies.

**A family at every deficit.** For $L\ge3$ and integer $N\ge1$ put
$$
 \begin{aligned}
 \eta&=\begin{cases}1/2&L=3,\\1/(L-2)-1/(4L)&L\ge4,\end{cases}
 & \alpha&=\eta+3/(4L),\\
 n&=8,& R&=1+\lceil32\eta\rceil,\\
 D&=2C+8(3LC+2R),& J&=L(L-2)N,\\
 a&=32DJ,& g&=\alpha a,\quad q=\eta a,\\
 u&=a/32,& S&=2DJ(J-1).
 \end{aligned}                                                       \tag{21}
$$
These parameters are integral where required, $8$ divides $q$, both $g,t$ are even and $1/(L-1)<\alpha\le3/4$. We have $L\alpha\le3$, $(L-2)q\le7a/8$, $q/8\le a/16$ and $u>D+1$. These imply (1), using $a\ge684L$ and the column calculation of Corollary 2. The first test at $k=I\ge a/5$ holds since $I(I+1)/2-L>S$. For the second,
$$
                    A=8DJ-LD-2C\ge (8J-L-1)D .
$$
Take $h=2J$. Since $J\ge L$, we have $hD\le A$ and $2J(A+1)-DJ(2J+1)>S$. The area $S$ grows quadratically in $a$ for fixed $L$, and the source contains at least $J+1$ copies.

**Approaching twice the smaller degree.** Take $L=3$, $N\ge3$ and
$$
 \begin{aligned}
 n&=4N,& R&=1+4(N-1),& D&=24+4N(108+2R),\\
 J&=N,& a&=32N^2D,& u&=a/(4N),\\
 q&=g=a-a/N,& S&=2DN(N-1).
 \end{aligned}                                                       \tag{22}
$$
Here $b/a=2-1/N$. Condition (1) follows from $q/n\le u$, $q=a-4u$ and $D+1<2u$. We have $I=a/N-38\ge a/(2N)$ and $A=a-24-3D$. The indices $k=I$, $h=2N$ satisfy (2), since $I(I+1)/2-3>S$ and $2N(A+1)-DN(2N+1)>S$. The source contains at least $N+1$ copies.

**Highest vectors.** In the finite example take $J=12$. In all three constructions put $c=S/(2J)-2$. Direct substitution gives $4J\le H$, $t,c$ positive even, $t+c+4J\le b$ and $a(b-t)>2S$, so (20) is ordered. Take the initial minor of height $H$ to power $t$ and binary brackets on $2J$ disjoint pairs to power $c$. Pad each position to degree $b-4J$ with the first coordinate and average. This is a nonzero highest vector by evaluation at generic real points with positive first coordinates.

Write $x_i,y_i$ for the first two coordinates and $P_d=\sum_{i<j}(y_i/x_i-y_j/x_j)^d$. Multiply the common vector by each of the symmetric polynomials
$$
                  \left(\prod_i x_i^{4J}\right)
                           P_2^{2J-2l}P_4^l,\qquad 0\le l\le J .
$$
All denominators cancel. Translation invariance gives the highest equations and the total second weight is $t+2Jc+4J=t+S$. For independence cancel the common nonzero polynomial. With $x_i=1$ and exactly $j$ of the $y_i$ equal to one and the rest zero, $P_2=P_4=j(a-j)$. The distinct values for $1\le j\le J+1$ give a Vandermonde matrix after row scaling and column reversal.

The [reproduction guide](README.md) and [internal review](REVIEW.md) accompany the proof. The argument still requires long columns and both prefix tests. Its constants depend on $L$ and on the limiting gap. The unrestricted ordinary conjecture remains open here.
