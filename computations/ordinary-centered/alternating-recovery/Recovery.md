# Two extractions for adjacent Foulkes multiplicities

Research draft of 20 December 2026. We give a finite comparison for partitions with as many rows as the smaller degree. The proof uses an alternating polynomial left after removing one determinant. Two equations for a lost vector imply that extracting the same linear factor twice kills it. Partial extractions then force simultaneous lower bounds on the lengths of the first several rows below the top one. The unrestricted ordinary conjecture remains open.

## 1. A bound from any initial group of rows

Work over $\mathbb C$. Write $S^i$ for a symmetric power and $[U]_\lambda$ for the Schur multiplicity in $U$. Use stable dimension throughout. Let $a\ge2$ and $\lambda\vdash a(a+1)$. Set
$$
 \begin{aligned}
 s_\lambda&=[S^a(S^{a+1}V)]_\lambda,&
 t_\lambda&=[S^{a+1}(S^a V)]_\lambda,\\
 p_k&=\lambda_2+\cdots+\lambda_{k+1},&
 p&=a(a+1)-\lambda_1 .
 \end{aligned}
$$

**Theorem 1.** Suppose $\lambda$ has exactly $a$ rows. Then $s_\lambda\le t_\lambda$ if either
$$
 \boxed{\begin{aligned}
          p_k &< k(a+2-k)-1 &&\text{for some }1\le k\le a-1,\\
          p &< \lfloor a^2/4\rfloor+2a-2 .
 \end{aligned}}                                                     \tag{1}
$$
The comparison is for full multiplicities. For $\lambda_a=1$ the map below is a combination of two determinant lifts. For $\lambda_a\ge2$ a single lift works in (1).

For example, at $k=3$ the threshold is $3a-4$. Section 6 gives an infinite family detected there with $p/a^2\to1$ and $s_\lambda\to\infty$. The two tests in (1) measure different features of a diagram.

The proof for one full column starts with the [exterior reduction](../exterior-transfer/Exterior.md#2-removing-a-determinant) and the [simultaneous test](../pair-equations/Pairs.md#6-one-commutator-for-two-tests) from earlier drafts. We rederive the operators without inverses. Sections 2 and 3 contain the general counting argument and the reason a repeated factor enters this particular comparison. The result concerns ordinary Foulkes. It does not assert injectivity of the canonical map in (1).

## 2. What a repeated factor forces

Take $n$ vector arguments $v_i$ in $V^*$ and polynomials of degree $c$ in each. For a new argument $u$ put
$$
 E_i=u\cdot\partial_{v_i},\qquad D_{S,q}=\prod_{i\in S} E_i^q,
       \qquad D_q=D_{[n],q}\quad(1\le q\le c).
$$
The product acts on polynomials initially independent of $u$. If $F$ is viewed as a multilinear functional on $n$ copies of $S^c V^*$, the output tests it on arguments divisible by $u^q$ in the selected positions. Indeed $E_i^q$ replaces $v_i^c$ by $(c!/(c-q)!)u^q v_i^{c-q}$, and powers span.

A highest vector uses an ordered alphabet $x,y_2,\ldots,y_h$. Its raising equations include invariance under adding multiples of $x$ to the other letters. For each monomial in such a vector sort the $n$ exponents of $x$ at the slots into increasing order $r_1\le\cdots\le r_n$, keeping repetitions.

**Lemma 2.** If $D_q F=0$ for a highest vector $F$, every monomial of $F$ satisfies
$$
                              r_j\le qj-1\qquad(1\le j\le n).         \tag{2}
$$
For $j\ge2$ the sharper bound is $r_j+r_1\le qj-1$. In particular for $q=2$ on a monomial with all $r_i>0$,
$$
             r_1=1,\qquad r_j\le 2(j-1)\quad(2\le j\le n).            \tag{3}
$$

**Partial extraction.** If $|S|=k$ and $qk\le c$, then $D_{S,q}$ is injective. At the $j$th donor the starting degrees of the donor and receiver differ by $c-q(j-1)\ge q$. On each finite $\mathfrak{sl}_2$ string for that pair, at least $q$ steps of transfer remain. More explicitly the difference of degrees is the number of steps available toward the receiver minus the number available in reverse. This is the power form of the transfer in [OpenAI's stabilization argument](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex). Untouched slots may be treated as coefficients.

Let $e=(1,0,\ldots,0)$ and $G=D_{S,q}F$. Every monomial of $G(e;v)$ has some position outside $S$ with $x$ exponent at most $q-1$, provided $k<n$. Otherwise applying $\prod_{j\notin S}\partial_{x(v_j)}^q$ would give a nonzero monomial of $(D_q F)(e;v)$. Distinct surviving monomials stay distinct under this fixed derivative.

Write $v_i=(x_i,z_i)$ and $u=(u_1,u')$. Equivariance preserves the highest vector equations, hence
$$
 G(u;v)=u_1^{qk}\,
   G\left(e;(x_i,z_i-x_i u'/u_1)_{1\le i\le n}\right).              \tag{4}
$$
This identity holds first at $u_1\ne0$. A term of degree $j$ in $u'$ increases the total of the $x_i$ exponents by $j$, with every individual increase nonnegative. Only $j\le qk$ matters by polynomiality.

Consequently every monomial of $G$ still has some outside exponent at most $q-1+qk$. An outside coefficient of $F$ that is nonzero stays nonzero under $D_{S,q}$ by partial injectivity. Take $S$ to index the $k$ smallest exponents of the monomial under study. This proves (2) at $j=k+1$. If $qk>c$ the bound is automatic. The case $k=0$ is evaluation of $D_q$ at $e$.

**Saving the smallest exponent.** Put $t=r_1$. Suppose $1\le k<n$ and $qk\le c$. Take the coefficient $H$ in $F$ of the specified outside monomial. It contains a monomial with at least $t$ copies of $x$ in each selected slot. In the case $q=2,t=1$,
$$
 \partial_{u_1}D_{S,2}H
   =2\left(\prod_{j\in S}E_j\right)
        \left(\sum_{i\in S}\partial_{x_i}\prod_{j\in S\setminus\{i\}}E_j\right)H .
                                                                        \tag{5}
$$
The inner expression at $e$ is $k\prod_{j\in S}\partial_{x_j}H\ne0$. The outer transfers start with receiver degree $k-1$ and donor degrees $c-1$. The largest receiver degree before a step is $2k-2<c-1$. Thus the outer product is injective. A monomial using $u_1$ in (4) has $j\le2k-1$, so some outside exponent is at most $2k$.

In general $t\le q-1$ by (2). Differentiate $D_{S,q}H$ in $u_1$ to order $t$ and divide by $t!$. By the product rule the result is
$$
 \left(\prod_{i\in S} E_i^{q-t}\right)
  \sum_{\substack{\beta_i\ge0\\\sum_{i\in S}\beta_i=t}}
          \prod_{i\in S}\left(\binom q{\beta_i}
                    E_i^{t-\beta_i}\partial_{x_i}^{\beta_i}\right)H .
$$
The sum at $e$ is $\binom{qk}t\prod_{i\in S}\partial_{x_i}^t H\ne0$. The receiver now starts at $t(k-1)$ and the donor degrees are $c-t\ge t(k-1)+k(q-t)$. The outer powers are injective. Hence some surviving term of this outside coefficient in (4) uses $u_1$ to degree at least $t$. It follows that $r_{k+1}\le q-1+qk-t$. When $qk>c$ this last inequality follows from $t\le q-1$.

**Passing to rows.** If $F$ has type $\rho$ and a monomial has transverse degrees $c-r_i$, then
$$
                \sum_{j=2}^{k+1}\rho_j\ge\sum_{i=1}^k(c-r_i).         \tag{6}
$$
Indeed $F$ is highest for the transverse alphabet with weight $(\rho_2,\rho_3,\ldots)$. Projection to a fixed pattern of $x$ exponents commutes with that group. A nonzero projection lies in a tensor product of symmetric powers of the indicated transverse degrees. Apply Pieri first to the $k$ largest degrees. They produce at most $k$ rows, and the subsequent additions can only increase their sum. Zeros may be appended to partitions.

In particular a nonzero kernel of $D_q$ on a type forces every sum on the left of (6) to be at least $k(c+1)-qk(k+1)/2$. In fact, putting $m=\min(q-1,\lfloor c/n\rfloor)$, we can add $(k-1)m$ to this lower bound. When $m>0$, $D_m$ is injective, so its value on $F$ is nonzero and remains so at $e$ by (4). There is a monomial with $r_1\ge m$. Apply the sharper estimate to its remaining $k-1$ exponents. For $q=2$ and $c\ge n$ this gives $k(c+1-k)-1$.

## 3. Two maps with a common obstruction

We now take $n=c=a$ and $d=a-1$. Put
$$
 X=\bigwedge^a S^a V,\qquad E=S^a V\otimes\bigwedge^a S^d V,\qquad
 J=V\otimes\bigwedge^{a+1}S^d V .
$$
We use alternating polynomials, with argument $u$ first in $E$. Define $j:J\to E$ by $jT=\langle u,T(u,v_1,\ldots,v_a)\rangle$ and let $\pi:E\to E/jJ$ be the quotient. Let $s_i$ interchange $u$ and $v_i$. Define
$$
 H_i=\prod_{j\ne i}E_j,\qquad D=D_1,\qquad
 B F=D F+\sum_{i=1}^a s_i H_i F .                                   \tag{7}
$$
Here $D F,B F\in E$ for $F\in X$. The slot swap restores the degrees, and donor permutations permute the added terms with the alternating sign.

**Proposition 3.** For $\mathrm i^2=-1$, the kernel of $\pi(D+\mathrm i B)$ consists of the $F$ satisfying
$$
                   DF\in jJ,\qquad BF=0.                             \tag{8}
$$
Every such $F$ satisfies
$$
                              D_2 F=0.                               \tag{9}
$$

**The two equations.** Use the Fischer product with squared monomial norms given by exponent factorials. Pairing with $jT$ first differentiates in $u$ and then pairs with an alternating tensor. But
$$
             \partial_u BF=\sum_{i=1}^a (1+s_i)\partial_{v_i} H_i F
$$
by the product rule, where the derivatives are gradients. Its full alternation is zero. Hence $BF$ is orthogonal to $jJ$. Also $\langle DF,BF\rangle$ is real. Indeed $DF=E_i H_i F$ and $E_i^*s_i=s_iE_i$ is self-adjoint. Pairing $DF+\mathrm i BF\in jJ$ with $BF$ and taking imaginary parts gives $BF=0$. The converse in (8) is immediate.

**The repeated factor.** From $DF\in jJ$ we get $DF(u;u,v_2,\ldots,v_a)=0$, since two arguments of $T$ agree. In the multilinear model, by polarization of the other slots,
$$
            F(u^a,uQ_2,\ldots,uQ_a)=0
                \qquad(Q_i\in S^{a-1}V^*).                           \tag{10}
$$
We can put $u^a$ in any position by alternation.

For fixed $u$ regard the low slots of $BF$ as multilinear arguments in $S^d V^*$. Insert $u R_j$ in every low slot, with $R_j\in S^{a-2} V^*$. Every swapped term in (7) vanishes. To see the degrees explicitly, before polarization it has the value
$$
 a^{a-1} F(v_i v_1^d,\ldots,v_i v_{i-1}^d,u^a,
                      v_i v_{i+1}^d,\ldots,v_i v_a^d).
$$
For $j\ne i$ replace $v_j^d$ by $uR_j$, keeping $v_i$ free. Equation (10) kills the expression identically in $v_i$, so its polarization in that slot also vanishes. As $BF=0$, the unswapped term gives
$$
                         F(u^2R_1,\ldots,u^2R_a)=0 .
$$
This is (9). One can check the factorization directly in the polynomial ring. Put $C_i=(DF)|_{v_i=u}$. Commuting the derivatives at the other slots gives
$$
 a\left(\prod_j E_j\right) s_i H_i F
       =E_i\left(\prod_{j\ne i}v_i\cdot\partial_{v_j}\right) C_i .
$$
Indeed $C_i=a\prod_{j\ne i} E_j(F|_{v_i=u})$, where the indicated derivatives only act on the other slots. The final $E_i$ differentiates the factors of $v_i$ inserted on the right. The two equations in (8) have distinct roles. The first kills the swapped terms on this subspace, and the second then kills the original term.

## 4. Returning to the ordinary multiplicities

Take $\dim V=a$. This detects every input type by Pieri, and the multiplicity spaces of these types have their stable dimensions. Let $D_0=\det(v_1,\ldots,v_a)$ for this section only. A highest vector in the input of type $\lambda$ is divisible by $D_0^{\lambda_a}$. Indeed the highest vectors on a square matrix are spanned by products of initial row minors of the prescribed column lengths, by matrix Cauchy decomposition. Equivalently multiplication by the determinant shifts both Cauchy labels by one column and gives the whole shifted summand.

**Last part one.** Write the input as $D_0 F$. Then $F\in X$ is alternating of type $\mu=\lambda-(1^a)$. We explain why the quotient in Section 3 injects, after a determinant twist, into the ordinary target.

Put $v_0=u$ and let $d_i=(-1)^i\det(v_0,\ldots,\widehat v_i,\ldots,v_a)$. For $G\in E$ define
$$
 G_i=(-1)^i G(v_i;v_0,\ldots,\widehat v_i,\ldots,v_a),\qquad
                       \mathcal L G=\sum_{i=0}^a d_iG_i .             \tag{11}
$$
Both lists transform by signed permutation, so the output is symmetric, of degree $a$ at each of its $a+1$ slots. Each term supplies the missing determinant character.

We have $\ker\mathcal L=jJ$. The inclusion follows from $\sum_i d_i v_i=0$. Conversely, on a generic frame the single relation $\sum_i d_i G_i=0$ gives a unique vector $T$ with $\langle v_i,T\rangle=G_i$ for all $i$. Solving after deleting any one column gives denominators dividing the corresponding minor. The minors have no common nonconstant divisor, since each variable column is absent from one of them. Thus $T$ is polynomial. Rescaling any one slot and using uniqueness shows that $T$ has degree $d$ there. Permuting slots gives the sign by the same uniqueness. Hence $T\in J$.

In fact (11) reaches every target type of length $a$. On highest vectors a product of initial minors of such a type contains a maximal minor. Expand in products of minors, take the required degrees and average over the slots. Each summand is then an average of one maximal minor times a polynomial in the remaining degrees. Moving the omitted slot to zero and alternating the others writes the average as (11), up to normalization. Also $j$ is injective here since vanishing at one slot gives zero pairing at all slots by alternation. Thus $t_\lambda=[E]_\mu-[J]_\mu$. This dimension formula can be read in $a-1$ letters by stability since $\mu_a=0$.

Our candidate map on the input is $D_0 F\mapsto\mathcal L(D+\mathrm i B)F$. Suppose a nonzero highest vector is lost. By Proposition 3 its residual $F$ satisfies (9). Since $D$ is injective, $(DF)(e;v)$ is nonzero by (4). Take any of its monomials and the unique monomial of $F$ that gave it. All first exponents $r_i$ in this input monomial are positive. In addition they are at most $a-1$. Indeed an exponent $a$ would leave the corresponding low slot a pure power of $x$ after differentiation. Setting that argument to $e$ gives zero by (10), so no such monomial occurs.

Now (3) gives $\sum_{i=1}^k r_i\le 1+k(k-1)$. Applying (6) to $\mu$ and adding back one box in each of the $k$ rows yields
$$
                         p_k\ge k(a+2-k)-1 .                           \tag{12}
$$
For the total, each remaining slot contributes at least one transverse letter. Thus
$$
 p\ge (a-1)+ka-1-k(k-1)+(a-k)=k(a-k)+2a-2 .
$$
Use $k=\lfloor a/2\rfloor$. This proves both alternatives of Theorem 1 in the one-column case.

**At least two full columns.** Write the input as $D_0^2 F$ with $F$ symmetric, of degree $c=a-1$ at each of the $a$ slots. Put $G=D_1 F$, now with these donor degrees. Use the symmetric output
$$
              \sum_{i=0}^a d_i^2 G(v_i;v_0,\ldots,\widehat v_i,\ldots,v_a).
                                                                         \tag{13}
$$
The degrees are $a$ throughout. Set $v_0=-\sum_{j=1}^a v_j$. All signed minors become $D_0$. After cancelling $D_0^2$ take the component of degree $a-1$ at every remaining slot. Only the term with $i=0$ contributes, since every other term already has degree $a$ in its distinguished remaining slot. For $i=0$ the component is $(-1)^a D_1^*D_1 F$ by Taylor expansion, with one letter sent to each slot. Consequently loss under (13) requires $D_1 F=0$.

Equations (2) and (6) with $q=1$ give
$$
             p_k\ge k(a+1)-k(k-1)/2,\qquad
             p\ge a(a-1)/2+2(a-1).                                  \tag{14}
$$
For the second inequality use all $a$ residual slots in (6), padding the residual partition by zeros, then restore two boxes in each row after the first. Both bounds imply the necessary inequalities above. The two constructions act on disjoint types, so the comparison holds on their sum. This finishes the proof of Theorem 1.

## 5. Repeated extraction at arbitrary gaps

Here is a separate consequence that requires no exterior powers. Return to $b\ge a\ge2$. Write $K_{a,b}$ for the kernel of evaluation of degree-$a$ polynomials on products of $b$ linear factors. Set $\kappa_{a,b}(\lambda)=[K_{a,b}]_\lambda$. Take $1\le q<b$. If for some $1\le k\le a$
$$
                   \sum_{j=2}^{k+1}\lambda_j
                          < k(b+1)-qk(k+1)/2 ,                       \tag{15}
$$
then
$$
        \kappa_{a,b}(\lambda)\le
               \sum_{\lambda/\nu\ \mathrm{horizontal\ of\ size}\ aq}
                            \kappa_{a,b-q}(\nu).                     \tag{16}
$$
The right side of (15) can be increased by $(k-1)\min(q-1,\lfloor b/a\rfloor)$. It then becomes $k(b+1-k)-1$ for $q=2$. In fact the transfer is injective on the entire input type under these tests, by Lemma 2 with $n=a,c=b$ and (6). In the model of polynomials $P$ on $S^b V^*$ its value up to a nonzero scalar is $P(u^q Q)$ with $Q\in S^{b-q}V^*$. If $P\in K_{a,b}$, each coefficient in $u$ vanishes on split $Q$. The new factor is $S^{aq}V$, so Pieri gives (16). This keeps only a single horizontal strip across the whole jump. It gives no general lower bound for the kernel of the reverse canonical map.

## 6. A family with growing multiplicities

Let $n\ge4$ and let $a\ge16n$ be even. Consider
$$
 \lambda=\left((8n+1)a-36n+1,\ a+4n+4,\ a+2,\
                            (a-8n+2)^{a-4},\ 1\right).               \tag{17}
$$
The sum of its parts is $a(a+1)$. The first two prefix tests of (1) are inconclusive. The third gives
$$
          p_3=3a-4n+8<3a-4,\qquad
                             n+1\le s_\lambda\le t_\lambda .         \tag{18}
$$
To prove the lower bound, use $a$ slots with first letters $x,y$. Start with the alternating determinant of the evaluations of the following $a$ quadratic monomials, using letters $x_1=x,x_2=y,\ldots,x_{a-1}$,
$$
             x^2,\quad x x_2,\ldots,x x_{a-1},\quad y^2 .
$$
It is nonzero by linear independence of the monomials, and every simple raise gives either zero or a repeated row. Its weight is $(a,3,1^{a-3},0)$. We multiply by three factors.

* Use one full determinant. Its sign makes the product symmetric.
* Take an initial $(a-1)$-row minor on the first $a-1$ slots to power $a-8n$. Take $4n$ disjoint triples of slots and use a squared initial three-row minor on each. Complete every slot to degree $a-2-4n$ in this factor by powers of $x$, then average the whole factor over the slots. The triples fit since $12n\le a$. The largest degree used before padding is at most $a-8n+2\le a-2-4n$. This is a nonzero symmetric highest vector by positivity on generic real tuples with positive first coordinates.
* Put $z_i=y(v_i)/x(v_i)$ and $P_j=\sum_{i<l}(z_i-z_l)^j$. Use the following $n+1$ symmetric factors,
$$
            \left(\prod_i x(v_i)^{4n}\right)
                          P_2^{\,2(n-r)} P_4^{\,r},\qquad 0\le r\le n .
$$
Each is polynomial, of slot degree $4n$, and has second weight $4n$. Translation invariance in $z$ gives the highest vector property. The ratio $P_4/P_2^2$ is nonconstant. On a tuple of $j$ ones and $a-j$ zeros it equals $1/(j(a-j))$, giving different answers for $j=1,2$. Thus the powers of this ratio are linearly independent over $\mathbb C$. Multiplication by the other common nonzero factors preserves independence in the polynomial ring.

The resulting slot degree is $a+1$. Adding the weights gives (17), proving (18). In this family
$$
                         p=a^2-8an+36n-1 .
$$
For instance take $a=16n^2$ and let $n$ grow. Then $p/a^2$ tends to one and both multiplicities grow without bound. This uses the row test even though the area test alone is insufficient.

## 7. What remains

For last part one the new test bounds the loss by a subspace of the kernel of $D_2$. Repeated extraction itself has a kernel in the relevant dimensions. For instance at $a=4$ in three letters its target is $\bigwedge^4 S^2 V$ tensored with $S^8 V$, so every type there has first part at least eight. The input $\bigwedge^4 S^4 V$ contains $(7,5,4)$ and $(7,6,3)$ once each, as checked in the [calculation](operators.txt). In the same calculation the weight $(6,5,5)$ has $43$ input vectors in a basis. The rank of $D_2$ there is $13$, while $B$ has rank $43$. Even $D^* B$ has only rank $41$, so compression to a square matrix can lose information.

For $\lambda=(108,24,15,1^9)$ at $(a,b)=(12,13)$, $p=48<58$. On $\mu=(107,23,14)$ the [character calculation](family.txt) gives multiplicities $1627,5988,206$ for $X,E,J$, respectively. Hence the ordinary multiplicities are $1627$ and $5782$. The calculation uses the quotient by all the relations, irrespective of the rank of the chosen map.

The full-height argument requires a determinant to remove. The [matching argument](Matchings.md) extends the row tests to growing gaps. Shorter partitions and the general comparison remain unresolved. See the [checks](README.md) and [internal review](REVIEW.md). Independent review and formal verification are pending.
