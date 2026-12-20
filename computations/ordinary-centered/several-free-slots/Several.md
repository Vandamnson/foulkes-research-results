# Several missing rows in the Foulkes comparison

Research draft of 20 December 2026. We give a sufficient condition for the ordinary Foulkes comparison with any prescribed number of missing rows. The gap between the degrees may grow linearly in the smaller degree. The main step is to recover equations with several freely chosen receivers after averaging. We divide by a common product only after proving that the divided polynomial still annihilates the input. This keeps the order of extraction from the ordinary slots independent of the gap. The unrestricted conjecture remains open.

## 1. The result

Let $S^i$ denote symmetric power. Write $b=a+g$ with $g\ge1$. We use the map
$$
 M:S^a(S^b V)\longrightarrow S^b(S^a V),\qquad
 M=\operatorname{Av}_{\mathfrak S_b}
               \prod_{i=1}^a\prod_{j=1}^g (u_j\cdot\partial_{v_i}).
$$
Here $v_i$ are the original arguments of a polynomial and $u_j$ are fresh ones. Each fresh argument receives one letter from every original argument. The product is followed by averaging over all $b$ positions. This is an ordinary comparison map, distinct from the canonical Foulkes--Howe map. We work over $\mathbb C$ in stable dimension.

Fix an integer $L\ge1$. For $\lambda\vdash ab$ with at most $a$ rows, pad by zeros and cut after $t$ columns. Use the notation
$$
 \begin{aligned}
 \theta_i&=\min(t,\lambda_i),&\mu_i&=\lambda_i-\theta_i,
                    & p_k&=\sum_{i=2}^{k+1}\mu_i,\\
 C&=L(L+1),& d&=b-t,& A&=d-L(g+C).
 \end{aligned}
$$

**Theorem 1.** Suppose $a\ge36L$, $Lg\le a$ and $1\le t<b$. Assume
$$
    \sum_{i=a-s+1}^a\theta_i>s^2
                       \quad(L<s\le\min(a,L+g)).                    \tag{1}
$$
If for some $1\le k\le a-L$ we have
$$
       \boxed{\quad kC\le A,\qquad
       p_k<H:=k(A+1)-C\binom{k+1}{2},\quad}                         \tag{2}
$$
then $M$ is injective on the entire type $\lambda$. In particular,
$$
              [S^a(S^b V)]_\lambda\le [S^b(S^a V)]_\lambda ,
$$
where brackets denote Schur multiplicity.

**A direct choice.** Suppose $\lambda_{a-L}\ge t=g+2C$. This implies (1). Indeed at $s=L+j$ the lower bound $jt$ exceeds $(L+j)^2$ since
$$
                 jt-(L+j)^2=j(g-j)+(2j-1)L^2>0 .
$$
Take $k=\lfloor A/C\rfloor$ whenever $1\le k\le a-L$. One may replace $p_k$ in (2) by the entire area $\sum_{i\ge2}\mu_i$. For fixed $L$ and $g/a\to\alpha$ with $0<\alpha<1/L$ we get
$$
                   \frac{H}{a^2}\longrightarrow
                           \frac{(1-L\alpha)^2}{2L(L+1)} .           \tag{3}
$$
This applies to diagrams of exactly $a-L$ rows. Section 8 gives families in which $L$ can also tend to infinity.

**Idea.** The first $t$ columns distinguish most original arguments from the new ones. At most $L$ original positions can still move. Section 3 leaves these together with the $g$ receivers. Sections 4 and 5 undo a common factor in the resulting equations. Section 6 counts exchanges within that smaller group. Only the movable slots need a derivative order growing with $g$. The much larger group of ordinary slots needs at most $L(L+1)$ derivatives per slot.

The [single-slot argument](../one-free-slot/Independent.md) gives a sharper bound for $L=1$. Here the same construction treats all $L$ simultaneously. We use the separation and counting method of the earlier project drafts *Foulkes multiplicities with a growing number of missing rows* and *An ordinary comparison from the first rows below the top*. The normalization in Section 5 is the change that removes the gap from the ordinary derivative order.

## 2. A receiver that already contains letters

For a partition $\gamma$ write $p_k(\gamma)=\sum_{i=2}^{k+1}\gamma_i$. Donors are separate vector arguments with prescribed degrees. A receiver is a further argument $u$. We will use both a single receiver and a sequence of independent receivers.

**Lemma 2.** Suppose there are at least $k$ donors, each of degree at least $n$. Let the receiver start in degree $r$. Extract $q\ge1$ letters from each donor into this receiver by applying the product of $(u\cdot\partial_{v_i})^q$. If
$$
                    r+(k-1)q\le n,
$$
then every irreducible type $\gamma$ in the kernel on donors and receiver satisfies
$$
               p_k(\gamma)\ge k(n+1-r)-q\binom{k+1}{2}.              \tag{4}
$$

**Proof.** We adapt the [partial extraction argument](../alternating-recovery/Recovery.md#2-what-a-repeated-factor-forces). Take a nonzero highest vector of type $\gamma$. For any one of its monomials, order the exponents of the first letter on the donors as $w_1\le w_2\le\cdots$. Extract from the first $j-1$ of these donors, with $1\le j\le k$. The partial operator is injective. At each step the degree difference between donor and receiver is at least $q$, so every two-slot $\mathfrak{sl}_2$ string has room for $q$ steps toward the receiver. This uses the transfer commutator in [quadratic stabilization](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). In particular the coefficient of the specified monomial in the untouched donors remains nonzero.

Specialize the receiver to the first basis covector. At least one untouched exponent in every surviving term is less than $q$. Otherwise the remaining derivatives in the first letter could not kill that term, since different surviving monomials give different outputs. To return to $u=(u_1,u')$, write the donor coordinates as $(x_i,y_i)$. The highest equations replace $y_i$ by $y_i-x_i u'/u_1$ and supply the factor $u_1^{r+(j-1)q}$. Only terms of degree at most $r+(j-1)q$ in $u'$ survive. Thus
$$
                              w_j\le r+jq-1 .
$$
Fixing all first-letter exponents preserves the highest equations for the other letters. The first $k$ chosen donors contribute at least $\sum_{j=1}^k(n-w_j)$ transverse letters. Multiplying these symmetric powers first gives at most $k$ rows by Pieri. The other transverse factors cannot shrink those rows. This proves (4).

**Two uses of containment.** If donor types are contained as diagrams in $\mu$, then after removing letters the types on the remaining donors are still contained in $\mu$. Indeed, split off the removed degrees before contracting them and use Littlewood--Richardson. This applies also when the removed letters enter other arguments. If a receiver of degree at most $m$ is then grouped with the donors, the joint types have $p_k(\gamma)\le p_k(\mu)+m$. We will allow this entire extra $m$ in Section 5. Spectator arguments cause no difficulty since one can take their coefficients before testing a kernel.

## 3. Selecting the movable positions

Suppose $M$ kills a nonzero highest vector of type $\lambda$. Use two independent coordinate alphabets, named $E$ and $V$, for the first $t$ columns and the remaining columns. Write $W=E\oplus V$. On the $b$ slot labels take the Cartan inclusion
$$
      \mathbf S_\lambda\mathbb C^b\longrightarrow
                \mathbf S_\theta\mathbb C^b\otimes
                \mathbf S_\mu\mathbb C^b.
$$
Matrix Cauchy realizes these slot representations as the respective spaces of coordinate highest vectors. The product of the two leading bideterminants generates the indicated irreducible copy. Identifying the alphabets gives an isomorphism on that copy since it takes the generator to the nonzero leading bideterminant of type $\lambda$. Invert this isomorphism. Transfers now act by the sum of their two alphabet actions and the kernel equation is preserved. The separated polynomial is symmetric in the old positions, of degree $b$ in each, and initially independent of the new positions.

In every monomial the $E$-degree on any $s$ old slots is at least $\sum_{i=a-s+1}^a\theta_i$ and at most $t$ per slot. Indeed the $E$-space is spanned by products of initial minors with heights the column lengths of $\theta$, using only the $a$ old labels. A minor of height $h$ uses at least $(h+s-a)_+$ of the specified slots.

Choose $m\le L$ maximal such that some monomial has total $E$-degree at most $m^2$ on $m$ old slots. The value zero is allowed. Among such groups of size $m$ take the smallest total $e$. Place these $m$ slots together with the $g$ receivers inside, leaving $a-m$ ordinary positions outside. In the zero output take total $E$-degree $e$ inside.

If $j>0$ receivers are outside, then $m+j$ original roles are inside. Their starting $E$-degree is at most
$$
                        e+j(m+j)\le(m+j)^2
$$
since only the $j$ outside receivers can take letters away from them. This contradicts maximality for $m+j\le L$ and (1) otherwise. Thus all receivers are inside. Minimality of $e$ now excludes every transfer of an $E$-letter from outside.

Fix a monomial of the exterior $E$ variables giving a nonzero input coefficient at this minimum. The remaining tensor is
$$
       0\ne F\in S^m(S^b W)\otimes
                     \bigotimes_{i=1}^{a-m} S^{d_i}V,\qquad d_i\ge d .
$$
It has type $\mu$ on the entire $V$ alphabet. Its image is zero under the transfers into $g$ receivers followed by averaging just the $m+g$ inside roles. Indeed, in the full average every allocation of the receiver roles has the same weight by the separate symmetries. With no outside receiver, the old labels can be fixed outside by old symmetry, leaving precisely this smaller average. All outside transfers use only $V$. No symmetry is required between the ordinary positions of $F$.

## 4. A section of restriction to products

From now on $z_1,\ldots,z_m\in W$ and $v_1,\ldots,v_{a-m}\in V$ are test variables. They define pure powers in the input tensor spaces. Write
$$
          U=v_1\cdots v_{a-m},\qquad Z=z_1\cdots z_m
$$
in the symmetric algebra of $W$. For a degree-$a$ form $B$ write $B(UZ)$ for the value of its polarization. A test $T$ of full degree $b$ in each $z_i$ and possibly lower degree in the ordinary positions satisfies $T\equiv0$ if every product with ordinary multipliers completing its multidegree pairs to zero with $F$. Only polynomial tests are used with this notation. One may multiply such identities further within the degree limits.

For degree-$a$ forms $B_1,\ldots,B_{m+g}$ put
$$
 \mathcal A(B_1,\ldots,B_{m+g})=
  \sum_{\sigma:[m]\hookrightarrow[m+g]}
     \prod_{i=1}^m B_{\sigma(i)}(z_i^a)
     \prod_{j\notin\operatorname{im}\sigma} B_j(UZ).
                                                                     \tag{5}
$$
On pure powers, a receiver gets $UZ$ and an original inside position retains $z_i^a$. The falling factorials from differentiation and the normalization of the average are constant across the assignments. Thus Section 3 gives $\mathcal A\equiv0$. Each ordinary degree in (5) is $g$.

Put $D=m(m+1)$. For $m>0$ we need a section of
$$
             B\longmapsto B_U,\qquad B_U(T)=B(UT)
                              \quad(T\in S^m W).
$$
Fix $x\in W^\vee$ nonzero on $V$, and put $X=\prod_i x(v_i)$. Choose $e_0\in W$ with $x(e_0)=1$. On homogeneous tensors set $e_0=1$, leaving the other variables in $\ker x$. This identifies $S^jW$ with polynomials of degree at most $j$ in the symmetric algebra of $\ker x$. Write a tilde for this substitution. The constant term of $\widetilde U$ is $X$.

On $X\ne0$ define $J:S^aW\to S^mW$ by
$$
       \widetilde{J(T)}
           =\left[\widetilde T
               \sum_{i=0}^m\frac{(X-\widetilde U)^i}{X^{i+1}}
             \right]_{\le m}.                                       \tag{6}
$$
The brackets discard terms of degree above $m$. Multiplication by $\widetilde U$ telescopes the sum to one modulo those terms. Thus $J(UT)=T$ for $T\in S^mW$. For a degree-$m$ form $R$ set
$$
              H_R=R\circ J,\qquad Q_B=B-H_{B_U}.
$$
Then $(H_R)_U=R$ and $(Q_B)_U=0$. For constant $R,B$ the ordinary degrees of $H_R,Q_B$ are respectively $-1,0$ as rational functions in each $v_i$. Multiplication by $X^{m+1}$ clears either denominator.

## 5. Recovering the divided equations

We first record two consequences of (2). Use $p_k=p_k(\mu)$. The following inequalities hold for each $0\le m\le L$,
$$
 \begin{aligned}
 d-D-g+1&\ge m+k,\\
 k(d-D-g+1-m)-\binom{k}{2}-m&\ge H,\\
 d-m&\ge kD,\qquad k(d-m+1)-D\binom{k+1}{2}\ge H .
 \end{aligned}                                                       \tag{7}
$$
For the first inequality use $d\ge L(g+C)+kC$ and $C\ge L+1$. For the second, subtract $H$ and use $L(g+C)\ge g+D$. The difference is at least $k(C-m)-m+(C-1)\binom{k}{2}\ge0$. The last line follows from $C\ge D$ and $L(g+C)\ge m$.

**Removing ordinary products.** Let $0\le r\le m$. Suppose a test $K$ is multilinear in $g+r$ independent degree-$m$ forms $R_j$ and has degree $D-r$ in each ordinary slot. Suppose
$$
                K\big((P_1)_U,\ldots,(P_{g+r})_U\big)\equiv0
$$
for all degree-$a$ forms $P_j$. Then $K(R_1,\ldots,R_{g+r})\equiv0$ for all $R_j$.

Indeed, pair $K$ against $F$ leaving the $R_j$ and the ordinary multipliers free. The resulting tensor has ordinary degrees $d_i-D+r$ and $g+r$ receivers initially of degree $m$. On the ordinary donors its types are contained in $\mu$ by splitting off the other degrees. The hypothesis says that adding one letter from each ordinary donor to each receiver kills the tensor. This follows by transposing the substitutions $R_j=(P_j)_U$.

At a first failed receiver the donor degrees are at least $d-D-g+1$. Split the current receiver by its $E$ and $V$ degrees. Its $V$ degree is at most $m$. By Section 2 the joint $V$ types at this step have prefix at most $p_k+m$. But (4) with $q=1$ and (7) require a prefix at least $H+m$. This contradicts (2). The removal assertion follows. For $m=0$ this same argument applies directly to the transfers of $F$ without any inside old roles. It excludes that case.

**Lemma 3.** Let $1\le m\le L$. Take $0\le c\le m$, arbitrary $B_1,\ldots,B_c$ and a linear form $y\in W^\vee$. Put $Y=\prod_i y(v_i)$. Then
$$
      P=Y^{c-g}\mathcal A(B_1,\ldots,B_c,
                   \underbrace{y^a,\ldots,y^a}_{m+g-c})
                   \quad\text{is polynomial and}\quad P\equiv0.    \tag{8}
$$
The ordinary degree of $P$ is $c$. When $c<g$ direct cancellation of $Y^{g-c}$ in an annihilating test would be unjustified.

**Proof.** Use $x$ from (6), chosen independently of $y$. For $0\le j\le m$ and $r=m-j$ form
$$
 K_j=X^D\mathcal A(Q_{B_1},\ldots,Q_{B_j},
                                H_{R_1},\ldots,H_{R_{g+r}}).
                                                                     \tag{9}
$$
Only terms assigning the $j$ forms $Q$ to old positions survive. All $g$ receiving factors then evaluate as $R_i(Z)$. At most $m$ denominators $X^{m+1}$ remain. Thus (9) is polynomial of ordinary degree $D-r$.

We claim $K_j\equiv0$ for all $j$, by descending induction. In (5) prescribe the first $j$ tests as $Q_{B_i}$, leave the other tests arbitrary $P_i$, and multiply by $X^D$. This is an allowed identity. Expand each $Q$ in a fixed basis of forms and clear its coefficients with the indicated powers of $X$. The total ordinary degree is $D+g\le d$.

Now expand each $P_i=Q_{P_i}+H_{(P_i)_U}$. Terms with more than $m$ forms $Q$ are zero. Each term with $j'>j$ such forms is a $K_{j'}$ with the remaining $R_i$ replaced by $(P_i)_U$. This substitution into the induction hypothesis is valid by multilinearity, since it only multiplies the identities by ordinary polynomials up to degree $D+g$. The term left is $K_j$ evaluated on the $(P_i)_U$. Removing the ordinary products proves the claim, including the starting case $j=m$.

Finally decompose all tests in (8) by the same splitting. In a summand with $j$ forms $Q$ let $h$ of them come from the $c$ arbitrary tests. Each unprojected pure test gives $(y^a)_U=Yy^m$. Thus after including the displayed power of $Y$ in (8) and multiplying by $X^D$, this summand is
$$
                      Y^{m-j+h} K_j
$$
with $c-h$ of its free $R$ arguments specialized to $(B_i)_U$ and the others to $y^m$. The exponent is nonnegative and the total ordinary degree is $D+c\le d$. Consequently $X^D P\equiv0$. Polynomiality of $P$ itself also follows immediately from (5), since at least $g-c$ receiving factors are pure if $c<g$.

The polynomial $P$ is independent of $x$. As $x$ varies, $X^D P\equiv0$ says that the ordinary tensor obtained by contracting with $P$ is killed by extracting $D$ letters per ordinary slot into one empty receiver. Its degrees are at least $d-c$, and its types are contained in $\mu$. The last line of (7) and Lemma 2 exclude this kernel. Hence $P\equiv0$, proving (8).

## 6. Counting exchanges among the movable slots

First we give the small calculation used on a group of $p\le m$ positions. Choose a first letter and call every other letter transverse. Use ordinary monomials in a basis beginning with the first letter.

**Lemma 4.** Take $p$ symmetric donors of degree $b$ and $g$ receivers initially carrying $a-p$ first letters each. Transfer one letter along every donor-receiver edge and average all $p+g$ positions. On inputs of total transverse degree $q\le p^2$, the coefficients with at least $g$ pure first-letter positions determine the input.

**Proof.** The case $p=0$ is immediate. For $p>0$ we have $p^2\le a$ by (2). Use normalized orbit averages as bases. Removing $g$ pure positions identifies the retained output basis with the input basis since each transverse list has size at most $a$. We include a scaling argument from the project note *A size-independent scaling for the subsystem on m old slots*.

Fix a column with transverse list sizes $s_i$. Divide by the positive weight of moving only first letters, $\prod_i(b-s_i)_{\underline g}$, using falling factorials. Multiply each output row by the product over its positions of
$$
          w(0)=1,\qquad w(s)=\frac{1}{9\binom as}\quad(s>0),
$$
and each input column by the reciprocal input product. For a zero-one array of edges carrying transverse letters let $f_i,h_j$ be the row and column sizes. Write $c$ for the number of nonempty receiving lists and $u$ for the number of initially nonempty donor lists emptied. Its contribution to the scaled column sum, if retained, is
$$
                      9^{u-c}\prod_j\binom a{h_j}^{-1}.              \tag{10}
$$
Indeed the relative number of assignments at donor $i$ is $(s_i)_{\underline{f_i}}/(a-s_i+f_i)_{\underline{f_i}}$. The binomial ratio in the weights cancels this factor. Counting assignments on one ordered input gives the column sum on orbit averages, since every output monomial is replaced by its normalized orbit average.

Let $r$ donors have list size one. A receiving column is plain if empty or if its only transverse edge comes from a singleton. All-plain arrays preserve the input multiset. Their total diagonal contribution is
$$
                      T_r=\sum_{i=0}^{\min(r,g)}
                                 \binom gi (r)_{\underline i}/a^i .
$$
For fixed nonplain columns the remaining plain columns contribute a factor at most $T_r$. In (10) charge each emptied singleton to its one edge, and each emptied nonsingleton to at least two edges. Thus one edge from a nonsingleton costs at most a factor three, and one from a singleton at most nine. Each nonempty receiving column also gives the factor $1/9$.

Put $\rho=p/a\le1/36$. Summing over choices in one nonplain column gives at most
$$
   B=\frac{\rho}{3}+\sum_{h=2}^p
            9^{h-1}\frac{\binom ph}{\binom ah}
       \le\frac{\rho}{3}+\frac{9\rho^2}{1-9\rho}
       \le\frac{2\rho}{3}.
$$
The first term counts a lone edge from a nonsingleton. We may overcount arrays by dropping feasibility restrictions. The whole column sum is at most $T_r(1+B)^g\le T_r\exp(2/3)<2T_r$ since $pg\le a$. Strict column diagonal dominance proves the lemma.

**Induction on the lists.** Fix a nonzero $y$ as first letter in $W^\vee$. A list $R$ of transverse letters represents the test $y^{b-|R|}\prod_{\ell\in R}\ell$ on a degree-$b$ slot. Let $T(\mathcal R)$ be the product of the $m$ such tests on the marked positions $z_i$. Permuting these tests has no effect on the pairing by symmetry of $F$.

Designate $p$ of the $m$ lists with total transverse size $q\le p^2$. We claim
$$
 \begin{gathered}
   B_p(q)=D-p(p+1)+q,\\
   Y^{B_p(q)}T(\mathcal R)\equiv0
       \quad\text{if every other list has size at most } a-B_p(q).
 \end{gathered}                                                      \tag{11}
$$
Use decreasing $p$ from $m$ to zero and increasing $q$ for each $p$. Fix the outside lists. In the $p+g$ designated output positions test all lists of total transverse size $q$ with at least $g$ pure positions. Prescribe the fixed lists at the $m-p$ outside positions. Use degree $a$ at each output. The number $c$ of nonpure tests is at most $m-p+\min(p,q)\le B_p(q)$. By Lemma 3 we have (5) multiplied by $Y^{B_p(q)-g}$ as a polynomial identity in the pairing.

Suppose $j$ receiver roles are outside, so $s=p+j$ old marked roles are inside. In expanding the polarizations count transverse letters as follows.

* Let $u$ move from inside marks to outside receivers.
* Let $v$ move from outside marks to inside receivers.
* Let $w$ move from ordinary donors to inside receivers.

The marked input lists inside have total
$$
        q'=q+u-v-w\le s^2,\qquad
        B_p(q)-B_s(q')=j(s+p+1)-u+v+w\ge j+v+w,                     \tag{12}
$$
since $u\le js$. An outside marked input list has at most $j+v$ letters beyond its prescribed size. Thus it has size at most $a-B_s(q')$.

Each receiving position with only first letters from the ordinary donors contributes $Y$. At most $j+w$ receiving positions fail to do so. Consequently the term contains at least $B_p(q)-j-w\ge B_s(q')$ full factors $Y$ after normalization. If $j+v+w>0$, the pair $(s,q')$ is earlier in the induction. The term vanishes by (11), with its remaining ordinary factors absorbed as multipliers.

For the remaining terms $j=v=w=0$. All outside marked inputs are fixed and all ordinary contributions are first letters. The factor is $Y^{B_p(q)}$. The only remaining choices are the $p$ inside old roles, their letters sent to the $g$ receivers, and the average on the $p+g$ positions. Each receiver has $a-p$ first letters supplied from outside. These are precisely the tests of Lemma 4, up to a common nonzero scalar from assigning the outside roles and differentiating first letters. Equivalently, for each ordinary multiplier the unknown pairings define a symmetric tensor on the $p$ inside slots of transverse degree $q$. Its retained output coefficients are zero. Lemma 4 makes the tensor zero, proving (11).

At $p=q=0$ all $m$ lists have size at most $a-D$. Spanning by monomials now gives
$$
                Y^D\prod_{i=1}^m y(z_i)^{g+D}\equiv0                 \tag{13}
$$
where in this display all marked multipliers of degree $a-D$ are also allowed. This is the step that leaves the power on the ordinary positions independent of $g$.

## 7. Completing the comparison

For every $y$, equation (13) tests extraction into a common receiver, with $g+D$ letters per mark and $D$ per ordinary slot. Indeed the powers are exactly the linear factors contributed by these derivatives on pure tensors, up to a nonzero scalar.

Transfer first from the $m$ marks. This is injective since $b\ge m(g+D)$ by (2), so at every step the degree difference is at least $g+D$. The result still has type $\mu$ on the $V$ alphabet by equivariance. The receiver now has $V$-degree at most $m(g+D)$, and the ordinary degrees are at least $d$. The remaining operations use only $V$.

Split by the $E$-degree of the receiver and take the remaining marked slots and the $E$ letters as spectators. The types on the ordinary slots and the $V$ part of the receiver together are contained in $\mu$. Here the receiver has been filled from the input itself. This explains why no extra term for its initial degree is needed in the upper bound on the prefix. We have $d-m(g+D)\ge kD$ and
$$
           k(d+1-m(g+D))-D\binom{k+1}{2}\ge H.
$$
Lemma 2 makes the remaining extraction injective because $p_k(\mu)<H$. Equation (13) therefore implies $F=0$, a contradiction. This proves Theorem 1.

## 8. A family with growing multiplicity

For integers $L,J\ge2$ set
$$
 \begin{aligned}
   C&=L(L+1),& a&=2C(2J+L+2),& g&=a/(2L),\\
   b&=a+g,& t&=g+2C,& h&=a-L,\\
   S&=CJ(2J-1),&
   \lambda&=\big(ab-(h-1)t-S,\ t+S,\ t^{h-2}\big).
 \end{aligned}                                                       \tag{14}
$$
Here $t$ is even since $g=(L+1)(2J+L+2)$ is even. We have $a\ge36L$, $h>2J$, and $A=2CJ$. With $k=2J$, condition (1) follows from Section 1 and (2) reads $S<S+2J$.

**Corollary 5.** For the family (14),
$$
       \lfloor J/2\rfloor+1\le [S^a(S^b V)]_\lambda
                                    \le [S^b(S^a V)]_\lambda .
$$

To prove the lower bound use the first two letters $x,y$. Start with an initial minor of height $h$ raised to $t$. Multiply by $J$ two-row minors on disjoint pairs of slots, each to the power $c=C(2J-1)-2$. Pad each slot with the first letter to degree $b-2J$ and average over the slots. There is room since $t+c+2J\le b$. This highest vector is nonzero by evaluating at generic real points with positive first coordinates, since both minor powers are even.

Write $z_i=y(v_i)/x(v_i)$ and $P_j=\sum_{i<r}(z_i-z_r)^j$. Multiply the common vector by each of the polynomials
$$
        \left(\prod_i x(v_i)^{2J}\right)
                  P_2^{J-2s}P_4^s,\qquad 0\le s\le\lfloor J/2\rfloor .
$$
They are symmetric and highest by simultaneous translation of the $z_i$. Their second weight is $2J$, giving $Jc+2J=S$ beyond the minor of height $h$. The slot degrees and the total area give exactly (14). For $i$ ones and $a-i$ zeros the ratio $P_4/P_2^2$ is $1/(i(a-i))$. Taking $1\le i\le\lfloor J/2\rfloor+1$ gives a Vandermonde matrix after nonzero row scalings. Thus the binary factors are independent, and multiplication by the common nonzero polynomial preserves independence.

For $L=2,J=8$ this gives
$$
              (a,b)=(240,300),\quad
              \lambda=(54216,792,72^{236}),\quad 720<736 .
$$
There are at least five source copies. Even the relaxed earlier prefix threshold $j(b+1)-g\binom{j+1}{2}$ has maximum $605$ here, below the second part alone. At fixed $L$, that maximum grows linearly in $J$ while the second part grows quadratically. Taking $J=L^3$ lets the number of missing rows, the gap and the guaranteed source multiplicity grow simultaneously.

**Scope.** The method requires enough long columns for (1), and enough degree to fill one receiver from all marks in Section 7. These are substantive restrictions. In particular (3) shrinks with $L$ and gives no uniform positive area fraction over all heights. The [calculations](README.md) and [internal review](REVIEW.md) accompany this argument. Independent review and formal verification are pending.
