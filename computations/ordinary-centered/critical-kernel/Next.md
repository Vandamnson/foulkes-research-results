# One more box and the longest profile

18 December 2026. This is the second part of the [kernel paper](Kernel.md). It uses the notation there and in [Pairs and triples](../sparse-increments/Blocks.md), abbreviated B. Section numbers continue from the first part. All results here are proposed arguments in characteristic zero, pending independent review.

## 7. The next comparison

**Proposed theorem.** For integers $b\ge a\ge2$ and $\lambda\vdash ab$,
\[
       \boxed{\qquad ab-\lambda_1\le 2a+3
                  \ \Longrightarrow\
             [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].\qquad}    \tag{7}
\]
In view of Section 6, we have to treat $|\mu|=2a+3$. One difficulty is that the residual product of power sums now has degree greater than the number of sites. We keep every formal profile and work with
\[
        N_n: V_n\otimes P_{n+1}\longrightarrow (R_n)_{2n+1}.
\]
The rule is the same as for $M_n$. Polarize the donor $x$ on the sites and sum each remaining argument separately over them.

There are two immediate sources of relations. Define $E_{n+1}:V_{n+1}\to P_{n+1}$ by (3) in degree $n+1$, omitting parts of size one. Its evaluation on $n$ centered sites is zero by the same generating series. Write $p_{n+1}$ for the inclusion of the single profile into $P_{n+1}$. Then
\[
 \begin{aligned}
 H_n&=V_n\otimes E_{n+1}(V_{n+1}),\\
 Z_n&=(1\otimes p_{n+1})S_{(n+1,n)}V
 \end{aligned}                                                    \tag{8}
\]
are in the kernel. The second relation is the vanishing of $[xy]^n y_1$ upon polarization in $x$ and evaluation at each site in $y$. These submodules are independent for $n\ge4$ since $E_{n+1}$ is injective on projection to any one profile, including a nonsingle profile.

**Kernel bound.** For $n\ge6$, the quotient of $\ker N_n$ by $H_n\oplus Z_n$ has at most one copy of
\[
                         L_n=(2n-2,2,1)                            \tag{9}
\]
and no other types. For $n=5$ allow also at most one copy of $(7,4)$. Only the upper bounds are needed for (7). Section 10.3 gives explicit relations and a dimension count proving that all of them are attained.

The argument controls one profile of each relation. Write $\pi_n$ for the unique longest profile, namely all twos for odd $n$, and one three with the rest twos for even $n$. Write $Q_n$ for the corresponding summand of the domain, $J_n$ for the projection of the kernel to it, and $B_n$ for the copy of $V_n\otimes V_{n+1}$ in $Q_n$ fully symmetric in all the letters outside $x$. In particular $B_n$ is exactly the projection of $H_n$. We prove simultaneously that
\[
 \begin{gathered}
   \ker(\ker N_n\longrightarrow J_n)=Z_n,\\
   J_n/B_n\text{ has only the types and multiplicity bounds above.}
 \end{gathered}                                                     \tag{10}
\]
The initial ranks and finite steps are given in Section 10.

## 8. Relations missing the longest profile

Suppose $n\ge7$ and assume (10) for smaller indices down to five. We first record two facts about the single and double profiles.

**Single profile.** On $m\ge4$ sites with excess $D=m+1$, the kernel on the single profile is $Z_m$. Indeed the highest polynomials are $x_1^{m-j}y_1^{D-j}[xy]^j$, with $0\le j\le m$. The first transfer preserves the bracket and gives factor $m-j$. For $j<m$ put $p=m-1$. Apply the test in Section 5 with coefficients $c_i^D$ in place of $c_i^m$. For $j\le p-2$ the leading coefficient in $T$ is $\binom{p-2}j(2^D+2(-1)^D)$. At $T=1$ the numerators for $j=p-1,p$ are
\[
 \begin{split}
  &-(p-2)2^D+(-1)^D\big((p+1)2^{p-2}+2\mathbf1_{p=3}\big),\\
  &-2^D+(-1)^D2^{p-1}.
 \end{split}
\]
Both are negative. The additional term when $p=3$ comes from the direction with $t_i=1$. Thus only $j=m$ is killed.

**Two profile slots.** Suppose $d=2$ or $3$ and $m=n-d>d$. In the residual test (4) for profile $(d,m+1)$, the image has zero intersection with
\[
                        S_{(m+1,m)}V\otimes V_{2d}.
\]
As in Section 4, $\Omega^{d+1}$ vanishes on the image. Pieri gives distinct shapes
\[
       (m+1+2d-i-j,m+j,i),\quad
       j=0,1,\quad 0\le i\le m,\quad i+j\le2d .
\]
For every shape that fits the alphabet a highest polynomial is
\[
              [xy]^{m-i}[xyz]^i y_1^{1-j}[yz]^j z_1^{2d-i-j}.
\]
It lies in the stated component in $x,y$ because replacing an $x$ letter by $y$ as a derivation kills it, and the bidegree is $(m,m+1)$. Set $y=e_1+e_3$ and restrict $x,z$ to the first two coordinates, taking $y=e_1$ in dimension two. Up to sign this gives $x_2^{m-i}[xz]^i z_2^j z_1^{2d-i-j}$. Apply $\Omega^{d+1}$ and evaluate at $x=e_2$, $z=e_1+e_2$. In a term with $h$ copies of $x_1z_2$ from the bracket, precisely $h$ derivatives in $x_1$ are required. Thus all nonzero terms have the same sign. The term with $h=0$ survives since $m\ge d+1$ and $2d-j\ge d+1$. No highest line of the indicated subspace is in the image, proving the claim.

**Elimination.** Now take a relation whose $\pi_n$ component is zero. Isolate a pair of identical directions with opposite scales and extract excess two as in Section 3. The residual relation on $m=n-2$ sites has excess $m+1$. Its longest profile is absent, because adjoining the pair would give $\pi_n$. By induction only $Z_m$ is possible. Injectivity of (4) eliminates all inputs containing a two with at least two other parts. The two-slot calculation just given eliminates $(2,m+1)$ as well.

Next isolate a triple and extract excess three. At $m=n-3\ge5$ the residual longest profile contains a two and has already disappeared. At $m=4$ a partition of five without ones or twos can only be $(5)$, so the single-profile assertion suffices. Again only $Z_m$ is possible. The same intersection argument and injectivity remove every input containing a three.

If any profile of length at least two remains, choose the smallest part $d$ present. It satisfies $4\le d\le(n+1)/2$. As in Section 5 use a collinear group of $k=2$ sites for even $d$ or $k=3$ for odd $d$, extracting excess $d$. Only one selected part contributes. The transfer is injective since $n-k\ge d$. On the remaining $m=n-k\ge4$ sites the excess is $n+1-d\le m-1$. The centered test is injective by Section 2 and B, Section 3.1. For the equality case use the same triangular change to distinct sites and the extension to zero scales explained in Section 2. This contradicts the choice of $d$. Only the single profile remains, proving the first assertion of (10).

## 9. Controlling the longest profile

Write $A_d$ on $Q_n$ for (4) summed over the slots of size $d$. For $d=2$ and also for $d=3$ when $n$ is even, the longest profile on $m=n-d$ sites becomes $\pi_n$ on adjoining $d$. The block test on a lift of an element of $J_n$ consequently gives
\[
                    A_d J_n\subseteq V_{2d}\otimes J_m .            \tag{11}
\]
Indeed the coefficient of excess $d$ in the block can use only one slot, and no other profile contributes to that residual projection. For $n\ge7$ all the indices $m$ used here are at least five.

If $A_2 f$ lies in $V_4\otimes B_{n-2}$, the letters outside the donor and a designated pair are fully symmetric in $f$. The sum over designated pairs is a nonzero multiple of the same map with any fixed one chosen and the other slots identified. Injectivity of the transfer on the two affected positions passes symmetry back, as in Section 3. Apply this observation to two different pairs. Their complementary sets overlap and cover all the letters outside the donor. Hence $f\in B_n$. Conversely $A_2 B_n\subseteq V_4\otimes B_{n-2}$. Thus
\[
            J_n/B_n\ \hookrightarrow\
                            V_4\otimes(J_{n-2}/B_{n-2}).            \tag{12}
\]
By induction, the only possible extra labels are obtained by a horizontal strip of length four from $L_{n-2}$, allowing also $(7,4)$ as starting shape when $n=7$. Every label has first row at least $n$ since the donor is $V_n$. When $n\ge8$, every such extra label has at most seven boxes below the first row.

### 9.1. The induction from seventeen sites onward

Suppose $n\ge17$, $m=n-2$ and $\xi$ is one of the possible labels just listed. Put $\xi^-=(\xi_1-4,\xi_2,\ldots)$. This is still a partition. Realize $Q_n$ as polynomials in the donor letters and in independent generators of degrees two and possibly three. Write $q_{11}$ for the quadratic generator corresponding to the square of the first letter. The number of quadratic slots is at least eight. At weight $\xi$ at most seven letters differ from the first. Every monomial therefore contains $q_{11}$ and at least two donor letters $x_1$. Thus every highest vector $f$ of this weight in $J_n$ is uniquely
\[
                         f=x_1^2 q_{11} f',\qquad f'\in Q_m .
\]
The simple raising operators are derivations killing $x_1^2 q_{11}$. Since multiplication by that factor is injective, $f'$ is highest of weight $\xi^-$.

Project $f'$ orthogonally onto $J_m$ in unitary metrics. The resulting map on highest spaces is injective. To see this, give the donor monomials their factorial squared norms, and use the induced unitary symmetric algebra metrics on the other factors. In an orthonormal basis of generators a monomial has squared norm the product of its occupation factorials. The $z_1^4$ coefficient of $A_2$ is precisely $\frac12\partial_{x_1}^2\partial_{q_{11}}$ in the monomial coordinates. Its adjoint is a fixed positive multiple of multiplication by $x_1^2q_{11}$, allowing for the norm of $q_{11}$. By (11) this coefficient on $f$ belongs to $J_m$. If $f'$ were orthogonal to $J_m$, its pairing with that coefficient would be zero, whereas adjunction gives a positive multiple of $\|f\|^2$.

The multiplicity at $\xi$ in $J_n$ is therefore at most the multiplicity at $\xi^-$ in $J_m$. The spaces $B_n$ and $B_m$ contribute equally at these weights by the two-row Pieri decomposition. Indeed each contributes one for labels with at most two rows and zero otherwise. The seven-box bound guarantees the second part fits both donors. Since $(L_n)^-=L_m$, the second assertion of (10) follows at $n$. This leaves only a finite calculation.

## 10. Finite certificates for the induction

All calculations here use the prime $1{,}000{,}003$. To bound a highest multiplicity, enumerate the weight space at the partition and impose the simple raising equations. In a commutative monomial basis each occurrence of letter $i+1$ can be changed to $i$, with the coefficients added. Impose the additional linear conditions below on the same columns. Computing the nullspace of the raising equations first and restricting the other tests to that nullspace computes the nullity of the stacked matrix over the prime field. The matrix is defined over the integers after clearing denominators prime to the modulus. A nonzero minor modulo the prime gives a nonzero minor over the rationals. Thus each reported nullity is an upper bound in characteristic zero.

### 10.1. Five and six sites

Take every partition of $2n+1$ with first part at least $n$ and at most $1+\lfloor(n+1)/2\rfloor$ rows. These limits follow by Pieri. At each weight the additional constraints are evaluations at centered configurations. Each row uses the power sums and the normalized donor polarization. For donor exponent $\alpha$ the latter is
\[
    \frac{\prod_i\alpha_i!}{n!}\,[t^\alpha]
                           \prod_{j=1}^n\langle t,v_j\rangle .
\]
The normalization matters here because the columns have already been combined by the raising equations. The test is repeated on the subspace omitting $\pi_n$. Summing over tested weights gives the following data.
\[
 \begin{array}{c|c|r|r|r}
 n&\text{omit longest}&\text{columns}&
        \text{highest dimension}&\text{remaining}\\ \hline
 5&\text{no}&2231&64&9\\
 5&\text{yes}&1669&46&1\\
 6&\text{no}&7592&146&9\\
 6&\text{yes}&4308&77&1
 \end{array}
\]
In both restricted tests the sole surviving line has type $(n+1,n)$. In the full tests (8) accounts for one of every two-row or one-row type and one more of type $(n+1,n)$. The only further allowances are one $L_n$ in each test and one $(7,4)$ for $n=5$. This proves the two initial cases. As in Section 5.1, the alphabet of each individual weight suffices.

### 10.2. Seven through sixteen sites

For each candidate $\xi$ from (12), use the weight space of $Q_n$. Write $C$ for the sum of all transpositions on the $2m+1$ residual letters of $Q_m$ and $C_Y$ for the analogous sum on the $m+1$ letters outside its donor. They ignore the extracted variable $z$. These class sums act on the indicated symmetric tensor spaces. On a Schur type $\gamma$ in the affected letters the scalar is the content sum
\[
                    c(\gamma)=\sum_i\left(\binom{\gamma_i}{2}
                                            -(i-1)\gamma_i\right).
\]
This follows also by expanding the quadratic Casimir on the tensor power. Let $\mathcal E_m$ consist of $L_m$ and, only for $m=5$, also $(7,4)$. By (11) and (10) at smaller indices, every $f\in J_n$ satisfies
\[
        \left(C_Y-\binom{m+1}{2}\right)
              \prod_{\gamma\in\mathcal E_m}(C-c(\gamma)) A_d f=0   \tag{13}
\]
for the choices of $d$ in (11). Indeed the product in $C$ kills all the possible extra types, and $C_Y$ acts on $B_m$ by its displayed top eigenvalue. These are necessary equations only. Coincidences of content sums cannot invalidate the upper bound.

A basis word consists of a donor exponent and a sorted multiset of slot exponents. For a selected slot $y$ of size $d$, transfer a multi-index $u$ of size $d$ from the donor exponent $\alpha$ with coefficient $\prod_i\binom{\alpha_i}{u_i}$. Combine $u$ with $y$ to make the extracted exponent. To compute a class sum, pairs inside a group act as the identity. Between two groups, exchange one letter from each with multiplicity the product of their counts. Re-sort the slots. This computes the operator on symmetric tensors because averaging within the groups and permuting equal groups commute with the class sum.

The calculation tests 25 candidate shapes at seven sites and 16 at each subsequent index through sixteen. At seven sites the remaining upper bounds are one each at $(8,7),(9,6),(10,5),(11,4)$ and $L_7$. The first four are already in $B_7$. At every subsequent index the only candidate with nonzero upper bound is $L_n$, with bound one. Hence (10) follows by induction. The weight-by-weight assertions and deterministic inputs are supplied in the accompanying programs.

As a cross-check, the same tests at the prime $65{,}537$ with different evaluation points give identical ranks. The 169 candidate weights in this step give 20,367 columns and 790 highest vectors. A second dimension calculation uses Pieri to remove the donor strip and the possible cubic strip, then takes the character of a symmetric power of the quadratic letters. Its multiplicities agree with the raising nullities at every candidate.

### 10.3. Realizing the extra relation

We can attain the upper bound. For $n\ge5$ on an alphabet of at least three letters, choose letters $X,Y,Z$ and write $X_i,Y_i,Z_i$ for their values at site $i$. Put $P_0=\prod_i X_i$. For a quadratic $Q$ and a linear form $L$ put
\[
       D(Q)=\sum_i Q_i\prod_{h\ne i}X_h,\qquad
       D(L\,;Q)=\sum_{i\ne j}L_i Q_j\prod_{h\ne i,j}X_h .
\]
Use the three symmetric polynomials of degree $n+1$
\[
          A=D(YZ),\quad B'=D(Y^2),\quad
          C=D(Y\,;YZ)-D(Z\,;Y^2).
\]
Then the following tensor in $V_n\otimes (R_n)_{n+1}$ is a relation of type $L_n$.
\[
      nX^{n-1}Y\otimes A-nX^{n-1}Z\otimes B'-X^n\otimes C .       \tag{14}
\]
Indeed $n e(X^{n-1}Y)=\sum_i Y_i\prod_{h\ne i}X_h$. Multiplying by $A$ and subtracting the corresponding product for $Z,B'$ cancels all terms with equal indices, since $Y_i(Y_iZ_i)=Z_iY_i^2$. The terms with distinct indices sum to $P_0 C$. This identity holds even before centering.

On centered sites, $D(XY)=D(XZ)=D(X^2)=0$. Under $Z\mapsto Z+tY$ the triple $(A,B',C)$ becomes $(A+tB',B',C)$. Under $Y\mapsto Y+tX$ it becomes $(A,B',C+ntA)$. For the latter assertion use
\[
       D(X\,;YZ)=(n-1)A,\qquad
       D(Y\,;XZ)=D(Z\,;XY)=-A .
\]
The terms quadratic in $t$ vanish by the same centering equations. Both substitutions therefore fix (14). It is highest of weight $(2n-2,2,1)$. It is nonzero, since at $X=(1,\ldots,1,1-n)$ and $Y=(1,-1,0,\ldots,0)$ the coefficient $B'$ is $-2(n-1)$.

The map $P_{n+1}\to(R_n)_{n+1}$ has kernel exactly $E_{n+1}(V_{n+1})$. The count in Section 2 now loses only the profile of $n+1$ singletons before cancellation of the mean, so the missing character is $h_{n+1}$. Thus (14) lifts modulo $H_n$ and is independent of $Z_n$ by its type. It also vanishes in the positive-site quotient. Changing any of its three representatives by a combination of linear sums gives allowed multipliers after multiplication by the donor.

At five sites the additional $(7,4)$ is forced as well. By Pieri the multiplicity in $V_5\otimes P_6$ is $4+1+3=8$, from $(6),(5,1),(4,2)$ respectively. The quotient has multiplicity $10-4=6$ by B, Appendix A with cap eleven. To see these last numbers directly, average $h_7h_4-h_8h_3$ on the permutation hyperplane, using $\sum h_i t^i=(1-t)/\prod_j(1-t^{d_j})$ for cycle lengths $d_j$. At five sites the only nonzero traces are $900,30$ on the identity and transpositions. At four sites they are $90,2,-2$ on the identity, transpositions and double transpositions. Hence the loss is at least two, one more than (8) supplies in that type.

In particular both the centered and positive-site maps have exactly the kernel character
\[
            h_n h_{n+1}+s_{(n+1,n)}+s_{L_n}
                             +\mathbf1_{n=5}s_{(7,4)}
                       \qquad(n\ge5) .                            \tag{15}
\]
Here the domain still uses the free algebra. For the domain with the centered factor the first term is omitted. Types too long for the alphabet contribute zero.

## 11. Accounting for the cap

Let $n=a+1$, $a\ge6$, $b>a$ and $|\mu|=2n+1$. The area condition for all increments holds since $4a+6\le a^2$. Write $P$ for the character of $P_{n+1}$ and $U$ for the positive-site quotient on $n$ sites at degree $2n+1$ with no cap. We claim
\[
 \begin{split}
 K_n-C_n=[s_\mu]\big(&U-h_nP+h_n h_{n+1}+s_{(n+1,n)}\\
                      &+h_n s_{(n-1,2)}-h_{n+1}s_{(n-2,2)}\big).
 \end{split}                                                       \tag{16}
\]
For the uncapped quotient in B, Appendix A, one may use cap $2n+1$ since every site is positive. Thus the Weyl expression for its character applies.

Use $W=\prod_i(1-x_i)$ as in B. On $n-1$ positive sites the contributions after multiplication by $W$ at total degrees $n-1,n,n+1$ are respectively
\[
 \begin{split}
 h_{n-1},\qquad&s_{(n-2,2)},\\
 X={}&h_{n-2}h_3+h_{n-3}h_2[h_2]-h_1h_{n-2}h_2+e_2 h_{n-1}.
 \end{split}
\]
Indeed excess two over the minimum uses either one triple or two doubles before multiplying by $W$. In the outer increment at most one of $n$ positive sites exceeds $n-1$. Its possible degrees are $n+2,n+1,n$. Thus one subtracts from $U$ the character
\[
         h_{n+2}h_{n-1}+h_{n+1}s_{(n-2,2)}+h_n X .
\]

In the inner increment one or two sites have degree $n$. For two such sites only residual degree one is needed, whose contribution after multiplying by $W$ is $h_1-h_1=0$. For one such site start with residual degree $n+1$ and no count or cap restriction, giving $P$ after $W$. Only $n-2$ further sites are available. The loss from counts $n+1,n,n-1$ is
\[
                         h_{n+1}+s_{(n-1,2)}+X .
\]
The cap $n-1$ removes another $h_{n+1}$. A site of degree $n$ in this residual calculation gives zero because the remaining degree-one contribution again cancels. None of these cap terms overlaps the count loss. The inner cost therefore uses
\[
                   h_n(P-2h_{n+1}-s_{(n-1,2)}-X).
\]
Subtract and use $h_nh_{n+1}-h_{n-1}h_{n+2}=s_{(n+1,n)}$ to obtain (16). Its last two terms combine by Pieri to give
\[
                s_{(n+2,n-1)}+s_{(n+1,n-1,1)}+s_{(n,n-1,2)} .
\]

The product defining $N_n$ factors through the quotient of character $U$, since its donor puts one letter on every site. The bound (10) implies that the first line inside (16) is nonnegative in each type other than possibly $L_n$. Indeed evaluation can only enlarge the kernel of the map into the quotient. At $L_n$ the extra relation (14) leaves a deficit of one in this estimate. We use the separate computation in Section 12. Here $K_n-C_n$ is exactly the adjacent difference since the diagonal terms cancel.

### 11.1. Increments after the first

At $r=n+1$ the residual excess is $r-1=n$. The inner cost is
\[
                  C_r=[s_\mu]\,h_r\big(P_n-h_n-s_{(n-2,2)}\big),
\]
using $P_n$ also for its character. Indeed the remaining cap is $n$ and the count $n-2$ excludes $n$ or $n-1$ positive sites. The second high site is impossible. For the outer increment use B, Section 3.1 with all profiles of excess $n$ except the single $n$. All remaining parts are at most $n-2=a-1$. For the pair and triple tests both the chosen block exponent $d=2,3$ and the complementary excess $n-d$ are below $a$. Hence the uncapped residual induction is valid. Profiles with all parts at least four and length at least two satisfy B, condition (3). Thus
\[
                        K_r\ge [s_\mu]h_r(P_n-h_n)\ge C_r .
\]
For $r\ge n+2$ the excess is at most $a$ and at most $r-2$. The argument of Section 6 applies, including the count restriction at excess $a$.

## 12. The remaining label at adjacent degrees

At $\mu=L_n$ the full diagram is $(A,B,2,1)$ with $B=2a$, $A=a(a+1)-2a-3$. We give the short binary calculation for all legal $A,B$ with this transverse tail. It is the case $b=a+1$, $k=2$ of the earlier hook calculation in this project. Only the following derivation is needed.

Use binary letters $z,z^{-1}$. Let $[i]=(z^i-z^{-i})/(z-z^{-1})$, $[j]!=\prod_{i=1}^j[i]$ and $G(i,j)=[i+j]!/([i]![j]!)$. The character of $\operatorname{Sym}^j(\operatorname{Sym}^i\mathbb C^2)$ is $G(i,j)$, by counting partitions in a rectangle. We claim that the adjacent difference at $(A,B,2,1)$ is the multiplicity of highest weight $A-B$ in
\[
                           G(a+1,a-3)\,[a-1].                    \tag{17}
\]
This is nonnegative since both factors are genuine binary characters.

Apply the symmetric-function involution $\omega$ on the alphabet transverse to the two binary letters and specialize the transformed alphabet to $x,y$. Write $F_{j,c}$ for the result on $h_j[h_c]$. Then
\[
 \sum_{j\ge0} w^j F_{j,c}=
 \frac{\prod_{i=0}^{c-1}(1+xwz^{c-1-2i})(1+ywz^{c-1-2i})}
 {\prod_{i=0}^{c}(1-wz^{c-2i})\prod_{i=0}^{c-2}(1-xywz^{c-2-2i})}.
\]
Indeed in the logarithm, at outer power $w^r$ the involution sends the transverse degree $l$ term to $(-1)^{(r-1)l}$ times the elementary function on $r$th powers. This follows from $\omega(p_j)=(-1)^{j-1}p_j$. Only $l=0,1,2$ remain. The coefficient of $x^i y^0$ is
\[
             D_i(j,c)=\frac{[j+c-i]!}{[j-i]![c-i]![i]!}
\]
for $i\le\min(j,c)$ and zero otherwise. This follows by choosing $i$ distinct factors in the numerator and using $G(c,j-i)$ for the other positions. It is symmetric in $j,c$, so the difference $\Delta=F_{a+1,a}-F_{a,a+1}$ vanishes at $y=0$.

In the Weyl extraction the factors between the binary and transverse letters transform under $\omega$ to
\[
            ((1+[2]x+x^2)(1+[2]y+y^2))^{-1}.
\]
Indeed the two original products over transverse letters $v$ are $\prod_v(1-vz)(1-v/z)$. Apply the involution to both arguments of transverse Schur extraction before specialization. The desired shape $(2,1)$ is self-transpose. Two variables suffice and its coefficient is the difference between the coefficients of $x^2 y$ and $x^3$. The latter vanishes. Thus the required binary expression is $B_2-[2]B_1$, where $B_i=[x^i y]\Delta$. The binary Weyl factor takes highest-weight differences. At $B\ge2$ the full weight is dominant and the fixed total determines both first rows from their difference.

Before subtraction the coefficient of $x^i y$ is $[c]D_i(j-1,c)+[c-1]D_{i-1}(j-1,c)$. Substituting the factorials gives, for $i=1,2$,
\[
          B_i=\frac{[a-1][a][2a-i]!}
                         {[a-i+1]![a-i+2]![i-1]!}.
\]
Now $B_1/B_2=[2a-1]/([a][a+1])$ and
$[a][a+1]-[2][2a-1]=[a-1][a-2]$, directly by expansion. This proves (17).

### 12.1. Small parameters and scope

The diagonal is equality and at height above $a$ the source vanishes. For $a=2$ use binary symmetry as in B, Section 4. At height at most $a$, $\mu_1\le a$ gives comparison from the diagonal. Otherwise enumerate $\mu=(m,\nu)$ at the specified size with $m>a$, $\nu_1\le m$ and $\ell(\nu)\le a-2$. Test $a<b\le m$ where $ab-|\mu|\ge m$. At $b=m$ the first row is legal since $|\mu|\le(a-1)m$. Beyond this point the source is constant and the target is nondecreasing by B, Appendix A. The two methods of enumeration give the same multiplicities in each applicable case.
\[
 \begin{array}{c|r|r|r|r}
 a&|\mu|&\text{tested}&\text{equal}&\text{strict}\\ \hline
 3&8 &10&8&2\\
 4&10&34&16&18\\
 3&9 &12&9&3\\
 4&11&47&23&24\\
 5&13&94&26&68
 \end{array}
\]
The first two rows supply the check in Section 6. The last three complete (7).
One enumeration counts the weights of a symmetric power by the Newton recurrence for multisets. The other averages over permutations. For cycle lengths $d_j$ a fixed monomial assigns an exponent vector $\alpha_j$ of total degree $c$ to each cycle, with weight $\sum_j d_j\alpha_j$. The first coordinate is determined by homogeneity. Both calculations extract multiplicities by Weyl alternation. For instance, at $a=6$ and $b=7$ the shape $(27,12,2,1)$ has multiplicities $31$ and $35$. In (17) the resulting difference of four is the multiplicity of highest weight fifteen in $G(7,3)[5]$.

### 12.2. What is needed for the comparison

The proof of (7) uses B for at most $2a+1$ boxes below the first row. The next two sizes require different information. In degree $2n$ the two kernel summands in (1) supply exactly the correction in (6). In degree $2n+1$ the relation (14) goes beyond the allowance in (16), and the separate binary computation handles that shape. The upper bounds in (10) suffice even without Section 10.3.

The finite ranks of Sections 5 and 10 and the small cases above enter the proof. Additional numerical tests of the cap corrections and of (17) serve only as checks. The accompanying review record gives the program names, recorded outputs and instructions for reproducing the calculation. The induction applies to the two indicated degrees. The unrestricted ordinary conjecture remains open in this work.
