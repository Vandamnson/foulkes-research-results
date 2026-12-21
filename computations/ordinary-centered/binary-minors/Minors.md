# The first row in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The finite argument and the earlier drafts used for its asymptotic application await independent review. There is no formal verification. The unrestricted comparison remains open.

## 1. The first row

For $1\le a<b$ and $\lambda\vdash ab$ put
$$
             S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
             \qquad B=\lambda_2,\qquad P=\sum_{i\ge3}\lambda_i .
$$
We work over the complex numbers. By a failure we mean $S>T$. Pad by zeros. We can assume $\ell(\lambda)\le a$ by the horizontal strip rule.

**Theorem 1.** Fix $\delta>0$. For all sufficiently large $a$,
$$
       \boxed{\quad \lambda_1\ge\delta a^2,\qquad
                       P\ge a^{9/5}(\log a)^5\quad\Longrightarrow\quad S\le T .\quad}     \tag{1}
$$
In particular, along any sequence of failures with $a\to\infty$,
$$
                 \operatorname{dist}\left(\frac{\lambda_1}{ab},\{0,1\}\right)
                           \longrightarrow0 .
$$

Indeed the earlier [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [quadratic second row](../quadratic-second/Second.md#1-result-and-outline) results give $b/a\to1$ and $B=o(a^2)$ on such a sequence. A limit strictly between zero and one would give a positive limiting fraction below the second row as well. Both endpoints still allow infinite families. We give no numerical onset in (1).

**Method.** We first give a finite theorem about one transfer map. Among the original positions a small group can be confused with the new ones during averaging. We call its members marks. The previous [four-slot calculation](../auxiliary-transfer/Auxiliary.md) used one mark and one new position. Here both counts may grow. We let the product of the other positions vary as a formal polynomial $U$ and restrict it to a plane. Two ways of testing the average give complementary equations.

* Powers of a single evaluation of $U$ give relations for products of many copies of one coefficient.
* Maximal minors of a matrix of binary derivatives give relations for products of many different coefficients.

Both relations replace a product by ones with a larger sum of squared indices. This recovers independent evaluations on the plane. Moving the plane then recovers the original tensor. Sections 2–9 prove the finite theorem. Section 10 gives an explicit family and Section 11 proves (1), listing the earlier inputs there.

## 2. A finite test with several marks

Write $b=a+g$, $g\ge1$. Use the averaged transfer
$$
  M=\operatorname{Av}_{\mathfrak S_b}
       \prod_{i=1}^a\prod_{j=1}^g (u_j\cdot\partial_{v_i})
       : S^a(S^b V)\longrightarrow S^b(S^a V).
$$
It gives one letter from each old position to each new one and then symmetrizes. The ordinary comparison permits this choice of map. We make no assertion on the rank of the canonical Foulkes–Howe map.

Take integers $L\ge1$, $1\le t<a$, $k,l\ge1$. Set
$$
 \begin{gathered}
   \theta_i=\min(t,\lambda_i),\qquad \mu_i=\lambda_i-\theta_i,\qquad d=b-t,\\
       P_k=\sum_{i=2}^{k+1}\mu_i,\qquad Q_l=\sum_{i=3}^{l+2}\mu_i .
 \end{gathered}
$$
The following integers bound the degrees used in the proof.
$$
 \begin{aligned}
     H&=g+L(L+1),& R&=(L+1)H,\\
     D&=(L+1)^2,& J&=2L(L+1),\\
     N&=(D+2L)R+DJ,& A&=LH+(l-1)(N+l),\\
     C&=N+l+L,& F&=C+A .
 \end{aligned}                                                        \tag{2}
$$

**Theorem 2.** Suppose
$$
 \begin{gathered}
       a\ge36L,\quad Lg\le a,\quad a-L\ge D+2L,\quad k+l-1\le a-L,\quad
                  d\ge k+F,\\
       \sum_{i=a-j+1}^a\theta_i>j^2\qquad(L<j\le\min(a,L+g)),\\
       \boxed{\quad P_k+L^2< k(d-C)-\binom{k}{2},\qquad
                    Q_l+L^2< l(d-k-F+1).\quad}                        \tag{3}
 \end{gathered}
$$
Then $M$ is injective on the entire type $\lambda$, giving $S\le T$.

The column condition in (3) holds if $t\ge g+2L(L+1)$ and $\lambda_{a-L}\ge t$. At $j=L+i$ the sum is at least $it$, and $it-j^2\ge i(g-i)+(2i-1)L^2>0$. The two prefix bounds serve different purposes. The first permits a second row on the scale of $a^2$ even when $L$ tends to infinity. The second controls how far the plane needs to move.

**Alternative to the second prefix bound.** Keep the sizes, the column condition, and the first prefix bound in (3). Instead of the bound on $Q_l$, it also suffices that for some $1\le K\le a-L$,
$$
             KR\le d,\qquad P_K+L^2<K(d+1)-R\binom{K+1}{2}.           \tag{3a}
$$
One can use $l=1$ for the sizes in this version. Its proof ends in Section 4.

## 3. The reduced average

**One receiver.** We recall an extraction fact, including the form with an initial receiver. Use a fixed first letter. Suppose at least $k$ donors of degrees at least $d'$ give $q\ge1$ letters each to a receiver of initial degree $v$, where $v+qk\le d'$. The transfer is injective on tensors whose monomials have, on every $k$ donors, strictly fewer than
$$
                          k(d'+1-v)-q\binom{k+1}{2}                        \tag{4}
$$
letters different from the first. Other positions may be spectators. For two positions the assertion of injectivity when the donor has strictly larger degree follows from the $\mathfrak{sl}_2$ strings. More generally a transfer of $q$ letters is injective when the difference is at least $q$.

Here is the [partial extraction argument](../transfer-jets/Jets.md#3-extraction-from-a-finite-taylor-expansion). In a putative kernel take a donor monomial with nonzero receiver coefficient and order its first exponents increasingly. Transfer from the first $j-1$ of those donors, $1\le j\le k$. This preserves a nonzero coefficient on the untouched monomial by the two-position rule. In the partial tensor the receiver component of degree $r$ outside the first letter vanishes at every untouched monomial with first exponents all at least $q+r$. Indeed inspect the final output in that degree with $q$ first letters removed from each untouched donor. Terms giving $s>0$ other letters in the remaining transfers start with receiver degree $r-s$ outside the line and first exponents at least $q+r-s$, so vanish by induction. The term giving only first letters has nonzero multiplier. This proves the claim for every $r$ starting at zero. Since the partial receiver has degree $v+q(j-1)$, the $j$th ordered exponent is at most $v+qj-1$. Summing contradicts (4).

**Selecting the marks.** We give the reduction of [Several missing rows](../several-free-slots/Several.md#3-selecting-the-movable-positions). If injectivity fails in stable dimension, separate the first $t$ columns of a lost highest vector into a second alphabet $\mathcal E$, leaving the other columns in $V$. On the $b$ slot labels take the Cartan inclusion of type $\lambda$ in the tensor product of types $\theta$ and $\mu$. Indeed by matrix Cauchy these are coordinate highest spaces. Identifying the alphabets takes the product of their leading minors to the leading product for $\lambda$. Invert that isomorphism on the copy generated by the pair. Thus slot transfers acting on both alphabets together and the average still kill the separated vector. It is symmetric on the $a$ old slots.

Each position has at most $t$ letters from $\mathcal E$, and any $j$ old ones have at least the sum of the last $j$ parts of $\theta$, by counting in the minors. Take $p\le L$ maximal such that a monomial has at most $p^2$ such letters on $p$ positions, allowing zero. Minimize the number $e$ on those marks. Take output $\mathcal E$ degree $e$ on the group of the marks and the $g$ receivers. If $j>0$ receivers were outside, the $p+j$ old roles inside started with at most $e+j(p+j)\le(p+j)^2$ such letters, contrary to maximality or (3). Thus all receivers are inside. Minimality excludes incoming letters of $\mathcal E$.

Fix a nonzero outside coefficient in $\mathcal E$ at this minimum. By old symmetry we obtain a tensor
$$
         0\ne G\in S^p(S^b W)\otimes\bigotimes_{i=1}^{a-p} S^{d_i}V,
           \qquad W=\mathcal E\oplus V,\qquad d_i\ge d,
$$
killed by transfer followed by averaging just the inside roles. Its $V$ part is highest of type $\mu$. On the outside donors any $k$ positions have at most $P_k+L^2$ letters outside the first line, and any $l$ have at most $Q_l+L^2$ outside the first plane. Indeed in a minor of height $h$ the two bounds are $\min(k,(h-1)_+)$ and $\min(l,(h-2)_+)$. The extra allowance covers all $e$ letters if marks are included. Removing letters and fixing coefficients at other positions preserves these upper bounds. For $p=0$ apply (4) with $q=1$ successively to the $g$ receivers, with minimum donor degree at least $d-g+1$. We henceforth have $1\le p\le L$.


**Tests.** Use vectors $z_1,\ldots,z_p$ for marks and $v_1,\ldots,v_n$ for outside positions, where $n=a-p$. Set $Z=\prod z_i$, $U=\prod v_i$ in the symmetric algebra. A test $T\equiv0$ means that the test times every multiplier completing the separate degrees pairs to zero with $G$. This allows multiplication within the degree limits. For forms of degree $a$ the averaged equation on pure powers reads
$$
       \mathcal A(P_1,\ldots,P_{p+g})
       =\sum_{\sigma:[p]\hookrightarrow[p+g]}
             \prod_i P_{\sigma(i)}(z_i^a)
             \prod_{j\notin\operatorname{im}\sigma}P_j(UZ)
               \equiv0.                                             \tag{5}
$$
The polarization factors are constant across the assignments. Each outside degree in (5) is $g$. Polynomial dependence of tests on $U$ is allowed by expansion in fixed bases, provided the additional outside degrees fit.

For the polynomial identities we may treat $U$ as an indeterminate in $S^n W$. Each degree in $U$ costs one degree per outside donor when $U=\prod v_i$. Identities of annihilation refer only to this latter substitution. Fix a plane $B_0\subset W^\vee$ of forms and write $U_0$ for the restriction of $U$ to it, viewed as a binary polynomial of degree $n$.

## 4. Repeated evaluations

For any form $y\in W^\vee$ let $Y=U(y)=\prod y(v_i)$. We first prove
$$
                                 Y^R\equiv0.                        \tag{6}
$$
In particular this conclusion allows arbitrary tests on all marks. The intermediate calculation follows the list induction of [Several missing rows](../several-free-slots/Several.md#6-counting-exchanges-among-the-movable-slots). We can afford $g$ extra outside degrees and need no division.

Complete a generic $y$ to a basis of forms. At each mark write a list of other letters, padded by $y$ to degree $b$. For $0\le j\le p$, designate $j$ lists of total size $v\le j^2$, and put
$$
                     h_j(v)=p(p+1)-j(j+1)+v .
$$
The product of the marked tests with $Y^{g+h_j(v)}$ vanishes in the pairing if each other list has size at most $a-h_j(v)$. Use decreasing $j$ and then increasing $v$.

Test the other lists at the $p-j$ exterior outputs. Test lists of total size $v$ on the $j+g$ interior outputs with at least $g$ of them empty. Pad to degree $a$ in all outputs. Multiply (5) by $Y^{h_j(v)}$. If $i$ receivers are exterior, there are $s=j+i$ old roles inside. Count transfers of nonpadding letters from inside marks to exterior receivers by $u$, from exterior marks to inside receivers by $w$, and from outside donors to inside receivers by $f$. The interior marked inputs have total
$$
 \begin{aligned}
        v'&=v+u-w-f\le s^2,\\
        h_j(v)-h_s(v')&=i(s+j+1)-u+w+f\ge i+w+f
 \end{aligned}
$$
since $u\le is$. Each exterior marked input gains at most $i+w$ nonpadding letters. At least $g-i-f$ receivers provide a full $Y$ from the outside donors. Thus for $i+w+f>0$ an earlier case applies with all its required factors.

For the remaining terms the exterior lists are fixed, and the coefficient matrix on the inside lists is the transfer from $j$ marked donors to $g$ receivers already supplied with $a-j$ padding letters each, followed by symmetrization. Use normalized orbit averages of monomials. Removing $g$ empty lists identifies the retained output labels with the input labels. Every input list fits since $v\le L^2<a$. Normalize the full transfer to random sampling without replacement at each donor. This changes the matrix by a common scalar. The probability that any of the $v$ nonpadding letters moves is at most $vg/b<1/2$ by (2)–(3), since $b\ge N>2L^2g$. With no such move the output is the original label. Thus the retained matrix is strictly column diagonally dominant, including the empty case. This proves the induction for each fixed outside multiplier. The same matrix is obtained by expanding the polarized tests, up to nonzero row and column normalizations.

At $j=v=0$, spanning the allowed lists gives
$$
                Y^{h}\prod_i y(z_i)^h\equiv0,\qquad h=g+p(p+1).
$$
It holds for every $y$ by polynomiality. Differentiate in a fixed direction, keeping all multipliers fixed, and multiply by $Y$. The term differentiating the outside factor vanishes by the original identity. Repeating shows that $Y^{h+j}$ times every derivative of order $j$ of the marked factor vanishes, for $0\le j\le ph$. The maximum outside degree $(p+1)h$ is at most $R$. Taking the top derivative gives
$$
                Y^{(p+1)h}\prod_i w(z_i)^h\equiv0
                                       \quad\text{for every }w\in W^\vee .
$$
For fixed $y$ the marked tests span all degrees after multiplying by arbitrary complementary factors. Indeed the transpose transfers $h$ letters from each mark to one common receiver. Each step is injective since $ph\le LH\le b$. This proves (6) after increasing the outside power.

**Proof under (3a).** Varying $y$ in (6) says that transferring $R$ letters from each outside donor to one empty receiver gives zero, with the marks as spectators. Apply (4) with $v=0$, $q=R$, $d'=d$ and index $K$. This contradicts (3a). In the rest of the finite proof we use the bound on $Q_l$ instead.

## 5. An inverse with a binary denominator

Set $r=p-1$. We seek forms $Q$ of degree $a-r$ such that $Q$ times any degree-$r$ product from $B_0$ gives zero at $UZ$, for all $Z$. To that end define
$$
      C_j:S^j B_0\otimes S^p W\longrightarrow S^{a-j}W,\qquad
                      C_j(D'\otimes Z)=D'(\partial)(UZ),
                     \qquad j=r,p.                                   \tag{7}
$$
Here $B_0$ acts by constant coefficient differentiation. Work over the polynomial ring of $U$. The next lemma bounds the cost of these tests independently of $\dim W$.

Let $X,Y$ be binary coordinates on $B_0$. Let $\Delta$ be any complex linear combination of maximal column minors of the map
$$
 \begin{aligned}
 S^p B_0\otimes S^p(B_0^\vee)&\longrightarrow S^n(B_0^\vee),\\
                   D'\otimes f&\longmapsto (D'(\partial)U_0) f .
 \end{aligned}                                                        \tag{8}
$$
There are $D_p=(p+1)^2$ columns. Put $\delta_0=\Delta^{p+1}$ and $m_0=(p+1)D_p$.

**Lemma 3.** There are polynomial matrices $J_j$ of degree $m_0-1$ in $U$ with
$$
                             J_j C_j=\delta_0 I,\qquad j=r,p.          \tag{9}
$$

**Proof.** We first compare a binary operator acting on a product with the same operator acting on the first factor only. For $0\le q\le p$, the two maps
$$
     D'\otimes f\longmapsto D'(\partial)(U_0 f),\quad
     D'\otimes f\longmapsto (D'(\partial)U_0)f ,
             \qquad D'\in S^p B_0,\quad \deg f=q
$$
differ by a constant invertible change on their common domain. To see this, write a symbol $P(w,X)=D'(w)f(X)$, now using $X$ for the pair of variables and $w$ for the pair of dual variables. Test $U_0=(w\cdot X)^n$ with $w$ variable. For the second map the result is $(n)_{\underline p}(w\cdot X)^{n-p}P(w,X)$, using falling factorials. For the first map replace $P$ by
$$
             \sum_{i=0}^{\min(p,q)}
          \frac{(n)_{\underline{p-i}}}{i!(n)_{\underline p}}
                        (w\cdot X)^i
          \left(\sum_j\partial_{w_j}\partial_{X_j}\right)^i P .
$$
This is the product rule, first for a power of a directional derivative and then by linearity. The constant term is the identity and every other summand is positive semidefinite in the factorial monomial inner product, since multiplication and differentiation are adjoints. Thus the change is invertible. Powers span the binary forms of degree $n$.

For $q=p$ the adjugate of each selected square submatrix of (8) gives a left inverse up to its determinant. Take the same linear combination as in $\Delta$. For $q<p$ multiply the output by a fixed nonzero binary form of degree $p-q$, use the preceding inverse and undo the fixed multiplication on its image by a linear left inverse. This works for the second map, and the constant change just proved gives the first map as well.

Choose a splitting $W=B_0^\vee\oplus W'$ with $W'$ annihilated by $B_0$. Order the $Z$ components by their degree $i$ in $W'$, for $0\le i\le p$. The map $C_p$ is triangular in that degree. Its diagonal blocks are the first binary maps with $q=p-i$ and a spectator $S^i W'$. Apply their left inverses up to $\Delta$ at the first $p+1$ output levels. The composite has the form $\Delta I+T$, with $T$ strictly lower triangular in those levels and of degree $D_p$ in $U$. Multiplication by $\sum_{i=0}^p(-T)^i\Delta^{p-i}$ gives (9) at $p$. Finally a further differentiation in any fixed nonzero direction of $B_0$ takes $C_r$ to $C_p$ after multiplying the operator symbol by that direction. Apply $J_p$ and undo that injective multiplication. This proves (9).


## 6. Eliminating the exchanges

Use the natural pairing of symmetric powers. For a degree-$(a-r)$ form $T'$ put
$$
       Q(T')=(\delta_0 I-C_r J_r)^\vee T' .
$$
The superscript denotes transpose. This form depends polynomially on $U$ in degree $m_0$. By (9), $Q(T')$ annihilates the image of $C_r$. Hence the polarization of $Q(T')B'$ is zero on $UZ$ for any $B'\in S^r B_0$. Throughout, the product of forms and the transpose of differentiation differ only by fixed nonzero normalization factors.

**Forcing the old positions.** In (5) prescribe $p$ forms $Q(T_i)B_i$, with $B_i\in S^r B_0$, and $g$ arbitrary forms $P_j$ of degree $a$. Each prescribed form must be on an old mark. Their assignments have equal pairing by symmetry. Thus
$$
           \prod_{i=1}^p Q(T_i)(z_i)B_i(z_i)
                            \prod_{j=1}^g P_j(UZ)\equiv0 .            \tag{10}
$$
The outside degree is $p m_0+g\le N$.

We may replace the last $g$ factors by arbitrary forms $R_j(Z)$ with $R_j$ of degree $p$. Indeed transpose these substitutions on the tests, leaving the $R_j$ and outside multipliers free. The tensor obtained before substitution has outside degrees $d_i-pm_0$ and $g$ receivers of initial degree $p$, coming from the $g$ copies of $Z$. Its outside monomials still obey the bound $P_k+L^2$ from Section 3, since the contraction consumes letters. Substitution $R_j=P_j(U\,\cdot\,)$ transposes to transferring one letter from each outside donor to this receiver. Before every such step the donor degrees are at least $d-pm_0-g+1\ge d-N$. The receiver starts at degree $p\le L$. By (3) and (4) with $q=1$ all these transfers are injective. This proves the replacement.

Taking $R_j$ to be powers in the plane shows that
$$
              \prod_{i=1}^p Q(T_i)(z_i) A_i(z_i)\equiv0,\qquad
                             A_i\in S^{r+g}B_0 .                    \tag{11}
$$
Indeed we initially have the $B_i$ of degree $r$, multiplied at each mark by the same $g$ linear forms. These products span the entire tensor product of the indicated binary spaces. The transpose transfers one letter from each of $p$ donors to each of $g$ empty receivers. Every donor starts each round with degree at least $r+1=p$, so each individual step is injective.

**Recovering powers on a mark.** We need a polynomial consequence of (9). For any degree-$(a+1)$ test divisible by a product of $p$ forms from $B_0$, multiplication by $\delta_0^2$ puts it in the span of
$$
                        Q(T')\,A',\qquad A'\in S^p B_0,               \tag{12}
$$
with polynomial coefficients of degree $m_0$ in $U$.

To verify this, take an arbitrary tensor $H'\in S^{a+1}W$ and a basis $x,y$ of $B_0$, acting by differentiation. Write
$$
      H_i=x^{p-i}y^i H',\qquad
      P_i'=J_rH_i,\qquad B_i'=\delta_0 H_i-C_rP_i'
                                      \quad (0\le i\le p) .
$$
The $H_i$ have degree $a-r$. Commutation gives $x H_{i+1}=y H_i$. Taking these derivatives in the last identity and applying $J_p$ gives
$$
       \delta_0(x P'_{i+1}-y P'_i)
                      =-J_p(x B'_{i+1}-y B'_i),\qquad 0\le i<p.
$$
On the left, $x,y$ multiply symbols of degree $r$. The map sending the list $P'_i$ to these differences is injective. In its kernel $x^p P'_p=y^p P'_0$, and $x^p$ cannot divide a nonzero symbol of degree $p-1$. The other entries then vanish. Apply a constant linear left inverse. Each $\delta_0 P'_i$ is expressed through the $B'_j$ with coefficients of degree $m_0-1$. Consequently
$$
                    \delta_0^2 H_i=\delta_0 B'_i+C_r(\delta_0 P'_i)
$$
is expressed through the $B'_j$ with coefficients of degree $m_0$. Transposing proves (12). No polynomial in $U$ was cancelled.

Multiply the span assertion by $g-1$ additional plane forms and apply it at every mark in (11). Put $s=r+g$. The outside degree is now $2pm_0\le N$. For any $y\in B_0$ we have proved
$$
                     \Delta^{2p(p+1)}\prod_i y(z_i)^s\equiv0 .       \tag{13}
$$
Since $\Delta$ was an arbitrary linear combination, polarization allows any product of $J_p'=2p(p+1)$ maximal minors in place of the power.

## 7. Straightening the binary coefficients

Write $U_0=\sum_{h=0}^n u_h X^{n-h}Y^h$. All the following manipulations are polynomial, so they survive the substitution of the product of outside positions. We claim that for any monomial $M'$ of degree $N$ in the $u_h$,
$$
                           M'\prod_i y(z_i)^s\equiv0
                                     \qquad(y\in B_0).                \tag{14}
$$

Give a coefficient monomial the weight equal to the sum of squares of its indices, with repetitions. We proceed downwards in weight at fixed degree $N$.

**Repeated indices.** If $u_h^R$ divides the monomial, take the coefficient of $X^{R(n-h)}Y^{Rh}$ in (6) with the evaluating form variable on $B_0$. It is the corresponding coefficient of $U_0^R$. The term $u_h^R$ has nonzero multiplier and every other term has larger weight at the same sum of indices. Multiply by the remaining coefficient factors and the desired marked powers, using (6) with arbitrary marked multipliers.

**Distinct indices.** For any $D_p$ distinct indices in $[p,n-p]$ the product of the corresponding $u_h$ occurs with nonzero coefficient as the unique term of least weight in a maximal minor of (8). To see this index columns by $(j,k')$, $0\le j,k'\le p$, using $j$ differentiations in $Y$ and multiplier $X^{p-k'}Y^{k'}$. In row $i$ the entry is
$$
             (h)_{\underline j}(n-h)_{\underline{p-j}} u_h,
                  \qquad h=i+j-k' ,
$$
with impossible entries zero. List the chosen $h$ increasingly and the offsets $j-k'$ decreasingly, allowing ties. Take rows $i=h-(j-k')$ in this pairing. They are strictly increasing and valid. In the determinant the weight is minimized by exactly this pairing of rows and offsets, by interchanging two out-of-order offsets and expanding the squares.

For a tied offset let the possible $j$ run from $j_0$ to $j_1$. Remove the nonzero row factors $(h)_{\underline{j_0}}(n-h)_{\underline{p-j_1}}$. The remaining coefficient matrix evaluates
$$
           (h-j_0)_{\underline v}(n-h-p+j_1)_{\underline{w-v}},
               \qquad 0\le v\le w=j_1-j_0 .
$$
These polynomials form a basis through degree $w$. Evaluation at $h=j_0,\ldots,j_1$ gives a triangular matrix with nonzero diagonal. Evaluation at any distinct selected indices is therefore invertible. The tied blocks give the claimed nonzero coefficient.

**Enough factors.** If every exponent is below $R$, the $2p$ boundary indices use at most $2p(R-1)$ factors. We can successively take $J_p'$ groups of $D_p$ distinct interior indices, removing only one copy of each each time. Otherwise the degree would be at most
$$
                   (2p+D_p-1)(R-1)+(J_p'-1)D_p<N .
$$
Use the product of their minors in (13) and multiply by the unused factors. Its least weight monomial is the one required and every other term has larger weight. This completes the induction proving (14).

In particular, with the same marked factor, we now have
$$
             \prod_{j=1}^N U(y_j)\,\prod_i y(z_i)^s\equiv0
                     \qquad\text{for arbitrary }y,y_j\in B_0.         \tag{15}
$$
The forms $y_j$ are independent choices. This is the point of using the two sets of relations together.


## 8. Choosing a plane that detects the donors

Use fixed bases beginning with the first two $V$ letters $e_1,e_2$, and let $x,y_0$ extract those coordinates, on $W$ as well as $V$. Take a nonzero monomial of $G$. Call the number of letters among $e_1,e_2$ at a position its plane degree. At most $l-1$ outside donors have plane degree below $k+F$. Indeed each such donor contributes at least $d-k-F+1$ letters outside the plane, contrary to the second prefix bound if there are $l$ of them. Denote their set by $I$, of size $h\le l-1$.

For every $i\notin I$ let $w_i$ be the first-letter exponent of the selected monomial and set
$$
          c_i=\min(w_i,k+C),\qquad q_i=k+C-c_i .
$$
Contract $c_i$ first letters there using $x$. The selected monomial remains nonzero since these monomial derivatives have distinct surviving preimages. Whenever $q_i>0$, its second-letter exponent at $i$ is at least $q_i+A$ by the original plane degree.

Next take $s$ letters from each mark and $N+l$ from each donor in $I$ into a common receiver. The total taken is
$$
                            u=ps+h(N+l)\le A .
$$
Every contributing position starts at degree at least $d\ge A$. Thus these steps are injective by the two-position rule and preserve a nonzero coefficient at the selected monomial of the other donors after the contractions.

Finally transfer $q_i$ letters from each donor outside $I$ to this same receiver. The result is nonzero. Indeed use the partial argument for (4) with the second letter distinguished. If the output were zero, the partial receiver component of degree $v$ outside that letter would vanish whenever every donor with $q_i>0$ had second exponent at least $q_i+v$. Inspect the output with $q_i$ second letters removed from each such donor. A term sending $j>0$ other letters starts with receiver order $v-j$ and second exponents at least $q_i+v-j$, proving the assertion by induction. The selected exponents suffice for all $v\le u$. If all $q_i=0$ there is no final transfer.

Consequently there is a form $y$ with $y(e_2)\ne0$ at which this common receiver gives a nonzero value. Take $B_0=\langle x,y\rangle$. Keep the first two letters unchanged and replace each further basis letter $e_j$ by $e_j-y(e_j)e_2/y(e_2)$. Both forms kill the new further letters, and the change preserves first-letter exponents. It restricts to a basis change on $V$ at the outside donors.

Now contract just the marked powers of $y$ on $G$. In the adapted basis there is a nonzero component of this tensor with plane degrees at least
$$
               N+l \quad(i\in I),\qquad k+C\quad(i\notin I).         \tag{16}
$$
Indeed otherwise the further contractions with $y^{N+l}$ at $I$ and $x^{c_i}y^{q_i}$ elsewhere would vanish. These are exactly the contractions just shown to be nonzero, up to nonzero scalars.

## 9. Removing the independent evaluations

Choose a plane and a marked contraction as in Section 8. Fix a nonzero coefficient of all letters outside the moving plane at the donors, with the degrees in (16). In (15) the forms $y_j$ on the outside slots vanish on those further letters. Taking their coefficients therefore leaves binary donors. The marks can be treated as spectators after the fixed contraction. The test (15) says exactly that transferring one letter from each binary donor to each of $N$ empty independent binary receivers kills this coefficient. The nonzero polarization constants are immaterial. Each step uses all the donors once.

For one receiver first transfer from $I$. Even in the last round these donors have degree at least $l+1$ before the round, so these $h$ steps are injective. At the other donors the degrees before any round are at least $k+C-N+1\ge k+h$. We explain the slight variant of (4) that uses their original full degrees in the count.

If this transfer failed, order the first-letter exponents of a nonzero coefficient on the other donors. Starting with the $h$ letters already received, the proof of (4) bounds the $j$th exponent by $h+j-1$ for $1\le j\le k$. There are at least $k$ such donors. Each earlier round removed at most one first letter per donor. Before all rounds the sum of the first exponents on these $k$ donors was therefore at most
$$
                              k(h+N-1)+\binom{k}{2}.
$$
Every surviving monomial has at least one original preimage with these bounds. The original full degrees are at least $d$, and the moving basis preserved the first exponents. The number of letters different from the first on this set was at least $k(d-h-N+1)-\binom{k}{2}$, contradicting (3). Thus every round is injective on the tensors in question. This contradicts (15) and completes the proof of Theorem 2.

## 10. Growing gaps and growing numbers of missing rows

For $r\ge2$ put $L=g=r$, $l=1$, $t_0=2r^2+4r$, and compute (2). Set
$$
               w=t_0+F+r^2,\qquad a=8rw,\qquad b=a+r .
$$
We use two choices of even integers $(t,q)$,
$$
                    (t_0,a-4w)\qquad\text{and}\qquad (a/4,2w).
$$
In each case put
$$
 \begin{gathered}
    u=aq/2+4r,\qquad k=a+r-t-F-r^2,\\
    \lambda=\left(ab-(a-r-1)t-u,\quad t+u,\quad t^{a-r-2}\right).
 \end{gathered}                                                        \tag{17}
$$
There are $r$ missing rows. In the first family $\lambda_2/a^2\to1/2$. In the second family $\lambda_1/a^2\to3/4$ and $\lambda_2/a^2\sim1/(8r)$. We claim
$$
                          r+1\le S\le T .
$$
Indeed $t+q+4r\le b$ and $ab-(a-r)t-2u>0$. The column condition follows from Section 2. We have $a/2<k\le a-r$, $Q_1=0$ and $P_k=u$. The second threshold is $r^2+1$. The first right side of (3) is at least $k^2/2$. In the first family $k\ge a-w$, so $k^2/2>u+r^2$ since $aw>4r+r^2$. In the second $k^2/2>a^2/8>aw+4r+r^2=u+r^2$. The remaining size conditions follow from $a=8rw$.

For the lower bound, take a leading minor of height $a-r$ to the even power $t$, and leading two-row determinants on $a/2$ disjoint pairs to even power $q$. Pad with first coordinates to degree $b-4r$ at each slot, possible since $t+q+4r\le b$. Average over the slots. Generic real points with positive first coordinates give a nonzero value. As in [Four auxiliary slots](../auxiliary-transfer/Auxiliary.md#7-a-family-approaching-one-half), write $x_i,y_i$ for the first two coordinates and $F_j=\sum_{i<h}(y_i/x_i-y_h/x_h)^j$. Multiply by
$$
                 \left(\prod_i x_i^{4r}\right) F_2^{2r-2i}F_4^i,
                                          \qquad 0\le i\le r .
$$
These are symmetric polynomial factors, highest by translation invariance of the differences. The ratio $F_4/F_2^2$ takes $r+1$ distinct values $1/(j(a-j))$ on lists of ratios with $j$ ones and the rest zero, for $1\le j\le r+1$. Cancelling the common nonzero rational factor proves independence.

The earlier [finite Taylor test](../transfer-jets/Jets.md#2-a-finite-test) cannot cover either family for large $r$. Its column condition would require at least $r$ allowed missing rows. With its notation its last threshold is bounded by $(a+1)^2/(2D)$ where $D\ge 2r(r+1)$, by maximizing the quadratic and using $d_0\le a$. At any allowed cut the residual second row is at least $\lambda_2-a$. The earlier [quadratic second row theorem](../quadratic-second/Second.md#1-result-and-outline) already gives the asymptotic multiplicity comparison for the first family. Here the proposed injection works at the indicated finite parameters.


## 11. Consequences for possible failures

We prove Theorem 1 by contradiction. This section is the only part of the proof of (1) that needs asymptotic results from the earlier drafts. We specify their uses because the finite criterion in Theorem 2 can be reviewed separately.

Suppose there is a sequence of failures as in (1) with $a\to\infty$. Decrease $\delta$ to at most $1/2$ if necessary. The two results cited in Section 1 give $g=o(a)$ and $B=o(a^2)$. Let $c$ be a lower median of $\lambda_3,\ldots,\lambda_b$, and put
$$
                              E=\sum_{i=3}^b|\lambda_i-c|.
$$
By [Absolute bounds, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) at index three, $E=O(a^{3/2})$, since a median minimizes the sum. Write $H_0=\log a$. Using $a^{9/5}H_0^5\le P\le ab-\delta a^2$ and $|P-(b-2)c|\le E$ gives eventually
$$
                \tfrac12 a^{4/5}H_0^5\le c\le(1-\delta/2)a .          \tag{18}
$$
For later use, [Equal coordinates, Theorem 2](../thin-classes/Thin.md#1-the-comparison) with two long rows gives, for each fixed $m>0$,
$$
         B\gtrsim a^2/H_0^m\qquad\Longrightarrow\qquad
                         E=O(a H_0^{100m/49}).                       \tag{19}
$$
Indeed at exponent $\rho=49/50$ it gives $(B/a^2)Z^\rho=O(1)$, where $Z$ is the square root of one plus the variance parameter of the list below the second row, padded to $b$ since $b<2a$. The median bound $E=O(a Z^2)$ follows from the sum of pairwise differences as in equation (3) of that draft. Its second-row power hypothesis holds with exponent $1+1/2$.

**Common parameters.** We choose $L$ in each range so the number of entries below $c/2$ is at most $L$. This includes all $g$ padded zeros. Set
$$
        t=g+2L(L+1),\qquad k=\lfloor\delta a/4\rfloor .
$$
In both ranges $L=O(a^{1/5})$, $t<c/2$, $\lambda_{a-L}\ge t$ and $d=a-o(a)$. Thus the column condition holds. The bounds
$$
                   P_j\le B+jc+E,\qquad Q_j\le jc+E                 \tag{20}
$$
follow directly from the median. Whenever we can choose $l$ with $E=o(la)$ and $F=o(a)$ in (2), all size conditions in (3) hold eventually. In fact $F\ge l$, and $k\le a/8$. On dividing the prefix bounds by $ka$ and $la$ respectively, the left sides have upper limit at most $1-\delta/2$ by (18) and (20). The right sides tend to $1-\delta/8$ and $1-\delta/4$. Thus Theorem 2 excludes a failure. Since $g\le L$, we have the useful estimates
$$
                     N=O(L^5),\qquad F=O(lL^5+l^2).
$$

**When $c<a/H_0^3$.** We have $P=O(a^2/H_0^3)$ by the initial estimate for $E$. By [Redistributing degrees](../redistribution/Comparison.md#1-the-proposed-bound), a failure requires $B+P>a^2/(10^7 H_0)^2$. Therefore $B\gtrsim a^2/H_0^2$ and (19) gives $E=O(a H_0^{200/49})$. Take
$$
                  L=\lceil a^{1/5}H_0^{-9/10}\rceil,\qquad
                  l=\lceil H_0^{17/4}\rceil .
$$
The number below $c/2$ is at most $2E/c=O(a^{1/5}H_0^{-45/49})$ by (18), which is $o(L)$. We have $E=o(la)$ and $lL^5=O(a H_0^{-1/4})$. Hence $F=o(a)$ as required.

**When $c\ge a/H_0^3$.** By the consequence of [Clipping long rows, Theorem 1](../clipped-variance/Clipping.md#1-a-test-at-every-gap), after deleting $O(H_0^4)$ long rows there is a center with total absolute deviation $O(aH_0^{84})$. It differs from $c$ by $O(H_0^{84})$, since on either side of $c$ there are at least $(b-2)/2$ entries counting ties before deletion. Thus the same deviation estimate holds about $c$ on the remaining entries. The number below $c/2$ is $O(H_0^{87})$. Take $L=\lceil H_0^{88}\rceil$. If $B\ge a^2/H_0^{400}$, use (19) and $l=\lceil H_0^{820}\rceil$. Then $E=o(la)$ and $F=o(a)$, ruling out this case as well.

It remains to consider $B<a^2/H_0^{400}$ in this last range. Use (3a) with the same $L,t,k$, $l=1$ and $K=\lfloor a/H_0^{380}\rfloor$. All size conditions and the first prefix bound still hold since $F$ is polylogarithmic. Also $R=O(L^3)$, so $KR=o(a)$. For the remaining bound
$$
          P_K+L^2\le K(1-\delta/2)a+o(Ka),\qquad
            K(d+1)-R\binom{K+1}{2}=Ka-o(Ka)
$$
since $B=o(Ka)$ and $E=O(a^{3/2})=o(Ka)$. This excludes the last possibility and proves (1).

**What is left.** On a sequence with a positive limiting first-row fraction, that limit must be one. Then $P<a^{9/5}(\log a)^5$ eventually. Since $B+P$ exceeds the bound of [Redistributing degrees](../redistribution/Comparison.md#1-the-proposed-bound), necessarily $B\gtrsim a^2/(\log a)^2$ while $B=o(a^2)$. At the other endpoint $P/a^2\to1$ and the median in (18) satisfies $c/a\to1$ by the absolute deviation bound. The margin between $c$ and $a$ used to pay for the prefix tests can then disappear. The present argument does not rule out either endpoint.
