# A polynomial range of heights in the Foulkes comparison

Research draft of 20 December 2026. We study the ordinary characteristic-zero Foulkes inequality for partitions with at most $L$ missing rows and a specified set of long columns. Two nearby linear forms allow the auxiliary extraction to be removed at the end of each round. The resulting degree requirement is polynomial in $L$. In particular $L$ can grow on the scale of the fourth root of the smaller degree. The unrestricted comparison remains open.

## 1. The comparison

Let $b=a+g$ with $1\le g<a$ and let $\lambda$ partition $ab$, with at most $a$ parts. Pad by zeros. For $L\ge2$ put
$$
      c=L(L+1),\qquad z=2a-b,\qquad t=g+2c,\qquad
                   P=\sum_{i=2}^a(\lambda_i-t)_+ .
$$
We work over $\mathbb C$. The map studied here sends one letter from each old position to each of $g$ new ones and then averages,
$$
 M=\operatorname{Av}_{\mathfrak S_b}
         \prod_{i=1}^a\prod_{j=1}^g(u_j\cdot\partial_{v_i})
         :S^a(S^b V)\longrightarrow S^b(S^a V).
$$
This is a map for the ordinary multiplicity comparison. The canonical Foulkes--Howe map is different.

**Theorem 1.** Suppose
$$
 \begin{gathered}
       a\ge16L^3(4L+1),\qquad z\ge2(3c+L),\qquad \lambda_{a-L}\ge t,\\
       \boxed{\qquad P<\min\left\{\frac{z^2}{8}-L,\,
                                      \frac{a^2}{40L^4}\right\}.\qquad}
 \end{gathered}                                                       \tag{1}
$$
Then $M$ is injective on type $\lambda$. In particular
$$
                   [s_\lambda]h_a[h_b]\le[s_\lambda]h_b[h_a].
$$

For a fixed limiting ratio strictly between one and two, (1) allows $L$ proportional to $a^{1/4}$ and a residual area proportional to $a$. For smaller $L$ the area can grow faster. At $L$ proportional to $a^{1/5}$ it can grow on the scale of $a^{6/5}$. Section 9 gives examples with positive multiplicities in both regimes.

**Why two forms?** The [previous calculation](../adaptive-receivers/Adaptive.md#3-choosing-the-steps) returns positions to the outside of a smaller average. A power of a linear form is needed there to clear denominators. Keeping this power through every return makes the degree cost at least exponential. Here one form $x$ records which positions carry enough first letters. A second form $y$, varying to finite Taylor order about $x$, clears the denominators. We recover identities in $x$ alone before using them in the next step. The increase in degree is charged to the positions still active. In particular it disappears when a round finishes.

## 2. A finite test

Use an arbitrary cut $1\le t<a$. Set
$$
 \begin{aligned}
    \theta_i&=\min(t,\lambda_i),&\mu_i&=\lambda_i-\theta_i,
                 &P_j&=\sum_{i=2}^{j+1}\mu_i,\\
    d&=b-t,& I&=a-t-c+1-L .
 \end{aligned}
$$
Choose an integer $1\le K\le a-L$ and put
$$
 \begin{aligned}
   c_p&=p(p+1), & C&=c+L,& D&=2c+L,\\
   T&=D(K-1), & B&=2T+C,& A_p&=p+\binom{p+1}{2}B,\\
   d_0&=\min(d,a-A_L).
 \end{aligned}                                                       \tag{2}
$$
Here $T$ will be the Taylor order, $B$ the power lost on an active position and $A_p$ a bound for the sum of the increases along a sequence of smaller groups.

**Theorem 2.** Assume $a\ge16L^3(4L+1)$ and $DK\le d_0$. Suppose
$$
 \begin{aligned}
    \sum_{i=a-l+1}^a\theta_i &> l^2
                  && (L<l\le\min(a,L+g)),\\
    P_k &< k I-\binom{k}{2}-L
                  &&\text{for some }1\le k\le\min(I,a-L),\\
    P_K+L^2 &< K(d_0+1)-D\binom{K+1}{2}.
 \end{aligned}                                                       \tag{3}
$$
Then the conclusion of Theorem 1 holds.

**Deduction of Theorem 1.** Return to $t=g+2c$ and set $K=\lfloor a/(16L^4)\rfloor$. For $l=L+j$ the column sum is at least $jt$, exceeding $l^2$ by at least $j(g-j)+(2j-1)L^2$. We have $I=z-3c+1-L\ge z/2$. The first threshold at $k=I$ is at least $z^2/8-L$.

For the other test $a/(20L^4)\le K\le a/(16L^4)$ since $a/(16L^4)\ge4$. For $L\ge2$ we have $D\le7L^2/2$, $B\le 7KL^2$ and $A_L\le6KL^4$. Thus $d_0\ge5a/8$ and $DK\le a/16$. Consequently
$$
        K(d_0+1)-D\binom{K+1}{2}-L^2
             \ge 9Ka/16-L^2\ge Ka/2\ge a^2/(40L^4).
$$
Both prefixes are bounded by $P$.

## 3. Extraction from a finite Taylor expansion

Fix a vector $e$ in a space $W$ and a linear form $x$ with $x(e)=1$. Use a basis of $W$ beginning with $e$ and continuing with a basis of $\ker x$. A letter other than $e$ is called transverse. Let $y=x+\xi$ where $\xi$ runs through the forms vanishing on $e$. Taylor order refers to total degree in the coordinates of $\xi$.

Consider donors of degrees at least $n$, a receiver of degree $v$ and any additional spectator factors. Move $q\ge1$ letters from every donor to the receiver, using the $q$th power of the transfer at each position. Evaluate the receiver at $y$. The following version of partial extraction also applies to tensors without any highest weight condition.

**Lemma 3.** Assume there are at least $k$ donors and $n\ge v+kq$. Suppose every monomial of the tensor has at most $P'$ transverse letters on any $k$ donors and
$$
                   P'<k(n+1-v)-q\binom{k+1}{2}.                    \tag{4}
$$
If all coefficients of the evaluated output through order $v+(k-1)q$ vanish, the tensor is zero.

**Proof.** Recall that transferring $q$ letters from one position to another is injective when the degree difference is at least $q$. The transfer and its reverse generate the usual two-position $\mathfrak{sl}_2$ action. Every string at the given weight has room for these $q$ steps.

Take any nonzero donor monomial coefficient, leaving the receiver and spectators free. Order its first-letter exponents as $w_1\le\cdots\le w_N$. For $1\le j\le k$ transfer from the first $j-1$ donors. This is injective by the degree condition. The coefficient of the specified monomial on the untouched donors is still nonzero, since one can take that coefficient before the partial transfer. The receiver now has degree $u=v+(j-1)q$.

We claim that its transverse component of degree $l\le u$ vanishes at every untouched monomial with all first exponents at least $q+l$. Use increasing $l$. Look at the coefficients of degree $l$ in $\xi$ in the final output and at the untouched monomial with $q$ first letters removed at every position. Giving only first letters on the remaining transfers contributes exactly the indicated component times a nonzero scalar. A term giving $h>0$ transverse letters in these transfers comes from degree $l-h$ on the partial receiver. If the individual numbers given are $h_i$, the starting first exponents in this other term are $w_i-h_i\ge q+l-h$, writing $w_i$ here for the exponents being tested. Such a term vanishes by induction. This proves the claim, including $l=0$.

Thus $w_j<q+u=v+jq$. Summing the transverse counts on the first $k$ donors contradicts (4).

**Two uses.** For a full transfer on an irreducible type $\gamma$, take a highest vector in a putative kernel. In its expansion in initial minors, any $k$ donor slots contain at most $\sum_{i=2}^{k+1}\gamma_i$ transverse letters. A minor of height $h$ gives at most $\min(k,h-1)$. Hence (4) with this prefix excludes the kernel.

Our other use will involve a tensor on the original positions, with some letters already contracted. We will have the same bound on every set of $K$ positions, allowing an additional $L^2$ letters. Taking coefficients, contracting some letters against fixed forms or passing to fewer donors cannot increase this bound. In particular the last test in (3) allows Lemma 3 with any $q\le D$, $v=0$, $n=d_0$ and Taylor order $T$.

## 4. A smaller average and its divided equations

We recall the reduction from [Several missing rows](../several-free-slots/Several.md#3-selecting-the-movable-positions) and [A recursive transfer](../nested-receivers/Nested.md#2-input-from-the-column-argument). We include the details concerning the transverse counts.

**Separating the columns.** Suppose $M$ loses a nonzero highest vector of type $\lambda$. Separate the first $t$ columns from the others, with independent alphabets $\mathcal E$ and $V$. In the Schur module on the $b$ slot labels use the Cartan inclusion of type $\lambda$ in the product of types $\theta$ and $\mu$. In the realization by coordinate highest vectors, identifying the two alphabets takes the product of leading bideterminants to the leading bideterminant of type $\lambda$. It gives an isomorphism on this copy, which we invert. The transfers and permutations on the labels respect this identification. Thus the separated vector is still killed by the averaged transfer. Its old positions are symmetric.

In a monomial any $l$ old positions carry at least the last $l$ parts of $\theta$ in letters of $\mathcal E$ and each position carries at most $t$. These statements follow by counting entries of initial minors on the $a$ old labels. Choose $p\le L$ maximal such that some monomial has at most $p^2$ letters of $\mathcal E$ on $p$ positions, allowing zero. Take the minimum such number $e'$ for this $p$. Place these marks and the $g$ receivers inside a group. Take total $\mathcal E$ degree $e'$ inside in the output. If $j>0$ receivers move outside, then the $p+j$ old positions inside started with at most
$$
                         e'+j(p+j)\le(p+j)^2
$$
such letters. This contradicts maximality or the first line of (3). Thus every receiver stays inside. Minimality now excludes incoming letters of $\mathcal E$. Old symmetry allows the remaining outside labels to be fixed.

Taking a nonzero coefficient of the outside $\mathcal E$ letters gives
$$
      0\ne G\in S^p(S^b W)\otimes\bigotimes_{i=1}^{a-p}S^{d_i}V,
      \qquad W=\mathcal E\oplus V,\qquad d_i\ge d .                   \tag{5}
$$
It is killed by the transfer averaged over the inside positions only. Its total $\mathcal E$ degree is $e'\le L^2$. In the $V$ letters it is highest of type $\mu$, since the coefficient operation commutes with that action. Fix $e$ equal to the first basis vector in $V$. Each monomial has at most $P_K+L^2$ transverse letters on any $K$ positions. Indeed the $V$ letters satisfy the minor count of Section 3, and we count every $\mathcal E$ letter as transverse. This bound holds in every basis beginning with $e$. Changing the other basis vectors cannot increase the number of factors different from $e$.

**Test notation.** Write $z_i$ for the marked test vectors and $v_i$ for the outside ones. Put $U=\prod v_i$, $Z=\prod z_i$ in the symmetric algebra. Write $P\equiv0$ if every product of $P$ with multipliers completing the slot degrees pairs to zero with the tensor. This permits further multiplication within the degree limits. Contraction by a fixed factor means that we leave arbitrary tests of complementary degrees free.

For $p+g$ forms of degree $a$, write
$$
 \mathcal A_p^U(P_1,\ldots,P_{p+g})=
   \sum_{\sigma:[p]\hookrightarrow[p+g]}
      \prod_{k=1}^p P_{\sigma(k)}(z_k^a)
      \prod_{l\notin\operatorname{im}\sigma}P_l(UZ).
$$
The transfer on pure powers gives precisely $\mathcal A_p^U\equiv0$, up to a common nonzero scalar. Each inside receiver takes one letter from every old position.

**A section.** For $y(e)=1$ write $Y_U=\prod_i y(v_i)$, and $P_U(Z)=P(UZ)$. Dehomogenize by setting $e=1$ in the symmetric algebra, keeping the generators of $\ker y$. On $Y_U\ne0$ define
$$
  \widetilde{J_U(F)}=[\widetilde F/\widetilde U]_{\le p},
  \qquad H_R^U=R\circ J_U,\qquad Q_P^U=P-H^U_{P_U} .                 \tag{6}
$$
The subscript in brackets means transverse degree at most $p$. Here $R$ is a degree-$p$ form. Division by the series with constant term $Y_U$ gives
$$
 \begin{gathered}
       (H_R^U)_U=R,\qquad (Q_P^U)_U=0,\qquad H^U_{y^p}=y^a/Y_U,\\
       Y_U^{p+1}H_R^U(z^a)\text{ is polynomial and divisible by }y(z)^{a-p}.
 \end{gathered}
$$
The outside degrees of a lift $H$ and a projection $Q$ of constant tests are $-1$ and zero. Only evaluations at old positions can require denominators.

**Removing the restrictions.** For $0\le h\le p$ we obtain
$$
       Y_U^C\,\mathcal A_p^U(P_1,\ldots,P_h,
                        H_{R_1}^U,\ldots,H_{R_{p+g-h}}^U)\equiv0     \tag{7}
$$
for arbitrary forms of the indicated degrees. Start with $c$ in place of $C$ and use $h$ projections $Q_P^U$ in the original identity. Multiplication by $Y_U^c$ permits the substitution since $p(p+1)\le c$ and $d\ge g+c$ by (3). Descend in $h$, decomposing each remaining form $D'$ as $Q_{D'}^U+H^U_{D'_U}$. More than $p$ projections give zero. Terms with more than $h$ vanish by induction after substituting the restrictions $D'_U$ in their free arguments. All terms have outside degree $c+g$.

In the remaining term put $l=p-h$. Before substitution its outside degree is $c-l$. Transposing the $g+l$ substitutions adds one letter from each outside donor to each of $g+l$ receivers starting with $p$ letters. At a first failed receiver the donor degrees are at least $d-c-g+1=I+L$. Split its letters between the two alphabets. The joint $V$ types at this step have prefix below row one through row $k+1$ at most $P_k+p$. Indeed the donor types are contained in $\mu$ by splitting off the contracted and transferred letters before taking coefficients, using Littlewood--Richardson. The receiver adds at most $p$ boxes. The full-transfer use of Lemma 3 with $q=1$ requires at least $kI-\binom{k}{2}$ in a kernel, contrary to (3). The case $p=0$ is excluded directly by the same estimate.

Thus the arguments of the lifts can be chosen freely. Expand each raw $P_i$ into its projection and lift and increase $c$ to $C$, permitted since $d\ge DK$. This gives (7).

## 5. Two directions and the local statement

Fix $x(e)=1$ and set $y=x+\xi$ as in Section 3. Work over the ring of polynomials in the coordinates of $\xi$ modulo terms of total degree greater than $T$. All test identities now mean coefficientwise identities through this order. They allow arbitrary polynomial multipliers over this ring within the slot degrees. Equation (7) holds in this sense because it holds for every $y(e)=1$ before truncation, with denominators cleared. Multilinearity permits the free tests to have coefficients in the ring.

**Polynomial quotients.** If $m,n$ are integers with $m+n\ge T$, then $x(z)^m y(z)^n$ is polynomial in $z$ through order $T$, even for negative exponents. Its expansion is
$$
              \sum_{i=0}^T\binom ni x(z)^{m+n-i}\xi(z)^i .          \tag{8}
$$
We also use ordinary products with nonnegative exponents of any total degree. Identities between these expressions may be checked after inverting $x(z)$ because it is a nonzero divisor, and $y(z)$ then differs from it by a nilpotent. At each outside point $x$ restricts nontrivially because its space contains $e$. This verifies polynomial equalities. We never infer vanishing in a pairing by cancelling a slot factor.

For $0\le f\le g$ set $r=g-f$ and define a form of degree $s+L$ by
$$
                          A(s,r)=x^{s+r}y^{L-r}.                    \tag{9}
$$
Assume $s\ge0$ is integral, with either $s\ge T$ or $s=r=0$. Thus (9) is polynomial in the truncated ring. The data at a group of $p\ge1$ symmetric marks are the equations
$$
 Y_U^C\mathcal A_p^U(P_1,\ldots,P_h,H_{R_1}^U,\ldots,H_{R_{p+f-h}}^U,
                    (H_{y^p}^U)^{[r]})\equiv0
                                   \qquad (0\le h\le p),            \tag{10}
$$
where $[r]$ denotes $r$ copies. The $P_i$ are arbitrary multiples of $A(s,r)$ of degree $a$. Each $R_i$ is an arbitrary degree-$p$ form. The lifts use direction $y$. At the root we may use (7) with $s=r=0$, $f=g$.

**Lemma 4.** Keep (2), the bounds $a\ge16L^3(4L+1)$, $DK\le d_0$ and the last inequality of (3). Suppose the tensor is independent of $\xi$, each of its $a-p$ outside degrees is at least $d_0$, and each of its $p\le L$ symmetric marks has degree $b$. Outside spaces may be subspaces of $W$ containing $e$. Assume the transverse bound $P_K+L^2$ on any $K$ positions. If (10) holds and $s+A_p\le A_L$, then
$$
                             \prod_{i=1}^p x(z_i)^{s+r+B}\equiv0 .   \tag{11}
$$
The conclusion is an ordinary identity with no factor on the outside positions.

We prove this by induction on $p$. The start of a round comes from the following calculation with all receivers fixed. The same calculation works at $p=1$.


## 6. Starting with every receiver fixed

**Lemma 5.** Under the hypotheses of Lemma 4 we have
$$
                             \prod_{i=1}^p x(z_i)^{s+g+B}\equiv0 .   \tag{12}
$$

**Proof.** Set $s_0=s+L+T$. The quotient $y^{s_0}/A(s,r)=y^{s+r+T}/x^{s+r}$ is polynomial by (8). Hence in (10) we may prescribe $p$ tests divisible by $y^{s_0}$ and set every other test to $y^a/Y_U$. Note $a-s_0\ge c$ by $s+B\le A_L$.

We give the list argument from [the earlier recursive calculation](../nested-receivers/Nested.md#4-starting-the-recursion) over the present coefficient ring. Complete $y$ to a basis of forms by fixed forms vanishing on $e$. A list of transverse forms at a position is padded by $y$ to its required degree. The change of basis is invertible over the truncated ring.

**Small groups.** Consider $l\le p$ symmetric donors of degree $b$ and $g$ receivers, each supplied with $a-l$ first letters from elsewhere. Transfer one letter from each donor into each receiver and average the $l+g$ positions. On total transverse degree $v\le l^2$ the outputs with at least $g$ pure positions determine the input.

Here are details of the matrix bound. Use normalized orbit averages of monomials. Removing $g$ pure positions identifies the retained output basis with the input basis. Divide each column by the positive coefficient from moving only first letters. Give a nonempty list of size $i$ weight $1/(\omega\binom ai)$ with $\omega=16L^2$, and the empty list weight one. Scale by the product of output weights divided by the product of input weights.

For an array recording which transfers are transverse, let $v_0$ count nonempty lists emptied, $l_0$ count nonempty receivers, and $h_j$ be the transverse size at receiver $j$. The scaled contribution, summing choices of transverse letters for this array, is
$$
                         \omega^{v_0-l_0}\prod_j\binom a{h_j}^{-1}.
$$
Indeed a donor of list size $i$ sending $k$ transverse letters contributes the ratio $(i)_{\underline k}/(a-i+k)_{\underline k}$ of falling factorials. The change in its binomial weight cancels this ratio.

Call a receiver simple if empty or if its only transverse letter comes from an originally singleton list. Arrays with only simple receivers preserve the multiset and contribute a diagonal amount $T_0$. After fixing the other receivers, the remaining simple choices have total factor at most $T_0$. Charge an emptied singleton a factor $\omega$ on its edge, and an emptied longer list at most $4L$ per edge since it has at least two. With $\rho=l/a$ the sum of the other choices per receiver is bounded by
$$
     \frac{\rho}{4L}+\sum_{j=2}^l\omega^{j-1}\frac{\binom lj}{\binom aj}
             \le\frac{\rho}{4L}+\frac{\omega\rho^2}{1-\omega\rho}
             \le\frac{\rho}{2L}.
$$
The last inequality follows from the lower bound on $a$. The full retained column sum is at most $T_0\exp(g\rho/(2L))\le T_0\exp(1/2)<2T_0$. This gives strict column diagonal dominance. The matrix is constant in the moving basis, so its inverse works through every Taylor order. The empty group is immediate.

**Induction on lists.** Designate $l$ marks of total transverse size $v\le l^2$. Put $b_l(v)=c_p-l(l+1)+v$. We claim that the marked input tests vanish with prefactor $Y_U^{C+b_l(v)}$ when every other list has size at most $a-s_0-b_l(v)$. Use decreasing $l$ and then increasing $v$. Test the other lists at exterior outputs and all lists of total size $v$ on the $l+g$ inside outputs with at least $g$ pure positions. Use the equations just obtained and multiply by $Y_U^{b_l(v)}$. This fits since $C+b_l(v)\le D\le d_0$.

If $j$ receivers occur outside, $h=l+j$ marked old roles occur inside. Count transverse transfers from inside marks to exterior receivers by $n_1$, from exterior marks to inside receivers by $n_2$, and from $U$ to inside receivers by $n_3$. The inside marked inputs have total
$$
  v'=v+n_1-n_2-n_3\le h^2,\qquad
  b_l(v)-b_h(v')=j(h+l+1)-n_1+n_2+n_3\ge j+n_2+n_3
$$
since $n_1\le jh$. An exterior marked input gains at most $j+n_2$ transverse letters. At most $j+n_3$ receivers fail to supply a full $Y_U$ from outside donors. This accounts for the normalization by $Y_U^{-g}$ of the $g$ fixed tests in the sum. If $j+n_2+n_3>0$ the term vanishes by the preceding pair $(h,v')$. Otherwise the exterior lists are fixed and we have the small symmetric calculation just proved. This proves the claim.

At $l=v=0$, increase $c_p$ to $c$ and span the remaining marked degrees by lists. We obtain
$$
                      Y_U^D\prod_i y(z_i)^{s_0+g+c}\equiv0 .
$$
Multiply at each mark by $x^{s+g+B}/y^{s_0+g+c}$, polynomial through order $T$ since the degree difference is $T$. What remains besides $Y_U^D$ is independent of $\xi$. Contract the marked powers of $x$ and regard the marks as spectators. The $a-p\ge K$ outside donors have degrees at least $d_0$. Lemma 3 with $q=D$ removes $Y_U^D$ and yields (12).

## 7. Freeing the tests

We now prove Lemma 4. In a group with $f$ free tests run rounds $q=1,\ldots,f$, allowing just $q$ tests to be free in the current round. If $f=0$, (12) already proves (11). Put
$$
                    r'=g-q,\qquad \sigma=s+B+r'.
$$
The assertion $\mathcal V_j(S)$ means
$$
       \prod_{k\in J}x(z_k)^{\sigma+S}
           \prod_{k\notin J}x(z_k)^{\sigma}\equiv0\qquad (|J|=j).    \tag{13}
$$
These identities have no $y$ factors. By symmetry all sets $J$ of the indicated size are equivalent. The initial assertion is $\mathcal V_p(1)$, by (12) in the first round and the preceding conclusion afterwards. We prove
$$
          \mathcal V_{j+1}(S)\ \Longrightarrow\ \mathcal V_j(S+B)
         \qquad (j=p-1,\ldots,1),\qquad S=1+(p-1-j)B .              \tag{14}
$$
At $p=1$ there are no steps in (14).

**The two factors.** Call a degree-$a$ test low or high according as it is a multiple of
$$
       A(s+B,r')=x^\sigma y^{L-r'},\qquad
       A(s+B+S,r')=x^{\sigma+S} y^{L-r'}                              \tag{15}
$$
respectively. Both are allowed in (10). Their quotients by $A(s,r)$ are
$$
          x^{B+u+r'-r} y^{r-r'}\qquad (u=0,S)
$$
of degrees $B+u\ge T$. Here $r'\ge r$. This is the first use of (8) in the round.

For later use we record the common degree bound, also valid at the last step $S=1+(p-1)B$,
$$
      s+B+S\le s+1+pB\le s+A_p\le A_L,\qquad
                      a-A_L\ge DK=T+D .                              \tag{16}
$$
In particular all factors in (15) have degree at most $a$.

**Forcing the low tests.** In (10) use $p-j$ low tests, $h\le j$ high tests, $j+q-h$ arbitrary lifts and $r'$ fixed lifts. This uses the option to specialize $r'-r$ additional arguments. In every assignment at least $l=\max(0,r'-p)$ fixed tests reach receivers, supplying $y^l$ at every mark. Since $L-r'+l\ge0$, a low or high test on an old position now carries $x^\sigma$ or $x^{\sigma+S}$ respectively. This is an exact polynomial identity through the specified order.

A lift on an old position contributes at least $y^{a-p+l}$ after clearing the outside denominators. It too carries $x^{\sigma+S}$, since
$$
          a-p+l-(\sigma+S)\ge a-2p-s-B-S\ge T .
$$
Use (8) for the quotient. The outside factor $Y_U^C$ clears all old denominators, including when a fixed test is old. If any low test reaches a receiver, at least $j+1$ old positions get high tests or lifts. Therefore (13) kills this assignment coefficient by coefficient, with no outside power needed by (13).

Fix the low tests on the $p-j$ positions to be returned to the outside. All their assignments have equal pairing by symmetry. Write $V'$ for the product of the returned points, $Y'=\prod_{z_i\ \mathrm{returned}}y(z_i)$, and $U'=UV'$. Contract the tensor at those positions with the fixed powers $x^\sigma$, obtaining $G'$ independent of $\xi$.

**Changing the outside group.** Before contraction the factors from the low tests, with their arbitrary quotients left free, are
$$
             \prod_{z_i\ \mathrm{returned}} x(z_i)^\sigma
                              \cdot (Y')^{L-r'} .
$$
If $L<r'$ this expression is interpreted as the product of the polynomials in (15). Use $H^U_{y^p}=Y'H^{U'}_{y^j}$ on each fixed test. Their $r'$ factors of $Y'$ leave exactly $(Y')^L$ after the marked contraction. Multiply by $(Y')^{C-L}$. The outside factor is now $Y_{U'}^C$, the same power as in (10). In particular the number of fixed tests has disappeared from this outside power.

We give details that the remaining lifts can be taken relative to $U'$. They are the projected restriction argument of [the earlier return step](../nested-receivers/Nested.md#5-passing-to-a-smaller-group), here over the Taylor ring. Successive truncation in (6) gives
$$
 H^U_{H_R^{V'}}=H_R^{U'},\qquad
       Q_E^{U'}=E-H^U_{H^{V'}_{E_{U'}}}.
$$
Here $E$ can be a high test or a lift $H_G^U$. Its restriction $E_{U'}$ has polynomial coefficients, equal to $G_{V'}$ for the latter. Prescribe $h$ projections of this kind by expanding the second equality. An old lift in a protected position counts among the free lifts of (10). The multiplier $(Y')^{C-L}$ suffices because $h(j+1)\le c$. The arbitrary quotients of the low tests allow these multipliers on the returned positions. Their initial available degree was $a-s-B-L$, and $a-s-B\ge D\ge C$.

Descend in $h$. Split each remaining free lift
$$
                           H_G^U=Q_{H_G^U}^{U'}+H_{G_{V'}}^{U'} .
$$
More than $j$ projections give zero. Terms with more than $h$ vanish by induction with the other arguments specialized. In the surviving term transpose the $j+q-h$ restrictions $G_{V'}$. Each returned donor starts with $b-\sigma-C+j-h$ letters. Before the last receiver it has at least
$$
                 b-\sigma-C+j-h-(j+q-h-1)=a-s-B-C+1\ge p .
$$
Each receiver starts with $j$ letters and has at most $p-1$ before each transfer. Thus all these two-position maps are injective. Their matrices are over $\mathbb C$, so they can be applied coefficient by coefficient. With $v$ old lifts among the $h$ projections the degrees used on the initial outside positions are $C+h-j-v$. On a returned position after contraction they are $C+h-j$, increasing to $C+q$ upon full substitution. All are within the stated degrees. Expanding each high test into its projection and lift gives (10) for $G'$ with
$$
                   p'=j,\qquad f'=q,\qquad s'=s+B+S .               \tag{17}
$$

**Applying induction.** The remaining marks are symmetric. The returned degrees are $b-\sigma=a+q-s-B\ge d_0$. The transverse bound survives the fixed contractions. Moreover $s'\ge T$ and
$$
                   s'+A_j\le s+1+pB+A_{p-1}=s+A_p\le A_L .
$$
The smaller conclusion (11) gives exponent $s'+r'+B=\sigma+S+B$ on the $j$ active marks. The returned marks keep precisely $\sigma$. This proves (14).


## 8. Ending the round

At $\mathcal V_1(S)$ we have $S=1+(p-1)B$. Take $p$ low tests, $q$ arbitrary lifts and $r'$ fixed lifts in (10). Any lift on an old position supplies the high power after including the fixed receivers, by (16) and the argument following it. Such an assignment vanishes. In the remaining assignments all low tests are old. The fixed receivers give $y^{r'}$ at each mark. Varying the quotients in the low tests gives
$$
             Y_U^C\prod_{k=1}^p x(z_k)^\sigma y(z_k)^L
                         \prod_{i=1}^q R_i(Z)\equiv0 .               \tag{18}
$$

Transpose the $q$ restrictions. Each donor has $b-\sigma-L=a+q-s-B-L$ letters, thus at least $a-s-B-L+1\ge p$ before the last empty receiver. The two-position rule again removes the free factors. Increase the powers of $y$ on the marks from $L$ to $C$. After contracting $x^\sigma$ on the marks we have an ordinary tensor independent of $\xi$ with all degrees at least $d_0$. Every position now supplies the same power $y^C$. The Taylor order $T$ is at least $C(K-1)$, and (3) allows Lemma 3 at order $C$. We obtain
$$
                                \prod_k x(z_k)^\sigma\equiv0 .
$$
This is the next $\mathcal V_p(1)$ because $r'$ decreases by one. At $q=f$ it is exactly (11), completing the induction. Only the inequalities along a single sequence of decreasing group sizes enter (16). The number of rounds and the number of other groups visited impose no further degree cost.

**Proof of Theorem 2.** Apply Lemma 4 to (5), using (7) as explained after (10). This gives
$$
                         \prod_{i=1}^p x(z_i)^B\equiv0
                             \qquad\text{for every }x(e)=1.
$$
The monomial bound used throughout was valid for all these choices of $x$. Homogeneity extends the identity to every $x$. It says exactly that transferring $B$ letters from each of the $p$ marks to one empty receiver kills $G$. Since $b\ge pB$ by (2) and the degree requirement, each transfer is injective by the two-position rule. Thus $G=0$, contradicting (5).

## 9. Families beyond the exponential cost

Take integers $L\ge2$, $J\ge1$ and put
$$
 \begin{aligned}
    a&=128L^4 J,& m&=a-L,& S&=aJ,\\
    b&\in\{3a/2,\ 2a-a/(2L)\},& t&=b-a+2c,\\
    \lambda&=\big(ab-(m-1)t-S,\ t+S,\ t^{m-2}\big).
 \end{aligned}                                                       \tag{19}
$$
Then
$$
                  \frac a8+1\le [s_\lambda]h_a[h_b]
                                      \le[s_\lambda]h_b[h_a].       \tag{20}
$$
Indeed $a\ge16L^3(4L+1)$ and $z\ge a/(2L)\ge2(3c+L)$. The parts are ordered since $a(b-t)>2S$. The residual area is $S$, with
$$
                \frac{a^2}{40L^4}=\frac{16}{5}S,\qquad
                \frac{z^2}{8}\ge4L^2 S .
$$
This proves the comparison by (1). Taking $J=1$ gives $L=(a/128)^{1/4}$. Taking $J=L$ gives $L=(a/128)^{1/5}$ and $S=aL$.

**Source multiplicity.** We include the construction of [the previous family](../adaptive-receivers/Adaptive.md#6-a-family-of-positive-multiplicities). Take $n=a/8$ and $d'=4J-2$. Multiply a leading minor of height $m$ to power $t$ by binary brackets on $2n$ disjoint pairs to power $d'$. Pad each slot to degree $b-4n$ with its first coordinate. This is possible because $4n\le m$ and $t+d'+4n\le b$. Average over the slots. Both powers of determinants are even, so the highest vector is nonzero by evaluation on generic real points with positive first coordinates.

In the first two coordinates $x_i,y_i$ put $F_k=\sum_{i<j}(y_i/x_i-y_j/x_j)^k$. Multiply the common vector by each of
$$
                \left(\prod_i x_i^{4n}\right)F_2^{2n-2l}F_4^l,
                                      \qquad 0\le l\le n .
$$
The denominators cancel. Translation invariance gives the highest equations, and the second weight is $t+2nd'+4n=t+S$. To check independence, cancel the common nonzero polynomial first. Set $x_i=1$, take $j$ ones among the $y_i$ and the rest zero. Then $F_2=F_4=j(a-j)$, with distinct values for $1\le j\le n+1$. This gives a Vandermonde matrix after scaling and reversing the columns, proving (20).

**A limitation of the preceding recursion.** Let $d_p$ denote a lower bound on the cost of every possible choice of steps in [the earlier recurrence (4)](../adaptive-receivers/Adaptive.md#3-choosing-the-steps). The cost at one position is at least six. At every larger size at least one round occurs, with one call at each smaller size. Hence we may take
$$
      d_1=6,\qquad
      d_p=p(p+1)(p+2)+\sum_{j<p}d_j
          =24\cdot2^p-3(p^2+5p+8).
$$
The last equality follows from $d_p=2d_{p-1}+3p(p+1)$. Thus $d_L>128L^4$ from $L=20$ on and $d_L>128L^5$ from $L=26$ on. Check the first value of each range, then use $(1+1/L)^5<2$.

Consequently the preceding test misses (19) for $L\ge20$ when $J=1$, and for $L\ge26$ whenever $1\le J\le L$. Any deficit parameter at least $L$ exceeds the available degree. Any smaller parameter fails its column test since the last $L$ rows are zero. This excludes every cut and schedule of that recurrence in these ranges.

**Numerical example.** Set $L=20$, $J=1$ and take the larger value of $b$. Then
$$
   \begin{aligned}
      (a,b)&=(20480000,40448000),\\
      \lambda&=(419413595665640,\ 40448840,\ 19968840^{20479978}).
   \end{aligned}
$$
The old lower bound on cost is $25164300>a$. Here the residual area $20480000$ is below the smaller threshold $65536000$ of (1). The source multiplicity is at least $2560001$ and the target multiplicity is at least the full source multiplicity. These bounds follow from the construction and the comparison, without computing either plethysm in full.

**Scope.** The polynomial dependence is useful when $L$ grows. At small $L$ the earlier tests can give a larger area threshold. For example, with $a=100000$, $b=187500$, $L=4$ and $t=87540$, the earlier finite calculation gives a second threshold of $2902843$. For this cut the largest second threshold in (3), after subtracting $L^2$, is $2805752$ at $K=56$. The [example check](families.py) enumerates the admissible indices for this comparison.

The [guide](README.md) and [internal review](REVIEW.md) give the scope of the checks. Neither the argument nor the examples establish the unrestricted Foulkes conjecture.
