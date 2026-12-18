# Full length with third part at most four

Research draft, 13 December 2026. Independent review pending. All groups and polynomial representations are over the complex numbers. This is an ordinary multiplicity claim.

**Proposed theorem.** Suppose $3\le a\le b$ and $\lambda\vdash ab$ has exactly $a$ parts and $\lambda_3\le4$. Then
\[
                       [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
\]

The cases up through three are in [Width-three.md](Width-three.md). At third part four write
\[
              \lambda=(A,B,\nu),\qquad \nu=(4^p,3^s,2^t,1^r),
              \qquad a=p+s+t+r+2 .
\]
Use the full-length generator bound from [Generators.md](Generators.md), especially (3) there. Let $U_i=\mathrm{Sym}^i\mathbb C^2$, $G(i,j)=\mathrm{Sym}^j U_i$, and let products denote tensor products. It suffices to prove
\[
             P_{a+1,a}\succeq \mathcal B,\qquad
 \mathcal B=[\,\beta\,]\bigwedge^a \mathrm{Sym}^2(\mathbb C^2\oplus Z),
 \qquad \beta=(3^r,2^t,1^s),\qquad\dim Z=\ell(\beta).             \tag{1}
\]
The bracket projects to the indicated Schur multiplicity in the $Z$ variables. The left side is the **image** on retaining terms with positive transverse degree at every site in the space of symmetric site polynomials of degree $a$ at each of $a+1$ sites, invariant under adding binary rows to the transverse rows, and of transverse highest type $\nu$. Nonnegative differences of binary highest-weight multiplicities define the order $\succeq$.

By [Generators.md, Sections 2–3](Generators.md) and [Split-row.md](Split-row.md), including the finite checks there, we may assume
\[
        a>10,\qquad r\le2,\qquad t\le39,\qquad
                       -3\le p-t-r\le1,\qquad p\ge1.             \tag{2}
\]
There is no bound on $s$. We give two constructions, then a finite verification with a proof of propagation in $s$.

## 1. Determinants and the coefficient to be retained

Use the four determinants of [Split-row.md, Section 2](Split-row.md), recalled here. Split the first transverse row across four sites. For the other transverse rows use groups $C_4,C_3,C_2,C_1$ of $w=p-1,s,t,r$ sites. Use four additional sites $R_1,R_2,R_3,R_4$. Determinant $D_k$ uses the initial rows on the ordered columns
\[
                C_4,C_3,\ldots,C_k,\quad
                 R_1,\ldots,\widehat R_k,\ldots,R_4.
\]
Multiply the four determinants by binary factors filling each site to degree $a$ and sum over all site permutations. The result is in the required highest space. Binary vectors are $u$, brackets are $[u,v]=\det(u,v)$ and $\Delta$ means the ordered product of pair brackets.

In the output take the coefficient with the unsplit transverse letters of degree $j$ concentrated at distinct sites, one site per letter, and the split letter used once at each of the last four sites. This is a coefficient of the projected space. The fourth powers force $C_4$ and all permutations within this group contribute the same sign. The cubes must come from the block
\[
                              Q=(C_3,R_4)
\]
since they use the first three determinants. Give $Q$ an alternating binary factor, and make any other factors involving it symmetric under its permutations. The determinant product and the binary coefficient then change by the same sign. We may fix the assignment of the cubes to $C_3$, leaving one extra site denoted by $R_4$.

There are two useful binary facts.

* On specializing three symmetric binary sites of degree $D$ to $(x,y,y)$, the image contains $[x,y]^2$ times **every** polynomial of bidegree $(D-2,2D-2)$ in $x,y$, for $D\ge2$. Indeed the kernel consists of multiples of the squared three-point Vandermonde, since the polynomial vanishes on a pair collision and is symmetric there. Thus the image has character $G(3,D)-G(3,D-4)$ by binary reciprocity, with a negative symmetric degree giving zero. Within $U_D U_{2D}$ the multiplicity at weight $3D-2j$, $0\le j\le D$, is the number of solutions of $2i+3k=j$ minus the number for $j-6$, by Gaussian first differences below the width cap. This is one except at $j=1$, where it is zero. All the terms $j\ge2$ suffice by Clebsch–Gordan.
* For points $x,y$ and $m$ further points $T$, multiplying degree $k$ per point symmetric polynomials in $(x,y)$ by degree $p$ per point symmetric polynomials in $(x,y,T)$ spans every product of degrees $k+p$ on the pair and $p$ on the remaining points, separately symmetric. Here $k\ge m$ is sufficient. This is the binary multiplication lemma of [Binary.md, Section 1](../common-roots/Binary.md) for forms of degrees two and $m$.

## 2. Two or more threes and at least one smaller part

Suppose $s\ge2$ and $t+r>0$. Choose one distinguished site $H$ among $C_2$ if $t>0$, and among $C_1$ otherwise. Put
\[
        e=\begin{cases}2&t>0,\\1&t=0,\end{cases}
        \quad d=3-e,\qquad D=a-3,\qquad
        W=w(a-4),\qquad N=2D-2+p .
\]
We claim the following lower bound:
\[
                  P_{a+1,a}\succeq U_W\, U_J\,G(2,N),           \tag{3}
\]
where
\[
 J=p(s-1)+
 \begin{cases}
  1+(t-1)(p+t+r-1)+r(p+t+1)-2\mathbf1_{(t,r)=(2,0)},& t>0,\\
  2+(r-1)(p+r),&t=0 .
 \end{cases}                                                  \tag{4}
\]

### 2.1. Forcing an exchange

Take the factor $\Delta(Q)$ and, at every site $v$ of $C_1,C_2$ other than $H$, the factor
\[
                            \prod_{u\in Q}[u,v].
\]
The remaining degree at $Q$ is $D-s-(t+r-1)=p$. Use an arbitrary symmetric polynomial of this degree per point there. The remaining degrees at the ordinary square and singleton sites are respectively $D-s=p+t+r-1$ and $a-s-2=p+t+r$. Use symmetric coefficients on the remaining squares and alternating coefficients on the remaining singletons. At $H$ use degree $D+d$, and on $R_1,R_2,R_3$ use an arbitrary symmetric coefficient of degree $D$ per site. At $C_4$ allow an independent symmetric factor of degree $a-4$ per site. Its top string is $U_W$.

Assign the binary vectors $x,y$ to two of the cube sites, and $x,x,y,y$ to the split sites. Assume $[x,y]\ne0$ on a dense open set. All other output vectors are still free. The extra position of $Q$ cannot land at a split site by $\Delta(Q)$. The marked square and singleton positions cannot land there either, by the brackets. Thus exactly $H,R_1,R_2,R_3$ occupy the four split sites. If $t>0$ all singleton positions are forced to be singletons, and $R_4$ goes to a square site. Otherwise $R_4$ goes to a singleton. Denote the vector at this displaced site by $z$.

### 2.2. The local determinant calculation

After the forced transverse choices have been removed, the first three determinants have columns
\[
        \bigl(H\text{ if } k\le e\text{ else }z,\quad
                  R_1,\ldots,\widehat R_k,\ldots,R_3\bigr)
                       \qquad (k=1,2,3),
\]
up to a fixed reordering. The last determinant has $R_1,R_2,R_3$. In these three-row determinants the split coordinate at $z$ is set to zero. The others are the two binary rows and the split coordinate as usual. For fixed $z$ the reordering signs have no dependence on the assignment of the four split sites. When the displaced output site changes, permuting two square labels contributes sign squared, and permuting two singleton labels contributes one sign.

For $H=x$, the other directions are $x,y,y$. Summing the coefficient of the four split coordinates over the three possible positions of the other $x$ gives, up to a common nonzero normalization,
\[
                           [x,y]^{4-d}[z,y]^d .
\]
Indeed the degrees in $x,y,z$ are $4-d,4,d$, so invariance forces this form. For $x=(1,0),y=(1,1),z=x$ the three contributions with $x$ in $R_1,R_2,R_3$ are $2,2,4$ when $e=2$ and $0,2,2$ when $e=1$ with the displayed column orders. They can be obtained by choosing which one of the four split sites supplies the last row in each determinant, with each site chosen once, and multiplying the four signed brackets. Replacing $H=x$ by $H=y$ exchanges $x,y$ and consequently introduces sign $(-1)^d$ when the bracket is put back in the original order.

Let $L$ be any linear form. By the first binary fact in Section 1, the coefficient on $R_1,R_2,R_3$ evaluated at $(x,y,y)$, multiplied by the coefficient at $H=x$, can be chosen in linear combination to be
\[
                    [x,y]^2 f(x,y)L(x)^d ,
\]
where $f$ is **any** symmetric polynomial of degree $2D-2$ per point. Indeed after division by the square, multiplication of the $x$ degrees $D-2$ and $D+d$ is surjective, leaving degree $2D-2$ on $y$. The swapped evaluation is automatically the swapped function. Therefore the sum of the two evaluations, apart from common factors, contributes
\[
       [x,y]^{6-d} f(x,y)
          \left([z,y]^d L(x)^d+(-1)^d[z,x]^d L(y)^d\right).
                                                               \tag{5}
\]
For $d=1$ the parentheses equal $[x,y]L(z)$. For $d=2$ both terms have positive sign.

Write $S$ for the other $s-2$ cube vectors. The degree-$p$ polynomial on $Q$ is evaluated on $x,y,S,z$. By the second binary fact, since $2D-2\ge s-1$, we may now replace its product with $f$ by **arbitrary** separate symmetric factors of degrees $N$ per point on $x,y$ and $p$ per point on $S,z$. This is an identity of polynomials in the arguments. In particular it applies with the same coefficients simultaneously at every possible choice of $z$. Use the latter factor $\prod_{u\in S} L(u)^p\, L(z)^p$. The arbitrary factor on $x,y$ will supply $G(2,N)$.

### 2.3. Nonvanishing and rank for $t>0$

Let $Z_2$ be the list of $t$ square vectors and $Z_1$ the list of $r$ singleton vectors in the output. We write $z\in Z_2$ for the displaced square. At the other squares use $L^{p+t+r-1}$, and at the singleton group use $\Delta(Z_1)\prod_{v\in Z_1}L(v)^{p+t+1}$. In the resulting coefficient all bracket factors involving the cube sites are common. More precisely $\Delta(Q)$ gives the Vandermonde of the cubes and their brackets with $z$, while the marks at all other lower sites supply the brackets of the cubes with those sites as well as the brackets with $z$. After dividing out the common nonzero factors and the arbitrary $G(2,N)$ factor, the remaining polynomial is, up to a nonzero constant,
\[
 \begin{split}
 &\prod_{u\in S}L(u)^p\prod_{v\in Z_1}L(v)^{p+t+1}\\
 &\quad{}\times
   \sum_{z\in Z_2} L(z)^{p+1}
          \prod_{v\in Z_2\setminus z}L(v)^{p+t+r-1}
          \prod_{v\in (Z_2\setminus z)\cup Z_1}[z,v].
 \end{split}                                                    \tag{6}
\]
Singleton permutations have the compensating Vandermonde sign and the summands here have the same sign convention. The formula is nonzero for $t=1$. If $t+r>2$ and $t>1$, remove the common powers $L(z)^{p+1}$ at all the squares, then make one square a root of $L$. Only its summand survives and it is generically nonzero.

For $(t,r)=(2,0)$, (6) cancels. In this case replace the linear factor $L$ in (5) by an auxiliary form $L_1$ and at the one other square $v$ put $L(v)^p L_2(v)$. Alternate $L_1,L_2$ using a basis of the plane of linear forms. Then $L_1(z)L_2(v)$ becomes a nonzero multiple of $[z,v]$, so that the terms now **add** with a factor $[z,v]^2$. This lowers the degree in $L$ by two, as recorded in (4).

After this modification where needed, the degree in $L$ is $J$. The nonzero polynomial family in the free variables $S,Z_1,Z_2$ gives an equivariant map from $U_J$, injective by irreducibility. These variables are independent of $x,y$ and the fourth-power sites. The common factors divided out were nonzero polynomials and do not affect rank. This proves (3) when $t>0$.

### 2.4. Rank for $t=0$, $r=1,2$

Write $Z_1$ for the one or two singleton vectors. If $r=2$, the ordinary singleton $v$ contributes $L(v)^{p+2}$ besides its bracket factors. As in (6) the cube brackets are common. For $r=2$ the two assignments of $z$ have opposite determinant signs, compensated by the reversal of the bracket $[z,v]$. Divide out this common alternant and then specialize the two singleton vectors to the same vector $z$. This specialization is used only **after** division to prove a lower bound on rank. For $r=1$ there is just one assignment. In both cases, besides the independent fourth-power factor and the arbitrary factor in $G(2,N)$, the remaining family up to a constant is
\[
        \prod_{u\in S}L(u)^p\,L(z)^k
        \left([z,y]^2 L(x)^2+[z,x]^2 L(y)^2\right),
                 \qquad k=p+(r-1)(p+r).
\]
The variables $x,y$ also occur in this expression, so we check rank for **each fixed independent pair**. Put $z=\xi x+\eta y$. Apart from $[x,y]^2$ the last factors are
\[
       (\xi L(x)+\eta L(y))^k
                    (\xi^2 L(x)^2+\eta^2 L(y)^2).
\]
Since $k\ge1$, each monomial in $\xi,\eta$ of degree $k+2$ has coefficient a positive multiple of the matching monomial in $L(x),L(y)$. Including the $s-2$ free vectors of $S$ therefore supplies all monomials of degree $p(s-2)+k+2=J$ in the coefficients of $L$. Thus after evaluation at every such $x,y$ the map in the $U_J$ variable is injective. Any kernel vector of the tensor product with $G(2,N)$ must vanish upon evaluating the latter factor at every independent pair, and hence be zero. The independent factor on $C_4$ gives $U_W$ as before. This proves (3).

## 3. The case without smaller parts

If $t=r=0$, (2) gives $p=1$ and $s=a-3\ge2$. The upper bound $\mathcal B$ is $U_s$. Indeed the column lengths of $\rho$ from [Generators.md, Section 2](Generators.md) must be $a-1,2$ for the first two columns. The Frobenius condition gives $\rho=(a,3,1^{a-3})$. With $\beta=(1^s)$ the only varying intermediate row is the first, ranging from 3 through $a$. Thus the binary character is one string of length $s+1$.

Use $\Delta(Q)$ on $Q$ and any symmetric factor $g$ of degree $s$ per site on $R_1,R_2,R_3$. After extracting the coefficient in Section 1, the four remaining three-by-three minors contribute the common nonzero symmetric polynomial described in [Split-row.md, Section 3](Split-row.md). After division by this and the Vandermonde of the cube sites, the result up to a constant is
\[
                 \sum_{i=1}^4 F(u_i)\,g(u_1,\ldots,\widehat u_i,\ldots,u_4),
             \qquad F(u)=\prod_{\text{cube sites }v}[v,u] ,
\]
where the $u_i$ are the four split vectors. This is injective in $g$. Indeed $F$ ranges over binary forms of degree $s$ by factorization and for any fixed nonzero $F$ this map is multiplication in the symmetric algebra on $U_s$. By the first binary fact in Section 1, $G(s,3)$ contains $U_s$ since the deficit $j=s$ is at least two. This proves (1) here.

## 4. At most one three

Now $s\le1$. Under (2), $p\ge3$, since $p\le2$ would imply $t+r\le p+3$ and $a\le10$. Use as markers the $w=p-1$ fourth-power sites. At every square and singleton use the product of brackets with all fourth-power sites. Set the four split vectors to $x,x,y,y$ where $x,y$ are distinct directions among the fourth-power sites. This forces all singleton and square positions away from the split sites. Singleton positions have to receive singletons and all square positions then receive squares. The cube sites are as in Section 1. The split sites therefore give the ordinary four-minor coefficient $4[x,y]^4$ from [Split-row.md](Split-row.md). The square coefficient, and the singleton coefficient after taking out its Vandermonde, can be independently arbitrary, supplying
\[
                 G(t+s+r+1,t)\ G(t+3+s,r).
\]

At the fourth-power sites the remaining degree is $E=p+s-2$. For any $0\le e_0\le E$ with $E-e_0$ a multiple of four use $I_w^{(E-e_0)/4}$ times $L^{e_0}$ at each point, where $I_w$ denotes the symmetric degree-four cycle polynomial of [Split-row.md, Section 2](Split-row.md) and the power of $I_w$ is taken once on the group. This is nonzero for generic distinct real directions.

Choose an even $0\le h\le D=a-3$. For $s=0$ take on the four remaining sites a sum over perfect matchings of the product of the two matched brackets to power $h$ and include $L^{D-h}$ at each site. This is symmetric and nonzero at $x,x,y,y$ for generic $L$. It supplies degree $4(D-h)$ in $L$.

For $s=1$ take on the cube and $R_4$ the bracket to the largest odd power $k\le D$, with $L^{D-k}$ at both positions. On $R_1,R_2,R_3$ sum over the three choices of a single edge, taking its bracket to power $h$, with $L^{D-h}$ at its endpoints and $L^D$ at the other site. The resulting symmetric triple factor is nonzero at $x,y,y$ for generic $L$. Specialize the cube direction to $y$ to eliminate the term where $R_4$ receives $y$. The other term is nonzero. The total degree on these two groups in $L$ is $3D-2h+2((D-1)\bmod2)$.

In each case, the nonzero dependence on $L$ is equivariant and involves no square or singleton vectors after the common markers are divided out. Thus, separately for any one allowed choice of $e_0,h$,
\[
 \begin{split}
   P_{a+1,a}&\succeq U_{J_0}\ G(t+s+r+1,t)\ G(t+3+s,r),\\
   J_0&=w e_0+
    \begin{cases}
          4(D-h),&s=0,\\
          3D-2h+2((D-1)\bmod2),&s=1 .
    \end{cases}
 \end{split}                                                     \tag{7}
\]
No independence between different choices of $e_0,h$ is required.

## 5. Propagation by increasing the number of threes

Keep $p,t,r$ fixed with $t+r>0$ and increase $s$ by one starting at any $s\ge8$. Write $\mathcal B_s$ for the upper bound at $s$. We claim that its irreducible multiplicities simply translate,
\[
                 [U_{i+1}]\mathcal B_{s+1}=[U_i]\mathcal B_s
                       \quad(i\ge0),\qquad [U_0]\mathcal B_{s+1}=0.     \tag{8}
\]
Here are the branching details. Write $h_1=\rho'_1$, $h_2=\rho'_2$ for the first two column lengths of a possible constituent before restriction. As in [Generators.md](Generators.md),
\[
           h_1=s+t+r+c,\quad h_2=p+3-c,\qquad c\in\{0,1,2\}.
\]
In particular $h_2\ge2$, so the Durfee size must be two. The arms are $h_1,h_2-1$ and the rows are
\[
                     (h_1+1,h_2+1,2^{h_2-2},1^{h_1-h_2}).
\]
For $s\ge8$, $h_1-h_2=s+t+r-p-3+2c\ge s-4\ge4$. The upper bound on the first row of $\beta$ is three. The interval for the first intermediate row therefore has difference of endpoints $h_1-h_2$.

The other intervals have unchanged differences when $s$ increases. To see this without any padding ambiguity, the tails of $\rho,\beta$ each gain one bottom one. The bottom of $\beta$ has length $h_1-c$ in the sense of its number of positive rows, with at least eight final ones. The bottom of $\rho$ has at least four final ones. Insert a one into both lists after row $h_1-3$, leaving the local neighboring entries in the constant runs unchanged. More explicitly, row $h_1-3$ and row $h_1-2$ are both ones in both lists since $c\le2$. The interlacing intervals
\[
         \max(\rho_{i+1},\beta_i)\le\gamma_i
                          \le\min(\rho_i,\beta_{i-1})
\]
gain one forced interval $[1,1]$ there. Other than the first interval, the only further change that could occur at the top is the upper bound for $\gamma_2$, which is $\min(h_2+1,\beta_1)$ and is fixed. Thus empty systems remain empty and compatible ones correspond bijectively at the level of $c$. The ambient dimension constraint $h_1\le\ell(\beta)+2$ is preserved.

As in [Split-row.md, Section 1](Split-row.md), the character contributed by a compatible $c$ is $U_{h_1-h_2}$ times strings with sum of highest weights at most three. The first string has weight at least four. Increasing that weight by one therefore shifts every Clebsch–Gordan output up by one with unchanged multiplicity, proving (8).

For the lower bound (3), $W,J,N$ increase by $p-1,p,2$ respectively. If $U_i$ occurs in $U_W U_J$, then $U_{i+1}$ occurs in $U_{W+p-1}U_{J+p}$ by the endpoints and parity of the Clebsch–Gordan interval. All strings of $G(2,N)$ persist in $G(2,N+2)$, since their weights are $2N-4k$. Finally if $U_o$ occurs in $U_i U_l$, then $U_{o+1}$ occurs in $U_{i+1}U_l$. These operations are injective on the indices of summands contributing each multiplicity. Consequently checking (3) against (1) at $s=8$ suffices for every larger $s$.

## 6. Exact finite calculation

The remaining calculation is [exchange.py](exchange.py), with output [exchange.txt](exchange.txt). It loops over $0\le t\le39,\ 0\le r\le2,\ \max(1,t+r-3)\le p\le t+r+1$ with $t+r>0$ and $0\le s\le8$. The multiplicities of $\mathcal B$ are computed by the interlacing intervals in [width_four.py](width_four.py), as explained in [Generators.md](Generators.md).

* The 152 small profiles with $a\le10$ use that earlier finite certificate.
* For 1,080 profiles one of the choices in (7) suffices. The program loops through the allowed values until one choice works for every required type.
* For 3,985 profiles (3) suffices. At type $U_o$ the program sums over $i=|J-W|,|J-W|+2,\ldots,J+W$, counting $2N-4k\ge0$ in $[|i-o|,i+o]$ when $i+o$ is even. This is direct Clebsch–Gordan counting. All 580 starts at $s=8$ are included.
* For the other three profiles $(a,p,s,t,r)=(11,1,5,2,1),(11,1,6,1,1),(12,1,7,1,1)$, use the exact character $P_{a+1,a}=K_{a+1,a}-U_a K_{a,a}$, valid by [Incidences.md, Section 2](Incidences.md) with upper site count $a+1$. In fact $p\ge1$, at least two tail entries are at least two, and $|\nu|\ge a+1$. The program computes both terms in the dual model [weights.py](../common-roots/weights.py) with complements $(4,\beta)$ and $\beta$. The smallest available multiplicity among the required types in the three cases is 42,725.

This proves the proposed theorem using the stated finite computations and the prior draft lemmas. [placement.py](placement.py) checks the local signs and cancellations in Section 2 on small examples by summing over labelled site placements. The uncorrected case with two squares and no singletons gives zero in this test, while the alternating replacement gives a nonzero result. See [placement.txt](placement.txt). These coefficient checks are separate from the proof of the uniform rank statement.

## 7. An independent check of the three direct cases

[involution.py](involution.py) recomputes the full binary characters in the three fallbacks without using any determinant complement. Applied to each of those tails it checks the diagonal, the adjacent source and the adjacent target. Its values agree with the dual calculation. See [involution.txt](involution.txt).

Here is the other calculation. In the symmetric functions on the transverse alphabet alone apply $\omega(p_k)=(-1)^{k-1}p_k$, taking a transverse Schur function to the one of transposed shape. With binary variables $(1,v)$ and transverse variables $z_i$, the generating function for the transformed ordinary characters in outer degree $n$ at fixed inner degree $c$ is
\[
 \prod_{I\subseteq[4],\ |I|\le c}
 \prod_{j=0}^{c-|I|}
       \left(1-(-1)^{|I|}u\,z_I v^j\right)^{-(-1)^{|I|}},
 \qquad z_I=\prod_{i\in I}z_i .
\]
Indeed in the outer logarithm the $k$th power-sum term turns the transverse complete function of degree $l$ into $(-1)^{(k-1)l}$ times the elementary function on the $k$th powers. This follows immediately from the substitution on each power sum in its cycle expansion. Four transverse variables suffice for the transposes in this check.

Taking the logarithmic derivative in total transverse degree gives the recurrence used by the script. A nonempty subset $I$ of size $l$ and positive integer $k$ have coefficient $l(-1)^{(k-1)l}$, decrease the exponent at each index in $I$ by $k$ and outer degree by $k$, and multiply the remaining coefficient by $\sum_{j=0}^{c-l}v^{kj}$. Divide the result by the transverse degree. At degree zero the coefficient is Gaussian. The transverse Weyl denominator then extracts the transposed type. Finally undo the transpose on labels, apply the two binary-transverse denominator factors by removing two vertical strips, and take the binary first difference in the dominant range. This is the ordinary Weyl computation used for small cases in [full.py](../common-roots/full.py), with the weight table replaced by the four-variable recurrence.

The script evaluates at $v=2^{384}$ without rounding or truncation and unpacks after the transverse Weyl sum. Nonnegative digits at that stage are bounded by the dimension of the original symmetric power on two plus the number of rows of the transverse shape. This bound and divisibility in every recurrence are checked explicitly.
