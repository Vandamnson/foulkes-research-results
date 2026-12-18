# Odd third parts and missing boxes in ordinary Foulkes

Local research draft, 13 December 2026. Characteristic zero. Independent mathematical review is pending. This is a partial comparison, with no assertion about the rank of any specific map between the two plethysms.

## 1. Statement

Let $b=a+d$, $d\ge1$. Pad a partition $\lambda$ of $ab$ with zeros to length $a$. A partition with more rows has zero source by Pieri. Put
\[
 q=\lambda_3,\qquad M=\sum_{i=3}^a(q-\lambda_i),\qquad
 L=dq,\qquad P=M+L,\qquad K=P/L.
\]
Thus $M$ counts the missing boxes in the last $a-2$ rows of the rectangle of width $q$.

**Theorem.** Suppose $q\ge3$ is odd. The source multiplicity is zero if $M<q-d-1$. Otherwise a sufficient range for the ordinary comparison is
\[
                   L\ge65,\qquad a\ge P(6000K)^{4K}.            \tag{1}
\]
In this range
\[
                 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
\]
There is no further restriction on the first two rows or on the pattern of missing boxes. Section 6 gives a stronger finite test. The uniform constants in (1) are deliberately large.

For example, for any fixed $C$ and along sequences with $M\le C d q$, $dq\ge65$ and $dq=o(a)$, the comparison holds eventually. At the adjacent gap and $M=q$ this includes a missing last row as well as arbitrary redistributions of those missing boxes. When $d$ grows, even the number of entirely missing rows can grow. These are multiplicity comparisons. They do not require the source to be positive.

The argument represents missing boxes by dual vector variables. The sign from the odd determinant twist forces a large exterior power on the untouched sites. In the target we use configurations with a single dual variable at each occupied site and retain many independent vectors after imposing two linear relations. Ordinary binary representation theory then compares all first two rows at once.

## 2. A model with two ordinary letters and dual variables

Use outer degree $n$, inner degree $c$, with $c\ge q$ in the model below. Let $\alpha=(A-q,B-q)$ where $A=\lambda_1$, $B=\lambda_2$. Reverse the list $q-\lambda_i$ for $3\le i\le n$ and omit zeros to get $\beta$, of length $p\le n-2$. Put $m=|\beta|$. Write $U_j=\mathrm{Sym}^j\mathbb C^2$.

Use matrices $X=(u_1,\ldots,u_n)$ and $Z=(z_1,\ldots,z_n)$ with two and $p$ rows respectively. Take polynomial functions on
\[
                   \mathcal Y=\{XZ^\mathsf t=0\}.                \tag{2}
\]
For the letter action take the formal polynomial variables as positive letters within each of the two alphabets. The slot action on the two arrays is by $g$ and $g^{-\mathsf t}$ on the right, $g\in\mathrm{GL}_n$. Use torus weight $(c-q)^n$ in the slots, so the difference between binary and dual degrees is $c-q$ at each site. Require the sign character of slot permutations. Take highest vectors of type $\beta$ on the $Z$ letters. The result is a binary space, denoted $H(n,c,\beta)$. For $p=0$ omit $Z$ and the equations.

**Lemma.** The multiplicity of $U_{A-B}$ in this space is $[s_\lambda]h_n[h_c]$, for the indicated $n,c$ and $|\lambda|=nc$.

Here are details of the rational highest-weight calculation. A polynomial in the entries, modulo vanishing on (2), decomposes by bidegree into finite-dimensional representations. For simultaneous highest vectors of the two letter groups and the slot group, the basic leading minors are those of the first rows and first columns of $X$ and those of the first rows and **last** columns of $Z$. A product of these minors for shapes $\alpha,\beta$ has letter weights $\alpha,\beta$ and slot highest weight
\[
         (\alpha_1,\alpha_2,0,\ldots,0,-\beta_p,\ldots,-\beta_1).
\]
It is nonzero on (2). It spans the joint highest line for these letter weights. For a direct proof, column operations adding earlier columns of $X$ to later ones act by the opposite inverse operations on $Z$. Together with lower unitriangular row operations, they reduce $X$ to its two leading diagonal pivots on the open set of nonzero leading minors. Now (2) forces the first two columns of $Z$ to vanish. Operations within the remaining columns and the allowed row operations reduce $Z$ to its reverse diagonal pivots. The independent letter weights determine the powers of all pivots, giving uniqueness. This open set is dense. Full row rank of $X$ defines an irreducible open with vector space fibers in $Z$, and any deficient $X$ can be approximated with $Z$ fixed, since its row space can be completed inside the annihilator of $Z$ of dimension at least two. The additional pivot conditions give a nonempty open therein. This also proves the assertion with empty alphabets. The row operations described here act by substitutions adding higher priority letters to lower ones.

It follows by semisimplicity that the joint letter highest space is the irreducible slot representation with the displayed weight. Tensoring with $\det^q$ gives $\mathbf S_\lambda\mathbb C^n$, shifts the slot weight to $(c^n)$ and changes the required sign into invariance. Matrix Cauchy decomposition at weight $(c^n)$ with permutation invariants gives precisely the ordinary plethysm multiplicity. The binary total degree $n(c-q)+m$ fixes $A+B-2q$, so no extra binary types enter when restricting to $\mathrm{SL}_2$.

In the source, $\beta$ has size $M$. In the target it becomes $\beta^+=(q^d,\beta)$ of size $P$. We compare the spaces for the fixed third and later rows. All subquotient arguments use semisimplicity in each finite bidegree, including the torus weight invariant under permutations.

## 3. Source estimate

In the source put $l=a+d-q$. For the zero assertion, if $l<0$ the total size alone gives $M\ge a(q-b)\ge q-d-1$, so there are no eligible partitions. Take $l\ge0$. Let $j$ be the number of sites with positive dual degree. Before imposing (2) there are $a-j$ sites with binary degree $l$ and no dual letters, forcing an exterior power of $U_l$ by the sign. Hence $j\ge q-d-1$ and $j\le M$, proving vanishing when claimed. For the estimates assume $a\ge P$ and $M\ge q-d-1$.

The largest possible binary highest weight is at most
\[
                   Z_*=(2M-q+d+1)a-M^2.                        \tag{3}
\]
At occupied degree $j$ the exterior factor has top $(a-j)(j+d-q+1)$. The remaining binary degree is $jl+M$. The sum increases with $j\le M\le a$, giving (3).

Put $f^\beta=\dim[\beta]$, the number of standard tableaux of shape $\beta$. Define $C(M,j)=\binom{M-1}{j-1}$ for $M\ge1,j\ge1$, $C(0,0)=1$, and zero in all other cases. An upper bound for the **entire binary dimension** is $f^\beta B$ with
\[
 B=\sum_{j=0}^{M}\binom{l+1}{a-j}\ C(M,j)\
                           \frac{(l+M+1)^j}{j!}.               \tag{4}
\]
Indeed, for a profile with $m_i$ occupied sites of dual degree $i\ge1$ and $\sum m_i=j$, the occupied factor is
\[
              \bigotimes_{i\ge1}\wedge^{m_i}
                          (U_{l+i}\otimes\mathrm{Sym}^i\mathbb C^p).
\]
This follows by induction from the stabilizer of the profile, or by signed symmetrization. Exterior Cauchy gives for each factor the terms
$\mathbf S_\rho U_{l+i}\otimes\mathbf S_{\rho'}(\mathrm{Sym}^i\mathbb C^p)$ for $\rho\vdash m_i$. By the hook-content formula
\[
        \dim\mathbf S_\rho U_{l+i}
       \le f^\rho (l+M+1)^{m_i}/m_i!.
\]
Indeed $i+m_i-1\le i m_i\le M$ for a nonempty group. On summing with weights $f^\rho=f^{\rho'}$, the transverse representations give $\bigotimes_i(\mathrm{Sym}^i\mathbb C^p)^{\otimes m_i}$ by Schur–Weyl duality. This is a summand of $(\mathbb C^p)^{\otimes M}$, so its $\beta$ multiplicity is at most $f^\beta$. The sum of $j!/\prod m_i!$ over profiles is $C(M,j)$ by ordered compositions. Multiplying by the unoccupied dimension proves (4). Passing to (2) can only decrease this bound.

## 4. Independent polynomials in the target

Put
\[
      u=P-q-d+1,\qquad R=a+d-P,\qquad V=a-q+1 .
\]
Use a profile with $P$ sites of dual degree one and $R$ sites of dual degree zero. The unoccupied factor is
\[
              \wedge^R U_{a-q}\simeq\mathrm{Sym}^u U_R.          \tag{5}
\]
The identity follows by dividing an alternating polynomial by its Vandermonde. On the $P$ occupied sites let $W_z$ be the space of alternating polynomials of binary degree $z$ at each site, multilinear in the dual vectors, highest of type $\beta^+$, restricted to (2) on these $P$ sites. Assume $P\ge p+d+2$. Then
\[
                 \dim W_z\ \ge\
                 f^\beta\binom{\lfloor z/3\rfloor+1}{P}.       \tag{6}
\]
The binomial is zero when there are too few exponents.

To prove this, before restriction choose $P$ distinct exponents from $0,3,\ldots,3\lfloor z/3\rfloor$ in affine binary coordinates $u_i=(1,x_i)$. Homogenize in each site. Attach any highest multilinear polynomial on the dual vectors of type $\beta^+$ and alternate simultaneously. These tensors are independent since the ordered vector of exponents distinguishes the permutation. There are $f^{\beta^+}\ge f^\beta$ choices per set of exponents. For the inequality one can extend standard tableaux from the subdiagram $\beta\subseteq\beta^+$, filling new cells in a fixed admissible order.

Now solve $\sum_i z_i=0$, $\sum_i x_i z_i=0$ for the final two dual vectors. After multiplying by $(x_P-x_{P-1})^2$, each substituted multilinear coefficient has degree at most two in each $x_i$. The boxes of exponents contributed by distinct ordered multiples of three are disjoint. Thus a relation on (2) implies that every original dual coefficient separately vanishes on this solution set. A nonzero multilinear dual coefficient cannot do so. On the full incidence variety with $P\ge p+d+2$ every dual array is allowed since its annihilator has dimension at least two. The locus of nonzero first binary coordinates and independent last two binary columns is dense by the irreducibility argument above. Normalize each binary vector to $(1,x_i)$ there by simultaneous inverse rescaling of its dual vector. The dual coefficient only changes by a nonzero scalar. This proves (6).

In the target $H(b,a,\beta^+)$ the full sign projection contains a space of character at least (5) times $W_V$. To check the lower bound, use representatives of the latter space and alternate over all $b$ slots, then specialize the dual variables to zero on the last $R$ sites. Only the indicated occupied support survives. Evaluation on the solution set for the first $P$ sites leaves the unoccupied binary variables completely free. Thus all parameters are recovered. Equivalently this restriction has the displayed tensor product in its image. This avoids any assumption that different profiles survive independently.

We will use the following shift rule. From any copies of $U_y$ in $W_z$, we obtain at least that many copies of $U_{y+P v}$ in $W_V$ whenever $0\le v\le V-z$ and $V-z-v$ is a multiple of four. Multiply a highest vector by the product of the first binary coordinate to power $v$ at every site and a symmetric invariant of degree $V-z-v$ per site. A degree-four invariant exists on every set of at least two points by symmetrizing fourth powers of brackets on disjoint pairs and a squared Vandermonde on one triple if needed. It is nonzero on generic real points. These multipliers are nonzero on the irreducible incidence variety, so highest vectors remain independent. The same shift by $s v$ holds on ordinary symmetric polynomials of $s$ points when multiplied by the pure binary product alone.

## 5. An interval from the unoccupied sites

Choose an odd $e\ge5$, put $j_0=(e+1)/2$, $s=u-e\ge1$, and set
\[
          F=R-2s-2,\quad A_0=(j_0-1)(R-2)-2s,\quad
                         B_0=j_0(R-2)-2s+2.
\]
For nonnegative degrees we use
\[
       \mathrm{Sym}^u U_R \succeq
                U_{A_0}\otimes U_{B_0}\otimes\mathrm{Sym}^s U_F. \tag{7}
\]
This is the two-cluster calculation of [Overlap.md, Section 6](../double-overlap/Overlap.md). Here are the details. Use columns of $s+2$ points, then $j_0-2$ pairs, then one point. Multiply Vandermonde squares within the columns, times freely chosen symmetric forms of the remaining degrees $F,R-2,\ldots,R-2,R$ in the respective columns. Symmetrize. Evaluate at one point repeated $j_0$ times, a second repeated $j_0-1$ times and $s$ further singletons. No column can repeat a point. This determines each column's set and all surviving terms agree. After removing the common Vandermondes the remaining products span the right side of (7).

For the spanning assertion, on nested sets of $v+w$ and $v$ binary points the symmetric products of degrees $l,m$ per point span all separately symmetric degrees $l+m,l$ on the complementary groups if $m\ge w$. To verify, use coefficient polynomials on the projective spaces of binary forms by factorization. On $\mathbb P^v$ the dual of multiplication by the universal form gives
$0\to E\to U_{v+w}^*\mathcal O\to U_w^*\mathcal O(1)\to0$.
Its degree-$l$ Koszul resolution twisted by $m$ gives the claimed surjection on sections if $H^i(\wedge^i E(m))=0$ for $1\le i\le\min(l,v)$. The identity $\wedge^i E(m)=\wedge^{v-i}E^*(m-w-1)$ and the exterior-power resolution from the dual sequence give a resolution by line bundles of degrees $m-w-1-j$, $0\le j\le v-i$. These are all at least $-v$, which proves the vanishing. Apply this first with $v=2,w=s,m=R-2$, then multiply all remaining pair factors, then split off one of the two points using degree $R$.

## 6. A finite sufficient test

Assume $M\ge q-d-1$, $P\le a$, $P\ge p+d+2$, and the nonnegative ranges in Section 5. Choose $z,v$ with
\[
 0\le z\le\min(F,V),\quad 0\le v\le V-z,\quad V-z-v\equiv0\bmod4.
\]
Set $W=s(F-z)$. A sufficient test is
\[
\begin{split}
 \max\{sF-Pv,\ P(v+z)-W\}&\le A_0+B_0,\\
 W+Pv&\ge \max\{R,Z_*\},\\
 \frac{\binom{s+z}s\binom{\lfloor z/3\rfloor+1}P}
      {(sz+1)(Pz+1)}&\ge B.
\end{split}                                                      \tag{8}
\]
For a binary representation call each irreducible summand a string, counted with multiplicity. The shift rule gives at least $\binom{s+z}s/(sz+1)$ strings in $\mathrm{Sym}^s U_F$ of highest weights in $[W,sF]$, by starting in $\mathrm{Sym}^s U_z$. Likewise (6) gives at least $f^\beta\binom{\lfloor z/3\rfloor+1}P/(Pz+1)$ strings in $W_V$ of highest weights in $[Pv,P(v+z)]$. Each denominator is an upper bound for the dimension of one string before the shift.

For any pair of these strings of highest weights $x,y$, the possible highest weights of their product are the step-two interval $[|x-y|,x+y]$. The other two factors in (7) give the step-two interval $[R,A_0+B_0]$ because $B_0-A_0=R$. By (8) the two real intervals overlap. Thus the tensor product of the four factors contains every binary type of the compatible parity from the smallest possible weight (zero or one) to their total highest weight, in particular through $Z_*$. To see there are no gaps, the possible two intermediate weights achieve distance zero or one. Increasing either intermediate weight by two moves each end of the Clebsch–Gordan interval by at most two, so the intervals together fill the range. Parity agrees between source and target, since their binary total degrees have difference
\[
               b(a-q)+P-a(b-q)-M=0.
\]
There are at least $f^\beta B$ pairs by (8), enough for the entire source dimension. This proves the finite test.

## 7. Uniform estimates

Under (1) put $X=a/P$. Then $X\ge(6000K)^{4K}\ge10^6 K$, $P\ge L\ge65$, and $P\ge p+d+2$ because $p\le M$. Take
\[
 e=2\lfloor L/8\rfloor-1,\qquad
 z=\lfloor a/(100K)\rfloor,\qquad
 v=V-z-4\left\lfloor\frac{V-z-\lfloor W/P\rfloor}{4}\right\rfloor.
\]
We give estimates with substantial slack. Since $(q-2)(d-1)\ge0$, we have $q+2d\le L+2$. For $d=1$ we have $u=M\ge L-2$. For $d\ge2$, $u=M+(d-1)(q-1)\ge L/3$. In particular $s=u-e\ge L/12$, $L/5\le e\le L/4$, and $R\ge a-P$, $F\ge a-4P$. Thus the degrees in (7) are nonnegative and $z\le F,V$. Since $F=V-u-2s-2\le V$ and $s<P$, we have $W/P\le V-z$. Hence the selected $v$ is in range and
\[
             W-P\le Pv\le W+3P,\qquad
                   W\ge sa-4P^2-La/100\ge sa-La/80 .
\]
It follows that the first left side in (8) is at most $La/100+3P$, while
\[
                A_0+B_0=e(R-2)-4s+2\ge La/6.
\]
For the second, $W+Pv\ge 2sa-La/40-P>R$ and
\[
           2s-(2M-q+d+1)=2L-q-3d+1-2e
                             \ge L/2-d-1\ge L/6-1.
\]
This proves the weight requirements using (3).

For (4), put $J=2M-q+d+1$. At a nonzero summand of (4), $\binom{l+1}{a-j}=\binom{l+1}{j+d-q+1}$. Since $l+1,l+M+1\le2a$ and $(2a)^i/i!\le X^i\exp(2P)$, summation of the composition counts gives
\[
                       B\le 2^P\exp(4P) X^J.
\]
The numerator in (8) is at least $(X/(300K))^{P+s}$ by the product bounds for binomials. Indeed $z\ge a/(200K)$, $\lfloor z/3\rfloor+1\ge a/(300K)$, and $s\le P$. The denominator is at most $4P^4 X^2\le 2^P X^2$. Since
\[
                  P+s-J-2=2L-q-2d-e-2\ge 0.75L-4\ge0.65L,
\]
it suffices that $X^{0.65L}\ge(300K)^{2P}4^P\exp(4P)$. The right hand side is at most $(6000K)^{2P}$, and (1) gives $X^{0.65L}\ge(6000K)^{2.6P}$. This proves (8) and the theorem.

The use of a global dimension bound loses considerable information near the highest binary weights. The unoccupied factor is an exterior power because $q$ is odd. The even case has a symmetric power there and requires a different estimate. The one-occupied-letter profile in Section 4 also requires room for $P$ sites, so it does not cover deep deficits.

## 8. A transfer to every higher gap

The one-letter profile in Section 4 has an additional property. It gives a free family over the binary polynomial algebra in the original target. This allows one to hold the construction gap fixed while the requested gap grows.

**Strengthening.** Suppose $q\ge7$ is odd. Let $h\ge2$ be a construction gap and write $L=hq$, $P=M+L$, $K=P/L$. If (1) holds with these parameters, then the ordinary comparison holds at **every** $b=a+d$ with $d\ge h$. No lower bound on $M$ is needed here.

**All-gap corollary.** If $q\ge65$ is odd, put $K_1=1+M/q$. A sufficient bound for the ordinary comparison at all $b\ge a$ with the same lower rows is
\[
              a\ \ge\ (M+2q)(6000 K_1)^{4K_1}.                 \tag{9}
\]
Indeed the diagonal is equality. The theorem of Section 1 covers $d=1$, including its zero-source case. Take $h=2$ for the rest. In particular for each fixed $C$ the comparison holds simultaneously at all gaps eventually along any sequence with $q$ odd, $q\ge65$, $M\le Cq$ and $q=o(a)$. No restriction is placed on the distribution or number of nonzero deficits.

### 8.1. From dual variables back to actual sites

Fix $n=a+h$. In the original target use $n$ letter rows in an $n$ by $n$ array $H$ with first two rows $X$ and remaining rows $T$. The target partition is padded to length $n$. For a polynomial $f(X,Z)$ in the model of Section 2 for $\beta^+$ set
\[
        G(X,T)=\det(H)^q f\big(X,(H^{-\mathsf t})_{\mathrm{rev}}\big),    \tag{10}
\]
where the indicated rows of the inverse transpose are the last $p+h$ rows in reverse order. They satisfy (2). On the invertible locus this substitution tests all generic pairs in (2). Indeed independent covectors annihilating the two given independent rows can be completed to the dual of a basis starting with those rows. Thus the substitution is injective on functions on the incidence variety.

A representative of transverse highest weight $\beta^+$ can be chosen before restriction by semisimplicity. Its dependence on the dual row variables is a sum of products of $q$ initial-row minors by the Schur construction, since the first part of $\beta^+$ is $q$. Complementary minors of the inverse transpose have just one determinant denominator each, so (10) is polynomial. Slot weights become $a$, and the signs cancel. Row additions from earlier to later transverse coordinates act by the opposite inverse operations in the dual variables, which are the required highest substitutions after reversing the order. The new transverse weight is $(q^{n-2})$ minus the reversed padded $\beta^+$, precisely the prescribed lower rows followed by $h$ zeros. The expression is also invariant under adding binary rows to transverse rows. As a binary special linear representation this map preserves the types. These conclusions also follow directly from matrix Cauchy decomposition. The zero-weight last rows may be omitted.

### 8.2. Why the constructed subspace is free

In the target $\mathrm{Sym}(\mathrm{Sym}^a\mathbb C^a)$ let $I$ be the ideal generated by the purely binary degree-one letters. Reduction modulo $I$ keeps those monomials with positive transverse degree at **every** site. This follows by writing the outer symmetric algebra in its basis of degree-$a$ monomials. We prove that on the entire image of the profile used in Section 4 reduction is injective. By semisimplicity, representatives of the subrepresentation from (5) and (6) may be taken in the image of that profile. Every such polynomial $f$ has a representative of degree at most one in each dual site.

Fix generic numerical $X$, with every pair of binary columns independent. Set the transverse entries of any two pivot sites $i,j$ to zero. On this slice the determinant of $H$ is a nonzero binary minor times the determinant of the square transverse matrix on the remaining sites. Equation (10) on this slice determines $G$ for the fixed $X$, since adding binary rows to $T$ can move any inputs to the slice. For a dual row written as a column $z$, the equations are $Xz=0$ and $Tz$ equal to a prescribed coordinate vector. The nonpivot entries of $z$ come from the inverse of the square transverse matrix. Scaling one nonpivot transverse column by $t$ multiplies its own dual entries by $t^{-1}$ and leaves every other nonpivot dual entry fixed. The two pivot entries are linear combinations of the nonpivot entries from $Xz=0$. They can each cost at most one more inverse power. Because $f$ has dual degree at most one per site, the determinant factor in (10) implies that **every nonpivot site has transverse degree at least $q-3$ in every monomial of the restriction**.

If $G$ is nonzero, its restriction at any pivot pair is nonzero for generic $X$. Fix two indices $i,j$ and first use a different pivot pair disjoint from them. Since $q-3>0$, some mixed derivative in one transverse coordinate of $i$ and one of $j$ is nonzero. The derivative still has the binary shear invariance, so it is nonzero when $i,j$ themselves are taken as the pivots. Equivalently the original $G$ has a nonzero component linear in each of $T_i,T_j$. Express $G$ by substituting into its restriction at $i,j$ the nonpivot variables shifted by linear combinations of $T_i,T_j$. Extracting this component reduces the degree at any remaining site by at most two. That degree is therefore at least $q-5\ge1$. This proves that the projection retaining all sites is nonzero on every nonzero vector of the constructed subspace, including all linear combinations.

Let $S=\mathrm{Sym}(U_a)$ be the binary subalgebra. Any subspace $W$ in one degree retained injectively modulo $I$ generates a copy of $S\otimes W$. In a polynomial relation on a basis of $W$, take the lowest degree in the binary generators among all coefficients. It would give a relation among the independent reductions of the basis elements in a polynomial algebra on the other generators. This proves freeness. Products remain transverse highest and shear invariant, since $S$ uses only the two binary letters.

### 8.3. A uniform generation bound for the source

Fix $a,q,\beta$ and write $C_d=H(a,a+d,\beta)$ with the binary character understood as in Section 2. For $\delta\ge q-1$ multiplication induces surjections
\[
             C_\delta\otimes S_{d-\delta}\longrightarrow C_d,
                         \qquad d\ge\delta,                    \tag{11}
\]
where $S_i=\mathrm{Sym}^i U_a$. Here degree one acts on the source by symmetric multilinear binary forms in its $a$ sites.

For a single step to gap $d\ge q$ a profile of dual degrees $i_j$ has binary degrees $l_j=a+d-q+i_j\ge a$ at all $a$ sites. On $(\mathbb P^1)^a$ multiplication by the symmetric multilinear system onto these degrees is surjective. Indeed this system is basepoint free, by taking a binary linear form nonzero at all points and multiplying its values. The Koszul obstruction groups for the multiplication are
\[
                 H^p\big(\mathcal O(l_j-p-1)_{j=1}^a\big)
                            \quad (1\le p\le a),
\]
where the displayed line bundle has multidegree $(l_1-p-1,\ldots,l_a-p-1)$. All vanish since each entry is at least $-1$. The usual connecting maps through the images of the exact Koszul complex give surjectivity. This works before imposing (2) with arbitrary coefficients in the dual sites. Passing to the quotient, projecting to the site sign and taking the required transverse type preserve the surjection by semisimplicity. Iteration gives (11).

### 8.4. One seed for the required comparisons

In Sections 4–7 now use $h$ everywhere in place of $d$. Put $d_0=\max(h,q-1)$ and
\[
       J_0=2M-q+d_0+1,\qquad Z_0=J_0a-M^2.
\]
In the finite test (8) replace $Z_*$ by $Z_0+3a$ and $B$ by (4) at $d_0$. These replacements suffice to prove the strengthening. Indeed for $h\le d'\le d_0$ the bounds on binary dimension and top weight from Section 3 can be taken at $d_0$ by monotonicity of the binomials and powers in (4) and of (3). In particular $J_0\ge0$. For each $d'$ take $\ell=a((d'-h)\bmod4)$. As in Section 4 there is a copy of $U_\ell$ in $S_{d'-h}$. Each multiplicity in $C_{d'}\otimes U_\ell$ is at most the dimension of $C_{d'}$ by Clebsch–Gordan. Its parity agrees with the target at the seed gap $h$, and the highest weight is at most $Z_0+3a$. Consequently the free seed contains $C_{d'}\otimes U_\ell$ for each separate comparison. We do not require a direct sum of them.

For $d\ge h$ set $d'=\min(d,d_0)$. Inside the free module generated by this subspace multiply by the binary invariant tensor pairing the two copies of $U_\ell$, one from the seed parameter and one from $S_{d'-h}$. This embeds $C_{d'}\otimes S_{d-d'}$ into the target at gap $d$, since multiplication by a nonzero vector of scalar polynomials is injective. This contains the desired source by (11) if $d>d_0$, or by equality otherwise.

Finally (1) suffices for these replacements. All the estimates of Section 7 apply without the condition $M\ge q-h-1$ since $h\ge2$ gives $u\ge L/3$. When $d_0=h$, replacing the top by $Z_0+3a$ is allowed by the slack $2s-J_0\ge L/6-1$. When $d_0=q-1>h$, $J_0=2M$ and
\[
 2s-J_0=2L-2q-2h+2-2e\ge L/2-2,\qquad
 P+s-J_0-2=2L-q-h-e-1\ge0.65 L.
\]
For the first bound use $q+h\le L/2+2$, from $(q-2)(h-2)\ge0$. This inequality also gives the second. Thus both weight and dimension estimates still hold, completing the proof.
