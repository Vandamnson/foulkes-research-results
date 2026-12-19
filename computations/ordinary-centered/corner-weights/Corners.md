# Which predecessors can carry a Foulkes multiplicity?

A research note on the ordinary comparison in characteristic zero. The main result is a pair of operator identities on the two multiplicity spaces. The source has a second identity involving the content of the strip. It allows one to discard more predecessors while keeping the extraction map injective. In particular, if the last part is at least $a-1$, **each removable corner separately detects the entire source**. Without a hypothesis on the last part, the predecessors using any particular removable corner span the entire target.

These assertions concern the two ends of the [Pieri construction](../pieri-cuts/Pieri.md). A bound comparing their dimensions is still needed. The arguments below impose no bound on the number of boxes below the first row.

## 1. Setup and result

Let $3\le a<b$, $N=ab$, and let $\lambda\vdash N$ have at most $a$ parts. Pad by zeros. Write $V_d=\operatorname{Sym}^d V$ for the letter space in degree $d$, and use

$$
 B_j=\operatorname{Sym}^a V_j,\qquad S_j=\operatorname{Sym}^j V_a,\qquad
 X=B_b[\lambda],\qquad Y=S_b[\lambda].
$$

Brackets denote Schur multiplicity. Work over $\mathbb C$ with the usual unitary structures. Take the letter space large enough, or omit labels of excessive length.

In the map

$$
 B_b \xrightarrow{\delta} B_{b-1}\otimes V_a
       \xrightarrow{F\otimes1} S_{b-1}\otimes V_a
       \xrightarrow{m} S_b,
$$

$\delta$ extracts one letter from each donor, $F$ is arbitrary equivariant and $m$ is multiplication. Use raw extraction $\prod_j(u\cdot\partial_{z_j})$ on donor variables $z_j$ and the new variable $u$. On the target use symmetric tensors with the induced norm, so $m^*$ separates one symmetric factor isometrically. For an ordinary horizontal removal $\lambda/\nu$ of size $a$, write

$$
 d_\nu:X\longrightarrow B_{b-1}[\nu],\qquad
 m_\nu:S_{b-1}[\nu]\longrightarrow Y
$$

for the two components in isometric Pieri coordinates. In measuring $d_\nu$ use the Fischer norms on the donor polynomials and on $u$, with squared monomial norms the products of exponent factorials. Rescaling the two sides of extraction changes none of the support statements.

Let $\mathcal D$ consist of the integer labels with

$$
 \lambda_j\ge\nu_j\ge\lambda_{j+1}\quad(j<a),\qquad
 \lambda_a\ge\nu_a,\qquad |\nu|=N-a.
$$

The ordinary set $\mathcal P$ has $\nu_a\ge0$. The other labels, denoted by $\mathcal N$, occur in a rational representation. They are essential in the source formulas. Put

$$
 \begin{aligned}
 x_i&=\lambda_i+a-i,& t_i&=\lambda_i-\nu_i,& y_i&=x_i-t_i,\\
 q_i&=\prod_{j\ne i}\frac{x_j-x_i+1}{x_j-x_i},&
 \beta_i&=\frac{x_i}{b}q_i,&
 w_i(\nu)&=t_i\prod_{j\ne i}\frac{y_j-x_i}{x_j-x_i}.
 \end{aligned}
$$

The $w_i$ are nonnegative and $w_i>0$ exactly when $t_i>0$, by $x_j\ge y_j>x_{j+1}$ for $j<a$. The sums of each of the three vectors $w,q,\beta$ are $a$. A removable corner is an $i$ with $\lambda_i>\lambda_{i+1}$, taking $\lambda_{a+1}=0$. These are exactly the rows with $\beta_i>0$. When $\lambda_a=0$, one also has $q_a>0$.

For an integer label define $c(\alpha)=\frac12\sum_j\alpha_j(\alpha_j+1-2j)$. Use the statistic

$$
 A_\nu=c(\lambda)-c(\nu)+\frac{a(3a-1)}2
      =\sum_i x_it_i+\sum_{i<j}t_it_j
      =\sum_i x_iw_i(\nu).                                            \tag{1}
$$

Indeed, with $P_\alpha(z)=\prod_i(z+\alpha_i+a-i)$, partial fractions give

$$
 \frac{P_\nu(z)}{P_\lambda(z)}=1-\sum_i\frac{w_i(\nu)}{z+x_i}.
$$

The first two coefficients at infinity give $\sum w_i=a$ and (1). Replacing $\nu$ by $\lambda+(1^a)$ gives residues $q_i$ and hence $\sum q_i=a$, $\sum x_iq_i=N$.

**Theorem.** There are positive semidefinite operators $R_\nu$ on $X$ summing to the identity over $\mathcal D$. For ordinary labels,

$$
 d_\nu^*d_\nu=f_\nu R_\nu,\qquad
 f_\nu=\prod_i x_i(x_i-1)\cdots(x_i-t_i+1).                         \tag{2}
$$

An empty product is one. Thus $f_\nu>0$ on $\mathcal P$. Let $T_\nu=m_\nu m_\nu^*$, summing to the identity on $Y$ over $\mathcal P$. Then for every $i$,

$$
 \begin{aligned}
 \sum_{\mathcal P} w_i T_\nu&=\beta_i I_Y,\\
 \sum_{\mathcal D} w_i R_\nu&=q_i I_X,\\
 \sum_{\mathcal D} w_i A_\nu R_\nu&=q_i\big((a-2)b+2x_i\big) I_X .
 \end{aligned}                                                       \tag{3}
$$

In particular the same right hand side $\beta_i$, on the respective spaces, occurs in the target identity and in

$$
 \sum_{\mathcal D} w_i\,\frac{A_\nu-(a-2)b}{2b}\,R_\nu=\beta_i I_X.    \tag{4}
$$

The multiplier in (4) may have either sign. Its use as a probability requires care.

## 2. Removing the first letter of a strip

Here is the local fact behind both sides of (3). In the symmetric removal of a horizontal strip of size $s$, the probability that the **first** box comes from row $i$ is $w_i/s$. In this paragraph only, use $\sum t_i=s$ in the definition of $w$. Probability means the squared norm of the orthogonal projection of the unit symmetric vector onto the indicated paths.

For a polynomial strip, restrict a Specht module first one letter at a time. On the multiplicity space for the fixed endpoint $\nu$, the group on the $s$ letters has a unique invariant line by Pieri. The paths are all orderings of the multiset of rows. Each deletion takes the current rightmost box of that row. Interlacing keeps all orders legal.

Consider two consecutive distinct rows $i,j$ at a current state with shifted parts $x$. The contents of the boxes being removed differ by $d=x_i-x_j$, with $|d|\ge2$. In the orthogonal branching basis the adjacent transposition has diagonal entries $1/d,-1/d$ on the two orders $ij,ji$. Indeed the sums of transpositions coupling a letter to all earlier ones act by the contents, by subtraction of the central content sums. Conjugating the earlier sum by the adjacent transposition yields the later sum minus that transposition. The diagonal entries follow, and the square of the transposition is one. The invariant line therefore has squared coordinate ratio $(d+1)/(d-1)$ for the two orders. One may compute the central content sum using the quadratic Casimir as in [the rank note, Section 4](../pieri-cuts/Pieri.md).

Now sample a row with probability $w_i/s$, decrease $x_i$ by one, keep the endpoint fixed and repeat. Partial fractions normalize this rule at every step. After choosing $i$ the weight $w_j$ for $j\ne i$ is multiplied by $d/(d-1)$. In the opposite order the corresponding factor is $d/(d+1)$. The probabilities thus have precisely the required adjacent ratios. The path graph is connected, so this gives the squared coordinates of the invariant vector. In particular it gives the stated first-letter probability.

The calculation applies also to $\mathbf S_\lambda U\otimes\operatorname{Sym}^s U^*$ for $U=\mathbb C^a$, with a possibly negative last part in $\nu$. Twist the two endpoint labels by the same sufficiently high determinant power. Moving the dual tensor factors to the other side identifies the multiplicity space with the one for adding the strip. This identification preserves Hilbert–Schmidt products by reindexing tensor entries. Normalizing intertwiners by their domain dimensions introduces only a common scalar. It also respects the first removal, since projection on the first intermediate type corresponds to factoring through that type after moving the first dual factor. Schur–Weyl duality now gives exactly the polynomial path calculation. The determinant shift preserves every content difference and every $w_i$.

## 3. The target

Use $Y$ as the invariant space in the Specht module $[\lambda]$ under permutations within $b$ groups of $a$ letters and permutations of the groups. Separating the last group and projecting to type $\nu$ on the other $N-a$ letters gives the squared projection operator $T_\nu$. The projection for removing one specified letter through row $i$ commutes with the type on those $N-a$ letters. By Section 2 its compression to $Y$ is $\sum_{\mathcal P}w_iT_\nu/a$.

On the other hand all $N$ choices of the specified letter have equal compressions by transitivity. Their average commutes with the symmetric group on all letters, so it is scalar on $[\lambda]$. Taking the trace gives the dimension ratio

$$
 \frac{\dim[\lambda-e_i]}{\dim[\lambda]}=\frac{x_iq_i}{N}
$$

by the hook formula, with zero at a noncorner. This proves the first line of (3). The argument uses equality of compressed operators, so it applies to every vector in $Y$. The [balanced restriction calculation](../balanced-compression/Polynomial.md) gives a related trace identity.

## 4. The source and its scale

By Cauchy decomposition, $X$ is the part of $L=\mathbf S_\lambda U$ at weight $(b^a)$ fixed by permutations of the coordinates of $U$. Let $h$ be the unit symmetric tensor on the $a$ distinct dual basis vectors, the sum over their orders divided by $\sqrt{a!}$. Project $v\otimes h$ orthogonally onto type $\nu$ in $L\otimes\operatorname{Sym}^a U^*$. Denote the resulting map by $D_\nu$ and put $R_\nu=D_\nu^*D_\nu$. Rational Pieri gives exactly $\mathcal D$, with multiplicity one. The output has weight $((b-1)^a)$ and is fixed by coordinate permutations.

We justify (2), including its normalization. Use $\operatorname{Sym}^N(U\otimes V)$ with the Fischer norm. Split off $a$ factors by the adjoint of multiplication. In tensor norms this is the isometric splitting times $\sqrt{\binom Na}$, since the degree $n$ Fischer norm squared is $n!$ times the symmetric tensor norm squared under the usual symmetrization of monomials. In the Cauchy summand of type $\lambda$ the Specht factors are paired by the identity tensor divided by $\sqrt{\dim[\lambda]}$. Restrict to the two groups of sizes $N-a,a$. The part of this tensor of type $[\nu]\otimes[a]$ has squared norm $\dim[\nu]/\dim[\lambda]$, since the identity restricts to the identity on that subspace and Pieri multiplicity is one. The other factors are isometric Pieri inclusions on $U$ and $V$.

On the separated factors the map sending $\prod_j(u_j\otimes v_j)$ to $(\prod_j u_j)\otimes(\prod_j v_j)$ is projection to the one-row summand times $\sqrt{a!}$ in Fischer norms, as checked on a repeated unit vector. Taking its squarefree donor coefficient now gives exactly raw extraction, since each chosen donor contributes one derivative. On $U$ this contracts the isometric inclusion $L\to\mathbf S_\nu U\otimes\operatorname{Sym}^a U$ against $h$. Moving the last factor to the domain gives an intertwiner whose squared Hilbert–Schmidt norm is $\dim L$. By multiplicity one its squared scale relative to orthogonal projection is $\dim L/\dim\mathbf S_\nu U$.

Consequently the squared scale is

$$
 \binom Na\,a!\,\frac{\dim[\nu]}{\dim[\lambda]}\,
               \frac{\dim\mathbf S_\lambda U}{\dim\mathbf S_\nu U}
       =\prod_i\frac{x_i!}{y_i!}.
$$

The equality uses the hook and Weyl dimension formulas. This proves (2). The scale only concerns ordinary $\nu$, since extraction in a polynomial ring cannot produce a negative part.

## 5. The mixed moment

On $L\otimes U^*$ put $H=\sum_{p,q}E_{pq}\otimes e_{pq}$, using the infinitesimal matrix units on $L$ and ordinary matrix units in the dual basis on the second factor. The dual Lie action of $E_{qp}$ is $-e_{pq}$. Thus $H$ is the negative cross term in the quadratic Casimir, with the factor of two removed. On the type $\lambda-e_i$ it acts by $x_i$. Indeed the Casimir $\sum E_{pq}E_{qp}$ in rank $a$ has eigenvalue $2c(\alpha)+a|\alpha|$ on any dominant integer weight $\alpha$, by commuting the raising operators to the right on a highest vector. Taking the difference for $\lambda,(0,\ldots,0,-1),\lambda-e_i$ gives the claimed value.

Let $P_i$ project to that type, or be zero if absent. Its partial trace on the dual factor is $q_i I_L$ by equivariance and the Weyl dimension ratio $\dim\mathbf S_{\lambda-e_i}U/\dim L$. This includes $i=a$ when $\lambda_a=0$. The one-factor reduced density of $h$ is $I/a$. Thus compression of $aP_i$ on the first auxiliary factor against $h$ gives $q_i I_L$. By Section 2 the same compression, restricted to $X$, equals $\sum_{\mathcal D}w_iR_\nu$. This proves the second line of (3).

For the third line, let $H_s$ act between $L$ and the $s$-th auxiliary factor. The sum $\mathcal H=\sum_{s=1}^a H_s$ preserves symmetric tensors and has eigenvalue $A_\nu$ there by the same Casimir calculation, since $c(0,\ldots,0,-a)=a(3a-1)/2$. Compress $aP_i\mathcal H$ against $h$, with $P_i$ still on the first factor. Compressing to the symmetric factors first gives $\sum w_i A_\nu R_\nu$ on $X$, since $\mathcal H$ acts on the right and preserves that subspace of symmetric factors.

Compute it again in the dual basis. The term with $H_1$ gives $x_iq_i I$. All other terms are equal. On two distinct factors the reduced density of $h$ is

$$
 \frac{1}{a(a-1)}\sum_{p\ne q}
      \big(|pq\rangle\langle pq|+|pq\rangle\langle qp|\big).
$$

Indeed the two indices must be distinct and the other $a-2$ indices must match in the same order. Writing $(P_i)_{pq}$ for entries on $L$, the contribution from the $a-1$ other terms, with the factor $a$ included, is

$$
 \sum_{p\ne q}(P_i)_{pp}E_{qq}
          +\sum_{p\ne q}(P_i)_{pq}E_{qp}.
$$

On the balanced weight the first sum is $(a-1)bq_i I$. The second is the partial trace of $P_iH=x_iP_i$ minus the diagonal contribution $bq_i I$. Adding the $H_1$ term proves (3). In fact both source identities hold on the entire balanced weight of $L$. Permutation invariance enters only to place the ordinary images in $B_{b-1}[\nu]$.

## 6. Smaller families that detect every vector

For each corner let

$$
 \mu_i=(a-2)b+2x_i,\qquad
 \mathcal H_i=\{\nu\in\mathcal P:t_i>0,\ A_\nu\ge\mu_i\}.
$$

**Detection criterion.** Suppose every $\nu\in\mathcal N$ with $t_i>0$ satisfies $A_\nu<\mu_i$. Then the joint projection $(d_\nu)_{\nu\in\mathcal H_i}$ is injective. On the target, for every removable corner with no extra hypothesis,

$$
                 \sum_{\nu\in\mathcal P:\ t_i>0}\operatorname{im}m_\nu=Y.
$$

Indeed for a unit vector $v\in X$, the numbers $w_i\langle R_\nu v,v\rangle/q_i$ form a probability distribution with mean $\mu_i$ for $A_\nu$. Some mass must occur at or above the mean. The hypothesis puts this mass on ordinary labels, and (2) gives injectivity. On the target the first line of (3) precludes a nonzero vector orthogonal to all the indicated images.

The source criterion applies in the following ranges, writing $r=\lambda_a$.

* If $r\ge a-1$, it applies to every corner.
* If $r=a-2$, it applies to every corner above row $a$.
* If $r=a-3$, it applies to the topmost removable corner.

To see this, for $\nu\in\mathcal N$ put $m=a-t_a$. Then $m\le a-r-1$. The terms of (1) involving row $a$ total $(a-m)(r+m)\le(a-m)(a-1)$. For $r=a-1$ only $m=0$ occurs. The only relevant corner is then $a$, and $\mu_a-a r=(a-2)(b-r)>0$. For $r\ge a$ there are no extra labels.

For $r=a-2$ and $i<a$ with $t_i>0$ we must have $m=1$, giving $A_\nu\le x_i+(a-1)^2$. This is strictly below $\mu_i$, since $(a-2)b+x_i>(a-1)^2$ for $a\ge3$, $b\ge a+1$ and $x_i>0$.

Finally let $r=a-3$ and take the topmost corner $i$. It is above row $a$ because the mean part is $b$. No removal is possible above $i$. In the contribution of rows $j<a$ to (1) the coefficient of $t_j$ after collecting earlier cross terms is $x_j+\sum_{k<j}t_k\le x_i$ for $j\ge i$, by interlacing. Hence for $m\le2$,

$$
       A_\nu\le m x_i+(a-m)(a-1)\le 2x_i+(a-2)(a-1)<\mu_i .
$$

Here $x_i\ge b$.

**Use in the rank problem.** For $J\subseteq\mathcal P$ let $X_J$ be the simultaneous kernel of $d_\nu$ outside $J$ and let $Y_J$ be the sum of $\operatorname{im}m_\nu$ inside $J$. Whenever detection holds at $i$,

$$
                    \dim X_J\le\sum_{\nu\in J\cap\mathcal H_i}
                                                \dim B_{b-1}[\nu].      \tag{5}
$$

For the canonical maps $C_j:B_j\to S_j$ one may replace the left side by $\dim(X_J\cap\ker C_b[\lambda])$ and the summands by $\dim\ker C_{b-1}[\nu]$, because extraction carries the kernel into the preceding kernel tensored with $V_a$ by [regrouping the last column](../pieri-cuts/Pieri.md). In particular if all those preceding kernels vanish for just one detecting family, the current canonical kernel on that cut vanishes too.

The single cost condition of [Section 4 of the rank note](../pieri-cuts/Pieri.md) is $A_\nu\ge ab$ in this notation. At the topmost removable corner one has $x_i>b$ unless all parts are equal. Where the new criterion applies, it then raises the cutoff by $2(x_i-b)$ and also requires removal in that row.

## 7. Which cuts can still matter?

For a finite family $E$ of labels write $W(E)$ for the convex hull of their vectors $w(\nu)$, with $W(\varnothing)=\varnothing$. Define

$$
 L(E)=\operatorname{conv}\{(w(\nu),A_\nu w(\nu)):\nu\in E\},
 \qquad p=(q,(\mu_i q_i)_i).
$$

Equations (2)–(3) imply

$$
 X_J\ne0\ \Longrightarrow\ p\in L(J\cup\mathcal N),\qquad
 Y_J\ne Y\ \Longrightarrow\ \beta\in W(\mathcal P\setminus J).         \tag{6}
$$

For the first implication take a unit vector of $X_J$ and use its squared projections. For the second take a unit vector perpendicular to $Y_J$. One may remove labels on which the relevant projection vanishes identically. Neither implication asserts sufficiency.

There is a common point in the two tests in a range near the rectangle. If $r\ge a$ and $ar\ge(a-2)b$, then $\mathcal N$ is empty and (1) gives $A_\nu\ge ar$. In (4) the modified operators are positive semidefinite and sum to the identity, the latter by summing over $i$. Thus $X_J\ne0$ also implies $\beta\in W(J)$. In this range every cut whose two hulls are disjoint has

$$
               \dim X_J-\dim Y_J\le\max(0,\dim X-\dim Y).
$$

For such a cut either $X_J=0$ or $Y_J=Y$. This excludes a stricter obstruction from that cut, without assuming the conjecture.

A related reduction works for **all** $\lambda$. Put $J^c=\mathcal P\setminus J$, $K=\ker C_b[\lambda]$, and let $P=m^*(\operatorname{im} C_b[\lambda])$ inside $E=\bigoplus_{\nu\in\mathcal P} S_{b-1}[\nu]$. Write $E_J$ for its ambient coordinate sum on $J$, $P_J^0=P\cap E_J$, and $I_J$ for the sum of $(\operatorname{im} C_{b-1}[\nu])^\perp$ over $\nu\in J$. Then

$$
 \dim X_J-\dim Y_J\le
       \dim(K\cap X_J)-\dim m(I_J)
           -\big(\dim P-\dim P_J^0-\dim P_{J^c}^0\big).               \tag{7}
$$

Indeed $m^* C_b$ equals $(C_{b-1}\otimes1)\delta$ up to a nonzero common scalar, so the image from $X_J$ is in $P_J^0$. This gives the upper bound on $\dim X_J$. Also $m(I_J)$ is perpendicular to $\operatorname{im} C_b[\lambda]$ by the same relation. The projection of $Y_J=m(E_J)$ onto that canonical image has rank $\dim P-\dim P_{J^c}^0$ by taking the adjoint. Adding these two contributions to the lower bound for $\dim Y_J$ proves (7).

The parenthesis in (7) is nonnegative and equals $\dim P-\dim P_{J^c}^0$ if $\beta\notin W(J)$, since then $P_J^0=0$ by (3). It follows in that situation that $X_J\subseteq K$. The parenthesis is the rank of the off-diagonal block of the orthogonal projection onto $P$ between $E_J$ and $E_{J^c}$. To check this let $B:P\to E_J$ be coordinate restriction and $D:P\to E_{J^c}$ the other restriction. The block $DB^*$ has rank $\dim P-\dim\ker B-\dim\ker D$, since $\ker D$ is contained in $(\ker B)^\perp$.

The target identities use the whole multiplication adjoint. Restricting the old factors to the preceding cokernel can change these identities. Formula (7) leaves this distinction explicit. The [trace test](Trace.md) instead projects after multiplying and so retains the target identities on the full current cokernel. For the full cut the parenthesis vanishes. Even perfect control of the strictly smaller cuts therefore leaves the global multiplicity comparison to prove.
