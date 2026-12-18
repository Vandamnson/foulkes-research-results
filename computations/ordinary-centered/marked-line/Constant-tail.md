# All full-length shapes with a constant tail

Research draft, 13 December 2026. Characteristic zero. This argument is independent of the marked-line interpolation and awaits independent review.

**Theorem.** For $3\le a\le b$ and every partition
\[
                    (A,B,q^{a-2})\vdash ab,\qquad q\ge1,
\]
the ordinary multiplicity in $h_a[h_b]$ is at most the multiplicity in $h_b[h_a]$. There is no restriction on $q$ beyond being a valid part. In particular this covers the example that defeats the generation step in [Full-length.md](Full-length.md), Section 7.

## 1. Reduction to one binary module

Use $a$ letter coordinates and take $n$ site vectors of degree $c$ each. Polynomials symmetric in the sites afford $\mathrm{Sym}^n(\mathrm{Sym}^c\mathbb C^a)$. Keep the first two coordinates as binary and take transverse highest vectors of weight $(q^{a-2})$ in the remaining letters, invariant under adding binary linear combinations to the transverse coordinates. Denote this space by $B_{n,c}(q)$. By the parabolic highest-vector argument, its multiplicity of $U_{A-B}=\mathrm{Sym}^{A-B}\mathbb C^2$ is exactly the required Schur multiplicity when $A+B=nc-(a-2)q$ and $A\ge B\ge q$. Indeed the invariants of the parabolic radical in any irreducible form one irreducible Levi module since a Levi highest vector there is already a full highest vector.

On $a$ sites, the full determinant to power $q$ divides every such vector. This follows from initial minors in the tableau realization, or from twisting the square matrix Cauchy decomposition by the determinant to remove $q$ full columns. The remaining polynomial is purely binary, of degree $b-q$ per site, with site permutation character $\operatorname{sgn}^q$. In odd parity divide further by the binary Vandermonde $\Delta$, the product of all pair brackets, leaving a symmetric polynomial. Conversely multiplication by these factors restores exactly the desired space. Therefore, with $V=U_a$,
\[
 B_{a,b}(q)\simeq
 \begin{cases}
       \mathrm{Sym}^{b-q} V, &q\text{ even},\\
       \mathrm{Sym}^{b-q-a+1} V, &q\text{ odd}.
 \end{cases}                                                    \tag{1}
\]
A negative exponent gives zero. The binary identification follows from factoring a degree-$a$ form into linear factors. Degree $l$ in its coefficients gives all symmetric polynomials of degree $l$ in each of the $a$ factors by injectivity and the common dimension $\binom{l+a}a$.

In the target, keep inner degree $a$ fixed. The graded algebra in the number of sites is the symmetric algebra on $\mathrm{Sym}^a\mathbb C^a$, with multiplication given by symmetrizing disjoint sites. In particular it has no zero divisors. Multiplication by any nonzero binary invariant in $B_{n,a}(q)$ embeds $\mathrm{Sym}^{b-n}V$ into $B_{b,a}(q)$ for $b\ge n$. For even $q\le a$ it suffices more generally to find an injection $\mathrm{Sym}^{a-q} V\to B_{a,a}(q)$ whose products by $\mathrm{Sym}^{b-a}V$ have the desired rank. Section 2 gives a direct argument in this range avoiding that rank question.

## 2. Even $q\le a$

Write $d=b-a$, $p=a-q$. The diagonal and $p=0$ are immediate from equality and multiplication by the determinant power, respectively. Suppose $d,p>0$. Multiply a polynomial of $S_p\otimes S_d$, $S_i=\mathrm{Sym}^i V$, by $D(X)^q$, with $D$ the full determinant on $a$ sites $X$. Here $S_p$ is realized on the $a$ binary projections, of degree $p$ per point, and $S_d$ on $d$ further binary points $W$, of degree $a$ per point. Symmetrize all $b$ sites.

Evaluate on multisets supported on $a$ linearly independent vectors. The determinant forces one of each into $X$, and all surviving summands agree since $q$ is even. Thus the rank is at least the rank of restricting every $W$ point to the set of $X$ points. The binary projections of the independent vectors may be generic. In particular this restriction has kernel exactly $S_{p-1}\otimes S_{d-1}$ embedded by the incidence form. Indeed on the projective space of binary degree-$a$ forms $f$ up to scalar, evaluation on distinct roots has kernel the line of $f$ itself in $V$. For the quotient $Q$ by the tautological line, the sequence
\[
  0\to S_{d-1}\mathcal O(p-1)\to S_d\mathcal O(p)
        \to (\mathrm{Sym}^d Q)\otimes\mathcal O(p)\to0
\]
is exact by local splitting. A quotient section vanishing on the dense locus of distinct roots is zero. Taking global sections on the left proves the kernel statement.

We need $S_p S_d-S_{p-1}S_{d-1}\succeq S_{p+d}$, where juxtaposition denotes tensor product. Ordinary multiplication $S_p S_d\to S_{p+d}$ is onto. It suffices to embed $S_{p-1}S_{d-1}$ into its kernel. Use coefficient variables $x,y\in V$ and the invariant pairing $(\ ,\ )$ on $V$. For odd $a$ multiply by the alternating form $(x,y)$. For even $a$ the pairing is symmetric and $p$ is even. Put $r=p-1$ and send $F$ to
\[
                  (x,y)F-\frac{(x,x)}r D^{x}_y F,
\]
with derivative in the $x$ variable along $y$. This vanishes at $x=y$. For generic $y$, normalize $(y,y)=1$ and write $x=zy+Z$ with $Z$ orthogonal to $y$. A kernel polynomial would satisfy $(z^2+(Z,Z))F'=rzF$ as a polynomial in $z$. At a simple root of the generic quadratic a nonzero solution has order $r/2$, impossible for odd $r$. This proves injectivity and the comparison.

## 3. Odd $1\le q\le a+1$

The key is a binary invariant at the first possible nonzero degree $b_0=a+q-1$ of (1). Put
\[
                  r=q-1,\qquad k=a-r.
\]
Use three disjoint ordered groups $C,P,R$ of sizes $k,r,r$ respectively. Write $D(C,P)$ for the full determinant on the concatenation and $[x,y]$ for the bracket in the first two letters. Take the full site symmetrization of
\[
       D(C,P)^{\,r} D(C,R)\,
       \Delta(C)\Delta(R)
       \prod_{i=1}^r [P_i,R_i]^{\,k}.                           \tag{2}
\]
The determinant factors give transverse weight $(q^{a-2})$. All factors are invariant under the binary special linear group and the shears. The degree of a point of $C$ is $r+1+k-1=a$, of $P$ is $r+k=a$, and of $R$ is $1+r-1+k=a$ whenever the group in question is nonempty. The case $r=0$ directly gives the full determinant times the Vandermonde.

For $r>0$ evaluate on $a$ independent vectors of which $k$ occur once and the remaining $r$ twice. Each nonzero determinant must receive one of each direction. The singletons must therefore lie in $C$, filling it, and each repeated direction occurs once in each of $P,R$. A permutation of $C$ changes the two alternating contributions $D(C,R)$ and $\Delta(C)$ by the same sign. A permutation of $R$ similarly gives two signs. The determinant on $C,P$ is raised to the even power $r$. Thus, up to a common nonzero numerical and determinant factor and the two Vandermondes, the sum is the permanent
\[
                  \operatorname{per}\big([z_i,z_j]^k\big)_{i,j=1}^r
\]
on the binary projections of the repeated vectors. For $k=0$ this is $r!$. For $k>0$ specialize half the $z_i$ to $(1,0)$ and half to $(0,1)$. Only permutations interchanging the halves contribute. The value is $(-1)^{kr/2}((r/2)!)^2$. This specialization tests the permanent alone. Consequently it is nonzero for generic projections, where the two Vandermondes are also nonzero and the full vectors can be completed to a basis. This proves (2) survives symmetrization. Multiplication in the target now gives (1) at every $b\ge b_0$.

## 4. Larger last parts

For completeness use the rectangular invariant argument of the earlier local [rectangles-and-first-row.txt](../../ordinary-1015/rectangles-and-first-row.txt). For every even $N\ge a$, $\mathrm{Sym}^N(\mathrm{Sym}^a\mathbb C^a)$ contains $\det^N$.

Here are details with explicit nonvanishing tests. At even $a$ take $N$ sites in cyclic order and an $a$-point determinant starting at each of the first $N/2$ positions in the step-two order $1,3,\ldots,N-1$. Square each determinant. Each point occurs in $a/2$ such windows and the product is nonzero after averaging by evaluation on real points in general position.

At odd $a$ use induction on $N$, with $a=1$ immediate and allowing all dimensions at each smaller degree. For $a<N<2a$, rectangular complementation identifies the multiplicity with that for dimension $N-a$ and the same $N$. Indeed in the matrix Cauchy decomposition on $N$ sites the multiplicity is the site permutation invariant dimension of the weight $(a^N)$ in $\mathbf S_{(N^a)}\mathbb C^N$. Dualizing and twisting by $\det^N$ complements the rectangle and sends the weight to $((N-a)^N)$, preserving invariant dimensions since $N$ is even. In this new dimension $N>2(N-a)$, so the product step below uses only smaller degrees.

For $N=2a$ use the design underlying [Bürgisser and Ikenmeyer, Proposition 3.24(2)](https://arxiv.org/pdf/1511.02927#page=15). Choose $a$ different complementary pairs of $a$-subsets of a $2a$-set. There are enough since $\binom{2a}a\ge2a$. Assign the $2a$ subsets thus chosen to the $2a$ sites, one per site. Form one determinant for each element of the ground set, using the sites whose assigned subset contains it. There are $a$ such sites and each site participates $a$ times. In the symmetrization evaluate on two copies of each basis vector. To survive, the two sites with a common basis vector must receive disjoint subsets and thus form a complementary pair. Every surviving assignment differs only by a common permutation of the basis directions or interchange of identical copies. The $2a$ determinant signs multiply to one, so there is no cancellation. For $N>2a$ multiply invariants of the smaller even degrees $a+1$ and $N-a-1$ in the target algebra. This completes the induction.

For even $q>a$ take $N=q$ and multiply this invariant by the binary subalgebra, as in Section 1. For odd $q>a+1$ multiply the $q=1$ invariant of Section 3 by the rectangular invariant for $N=q-1$. This has the required degree $a+q-1$ and transverse weight. Equation (1) concludes the proof.

The independent checks in [constant.py](constant.py) compute the unaveraged sum over distinct multiset orderings at small sizes and compare a selection of ordinary multiplicities. The next section treats a further special case.

## 5. A nonconstant extension at the first contributing degree

The same construction proves another ordinary comparison without any generation hypothesis. Suppose
\[
 3\le q\le a-1\ \text{odd},\quad
 1\le s\le q-1,\quad b=a+q-1-s,\quad
 \nu=((q+1)^s,q^{a-2-s}).
\]
Assume $q-1-s\ne1$ and at least one of $a,s$ is even. Then the ordinary comparison holds for every partition $(A,B,\nu)$ of $ab$.

Here we use the interpolation lemma of [Marked-line.md](Marked-line.md) also with alternating sites. Its proof commutes with site permutations and therefore applies verbatim to alternating input and output, with the symmetric condition replaced by alternation. On $n$ sites of degree $l$ in that alternating model, a single transverse column of height $s$ gives
\[
        \mathrm{Sym}^{l+s-n+1} U_n\ \otimes\ \wedge^s U_{n-3}.
                                                                    \tag{3}
\]
Indeed divide the alternating black polynomial by the black Vandermonde. The latter contributes order one at each pair and alternating marks supply order at least $|T|-1$ at a collision of the marks in $T$. Thus the residual polynomial has no further conditions. Its black degree is $l+s-n+1$. The transverse multiplicity can equivalently be realized by the transverse highest vector of shape $(1^s)$ in $s$ letters. This proves (3) whenever $n\ge s+2$ and $s\ge1$.

Strip $q$ full determinants in the source. We obtain alternating binary sites with this additional transverse column at $n=a$, $l=a-1-s$. The source module is therefore $\wedge^s U_{a-3}$. This is the earliest degree with nonnegative black exponent in (3).

Put $k=a-q+1\ge2$, $h=q-1-s$, $n=k+s=a-h$. Modify (2) as follows.

* Use groups $C,P,R$ of sizes $n,h,h$. Keep the two determinants with exponents $q-1,1$.
* In place of $\Delta(C)$ take any alternating site polynomial on $C$ of degree $k-1$ with one transverse column of height $s$, using the first $s$ transverse letters. By (3) these choices afford $\wedge^s U_{n-3}$.
* Keep $\Delta(R)$ and the $h$ matched brackets to power $k$. Multiply by an arbitrary symmetric binary polynomial on $R$ of degree $s$ per point, affording $\mathrm{Sym}^h U_s$. For $h=0$ use scalar factors.

The degree on $C$ is $q+k-1=a$, on $P$ it is $q-1+k=a$, and on $R$ it is $1+h-1+k+s=a$. The transverse weight is $\nu$. Evaluating the symmetrization on $n$ singleton and $h$ repeated directions gives exactly the same determinant signs as before. The new factor on $C$ alternates in place of its Vandermonde. The permanent on $h$ labels is nonzero because either $h$ is even, using the earlier two-group test, or $k$ is even, in which case real distinct projections yield a positive summand from any derangement when $h\ge2$. The exclusion of $h=1$ is essential for this construction since the one-entry permanent then vanishes. At $h=0$ the comparison is equality.

After removing the common nonzero polynomial factors, the result is the product of the chosen polynomial on the singleton vectors with the chosen binary polynomial on the repeated vectors. Those two sets are independent on a dense open, proving joint injectivity on the tensor product. The target therefore contains
\[
       \wedge^s U_{n-3}\otimes\mathrm{Sym}^h U_s
             \simeq \mathrm{Sym}^s U_{n-2-s}\otimes
                     \mathrm{Sym}^s U_h
             \succeq \mathrm{Sym}^s U_{a-2-s}
             \simeq \wedge^s U_{a-3}.
\]
The exterior identities divide by a Vandermonde and the middle symmetric identity uses binary factorization. The inclusion follows by multiplying forms pointwise at $s$ sites. More explicitly, on unordered $s$ points this is ordinary multiplication of coefficient polynomials of degrees $n-2-s$ and $h$, which is onto in degree $a-2-s$. Semisimplicity reverses the surjection. This proves the comparison for the stated range with $h\ne1$. The injection at this single degree does not on its own imply freeness over the binary polynomial algebra. Section 6 proves freeness under additional hypotheses by a different evaluation.

## 6. Independence over binary polynomials for a family of nonconstant tails

**Theorem.** Suppose $7\le q\le a-1$ is odd and $1\le s\le q-3$. For
\[
          \nu=((q+1)^s,q^{a-2-s})
\]
the ordinary comparison holds for **all** $b\ge a$ and all valid first two parts. This includes odd $a$ and odd $s$ together. No parity assumption on $b$ is needed.

Use $r=q-1\ge6$, $k=a-r\ge2$, $h=r-s\ge2$, $n=k+s$, and $b_0=a+h$. By (3) and determinant removal the binary source equals
\[
              \mathrm{Sym}^{b-b_0}U_a\otimes\wedge^s U_{a-3}.    \tag{4}
\]
The negative range gives zero. Take precisely the symmetrized polynomials of Section 5 at $b_0$ with the indicated change in hypotheses. We will prove that the image of the whole parameter space
\[
             \mathcal P=\wedge^s U_{n-3}\otimes\mathrm{Sym}^h U_s
\]
remains injective after setting all purely binary generators of the target symmetric algebra to zero. Consequently its products by the binary subalgebra are free. Indeed write the polynomial algebra in the purely binary generators and all other generators. In any relation with binary coefficients, look at the least binary degree among its nonzero coefficients. This gives a relation among the reduced images, which are linearly independent. By the final inclusion of Section 5 this proves (4) embeds into the target at every degree.

### 6.1. Separate the sites with one transverse letter

Setting the purely binary generators to zero retains the components of a symmetric site tensor with positive transverse degree in **every** site. This follows by using the monomial basis of $\mathrm{Sym}^a\mathbb C^a$ in the outer symmetric algebra. Among these components keep precisely degree one in the final $h$ sites, now called $R$, and degree at least two in each of the other $a$ sites, called $X$. Each originally designated $R$ site has transverse degree at most one. Hence every surviving term uses the last $h$ sites in that role.

Write a site as $(u_i,T_i)$ with binary and transverse projections. Up to a constant independent of the parameters, before imposing the lower bounds on $X$ the surviving expression is
\[
                   D(X)^r\,P(X,R).
\]
Here $D(X)$ is the full determinant, since $C$ and the group called $P$ in Section 5 together exhaust $X$ and $r$ is even. To avoid a conflict of notation denote that group in this section by $J$. For a simple parameter $A\otimes B$ the second factor is
\[
 P(X,R)=\Delta(R) B(R)
     \sum_{\substack{C\subset X\\|C|=n}}
       D(C,R_T)\, A(C)\,
       \operatorname{per}\big([u_i,u_j]^k\big)_{i\in J=X\setminus C,\,j\in R}.
                                                                    \tag{5}
\]
In $D(C,R_T)$ replace each $R$ site by $(0,T_j)$. Both determinants with the alternating partners have paired signs, so arbitrary internal orders of $C$ and $R$ give the same result. The independent permutations of the matched brackets yield the indicated permanent. All subsets have the same positive counting factor. The alternating polynomial $A$ uses the first $s$ transverse letters once each and $B$ is purely binary. Any monomial of $A$ uses distinct sites for its $s$ transverse letters, by column alternation of those letters. Equivalently, with a repeated site the coefficient is fixed by the exchange of two transverse letters and is also alternating. Thus $P$ has transverse degree at most two in each $X$ site.

### 6.2. The factor $P$ detects every parameter

The coefficient of any fixed assignment of the $s$ transverse letters to different sites in $A$ determines $A$. All such assignments are related by site permutations, since $A$ alternates. Equivalently, this coefficient on a chosen set of $s$ sites is an alternating determinant of their first $s$ transverse coordinates times a binary coefficient. As a function of arbitrary binary projections, that coefficient is an injective linear test on the first parameter factor.

For $s\ge2$, take the $T_j$ for $R$ to be independent, spanning a space containing the first two transverse coordinate vectors. Fix $n$ sites in $X$. In (5) take degree two in a chosen $s-2$ of these, degree one in the other $n-s+2$, and zero outside. Every selected site must belong to $C$, so $C$ is fixed. At two degree-one sites set the transverse vectors to the first and second coordinate vectors. They cannot be used transversely by $D(C,R_T)$, forcing the two binary columns of that determinant there. These two sites and the $s-2$ double sites use all the transverse slots in $A$. This extracts exactly the coefficient described in the preceding paragraph, times the binary bracket of the two selected sites and transverse determinants that are generically nonzero. Indeed the other $n-2$ transverse vectors can be independent modulo the span of $R_T$, and the $s-2$ double sites can simultaneously have independent projections onto coordinates $3,\ldots,s$. Each is a nonempty open condition. The permanent between the disjoint $J$ and $R$ groups is nonzero as a polynomial, as seen by using one common binary direction on $J$ and a different one on $R$.

For $s=1$, use $R_T$ spanning the first transverse coordinate vector and choose one site $i$ with that vector. Select transverse degree one there and on $n-2$ other fixed sites, collectively $S$, and zero elsewhere. The determinant must use $i$ as a binary column, so $A$ takes its unique transverse letter there. The determinant uses the transverse coordinates of $S$ and its second binary column is a single further site $j$ chosen among the $h+1$ remaining sites. In (5) specialize all these $h+1$ binary vectors to the same vector $z$. All choices give identical contributions, as is seen by ordering $C$ as $i,j,S$. The $A$ coefficient is tested at arbitrary independent binary arguments $u_i,z,(u_l)_{l\in S}$. The determinant contributes a nonzero transverse factor times $[u_i,z]$, and the permanent contributes $h!\prod_{l\in R}[z,u_l]^k$. This specialization is applied only to the factor $P$.

In both cases the remaining test on $B$ is its value on independent binary arguments in $R$. All other multipliers are common nonzero polynomials. The tensor product of the two injective coefficient tests in independent sets of arguments is injective. Thus (5) detects arbitrary linear combinations of parameters.

### 6.3. A determinant power preserves detection under the degree projection

It remains essential to check that projecting $D(X)^rP$ to transverse degree at least two per $X$ site has lost no information. This argument applies to any polynomial $P$ of transverse degree at most two per $X$ site.

Independently rescale $T_i$ to $T_i/z_i$ for $i\in X$ and clear each denominator by $z_i^{r+2}$. This gives $\widehat D^r\widehat P$, where
\[
 \widehat D=\det\big((z_i u_i,T_i)_{i\in X}\big),\qquad
 \widehat P=\Big(\prod_{i\in X} z_i^2\Big) P((u_i,T_i/z_i)_{i\in X},R).
\]
The degree projection retains exactly the image in the ring with $z_i^{r+1}=0$ for all $i$. It suffices that multiplication by $\widehat D^r$ there be injective on the span of monomials with exponents at most two, for generic numerical $u_i,T_i$. This is a full column rank condition.

Partition the $a\ge8$ indices into two groups of sizes at least three. Use binary vector $(1,0)$ in one group and $(0,1)$ in the other. For the $a-2$ transverse rows take bases of the sum-zero row subspaces within the two groups, extended by zero. Then $\widehat D$ is a nonzero multiple of the product of the two group sums of the $z_i$, by reducing the first two rows modulo the transverse rows.

In a group of $j\ge3$ variables, multiplication by the $r$-th power of their sum is injective from degree $l$ to $l+r$ when $2l+r\le jr$. Indeed identify each truncated factor with the binary string $U_r$ where $z^i$ has weight $r-2i$, the lowering operator multiplies by $z$ and the raising operator sends $z^i$ to $i(r-i+1)z^{i-1}$. The sum acts as the tensor lowering operator and the stated inequality is the injective range on every string. Here $l\le2j$ and $4j+r\le jr$ for $r\ge6,j\ge3$. Taking tensor products gives the required injection at this specialization, hence generically.

If the original projected expression is zero as a polynomial, then for generic $u_i,T_i$ we get $\widehat P=0$. Specializing all $z_i=1$ gives $P=0$ by density. This argument does not require the specializations used to test (5) to be points of full rank for the degree projection. Section 6.2 now proves the desired independence.

An example in [projected.py](projected.py) computes a nonzero retained coefficient and checks the full parameter rank for $a=8,q=7,s=2$. This finite calculation is independent of the general string argument.
