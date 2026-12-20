# Removing the last receiver constraint in the Foulkes comparison

Research draft of 20 December 2026. For diagrams with two missing rows we give an ordinary comparison in a region of quadratic size whenever the ratio of degrees tends to a fixed number strictly between one and two. More generally, with $L\ge2$ missing rows we allow the gap divided by the smaller degree to tend to any positive number below $1/(L-1)$. The proof moves marked arguments back into the ordinary group and handles the last one by a differential identity. The unrestricted conjecture remains open.

## 1. The bound

Use symmetric powers $S^j$ over $\mathbb C$ and stable Schur multiplicities. Let $b=a+g$ with $g\ge1$. Our map is
$$
 M:S^a(S^b V)\longrightarrow S^b(S^a V),\qquad
 M=\operatorname{Av}_{\mathfrak S_b}
         \prod_{i=1}^a\prod_{j=1}^g(u_j\cdot\partial_{v_i}).
$$
Each of the $a$ original arguments contributes one letter to each of $g$ new arguments before averaging. This is a choice of map for ordinary Foulkes. The canonical Foulkes--Howe map is different.

Fix an integer $L\ge2$. For a partition $\lambda$ of $ab$ with at most $a$ rows, pad by zeros. Choose a cut after $t$ columns, $1\le t<a$, and put
$$
 \begin{aligned}
 C&=L(L+1),& B&=2LC,& d&=b-t,& I&=a-t-C+1-L,\\
 \theta_i&=\min(t,\lambda_i),&\mu_i&=\lambda_i-\theta_i,
       &P_j&=\sum_{i=2}^{j+1}\mu_i .
 \end{aligned}
$$

**Theorem 1.** Assume
$$
 \begin{gathered}
   a\ge208L,\qquad (L-1)g+B+L^2\le a,\\
   \sum_{i=a-s+1}^{a}\theta_i>s^2\qquad (L<s\le\min(a,L+g)).
 \end{gathered}                                                       \tag{1}
$$
Suppose both of the following tests hold, possibly at different indices,
$$
 \boxed{\begin{aligned}
   P_k&< kI-\binom{k}{2}-L &&(1\le k\le\min(I,a-L)),\\
   P_h&< h(d+1)-B\binom{h+1}{2}-L^2
                        &&(1\le h\le\min(\lfloor d/B\rfloor,a-L)).
 \end{aligned}}                                                      \tag{2}
$$
Then $M$ is injective on type $\lambda$. In particular
$$
                  [S^a(S^b V)]_\lambda\le[S^b(S^a V)]_\lambda .
$$

**Quadratic range.** Take $t=g+2C$ and $\lambda_{a-L}\ge t$. For $s=L+j$ the column sum in (1) is at least $jt$, exceeding $s^2$ by at least $j(g-j)+(2j-1)L^2$. Replace both prefixes by the total area $P=\sum_{i=2}^a\mu_i$. For fixed $L$ and $g/a\to\alpha$ in $(0,1/(L-1))$, use $k=I$ and $h=\lfloor d/B\rfloor$ for all sufficiently large $a$. The smaller threshold in (2), divided by $a^2$, tends to
$$
               \min\left\{\frac{(1-\alpha)^2}{2},
                            \frac{1}{4L^2(L+1)}\right\}.            \tag{3}
$$
For $L=2$ the second constant is $1/48$. Section 8 also gives a family with $b/a\to2$ and a smaller residual area.

**What changes.** The earlier draft [Several missing rows](../several-free-slots/Several.md), denoted by S below, uses the same map. Its final common receiver can take $m(g+m(m+1))$ letters from $m$ movable positions before reaching any ordinary donor. This constrains the gap. Here we return one position at a time to the ordinary group. The cost in the gap is paid only $m-1$ times. At the last position a differential identity replaces the remaining transfer. The terminal common receiver needs only $B$ letters per position, independent of $g$. There is a cost in the area constant, so the earlier test remains useful.

## 2. Three ingredients from the earlier argument

We specify the dependencies on S. Its main theorem is not assumed. In particular its restriction $Lg\le a$ will be relaxed in Section 5.

**A bound for extraction.** By [S, Lemma 2](../several-free-slots/Several.md#2-a-receiver-that-already-contains-letters), if donors of degrees at least $n$ give $q$ letters each to a receiver of initial degree $r$, a type $\gamma$ in the joint kernel satisfies
$$
       \sum_{i=2}^{k+1}\gamma_i\ge k(n+1-r)-q\binom{k+1}{2}            \tag{4}
$$
for $k$ at most the number of donors with $r+(k-1)q\le n$. In fact, partial extraction from $j-1$ donors is injective by the two-slot commutator. On a highest vector in the kernel the $j$th smallest first exponent is at most $r+jq-1$. Summing the transverse degrees and applying Pieri gives (4). We use the same commutator in the following form. Taking $q$ letters from one donor into a receiver is injective if their degree difference is at least $q$, by the lengths of the $\mathfrak{sl}_2$ strings.

**Selecting the marks.** Suppose a nonzero highest vector of type $\lambda$ is lost. As in [S, Section 3](../several-free-slots/Several.md#3-selecting-the-movable-positions), separate the two groups of columns into independent alphabets $E,V$ by the Cartan inclusion on slot labels. The product of leading bideterminants generates the copy on which identifying the alphabets is an isomorphism. The slot transfers and permutations preserve this identification. In the separated polynomial every $s$ original slots carry at least the sum of the last $s$ parts of $\theta$ in $E$ letters and each slot carries at most $t$.

Choose $m\le L$ maximal such that some monomial has at most $m^2$ letters of $E$ on $m$ slots. Take the minimum such total $e$. Group these marked slots with the $g$ receivers and take output $E$-degree $e$ in the group. If $j>0$ receivers moved outside, the $m+j$ original roles inside had at most $e+j(m+j)\le(m+j)^2$ such letters initially, contrary to maximality or (1). Minimality of $e$ then excludes incoming $E$ letters. A nonzero exterior $E$ coefficient gives
$$
  0\ne F\in S^m(S^b W)\otimes\bigotimes_{i=1}^{a-m}S^{d_i}V,\qquad
        W=E\oplus V,\quad d_i\ge d .                                 \tag{5}
$$
It has total $E$-degree $e$ and type $\mu$ on $V$. Its transfers are killed by averaging just the $m+g$ inside roles. The marked positions are symmetric. The ordinary positions can have distinct degrees.

**Removing products.** Use test variables $v_i\in V$ and $z_j\in W$ for the ordinary and marked positions. Their pure powers span. Put $U=\prod_i v_i$ and $Z=\prod_j z_j$ in the symmetric algebra. A polynomial test satisfies $P\equiv0$ when every product with multipliers completing all slot degrees pairs to zero with $F$. Multiplication within the remaining degrees preserves such an identity.

Write $R_U(T)=R(UT)$ for restriction of a form by a product, with values evaluated by polarization. We need the following consequence of [S, Section 5](../several-free-slots/Several.md#5-recovering-the-divided-equations). Suppose a test $K$ has full marked degrees, degree $C-r$ in each ordinary variable and is multilinear in $g+r$ degree-$m$ forms. If $K\equiv0$ whenever all these forms are restrictions $(P_j)_U$ of degree-$a$ forms, it holds for arbitrary forms. Here $0\le r\le m$.

Indeed, transpose the substitutions to fill $g+r$ receivers starting with degree $m$ from the ordinary positions. At a first failed receiver the ordinary degrees are at least $d-C-g+1=I+L$. The remaining ordinary types are contained in $\mu$ by splitting off the other degrees and using Littlewood--Richardson. Including the current receiver adds at most $m$ boxes to the prefix, after splitting off any $E$ letters in it. With $q=1$ the lower bound (4) is at least $kI-\binom{k}{2}>P_k+m$, by (2). This proves removal. The same bound excludes $m=0$ directly, so below $1\le m\le L$.

## 3. Sections that compose

Fix a linear form $x$ on $W$ nonzero on $V$. For a product $A$ of $a-p$ points write $\Omega=x(A)$ for the product of their $x$ coordinates. On $\Omega\ne0$ we need a right inverse $H^A$ to $P\mapsto P_A$.

Choose $e_0$ with $x(e_0)=1$. In the symmetric algebra set $e_0=1$, writing a tilde for the resulting polynomial on the other generators in $\ker x$. On degree $j$ this identifies homogeneous tensors with polynomials of degree at most $j$. Define
$$
 \widetilde{J_A(F_0)}
     =\left[\frac{\widetilde F_0}{\widetilde A}\right]_{\le p},
 \qquad H_R^A=R\circ J_A,\qquad Q_P^A=P-H^A_{P_A}.                  \tag{6}
$$
The quotient is a truncated power series, with inverse
$\sum_{i=0}^p(\Omega-\widetilde A)^i/\Omega^{i+1}$.
Thus $(H_R^A)_A=R$, $(Q_P^A)_A=0$, and $\Omega^{p+1}$ clears the coefficients of either form. For constant $P,R$ their degrees at each point of $A$ are respectively zero for $Q$ and minus one for $H$. Since $J_A$ only uses the first $p$ transverse degrees, $H_R^A(z^a)$ is divisible by $x(z)^{a-p}$. Also $H^A_{x^p}=x^a/\Omega$.

If $A=UT$ where $U$ has degree $a-m$ and $T$ has degree $m-p$, then
$$
      H^U_{H^T_R}=H^{UT}_R,\qquad
      Q^{UT}_{H^U_R}=H^U_{Q^T_R}.                                    \tag{7}
$$
In the second formula $R$ has degree $m$, in the first degree $p$. Indeed division first by $\widetilde U$ through degree $m$ and then by $\widetilde T$ through degree $p$ agrees with division by their product through degree $p$. Here $H^T$ goes from degree $p$ to degree $m$. All identities in the pairing below are polynomial after the indicated powers of ordinary coordinates are included.

## 4. Keeping independent receiving tests

Let $p$ of the $m$ marked positions remain active. Denote the others by $t_i$ and put
$$
 T=\prod_{i=1}^{m-p}t_i,\quad A=UT,\quad X=x(U),\quad
 Y=x(T),\quad\Omega=XY,\quad Z_p=\prod_{i=1}^p z_i .
$$
Initially $p=m$, with $T=1$. Define
$$
 \mathcal A_p^A(P_1,\ldots,P_{p+g})=
 \sum_{\sigma:[p]\hookrightarrow[p+g]}
    \prod_{i=1}^p P_{\sigma(i)}(z_i^a)
    \prod_{j\notin\operatorname{im}\sigma}P_j(AZ_p).
                                                                      \tag{8}
$$
For $p=m$ we have $\mathcal A_m^U\equiv0$ by (5). On pure powers each receiver gets $UZ$ and an old mark retains its own $a$th power. The normalizations are the same for every assignment.

Use the following two integers to track ordinary and marked degrees,
$$
       \beta_p=(2(m-p)+1)C,\qquad s_p=(m-p)(g+2C).
$$
In particular $\beta_p+C\le B$ and $s_p+L^2\le a$. Call a degree-$a$ form allowed at stage $p$ if it is divisible by $x^{s_p}$. The assertion at stage $p$ is
$$
 \boxed{\quad \Omega^{\beta_p}\mathcal A_p^A
      (P_1,\ldots,P_j,H^A_{R_1},\ldots,H^A_{R_{p+g-j}})
       \equiv0,\qquad 0\le j\le p .\quad}                            \tag{9}
$$
The $P_i$ are arbitrary allowed forms and the $R_i$ are arbitrary degree-$p$ forms. There are at most $p$ uncleared old evaluations of $H$ in each term, since $H_R^A(AZ_p)=R(Z_p)$. The ordinary degrees in (9) are $\beta_p+j-p$, including at the $t_i$. These $t_i$ may use any multipliers up to their original degrees $b$.

**Starting the induction.** For $p=m$, $s_m=0$ and $\beta_m=C$. First take the $j$ displayed $P$ tests to be $Q^U_{P_i}$. We verify this version by decreasing $j$. Start with the raw equation (8) multiplied by $X^C$, prescribe these $j$ projections and leave the other tests arbitrary $G$. This is legal by expansion in a basis since $m(m+1)\le C$ and $C+g\le d$. Expand each remaining $G=Q_G^U+H^U_{G_U}$. More than $m$ projections give zero since they cannot be assigned to receivers. Terms with more than $j$ projections vanish by induction, substituting the $G_U$ into the free arguments. These substitutions use ordinary multipliers of degree one each. What remains is (9) with $j$ projections and every $R$ of the form $G_U$. Section 2 with $r=m-j$ removes these restrictions. This also treats the initial case $j=m$. Expanding the first $j$ arbitrary forms into their two summands now gives (9).

## 5. What one stage recovers

For $p\ge2$ we claim that (9) implies
$$
        \Omega^{\beta_p+C}\prod_{i=1}^p x(z_i)^{s_{p-1}}\equiv0 .
                                                                      \tag{10}
$$
This means that arbitrary remaining degrees are available at every position. We give the details because the marked tests in (9) have a restriction and the gap range in S is smaller.

**The small calculation.** For $r\le p$ symmetric donors of degree $b$, give $g$ receivers $a-r$ first letters each. Transfer one letter along every edge and symmetrize. On inputs with at most $r^2$ transverse letters, keeping outputs with at least $g$ positions entirely in the first letter determines the input.

Use the [count in S, Lemma 4](../several-free-slots/Several.md#6-counting-exchanges-among-the-movable-slots) with the weight of a nonempty transverse list of size $i$ changed to $1/(16\binom ai)$, keeping weight one on an empty list. Here $r^2\le a$. For clarity, after dividing each column by the coefficient of transferring only first letters and scaling by the output weights over the input weights, an array of transverse transfers contributes
$$
                 16^{u-c}\prod_j\binom a{h_j}^{-1}
$$
to its retained column sum. Here $u$ initially nonempty lists were emptied, $c$ receiving lists are nonempty, and $h_j$ is the number of transverse letters reaching receiver $j$. The formula follows by cancelling the falling factorials for choosing the letters with the change of binomial weights on the donors.

Call an array column plain if it is empty or moves just one singleton list. Arrays with only plain columns preserve the list multiset. Denote their total diagonal contribution by $T_0$. Once the other columns are fixed, plain columns contribute a factor at most $T_0$, since they use a subset of the available singletons and receivers. Charge an emptied singleton a factor $16$ on its edge, and an emptied longer list at most $4$ per edge. With $\rho=r/a\le1/208$, the other choices per receiver have sum bounded by
$$
 \rho/4+\sum_{j=2}^r16^{j-1}\frac{\binom rj}{\binom aj}
       \le\rho/4+\frac{16\rho^2}{1-16\rho}\le\rho/3.
$$
Since $rg\le Lg\le2a$ by (1), the whole column sum is at most $T_0\exp(2/3)<2T_0$. This proves strict column diagonal dominance. For $r=0$ there is nothing to check.

**The list induction.** Use a basis of forms beginning with $x$. Write a test on each marked slot as a list of transverse letters padded to its degree by $x$. Take $j=p$ in (9) and the remaining $g$ tests from $R=x^p$. Thus for any allowed $p$ tests we have (8) with those tests and $g$ copies of $x^a$, multiplied by $\Omega^{\beta_p-g}$. This expression is understood by (9) even when the exponent is negative.

Designate $r$ of the $p$ input lists of total transverse size $q\le r^2$. Set
$$
                  D_r(q)=p(p+1)-r(r+1)+q .
$$
We show that the product of the degree-$b$ marked tests times $\Omega^{\beta_p+D_r(q)}$ annihilates $F$ if every other list has size at most
$$
                             a-s_p-D_r(q).                           \tag{11}
$$
Proceed by decreasing $r$ and increasing $q$. Fix the other lists and prescribe them in the outside output positions. In the remaining $r+g$ positions take all lists of total size $q$ with at least $g$ pure positions. These are allowed tests since $q\le L^2\le a-s_p$. Multiply the preceding equation by $\Omega^{D_r(q)}$.

If $j$ receivers are outside, $l=r+j$ old marks are inside. Count the transverse letters sent from inside marks to outside receivers by $u$, from outside marks to inside receivers by $v$, and from the ordinary positions of $A$ to inside receivers by $w$. The inside input total $q'$ satisfies
$$
  q'=q+u-v-w\le l^2,\qquad
  D_r(q)-D_l(q')=j(l+r+1)-u+v+w\ge j+v+w
$$
since $u\le jl$. An outside marked input gains at most $j+v$ letters beyond its prescribed size, so it obeys (11) at the earlier pair. At most $j+w$ receivers fail to contribute the entire factor $\Omega$. Thus if $j+v+w>0$ we have enough factors for the induction hypothesis and the term vanishes. For $j=v=w=0$ the exterior contributions are fixed and the small calculation applies to the $r$ inside marks. This proves the claim. More precisely, all outside marked lists are fixed in this last case, and each receiving position gets $a-r$ first letters from outside the $r$ marks. For each fixed multiplier in the ordinary variables, the unknown pairings on the inside marks form a symmetric tensor of transverse degree $q$. Its retained output coefficients vanish by the preceding equation, up to the same nonzero normalization of the transfer. The small calculation forces this tensor to vanish.

At $r=q=0$ all marked tests divisible by $x^{g+s_p+p(p+1)}$ are covered, with outside exponent $\beta_p+p(p+1)$. Since $s_{p-1}=s_p+g+2C$ and $p(p+1)\le C$, this proves (10).

## 6. Returning a mark to the ordinary group

We now show that (10) at stage $p+1$ supplies (9) at stage $p$, for $1\le p<m$. The following argument always starts from the original $m$-slot identity. This permits arbitrary tests on positions returned at earlier stages.

Keep $T,A,X,Y,\Omega$ as in Section 4 for the new stage $p$. Put $K=\beta_p-C=2(m-p)C$ and $s=s_p$. By (10) at stage $p+1$ and marked symmetry we have
$$
      X^K\prod_{i\in J} x(z_i)^s
                  \prod_{i\notin J}x(z_i)^K\equiv0
                 \quad (J\subseteq[m],\ |J|=p+1),                  \tag{12}
$$
where all $m$ original marked variables are temporarily denoted by $z_i$. Here $s\ge K$, and $a-m\ge s$.

**Forcing the exterior assignments.** In (9) at $m$ use $m-p$ tests divisible by $x^K$ as exterior tests. For the remaining $p+g$ tests take at most $p$ allowed forms and the rest of the form $H_R^U$ with $R$ arbitrary of degree $m$. Multiply by $X^K$. Whenever an exterior test is assigned to a receiver, at least $p+1$ marked slots get a form divisible by $x^s$. This includes each $H_R^U$ since its first-letter power is at least $a-m$. All other marked slots get at least $K$ first letters. The power $X^C$ from the initial equation clears all denominators before (12) is used.

All exterior tests must therefore occupy old positions. In the pairing their assignments give equal contributions by symmetry, and their common multiplicity is $(m)_{\underline{m-p}}$. Fix them on the variables of $T$. Their arbitrary quotients by $x^K$ furnish all multipliers of degree $a-K$ on these slots. It follows that
$$
       X^{K+C}Y^K\mathcal A_p^{UT}(P_1,\ldots,P_j,
                  H^U_{R_1},\ldots,H^U_{R_{p+g-j}})\equiv0          \tag{13}
$$
for $j\le p$ and allowed $P_i$. In (13) the $R_i$ are still degree-$m$ forms. A receiver now gives $R_i(TZ_p)$. In particular the degree at each point of $T$ is $K+g$.

**Removing the returned points.** We prove the projected version of (9) with first $j$ tests $Q_D^{UT}$, where each $D$ is either an allowed constant form or $H_R^U$ for a constant $R$. These two choices will be used together. For $u$ tests of the latter kind, the cleared expression has degree $\beta_p+j-p-u$ on $U$ and $\beta_p+j-p$ on $T$. The coefficients are polynomial. Each marked evaluation has denominator at worst $X^{m+1}Y^{p+1}$ by (6) and (7). There are only $p$ marked evaluations.

First (13) multiplied by $Y^C$ permits any $j$ of these projected tests while the remaining tests are still $H_R^U$. To see this, expand a prescribed projection as
$$
              Q_D^{UT}=D-H^U_{H^T_{D_{UT}}}.
$$
For constant $D$, the coefficients supplied by $D_{UT}$ are linear in each point of $U$ and $T$. For $D=H_R^U$ we have $D_{UT}=R_T$, independent of $U$. In either case the $H^T$ denominators use at most $p+1$ powers of $Y$ per test. Thus $Y^C$ suffices. The coefficients multiplying (13) are ordinary polynomials and all resulting degrees fit, since $\beta_p\le B\le d$ and $\beta_p+g\le b$.

Proceed by descending $j$ as in Section 4, now expanding each remaining test by
$$
                  H_R^U=Q^{UT}_{H_R^U}+H^{UT}_{R_T}.                \tag{14}
$$
More than $p$ projections vanish. Terms with more than $j$ projections vanish by induction, since the new projections are among the two choices just allowed. Replacing the free arguments by $R_T$ uses only ordinary multipliers in $T$. What remains is the projected equation with all free degree-$p$ forms restricted to $R_T$.

To remove those restrictions, transpose the $p+g-j$ substitutions. Each point of $T$ is a donor of remaining degree $b-\beta_p+p-j$, and each receiver starts with $p$ letters. Even at the last receiver a donor starts with $a-\beta_p+1\ge m$ letters, and the receiver has at most $m-1$ before each step. These transfers are injective by the two-slot commutator. This proves the projected equation with independent degree-$p$ tests. Finally expand arbitrary allowed forms as $P=Q_P^{UT}+H^{UT}_{P_{UT}}$. This gives (9) at stage $p$.


## 7. The final marked position

Take $p=1$. Write $A=\prod u$ for the product of all $a-1$ other points. Set
$$
 \beta=\beta_1=(2m-1)C,\quad z=z_1,\quad w=x(z),\quad
             \bar u=\sum_{u\mid A}\frac{u}{x(u)},\quad n=g+1 .
$$
The sum counts positions with multiplicity. Following the [one-position argument](../one-free-slot/Independent.md), keep the power $\beta$ variable. The linear truncation in (6) gives
$$
          H_R^A(z^a)=\Omega^{-1} w^{a-1}
                               \big(aR(z)-wR(\bar u)\big).
$$
In (9) take $j=0$. Choosing each lift in turn for the old position differentiates the product of the $n$ linear forms. Such products span, so for every degree-$n$ form $P$,
$$
     \Omega^{\beta-1}w^{a-1}
               \big(anP(z)-w\partial_{z,\bar u}P(z)\big)\equiv0 .   \tag{15}
$$
Here $\partial_{z,v}$ denotes differentiation of $z$ in direction $v$.

**Recovering the uncorrected product.** We claim
$$
                       \Omega^{\beta-1} w^{a-1}\equiv0.              \tag{16}
$$
For any linear form $y$, take $P=w^{n-j}y(z)^j$ in (15). We induct on $0\le j\le n$ to obtain the vanishing of $\Omega^{\beta-1}w^{b-j}y(z)^j$. Since $x(\bar u)=a-1$, the initial coefficient is $an-(a-1)n=n$. For $j>0$ add $j/(\beta-1)$ times the derivative of the previous identity with respect to the parameter $x$ in direction $y$, holding the multipliers fixed. The two terms with $y(\bar u)$ cancel. The remaining coefficient is
$$
            an-(a-1)(n-j)+\frac{j(b-j+1)}{\beta-1}>0 .
$$
At $j=n$ the powers $y(z)^n$ span all completions, proving (16).

**A second proof of (16).** Put $f=a-1$ and $D=f(\beta-1)$. Use an auxiliary point $v$ and the two transfers
$$
 G=x(v)^D w^fP(z),\qquad
 \mathcal R=(z\cdot\partial_v)(v\cdot\partial_z),\qquad
 c=(\beta-1)an+f(D+1)+n .
$$
Direct differentiation gives
$$
 \frac{c-\mathcal R}{\beta-1}G
      =anG-f x(v)^{D-1}w^{f+1}\partial_{z,v}P(z).
$$
Polarize $v$ into $\beta-1$ copies of each point of $A$. The right side becomes the test in (15), since $f(\beta-1)/D=1$. The span of the $G$ is stable under $\mathcal R$. Indeed a term $x(v)^{D-1}y(v)w^{f+1}P'(z)$ with $P'$ of degree $n-1$ belongs to that span by differentiating $x(v)^Dw^{f+1}P'(z)$ in the parameter $x$ and subtracting the term from $w$.

On bidegree $(D,b)$ the two-slot strings of highest weight $D+b-2i$ give eigenvalues $(b-i)(D-i+1)$, $0\le i\le\min(D,b)$. The difference between $c$ and their maximum is
$$
                      c-b(D+1)=(\beta-1)n>0 .
$$
Thus $c-\mathcal R$ maps the span onto itself. After polarization the tests in (15) span the tests in (16) with degree-$n$ completions.

**Removing the shift.** For an allowed form $P$ of degree $a$, subtract from (9) at $j=1$ its $j=0$ version with one free argument set to $P_A$. The coefficients of this substitution are polynomial on the outside points. The projected test $Q_P^A$ must occupy the old position. The remaining receiving factors span degree $g$ in $z$, giving $\Omega^\beta Q_P^A(z^a)\equiv0$. We also have the identity
$$
 \Omega^\beta H_R^A(z^a)=
 \left(a+\frac{a-1}{\beta-1}\right)\Omega^{\beta-1} w^{a-1}R(z)
     -\frac{w}{\beta-1}\partial_{x,R}
                        \left(\Omega^{\beta-1}w^{a-1}\right).
$$
Both terms vanish in the pairing by (16) and its derivative. Differentiate first for a fixed basis of directions $R$, then substitute $R=P_A$ by multiplying the resulting identities by its coefficients. Adding the projected and lifted tests recovers all allowed $P$. Including the marked multipliers gives
$$
                            \Omega^\beta w^{s_1}\equiv0 .           \tag{17}
$$

**Completing the proof of Theorem 1.** Return to (9) at $p=m$ with $m$ tests divisible by $x^\beta$ and $g$ lifts $H^U_{R_j}$. Multiply by $X^\beta$. Whenever a lift goes to an old mark, its first-letter power is at least $a-m\ge s_1$. All other marks get at least $\beta$ first letters, since $a-m\ge\beta$. The factor $X^C$ clears all denominators. Thus (17), used with that mark as the last one, kills these terms. The remaining assignments are equal in the pairing by symmetry. Removing the arbitrary degree-$(a-\beta)$ quotients of the old tests gives
$$
               X^{\beta+C}\prod_{i=1}^m x(z_i)^\beta
                          \prod_{j=1}^g R_j(Z)\equiv0 .
$$
Transpose these $g$ substitutions. Each of $m$ marked donors starts with $b-\beta$ letters. Even before the last receiver each donor has at least $a-\beta+1\ge m$ letters. The receivers start empty, so the transfers are injective one at a time. We may omit all $R_j(Z)$. Since $\beta+C\le B$, we obtain
$$
                        X^B\prod_{i=1}^m x(z_i)^B\equiv0 .
$$
This holds for all $x$ by polynomiality. Equivalently, extracting $B$ letters from each of the $a$ positions into one empty receiver kills $F$.

View the ordinary positions in $W$ by the inclusion of $V$. In the decomposition under $\mathrm{GL}(W)$ any type $\gamma$ supporting $F$ restricts to type $\mu$ on $V$ with $E$-degree $e$. Thus $\mu\subseteq\gamma$ and $|\gamma|-|\mu|=e\le L^2$ by Littlewood--Richardson. In particular $\sum_{i=2}^{h+1}\gamma_i\le P_h+L^2$. The extraction is equivariant on the ambient tensor product over $W$. Its kernel bound (4) with $q=B$, $n=d$, $r=0$ and $k=h$ contradicts the second inequality of (2). This proves the theorem.

## 8. Two families with growing multiplicity

Both families use the diagram
$$
 \lambda=\big(ab-(H-1)t-S,\ t+S,\ t^{H-2}\big),\qquad
                      H=a-L,\quad t=g+2C .                         \tag{18}
$$
Here $S$ denotes the residual area below the top row. Thus every positive prefix in (2) equals $S$. We always have $a(b-t)>2S$, so the rows are ordered.

**A family for every $L$.** For integers $L\ge2$, $N\ge3$ put
$$
       J=(2L-1)N,\quad a=2BJ,\quad g=4BN,\quad S=2BJ(J-1).
$$
Then $g/a=2/(2L-1)>1/L$. The gap condition of the previous several-position test fails. We have $a\ge208L$ and $a-(L-1)g=2BN\ge B+L^2$. As $a-g\ge a/3$ and $a/12\ge3C+L-1$, the index $I$ is at least $a/4$. Use $k=I$ and $h=2J-1=\lfloor d/B\rfloor$. The first threshold is $I(I+1)/2-L>a^2/48>S$. The second exceeds $S$ by
$$
                    J(B-4C+2)+2C-1-L^2>0 .
$$
For example $L=2,N=3$ gives $(a,b)=(432,720)$ and
$$
                    \lambda=(178884,3756,300^{428}).
$$
The residual area is $3456$, the two thresholds are $7873$ and $3481$, and the source contains at least ten copies.

**Approaching twice the smaller degree.** Take $L=2$, $N\ge6$ and
$$
           J=N,\qquad a=48N^2,\qquad g=a-12N,\qquad S=24N^2 .
$$
Now $b/a=2-1/(4N)$. The gap condition in (1) holds since $12N\ge28$. Take $k=I=12N-19$ and $h=2N^2-1$. The thresholds are $\binom{I+1}{2}-2$ and $h(24N^2-11)-4$, both greater than $S$. The area in this family grows linearly in $a$.

**Source multiplicity.** We construct $J+1$ independent highest vectors in each family. Use coordinates starting with $x_i,y_i$ at the $a$ input positions. Put $c=S/(2J)-2$, so $c=B(J-1)-2$ in the first family and $c=12N-2$ in the second. In each case $c$ and $t$ are positive even integers, $4J\le H$ and $t+c+4J\le b$.

Take the initial minor of height $H$ on the first $H$ positions to power $t$. On $2J$ disjoint pairs among those positions multiply in the brackets $(x_i y_j-x_j y_i)^c$. Pad each position to degree $b-4J$ with its first coordinate and average over the $a$ positions. This highest vector is nonzero by evaluation at generic real points, since every exponent used is even.

For $q=2,4$ put $P_q=\sum_{i<j}(y_i/x_i-y_j/x_j)^q$. Multiply the averaged vector by each of the symmetric expressions
$$
                  \left(\prod_i x_i^{4J}\right)P_2^{2J-2r}P_4^r,
                         \qquad 0\le r\le J .
$$
They are polynomials since each denominator uses at most $4J$ copies of any $x_i$. Translation invariance of the differences gives the highest equations. The added second weight is $4J$, so the total second weight is $t+2Jc+4J=t+S$, as required. To prove independence, cancel the common nonzero vector as a polynomial factor. Set $x_i=1$ and set exactly $l$ of the $y_i$ to one and all others to zero. For $1\le l\le J+1$ we have $P_2=P_4=l(a-l)$, with distinct positive values. The resulting matrix is Vandermonde after row scaling and reversal of columns.

## 9. Comparing the two bounds

Theorem 1 and [S, Theorem 1](../several-free-slots/Several.md#1-the-result) cover different sets of diagrams. We first compare the sufficient area bounds for the same cut $t=g+2C$. Then we show that changing the cut or the parameter $L$ does not erase the distinction.

**The crossover.** Fix $L\ge2$. For $g/a\to\alpha$ in $(0,1/L)$, the limiting coefficient of $a^2$ allowed below row one beyond the cut in S is
$$
                         \frac{(1-L\alpha)^2}{2C}.
$$
This is smaller than the first term in (3). Comparing it with the second term in (3) gives equality of the two area bounds at
$$
                         \alpha_L=\frac{1-1/\sqrt{2L}}{L}.
$$
Below $\alpha_L$ the coefficient in S is larger. Above $\alpha_L$ the present one is larger and stays positive through the additional range $1/L\le\alpha<1/(L-1)$. With two missing rows the crossover is at $b/a\to5/4$. These are leading constants for the total area test. The prefix tests can give more.

**Where Theorem 1 gains.** In the first family of Section 8 a smaller parameter $L'<L$ fails the column condition of S already at $s=L'+1$, where all bottom rows counted are empty. Every $L'\ge L$ fails $L'g\le a$. This works for all choices of cut in S.

**Where S gains.** Conversely, in (18) take
$$
      L=2,\quad N\ge2,\quad a=240N,\quad g=24N,\quad
                 t=g+12,\quad S=2304N^2 .
$$
Here the letter $S$ in the display denotes the residual area. In the earlier test $A=a-2g-24=192N-24$, so $k=A/6=32N-4$ gives threshold
$$
               k(A+1)-6\binom{k+1}{2}=k(3k-2)>2304N^2 .
$$
The column condition holds as in Section 1. These diagrams have at least $6N+1$ source copies by the construction in Section 8 with $J=6N$ and $c=192N-2$.

For every parameter $L'\ge2$ in Theorem 1 we have $B'\ge24$. For every permitted cut $t'<a$ and every positive index $h$, the second prefix and its proposed upper bound satisfy
$$
 \begin{aligned}
  P_h&\ge\lambda_2-t'>2304N^2-216N+12,\\
  h(b-t'+1)-B'\binom{h+1}{2}-(L')^2
       &\le\frac{(264N+1)^2}{48}<2304N^2-216N+12 .
 \end{aligned}
$$
Thus this entire family fails the second test. The comparison concerns the two sufficient criteria. Failure of a criterion makes no assertion about the kernel.

The column and prefix conditions remain essential to the present proof. The ordinary conjecture for general diagrams is open here. See the [reproduction guide](README.md) and [internal review](REVIEW.md) for the scope of the checks.
