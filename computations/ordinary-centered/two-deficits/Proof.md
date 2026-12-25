# Two missing rows and additional deficits at odd width

Research draft of 25 December 2026, developed with OpenAI Codex. Work over the complex numbers. This is a proposed argument for ordinary Foulkes multiplicities. Independent mathematical review and formal verification are pending.

## 1. Statement

Take $a\ge2$, $b=a+g$ odd, $g\ge1$. Write $\lambda\vdash ab$ with at most $a$ rows, padded with zeros to length $a$. Define
$$
 \begin{aligned}
  u&=\lambda_{a-1},\qquad v=\lambda_a,\qquad \Delta=u+v,\\
  L&=\#\{i:\lambda_i>b\},\qquad E=\sum_{i\le a-2}(b-\lambda_i)_+ .
 \end{aligned}
$$
The last two rows may be empty, including at gap one. We count the number of rows longer than $b$ and the total number of boxes missing from width $b$ in the remaining rows through row $a-2$.

**Theorem 1.** For $\Delta\le2b$ put
$$
 d=g+2,\qquad C=\begin{cases}4&d=3,\\d(d-1)&d\ge4,\end{cases}
 \qquad H=\begin{cases}
        6L+3(g+1)-(\Delta-1)_+&E=0,\\
        7L+3(g+1)+3E-\Delta&E>0 .
          \end{cases}
$$
Suppose $u\le b$. If $H<0$ the source multiplicity vanishes. For $H\ge0$ the proposed result is
$$
 \boxed{\begin{gathered}
 b\ge (9d-6)(H+E)+3CE+3+3(d-1)(2C-1)\\
 \Longrightarrow\qquad
 S=[s_\lambda]h_a[h_b]\ \le\ T=[s_\lambda]h_b[h_a].
 \end{gathered}}                                                   \tag{1}
$$
Here $s_\lambda$ denotes a Schur function and $h_i$ a complete symmetric function.

**At gap one**, for even $a$ with $b=a+1$ the following sufficient condition holds with no other shape hypothesis besides length at most $a$:
$$
                    b\ge147L+96E+171 .                             \tag{2}
$$
Indeed if $u>b$ then $L\ge a-1$, contradicting (2). At $E=0$ we can use $b\ge126L+171$, including when $\lambda$ has exactly $a-2$ nonzero parts and both missing rows have been moved entirely above the rectangle. With specified last rows the bound at $E=0$ improves to $126L+171-21(\Delta-1)_+$ under $u\le b$.

More generally at any fixed positive gap with $b$ odd, $L+E=o(a)$ suffices for all sufficiently large $a$. Section 8 gives examples with positive source and two empty rows. The unrestricted comparison remains open.

**How the proof works.** The [binary quadratic projection](../cubic-projection/Proof.md#1-result) used a letter of an auxiliary tensor to distinguish two empty sites at gap one. That tensor is trivial when $u=v=0$. In its place we take one letter from an occupied site and record where it came from. Before projecting, a substitution recovers $4+E$ times the input in that case. We show that the projection retains enough information for the same recovery. This uses a restriction to matrices in which a large set of sites carries independent binary quadratics. The [projection argument](Projection.md) also allows a further alphabet of degree $E$. Its last two sections concern only $E>0$.

## 2. Matrix model and the choice of representatives

Assume $u\le b$. Write $\alpha$ for the positive excesses over $b$ and $\beta$ for the positive deficits from $b$ through row $a-2$, both decreasing. Thus $\ell(\alpha)=L$, $\ell(\beta)=s\le E$, $|\beta|=E$ and
$$
                   |\alpha|=2b+E-\Delta .
$$
Use $B=\langle x,y\rangle$, $D=B\oplus\langle z_1,\ldots,z_g\rangle$, and a space $W$ with $s$ letters. For $V=B,D$ let $A(V)=\mathbb S_{(u,v)}V$. Use matrices $Y,X$ in $m$ columns, called sites, with rows indexed by the letters of $V\oplus W$ and by $L$ further letters respectively. Take the quotient by the entries of
$$
                          YX^{\mathsf T}=0.                         \tag{3}
$$
In both spaces take the alternating character of the sites and highest type $\alpha$ in $X$. Tensor with $A(V)$, imposing the following conditions.

* Take degree $b\dim V$ in $V$, including $A(V)$, and $\mathrm{SL}(V)$ invariants.
* In the matrix factor require degree $E$ and highest type $\beta$ in $W$, and annihilation by every operation replacing a $W$ letter by a $V$ letter. These last operations do not act on $A(V)$.

The choices $(m,V,\deg Y_i-\deg X_i)$ are $(a,B,0)$ for $S$ and $(b,D,g)$ for $T$ at every site $i$. To verify the dimensions use [mixed Cauchy](../mixed-center/Mixed.md#1-rational-cauchy-identity) with the site factor twisted by $-b$ and dualized. This gives the two lists of positive labels
$$
             (b-v,b-u,\beta),\qquad (b^g,b-v,b-u,\beta)
$$
and the common negative list $\alpha$. The sign on both lines is from odd $b$. The kernel of the replacements from $W$ to $V$ in each irreducible on $V\oplus W$ is its top Levi constituent. Indeed its highest vectors for the two separate groups are highest for the full group, so there is just the one constituent with the first $\dim V$ rows and the remaining rows. Pairing with $A(V)$ to get $\det^b$ gives the stated conditions. The two row counts in the matrices sum to at most the number of sites. Here $A(V)$ is used only for pairing and is external to the equations.

We use projection onto these conditions in finite degrees. The projection onto the joint kernel of the replacements can be taken orthogonally in unitary tensor models, followed by the separate group projections. It commutes with equivariant maps on the matrix factor. For example the orthogonal complement of that kernel is the sum of the images of the opposite replacements. Both spaces are preserved by intertwiners. This observation also applies to substitution on the columns and passage to (3). Throughout one may take representatives of the stated types by complete reducibility.

**Vanishing and size.** In an alternating source representative at most one site has $X$ degree zero. At most $2L$ distinct degree-one sites can use just the binary letters. At most $E$ additional ones can use $W$. Hence
$$
                 2b+E-\Delta\ge2(a-1)-2L-E,\qquad
                 \Delta\le2(g+1)+2L+2E .                          \tag{4}
$$
This proves the vanishing assertion. With positive source we have $H\ge4L+g+1+E$. In particular under (1) we may use $a\ge5L+3E+4$. We can suppose $L\ge1$, since for $L=0$ the alternating source needs $a\le1$.

For $m\ge L+s+2$ one may test the binary quotient on (3) at $X$ of rank $L$. The entries are a regular sequence and their ideal is radical by the relatively prime squarefree initial monomials in [the quotient argument](../harmonic-products/Algebra.md#1-harmonic-realization). The full-rank stratum is a vector bundle over the open set of such $X$. Any $X$ with $YX^{\mathsf T}=0$ can be approximated in the annihilator of the rows of $Y$ by matrices of full rank. This proves density, also with any fixed $L$ columns of $X$ invertible on a dense open set.

## 3. Separating the empty sites and the singletons

Call the sites of $X$ degrees zero and one empty sites and singletons. The next observation allows a leading coefficient in those degrees to be taken on the quotient.

**Lemma 2.** On $m\ge3L+s+E+2$ binary sites let $I$ be the ideal (3) in the polynomial ring $R$ in $X,Y$, and let
$$
                  M=\prod_{i=1}^m (X_{1i},\ldots,X_{Li})^2 .
$$
In $W$ degrees through $E$, $M\cap I=IM$.

**Proof.** Write $J_i$ for the individual squared ideals. Use the exact complex
$$
 0\longrightarrow R/M\longrightarrow C_1\longrightarrow C_2
                 \longrightarrow\cdots,\qquad
 C_j=\bigoplus_{|J|=j}R\Big/\sum_{i\in J}J_i .
$$
The arrows are alternating sums of quotient maps. On each monomial one gets the augmented cochain complex of the simplex on the indices of degree less than two, or a zero complex.

Use Koszul homology for the entries of (3), with each exterior symbol carrying its relation's degree. In $W$ degrees through $E$ the complex stops at $2L+E$, since at most $2L$ symbols use binary rows. For $j\le2L+E$ each summand of $C_j$ has zero positive homology. Indeed filter by total $X$ degree on the $j$ truncated sites, using the decreasing filtration by degree at least a given value. The filtration is finite. On the associated graded complex the relations sum just over the other $m-j\ge L+s+2$ sites, where they form a regular sequence. Exactness there, tensored with the truncated factors, gives the assertion.

The short exact sequences from the displayed complex now give $H_1(R/M)=0$ in the indicated degrees. More explicitly, if $K_1=R/M$ and $0\to K_j\to C_j\to K_{j+1}\to0$, then $H_j(K_j)\simeq H_{j+1}(K_{j+1})$ through $j=2L+E$. The last group is zero by degree. Thus $H_0(M)\to H_0(R)$ is injective, as required. $\square$

Order the pairs $(p,r)$, the numbers of empty sites and singletons, lexicographically. Filter the source by **images in the quotient** of representatives supported at pairs no larger than $(p,r)$. Here $0\le p\le1$ and $0\le r\le2L+E$. Choose linear sections of the successive quotients in representatives of the stated types.

For a nonzero class at one successive quotient, prescribe the $p$ empty sites and $r$ singletons at fixed positions. The coefficient of these degrees, with every other $X$ degree at least two, is nonzero modulo (3) on the other $m=a-p-r$ sites. To prove this, suppose it vanishes. It belongs to $M$ there, and $m\ge3L+s+E+2$ by (4) and (1). Apply Lemma 2 with singleton variables as coefficients. Express this part as a sum of the relations on those $m$ sites times members of $M$. We can keep the site differences, since each relation has difference zero in every column. Replace these partial relations by the full ones. Terms added at empty sites decrease $p$, and those added at singletons keep $p$ and decrease $r$. Alternating the expression recovers the entire top part up to a nonzero multiple, because its coefficient already alternates within each of the three groups. Subtract and project back to the required types, which preserves the filtration. This contradicts a nonzero successive class.

## 4. A restriction leaving independent quadratic factors

Fix this coefficient and put $n=a-p$. On the $m=n-r$ sites of degree at least two the sum of the degrees above two is
$$
                    t=2(g+p)+E-\Delta+r\ge0.                      \tag{5}
$$
We claim that one can choose a subset $J$ of these $m$ sites and require degree **exactly two** on the $k=m-|J|$ sites outside $J$ in this group. The resulting coefficient is still nonzero on the equations
$$
                          \sum_{i\in J}Y_i X_i^{\mathsf T}=0        \tag{6}
$$
with $X_J$ of rank $L$, leaving all $Y$ columns outside $J$ independent. We can arrange
$$
                  |J|\le3L+t,\qquad |J|\le2L+\max(t,1)\ \text{if }E=0 .   \tag{7}
$$
We use column vectors in (6).

**First bound.** Select $L$ pivot columns of $X$, invertible on a dense open set. Scale each other $X_i$ in this group of $m$ by a separate variable $\tau_i$, and solve the equations on the $m$ sites for the pivot columns of $Y$. Each solved column is linear homogeneous in the $\tau_i$. Divide the resulting polynomial by the product of the $\tau_i^2$. It is nonzero by Section 3 and setting every $\tau_i=1$ on the general chart. Its degree is $2L+t$ by the total degree and equality of $X,Y$ degrees at the pivots. Keep the pivots and the support of a nonzero monomial, setting the other $\tau_i$ to zero after division. This gives (6). Indeed the constant term in each removed scalar after division uses exactly degree two there, and those columns no longer enter the equations for the pivots.

**Second bound.** When $E=0$, take a general solution on the $m$ sites with nonzero coefficient. Keep its binary $Y$ fixed, and scale all $X_i$ by $\tau_i$ subject to the $2L$ linear equations
$$
                          \sum_i\tau_i Y_iX_i^{\mathsf T}=0 .
$$
We may assume any $2L$ coefficient columns are independent. Here $m>2L$ by the size hypothesis. To see the open condition is nonempty, first take general rank-one columns in a space of dimension $2L$. Any specified $2L$ can be a tensor product basis, so all the required determinants can be nonzero at once. Choose a dependence with every coordinate nonzero, possible since deleting any column still leaves a spanning set. Absorb the scalars into $X$. This gives a solution with the required minors and with $X$ of full rank. Apply the density of Section 2.

Divide the coefficient by the product of all $\tau_i^2$ before restricting to this linear space. The resulting polynomial of degree $t$ is nonzero there since the vector of ones belongs to the space. Solve for $2L$ pivots and keep the support of one nonzero monomial in the free scalars. If that support is empty, keep one free scalar as well. Every pivot depends with nonzero coefficient on any one free scalar, by the minor condition. Thus after the other free scalars are set to zero, all retained scalars, including the pivots, can be taken nonzero with the polynomial nonzero. Take $J$ to be this retained set. Its $X$ matrix has full rank, since the pivot tensor columns span. Again setting the other scalars to zero after division extracts exactly degree two there.

In both cases keep the singleton and the $k$ quadratic variables as independent columns. One can fix all $X$ variables, including the unscaled directions at extracted columns, so that the binary coefficient is nonzero on (6). Put
$$
                       h=b-k=g+p+r+|J| .
$$
Using (5), $r\le 2L+E$ and (7) gives $h\le H$. For the second bound the possible extra one occurs only at $t=0$, when $\Delta=2(g+p)+r\ge2$.

We will test target classes on this same restriction. Set $X$ to zero at the empty positions and scale the $X$ columns of the singletons by $\epsilon^2$ and the $k$ specified quadratic columns by $\epsilon$. Solve for $Y$ on $L$ invertible pivot columns of $X_J$ to maintain the full equations (3). At order zero the remaining equations are (6). In terms with the specified empty sites and at most $r$ singletons, the order is at least $2r+2k$. Indeed each singleton in the first group saves two units from the bound with all degrees at least two, while one in the second saves just one. Equality forces exactly the prescribed singletons and degree two throughout the second group. The pivot substitution is polynomial in $\epsilon$ with nonnegative orders. Thus the coefficient at $2r+2k$ tests the extracted expression on (6), with independent quadratic columns. This works for arbitrary target rows. The full-rank requirement in (7) is useful precisely here.

## 5. The target construction

Choose representatives for the successive source spaces of Section 3. For each take its part with exactly $p$ empty sites at fixed last positions, including all terms of that part with at most $r$ singletons. Delete those empty sites. This leaves $n=a-p$ positive sites. We construct a polynomial on these sites and $g+p$ new empty sites, in the letters of $D\oplus W$ with auxiliary tensor $A(D)$. Write $Z=z_1\cdots z_g$ and $Z_i$ for this monomial at site $i$.

In all cases multiply the positive part by $\prod_{i=1}^n Z_i$. Write $M_0=z_1^g\wedge\cdots\wedge z_g^g$. At $p=0$ use $M_0$ for the new sites. At $p=1$, $g\ge2$ use $M_0\wedge Z$. In both cases include the auxiliary tensor unchanged. Wedges denote alternating products in the empty sites.

**Two empty sites at gap one.** In the remaining case $p=g=1$ write $z=z_1$. On the part $F$ of given positive $X$ degrees $m_i$, use the following expression before multiplying by $\prod z_i$:
$$
 \begin{aligned}
 &\sum_{j=x,y}(z\wedge j)\otimes E^A_{zj}F\\
 &\qquad+\sum_{i=1}^n\frac{m_i-2}{m_i}
        \sum_{j\in\mathcal B}(z\wedge j)\otimes z_i\partial_{j_i}F .    \tag{8}
 \end{aligned}
$$
Here $\mathcal B$ is a basis of $B\oplus W$ containing $x,y$, and $E^A$ acts only on the auxiliary tensor. The first line is zero when $u=v=0$. The second line can use an occupied site of any degree except two. In particular it never acts on the independent quadratic columns in the test of Section 4.

In every case alternate in the full $b$ sites and project onto the target conditions of Section 2. These operations commute. The degrees at the sites, including the new sites, have the required difference $g$. Each summand preserves the $X$ type. In (8) a letter moved from a positive column or from $A(B)$ appears in the wedge, so the total $W$ degree is unchanged. The expression is equivariant for changes of $W$. Its total degree on $D$ including the auxiliary tensor is $db$.

To prove independence, take a nonzero combination of source sections with largest pair $(p,r)$. Set the $X$ columns at the last $g+p$ sites to zero. Terms with fewer empty sites vanish. Only permutations preserving the empty set can contribute. The positive group is alternating since each operation there commutes with permutations, including the weighted sum in (8). Thus the two groups contribute a common nonzero factor from alternation. Use the coefficient test of Section 4 on the other sites. Smaller $r$ disappear. At the chosen pair we can compute on the extracted coefficient, since (8) does not change the $X$ degrees. In (8) derivatives on the original columns are taken **before** solving (6). All column substitutions commute with the target projections. It remains to check that the extracted expression has nonzero projection.

## 6. Recovering a letter after the signed average

After fixing $X$ as in Section 4 the row variables on the $r+|J|$ remaining positive sites are free modulo the common linear relations (6). Denote their column space of generators by $P$. Thus the column indices give elements $e_i\in P$, and for a letter $j$ we write $j_i=j\otimes e_i$. All $e_i$ are nonzero, since the binary coefficient survives and each of these sites has positive degree. Put
$$
                  G=\prod_{i\ \text{remaining}} Z_i .
$$
This is a nonzero polynomial. For a single new letter we write $G(z)$. The $k$ free quadratics are separate factors. We describe three spaces for what remains. The binary space to be recovered is
$$
       U_0=\operatorname{Sym}^{2h+E-\Delta}((B\oplus W)\otimes P)
                       \otimes A(B).
$$
The target space $T_0$ consists of the polynomial factors on $P$, the empty wedge and $A(D)$, of total degree $dh+E$. More precisely take the polynomial degree $2h+E-\Delta+g(r+|J|)$ on $(D\oplus W)\otimes P$ and the wedge $\bigwedge^{g+p}\operatorname{Sym}^g(D\oplus W)$. These spaces include all distributions of $W$ degree. The auxiliary factors are fixed under operations from the first letters into $W$.

We need a space $U$ with maps $J_0:U\to T_0$ and $R:U\to U_0$. In the cases with $M_0$ or $M_0\wedge Z$ take $U=U_0$, $R=1$ and $J_0$ the specified multiplication by $G$ and insertion of the wedge. For (8) use the direct sum of two spaces as follows. Put $N=2h+E-\Delta$ and $P_B=(B\oplus W)\otimes P$.

* The first space is $(B\oplus W)\otimes\operatorname{Sym}^N P_B\otimes A(D)_{z=1}$, using the subspace of $z$ degree one in the auxiliary factor. $J_0$ sends the first letter $j$ to $z\wedge j$, multiplies by $G(z)$ and keeps the other factors. The map $R$ sends the unique auxiliary $z$ to the projection of $j$ onto $B$. This is a substitution on the auxiliary Schur tensor, linear in $j$ on this subspace.
* The second space is $(B\oplus W)\otimes P\otimes\operatorname{Sym}^{N-1} P_B\otimes A(B)$. Take a negative symmetric degree to give the zero space. Here $J_0$ sends $j\otimes e$ to $(z\wedge j)\otimes(z\otimes e)$ and multiplies by $G(z)$. The map $R$ multiplies $j\otimes e$ back into the ordinary polynomial.

In both spaces treat the new $z$ as fixed under the binary group. They have total degree $2h+E$ on $B\oplus W$ counting the binary entries of the auxiliary factor. The maps intertwine $\mathrm{GL}(B)\times\mathrm{GL}(W)$ and the substitutions adding $W$ letters to $B$, which act trivially on the auxiliary factors. For the first space this uses that projection to $B$ kills the added letters. The image of $J_0$ has degree $h$ in each new letter.

The coefficient being tested comes from a vector in $U$ with the $k$ additional quadratic factors, by applying $J_0$ and multiplying each quadratic by $Z$. To obtain this vector in (8), keep the moved letter $j$ and, in the second line, the column index until after (6) is imposed. In these two summands of (8), applying $R$ gives exactly **$4+E$ times** the original extracted binary coefficient. Indeed, the first line returns $\Delta$ copies by the single replacement in the auxiliary tensor. In the second line Euler's identity returns $\sum_i(m_i-2)$ copies. The independent quadratics have multiplier zero and
$$
       \Delta+\sum_{i=1}^n(m_i-2)=\Delta+(2b+E-\Delta)-2(b-2)=4+E .
$$
This computation uses the original positive columns, so it requires no differentiation on a quotient.

**Signed test.** Adjoin any number of further quadratic factors mapped by $q\mapsto Zq$. We claim that if a vector is odd for interchanging $x,y$ and the signed average of its image under $J_0$ and these maps over permutations of the $d$ letters vanishes, then its image under $R$ with the identity on the quadratics vanishes.

For $M_0$ or $M_0\wedge Z$ the pure powers in the wedge determine the new letters. The terms that can return to the wedge preserve the set of new letters. Their signs agree after multiplication by the permutation sign since $G$ and the quadratic multipliers are symmetric in those letters and $M_0$ is alternating. Hence the component at this wedge recovers the input up to injective multiplications and a nonzero scalar.

For (8) write the image as a sum with wedges $z\wedge j$ and coefficients $H_j$, including the multipliers on the extra quadratics. At $z\wedge x$ the signed average, up to a nonzero factor, gives
$$
                          H_x+(xz)H_x .                           \tag{9}
$$
Indeed the permutations fixing $z$ are already accounted for by oddness under $(xy)$. Of the other cosets just the one exchanging $x$ with $z$ can return to this wedge, and the wedge reversal cancels its sign. Similarly one obtains $H_y+(yz)H_y$. At $z\wedge w$ with $w$ a basis letter of $W$ one gets just a multiple of $H_w$.

If the average is zero, substitute $z=x$ throughout (9), including in the auxiliary tensor and the additional quadratic positions. Divide by the nonzero $G(x)$ and the product of the extra $x$ factors. This gives zero for the $x$ contribution to $R$, with both spaces included simultaneously. The $y$ case gives the next contribution. For a $W$ letter, use $H_w=0$, substitute $z=w$ on the column space $P$, send $z$ to zero on the auxiliary factor, and send $z$ to $x$ on the additional quadratic positions. Cancelling $G(w)$ and the extra $x$ factors gives the remaining contribution to $R$. These cancellations are in polynomial rings with independent variables on each set of columns, tensored with a vector space. This proves the claim.

## 7. Completion of the comparison

Apply the [projection lemma](Projection.md#1-the-projection-test) with $k$ independent quadratics, the two maps of Section 6 and odd $b=k+h$. Its size hypothesis holds by (1) since $h\le H$. Therefore vanishing after the target projection would force vanishing after the binary projection of the recovered vector. But that vector is a nonzero multiple of the original binary coefficient and already satisfies the binary highest conditions. This is a contradiction. The column substitutions keep the $W$ type, since they are simultaneous in all rows and (8) is $\mathrm{GL}(W)$ equivariant. The $X$ highest condition was preserved before specialization. The separation in Section 5 proves independence on the entire source. This proves Theorem 1. $\square$

## 8. Positive examples with no auxiliary letter

Let $a\ge200000$ be even and $b=a+1$. Put $n=a-1$, $N=a-3$. Choose the first $N$ quadratic monomials in order of increasing larger index and then increasing smaller index. Let $L$ be the number of letters used and $\rho$ their combined weight. Thus $L$ is the least integer with $L(L+1)/2\ge N$. For $E=0,2$ take
$$
      u=v=0,\qquad \alpha=\rho+(8+E),\qquad
      \beta=\varnothing\ \text{or }(2)
$$
respectively, adding $8+E$ to the first part only. In other words the first $L$ rows are $b+\alpha_i$, followed by rows of size $b$, then a row of size $b-2$ only in the second example, then two zeros. We have $n\ge 3(2+s)L$ and (2), since $L\le\sqrt{2a}+1$. It suffices to check the first endpoint and the slopes. Both examples have **strictly positive source**.

Use the matrix model on $n$ positive sites and distinguish sites 1 and 2. Let $H$ be the determinant evaluating the chosen quadratic monomials of $X$ at sites $3,\ldots,n$. Its columns are independent functions and elementary raisings of the monomials give zero or a repeated column. Use $X_{11}^{4+E/2} X_{12}^{4+E/2}H$ on the $X$ side. For the $Y$ letters write $[ij]$ for a two-row minor in the binary letters, $[12i]$ for the three-row minor including $W$ when $E=2$. On an even list $S'$ let $Q(S')$ be the sum over pairings of products of squared binary minors. Use
$$
      [12]^3\sum_{i=3}^n
        \begin{cases}
             [1i][2i] & E=0,\\
             [12i]^2 & E=2
        \end{cases}
         Q(\{3,\ldots,n\}\setminus\{i\}).                         \tag{10}
$$
This has binary weight $(b,b)$ and the required $W$ weight. It is killed by the replacements from $W$ to $B$. With the first two binary columns the coordinate basis and the remaining ones $(1,t_i)$ at distinct positive real numbers, the first sum has terms of one strict sign. For the second, take the third row zero at the first two columns and one at the rest. Thus (10) is nonzero. It alternates at the two distinguished sites and is symmetric on the rest. Multiplying and alternating over the $n$ sites gives the required types, with matching degrees on every site.

To see nonvanishing on (3), take general columns $X_i,Y_i$ and scale $X_i$ by $\tau_i$ satisfying $\sum_i\tau_iY_i X_i^{\mathsf T}=0$. After division by $\prod_i\tau_i^2$ each choice of two distinguished sites contributes one monomial $\tau_i^c\tau_j^c$, $c=2+E/2$, with generically nonzero coefficient. These monomials are independent on the kernel for general columns. Indeed specialize the coefficient columns to the $(2+s)L$ coordinate tensors, each repeated at least three times. In each group the sum of the variables is zero. Eliminate the last. The powers $\tau_i^c$ are independent since the last power has mixed terms. The pair products in the same group are independent since the coefficient of $\tau_i^{2c-1}\tau_j$ with distinct remaining indices detects the pair of $i$ and the eliminated index. After discarding such pairs the remaining monomials are distinct. Products between groups are independent by tensoring, and different group degrees separate the cases. This is a full-rank test on an open chart. The kernel there also meets the set with all $\tau_i\ne0$. Simultaneous nonvanishing follows on a common dense open set.

Finally insert one empty site and alternate on $a$ sites. At that empty site set $X=0$ to recover the preceding nonzero restriction. Thus these are positive classes with $p=1$, $r=0$, exactly where an attempt to use the same letter twice at the new empty sites would fail.
