# Matchings in the ordinary Foulkes comparison

Research draft of 20 December 2026. We construct an equivariant map by matching some of the original slots with distinct new slots. Its kernel on diagrams with a full column is controlled by extraction of a repeated linear factor. This gives a finite comparison at growing degree gaps. The unrestricted conjecture remains open.

## 1. The comparison

Write $S^j$ for symmetric power and $[U]_\lambda$ for the Schur multiplicity in $U$. Work over $\mathbb C$ and use stable multiplicities. Let $b=a+g$, with $a\ge2$ and $g\ge1$. For $\lambda\vdash ab$ put
$$
 \begin{aligned}
 s_\lambda&=[S^a(S^b V)]_\lambda,& t_\lambda&=[S^b(S^a V)]_\lambda,\\
 p_k&=\lambda_2+\cdots+\lambda_{k+1},& p&=ab-\lambda_1 .
 \end{aligned}
$$
The following thresholds depend on the number $k$ of rows counted below the first.
$$
 P_k=\begin{cases}
       a-2g+2 & k=1,\\
       k(a+2g+1)-(3g-1)\binom{k+1}{2}+g-2 & k\ge2 .
      \end{cases}                                                     \tag{1}
$$

**Theorem 1.** Suppose $\lambda$ has exactly $a$ rows and $2g\le a$. Then $s_\lambda\le t_\lambda$ if for some $1\le k\le a-1$,
$$
       \boxed{\quad p_k<P_k\qquad\text{or}\qquad
                        p<P_k+2a-1-2k .\quad}                         \tag{2}
$$

For $g=1$ we recover $P_k=k(a+2-k)-1$ and the area test $p<\lfloor a^2/4\rfloor+2a-2$ of [Two extractions](Recovery.md). For each fixed $g$ the maximum of the second threshold in (2) is $a^2/(2(3g-1))+O_g(a)$ by completing the square. The first test can extend much further. Section 6 gives examples with $g\to\infty$, $p/(ab)\to1$ and $s_\lambda\to\infty$.

We give one map for every positive last part. Its correction and its kernel description work at arbitrary gaps. The condition $2g\le a$ enters when we specialize all the new arguments to one point. The map concerns ordinary multiplicities. We make no assertion here about the rank of the canonical map.

## 2. A test for relations among the minors

Take $\dim V=a$. All input types have at most $a$ rows by Pieri. In these letters we retain the full multiplicities at our $\lambda$ on both sides. We use the polynomial model with covectors as arguments. Put
$$
 \begin{gathered}
 c=b-1,\qquad d=a-1,\qquad X=\bigwedge^a S^c V,\\
 E=S^g(S^a V)\otimes\bigwedge^a S^d V .
 \end{gathered}
$$
The full-height part of the source consists of $\det(v_1,\ldots,v_a)F(v_1,\ldots,v_a)$ with $F\in X$. Indeed multiplication by the determinant shifts the two Cauchy labels on a square matrix by $(1^a)$, giving exactly the types of positive last part. Dividing reduces each slot degree by one and changes symmetry to alternation. The residual type is $\mu=\lambda-(1^a)$.

Write $G\in E$ with $g$ symmetric arguments $u_i$ of degree $a$, followed by $a$ alternating arguments $v_p$ of degree $d$. For $b$ arguments $w_j$ form
$$
         \mathcal L G=\sum_{\substack{I\subseteq[b]\\|I|=a}}
                    \det(w_I)G(w_{I^c};w_I).                         \tag{3}
$$
Lists use increasing order. Reordering the determinant columns also reorders the alternating arguments, so the output is symmetric of degree $a$ at every slot. The determinant restores the missing character. We need a subspace of $E$ on which this lift loses no information.

Use the Fischer product with squared monomial norms given by exponent factorials. For a gradient in $u_i$, let $\operatorname{Alt}_i$ alternate its polynomial arguments $u_i,v_1,\ldots,v_a$, leaving the other receivers and the gradient component fixed.

**Lemma 2.** If $\operatorname{Alt}_i\partial_{u_i}G=0$ for every $i$, then $G\perp\ker\mathcal L$. Also every $G\in\ker\mathcal L$ satisfies
$$
                  G(e,\ldots,e\,;e,v_2,\ldots,v_a)=0                 \tag{4}
$$
for arbitrary covectors $e,v_2,\ldots,v_a$.

**Proof.** Use an auxiliary exterior algebra with orthonormal basis wedges $\epsilon_I$ on $b$ labels. Write $w_{rj}$ for row $r$ of column $j$. Put
$$
 h_G=\sum_{|I|=a}G(w_{I^c};w_I)\epsilon_I,\qquad
 d_r=\sum_j w_{rj}\iota_j,\qquad d_s^*=\sum_j\epsilon_j\wedge\partial_{w_{sj}},
$$
where $\iota_j$ contracts by label $j$. Then $\mathcal L G=d_a\cdots d_1 h_G$, by the determinant expansion. Passing to $h_G$ multiplies inner products by $\binom ba$. In $d_s^*h_G$ the coefficient of each $(a+1)$-fold wedge is the signed sum over the choice of one new label. This is precisely the indicated gradient alternation up to a nonzero constant, since the old $a$ labels already alternate.

At fixed polynomial degree and exterior degree $a$ let $U=\bigcap_{s=1}^a\ker d_s^*$. We claim
$$
                U=(\ker(d_a\cdots d_1))^\perp .                      \tag{5}
$$
Its orthogonal complement is $\sum_s\operatorname{im}d_s$ from exterior degree $a+1$, killed by the product since the contractions anticommute and square to zero. It remains to prove injectivity on $U$.

Both $U$ and the kernel of the product are stable under row changes, since the $d_s^*$ transform among themselves and the product transforms by a determinant. A nonzero intersection therefore contains a highest weight vector $h$. The elementary anticommutator is
$$
       d_s^*d_r+d_rd_s^*=\sum_j w_{rj}\partial_{w_{sj}}+\delta_{rs}N ,
$$
where $N$ counts the exterior degree. Write $h_0=h$ and $h_j=d_j\cdots d_1h$. We have $d_s^* h_{s-1}=0$. Indeed on commuting $d_s^*$ past each $d_r$ with $r<s$ the extra row raise commutes with all earlier $d_i$, $i<r$, and kills $h$. Thus
$$
             \|h_s\|^2=(\deg_s h+a-s+1)\|h_{s-1}\|^2 ,
$$
since none of the previous steps changed row $s$. Every factor is positive. This proves (5), and pulling back the inner products proves the first assertion.

For (4), insert $g+1$ copies of $e$ and the other $a-1$ arguments into (3). A surviving determinant uses exactly one copy of $e$. The $g+1$ equal terms give (4) after cancelling the common nonzero determinant polynomial. This proves the lemma.

## 3. Matching distinct slots

Put $E_{ip}=u_i\cdot\partial_{v_p}$, with $1\le i\le g$ and $1\le p\le a$. They commute. A matching $M$ is a subset of the pairs $(i,p)$ with no repeated index on either side. Let $s_{ip}$ interchange $u_i$ and $v_p$. Define
$$
 \begin{aligned}
 H_M&=\prod_{(i,p)\notin M} E_{ip},&
 S_M&=\prod_{(i,p)\in M}s_{ip},&
 Q_M&=S_M H_M,\\
 D&=Q_{\varnothing},&
 B&=\sum_M Q_M .
 \end{aligned}                                                       \tag{6}
$$
The sum includes the empty matching once. In $H_M F$, a matched receiver has degree $a-1$ and a matched donor has degree $a$. Interchanging the two restores the required degrees. The two permutation groups permute the matchings, with the donor sign from $F$. Thus $D,B:X\to E$.

**Proposition 3.** For $\mathrm i^2=-1$ and every $g\ge1$,
$$
   \boxed{\qquad
   \ker\big(\mathcal L(D+\mathrm i B)\big)
             =\ker(\mathcal L D)\cap\ker B .
   \qquad}                                                           \tag{7}
$$

**The matching weights.** View $F$ as a multilinear form on $a$ copies of $S^c V^*$. Write $T$ for the set of matched donors, $m=|T|$ and $P$ for the product of all unmatched $u_i$ in the symmetric algebra. Then
$$
 \begin{aligned}
 Q_M F&=(c!/d!)^a a^{-m} F(A_1,\ldots,A_a),\\
 A_p&=\begin{cases}
        P v_p^d\prod_{t\in T}v_t & p\notin T,\\
        P u_i^a\prod_{t\in T\setminus\{p\}}v_t & (i,p)\in M .
       \end{cases}
 \end{aligned}                                                       \tag{8}
$$
Each unmatched donor contributes $c!/d!$ by differentiation. The matched donors have one fewer derivative each, contributing $c!/a!$ instead. This accounts for the entire scalar.

**The gradient.** Fix $i$ and a direction for differentiation in $u_i$. If $i$ is unmatched, its variable occurs once in each $A_p$. Consider the contribution from differentiating $A_p$.

* If $p\in T$, the resulting argument contains neither $u_i$ nor $v_p$. Every other argument contains both once. The contribution is fixed by $s_{ip}$, so its alternation is zero.
* If $p\notin T$, swap $u_i$ and $v_p$ in this contribution. The result equals the derivative for $M\cup\{(i,p)\}$. Indeed the other arguments replace $u_i$ by $v_p$, and the distinguished one uses $u_i^d$ times the direction. The factor $a$ from differentiating $u_i^a$ cancels the extra $a^{-1}$ in (8). The two contributions therefore cancel upon alternation.

Every derivative from a matching using $i$ occurs exactly once in the second step. Thus Lemma 2 gives $BF\perp\ker\mathcal L$.

**The pairing.** We have $DF=(\prod_{(i,p)\in M}E_{ip})H_MF$. The operator $(\prod E_{ip})^* S_M$ over these pairs is self-adjoint. Each factor $E_{ip}^*s_{ip}=s_{ip}E_{ip}$ is self-adjoint and the pairs are disjoint. Hence $\langle DF,Q_MF\rangle$ is real. Sum over $M$. If $DF+\mathrm i BF\in\ker\mathcal L$, pairing with $BF$ and taking imaginary parts gives $\|BF\|^2=0$. This proves (7).

## 4. Bringing all receivers to one point

For one new argument $u$ write
$$
             T_q=\prod_{p=1}^a(u\cdot\partial_{v_p})^q ,
                      \qquad 1\le q\le c .
$$
In particular $T_g$ is obtained by evaluating $D$ with all receivers equal. We will apply the [partial extraction lemma](Recovery.md#2-what-a-repeated-factor-forces) with $D_q$ there denoted here by $T_q$.

**Proposition 4.** If $2g\le a$, then
$$
          \ker\big(\mathcal L(D+\mathrm i B)\big)\subseteq
                                    \ker T_{3g-1}.                    \tag{9}
$$

**Proof.** It suffices by equivariance and complete reducibility to prove the assertion for every highest vector $F$ in the kernel. Let $e=(1,0,\ldots,0)$, with first letter $x$. Apply (4) to $DF$ and polarize the other slots. From (8) with $M=\varnothing$ we get
$$
      F(e^c,e^g Q_2,\ldots,e^g Q_a)=0
                              \qquad(Q_j\in S^d V^*).                 \tag{10}
$$
By alternation we may put $e^c$ in any position. Thus no monomial of $F$ has first exponent $c$ at one slot and at least $g$ at every other slot.

We need slightly more. The transverse degree at a slot means its degree in all letters except $x$. If this degree at one slot $p$ is $r$, then **some other first exponent is at most $g+r-1$**. Indeed put all first coordinates equal to one, obtaining a polynomial $f(z_1,\ldots,z_a)$ in transverse coordinates. Separate homogeneity makes this substitution injective on monomials. The raising equations imply simultaneous translation invariance, so
$$
                f(z_1,\ldots,z_a)=f(z_1-z_p,\ldots,z_a-z_p).
$$
The right side starts with the polynomial having $z_p=0$. By (10) each of its monomials has some other first exponent at most $g-1$ before translation. Transferring $r$ transverse letters to slot $p$ increases that first exponent by at most $r$. This proves the assertion.

Now take $BF=0$ from (7). Set every $u_i=e$ and polarize all low slots, replacing $v_j^d$ by $e^{2g-1}R_j$ with $R_j\in S^{a-2g}V^*$. We claim that each nonempty matching contributes zero separately.

For a fixed $M$ first perform the replacement only at unmatched $j$, where $v_j$ occurs solely in $A_j$. Keep the matched variables free. A matched $A_p$ in (8) has at least $a+g-m=c-m+1$ copies of $e$, so its transverse degree is at most $m-1$. Every other argument contains at least $g+m-1$ copies of $e$. For another matched argument use $a+g-m\ge g+m-1$. For an unmatched one use
$$
                    (g-m)+(2g-1)=3g-m-1\ge g+m-1 .
$$
The assertion just proved forces zero. This is an identity in the remaining free variables, so it stays zero under their polarization.

The empty matching consequently gives
$$
           F(e^{3g-1}R_1,\ldots,e^{3g-1}R_a)=0 .
$$
Equivalently $(T_{3g-1}F)(e;v)=0$. For a highest vector the identity at $e$ suffices. In the chart where the first coordinate of $u$ is nonzero, simultaneous row additions clear its other coordinates and homogeneity rescales it to $e$. This proves (9).

## 5. Counting the forced boxes

We finish the proof of Theorem 1. Suppose a highest vector $\det(v_1,\ldots,v_a)F$ of type $\lambda$ is lost, with $F\ne0$ of type $\mu$. Sort the first exponents of each monomial of $F$ in increasing order $r_1\le\cdots\le r_a$. Recall two consequences of [Lemma 2 and equation (6) of Two extractions](Recovery.md#2-what-a-repeated-factor-forces).

* If $T_h F=0$, then $r_1\le h-1$ and $r_1+r_j\le hj-1$ for $j\ge2$.
* For each monomial, $\mu_2+\cdots+\mu_{k+1}\ge kc-\sum_{i=1}^k r_i$. The total below the first row of $\mu$ equals $\sum_{i=1}^a(c-r_i)$.

In the first assertion partial transfer on the $j-1$ least exponents forces a small exponent outside them. Differentiating the partially filled receiver $r_1$ times saves that many additional letters. The second assertion is Pieri applied to the transverse alphabet.

Put $q=3g-1$ and write
$$
 \begin{aligned}
 C_1&=q-1,\\
 C_k&=q\left(\binom{k+1}{2}-1\right)-(k-1)-(k-2)g
                                              &&(k\ge2).
 \end{aligned}
$$
Then $P_k=k(c+1)-C_k$.

**When $T_g F\ne0$.** Its value at $e$ is nonzero by the same highest vector argument as in Section 4. Consequently some monomial has $r_1\ge g$. All $r_i\le c-1$ on this monomial by (10). Proposition 4 gives $T_q F=0$. At $k=1$ we have $r_1\le C_1$, and for $k\ge2$ we obtain
$$
  \sum_{i=1}^k r_i\le r_1+\sum_{j=2}^k(qj-1-r_1)\le C_k .
$$
Restoring the determinant adds one box per row. Hence
$$
 \begin{aligned}
 p_k&\ge k+kc-C_k=P_k ,\\
 p&\ge (a-1)+kc-C_k+(a-k)=P_k+2a-1-2k .
 \end{aligned}                                                       \tag{11}
$$
The term $a-k$ counts one transverse letter at each remaining slot.

**When $T_g F=0$.** Now any monomial satisfies
$$
               \sum_{i=1}^k r_i\le g\binom{k+1}{2}-k\le C_k-1 .
$$
Indeed the difference from $C_k$ is $2g-1$ at $k=1$, and for $k\ge2$ it is $(2g-1)\binom{k+1}{2}-(k+1)g+2$, increasing from $3g-1$. At most one exponent equals $c$, since two identical pure powers cannot occur in an alternating polynomial. We may lose one of the last $a-k$ letters in (11), paid for by the extra unit saved in the first $k$. Thus (11) holds again.

Either strict inequality of (2) excludes every nonzero highest vector in the kernel at $\lambda$. Multiplying back by the determinant character as in (3) gives an injection on this type, proving Theorem 1.

## 6. A growing gap with a large tail

Take $n\ge4$, even $a\ge16n$, and $g\ge1$ with $4n>11g+1$. Set
$$
 \lambda=\left((8n+g)a-36n+1,\ a+4n+4,\ a+2,\
                           (a-8n+2)^{a-4},\ 1\right).
$$
This has size $a(a+g)$ and exactly $a$ rows. The first two prefix tests fail, while
$$
       p_3=3a-4n+8<3a-11g+7=P_3,\qquad n+1\le s_\lambda\le t_\lambda .
$$
For the lower bound take the $n+1$ independent highest vectors of [Section 6 of Two extractions](Recovery.md#6-a-family-with-growing-multiplicities). Multiply each by $\prod_{j=1}^a x(v_j)^{g-1}$. This adds $a(g-1)$ boxes to the first row and preserves independence by cancellation in the polynomial ring.

In particular let $g=\lfloor n/3\rfloor$. Taking $a=16n^2$ gives
$$
                  \frac{p}{ab}=\frac{a^2-8an+36n-1}{a(a+g)}
                           \longrightarrow 1 .
$$
Taking $a=16n$ instead gives $g/a\to1/48$ and $p/a^2\to1/2$. In both sequences the degree gap and the two multiplicities grow without bound.

**Scope.** A potential loss must satisfy both original equations (7). Proposition 4 gives a necessary consequence that can be weaker, even for $g=1$. The proof leaves open the simultaneous kernel outside the stated tests, and it uses a full determinant on the source. The [calculations](README.md) and [internal review](REVIEW.md) record the checks. Independent review and formal verification are pending.

## 7. The two averages before removing a determinant

We give another interpretation of (6) that identifies which ordinary maps are being combined. In particular it explains why adding all the matchings is natural. Write $\operatorname{Av}$ for normalized averaging over the $b$ slots. Use $D$ for the same product of derivatives as in (6), now also on the original symmetric polynomials $P$ with slot degree $b$. In $h$ letters, $1\le h\le a$, put
$$
 \begin{aligned}
 C_h&=\sum_{\substack{I\subseteq[a]\\|I|=h}}
                   \det(v_I)\det(\partial_{v_I}),\\
 A P&=\operatorname{Av} D P,\qquad
 Z_h P=\operatorname{Av} C_h D P .
 \end{aligned}                                                       \tag{12}
$$
Only the original slots occur in $C_h$. The map $A$ is the averaged marked transfer with $g$ new arguments. For $Z_h$ we first extract the same letters, then apply the sum of minor operators to the original slots before averaging.

**Proposition 5.** For $h=a$ and $P=\Delta F$, where $\Delta=\det(v_1,\ldots,v_a)$, we have
$$
      \binom ba A P=\mathcal L B F,\qquad
      \binom ba Z_a P=\mathcal L D\big(\Delta^*\Delta F\big).         \tag{13}
$$
On every full-height type $\lambda$ the operator $\Delta^*\Delta$ on the residual space is the positive scalar $\tau_\lambda=\prod_{s=1}^a(\lambda_s+a-s)$. In particular $\langle A P,Z_a P\rangle$ is real and the kernel of $Z_a+\mathrm i A$ there is exactly the common kernel. Under $2g\le a$ this kernel obeys (9) after removing $\Delta$.

**Proof.** Expand $D(\Delta F)$ by Leibniz. At most one derivative at each donor can land on $\Delta$, since that column has degree one. Two derivatives with the same receiver landing there give two equal columns. The surviving choices are precisely matchings. In the term indexed by $M$ the determinant has the matched columns replaced by their respective $u_i$ and the other factor is $H_M F$. Interchange those disjoint pairs in the average. The term becomes $\operatorname{Av}(\Delta Q_M F)$. Summing gives the first formula of (13). For the second, $\Delta^*=\det(\partial_v)$ commutes with $D$, and averaging $\Delta$ times a separately symmetric and alternating coefficient gives $\mathcal L$ divided by $\binom ba$.

The norm calculation in Lemma 2 gives more precisely
$$
    (d_a\cdots d_1)^*(d_a\cdots d_1)H
         =\prod_{s=1}^a(\mu_s+a-s+1)H
$$
for a highest vector $H\in U$ of weight $\mu$. Indeed $d_s^*H_s=(\mu_s+a-s+1)H_{s-1}$ in that proof. With just $a$ columns every top wedge is in $U$, giving the assertion for $\Delta^*\Delta$. With $b$ columns take $H=h_{BF}$. Then for a highest $F$,
$$
 \langle\mathcal L DF,\mathcal L BF\rangle
                =\tau_\lambda\binom ba\langle DF,BF\rangle .
$$
This is real by Proposition 3. On each type the same identity holds throughout by unitary equivariance, since the highest lines supply the whole multiplicity space. Distinct types are orthogonal. This proves the pairing claim and the kernel assertion follows by taking norms. Proposition 3 then identifies the same common kernel as in (7).

**Moving exterior labels.** The expansion has an operator form at every height. Use one exterior label per slot and replace each $E_{ip}$ by
$$
              \widetilde E_{ip}=u_i\cdot\partial_{v_p}
                                +\epsilon_{u_i}\wedge\iota_{v_p}.
$$
The second summand transfers a wedge label. These operators commute with one another and with every $d_r$ and $d_s^*$ from Lemma 2. For instance the commutators of the two summands with $d_s^*$ give opposite copies of $\epsilon_{u_i}\wedge\partial_{v_{sp}}$ up to the common choice of order. Thus one can apply the product before or after recovering a polynomial by $d_h\cdots d_1$. Starting with $\sum_{|I|=h}\det(\partial_{v_I})P\,\epsilon_I$ on the old slots, the result after contraction is $D C_h P$. Every chosen set of label moves is again a matching. For $h<a$ this observation alone does not prove the real pairing.

**The difficulty at smaller height.** In two letters take $a=4$, $b=5$. Let $P,Q$ be the normalized orbit averages of products of the monomials in the respective lists
$$
        (y^5,x^2y^3,x^3y^2,x^5),\qquad (y^5,y^5,x^5,x^5).
$$
The [exact expansion](height.txt) gives
$$
          \langle A Q,Z_2P\rangle=-2764800000,\qquad
          \langle A P,Z_2Q\rangle=-11059200000 .
$$
Hence the pairing fails to be Hermitian. A complex linear combination of these two real inputs has nonreal diagonal pairing. This rules out extending the pairing step directly. It gives no multiplicity counterexample.
