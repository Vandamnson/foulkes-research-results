# An exterior power near the long rows of a Foulkes partition

Research draft of 19 December 2026, corrected 25 December 2026 in Section 6. The argument and its dependencies await independent review. Work in characteristic zero and use complex representations.

## 1. A bound from below on the long rows

Fix integers $j\ge2$ and $q\ge1$. Set $b=a+q$, $p=j+q$ and
$$
                             c=b+j-1=a+p-1 .
$$
Let $\lambda\vdash ab$ have length at most $a$, with zeros appended. For greater length the source vanishes by Pieri.

**Theorem 1.** For all sufficiently large $a$ depending on $j,q$,
$$
 \boxed{\quad c\ \text{odd},\qquad\lambda_{a-j}\ge c
 \quad\Longrightarrow\quad S=[s_\lambda]h_a[h_b]\le
                            T=[s_\lambda]h_b[h_a].\quad}             \tag{1}
$$
There is no upper bound on the number of parts strictly greater than $c$. The last $j$ rows may include zeros. There is no effective onset in this argument.

Here is a stronger form of the new part of the proof. Let $R=\#\{i:\lambda_i\ge c+2\}$. Along sequences satisfying the hypotheses with $S>0$ and $R\to\infty$, we obtain $T/S\to\infty$. For bounded $R$ the proof reduces to the earlier [fixed-exception result](../reverse-growth/Theorem.md) at an even common row length. Only this last step uses that result.

For example let $j=2$, $q=1$, $b=6m$, $h=2m-2$ and $m\ge2$. Consider
$$
              \lambda=((b+4)^h,(b+2)^3,(b+1)^{b-6-h},6,0).
                                                                    \tag{2}
$$
The last row is missing, two groups of different row lengths grow, and $S=1$ as shown below. Section 9 gives a polynomial lower bound for $T$.

**Why change the base?** In the [one-short-row projection](../one-deficit/Comparison.md) the base was $b$. With two short rows that projection on a general fiber can have a large kernel. For $b=a+1$ even, $b\ge6$, take $\lambda=(b+8,(b+2)^{b-4},0,0)$. It has $b-3$ excess rows and the two deficits are both $b$. The fiber has dimension three as a letter space $U$. The map would go from $\mathbb S_{(b,b)}U$, of dimension $\binom{b+2}2$, to the line $\mathbb S_{(b,b,b)}U$.

The source here is positive. In the mixed model at base $b$ write $r=b-3$, use arrays $X,Y$ of $r,2$ rows on $a$ columns and impose $XY^{\mathsf T}=0$. Take a maximal determinant of $X$ and three extra entries of its first row. List the $b$ column indices used with repetitions, choosing the three extras at three distinct indices already present. Pair occurrences so that no pair has equal indices. This is possible by sorting and matching the two halves in order. Multiply by the two-row $Y$ determinants on those pairs. Square the whole expression and average over the sites. This is highest of types $(8,2^{r-1})$ and $(b,b)$ at site degree zero. It is nonzero on the equations. Take real $Y$ with every pair of columns independent and use a generic basis of its kernel as the rows of $X$. Every maximal minor of $X$ is nonzero by complementary minors. One summand is positive and all are nonnegative. The dimension obstruction concerns a proposed proof on the entire fiber. It gives no negative multiplicity difference.

## 2. A bounded number of nonlinear sites

Write $E$ for the sum of the last $j$ parts and $\delta$ for those parts in decreasing order. With $\alpha_i=\lambda_i-c$ for $1\le i\le a-j$ put
$$
             \tau=\alpha',\qquad
             |\alpha|=b+(j-1)p-E,\qquad \tau_2=R.                    \tag{3}
$$
Primes on partitions denote transposition. All but the last $j$ rows reach $c$ by hypothesis. For large $a$ and $S>0$ the last $j$ parts are strictly smaller than $c$. Indeed if one more row reached $c$, the total excess above $c$ would be at most $ab-(a-j+1)c=(j-1)(p-1)$. At the odd base $c$, the mixed exterior power would have at most a fixed number of distinct sites with zero excess, and every other site costs at least one unit of excess. This contradicts $a\to\infty$.

Here is the mixed model used throughout. For $t=j,p$ take $F_t=\mathbb C^t$ and an auxiliary space $X$ large enough for $\alpha$. Use $n=a,b$ sites respectively. Put
$$
 \begin{aligned}
   W_t&=\bigoplus_{s\ge0}\operatorname{Sym}^{t-1+s}F_t
                              \otimes\operatorname{Sym}^s X,\\
   G_t&=\binom{2t-2}{t-1},\qquad D_t=\binom{2t-1}t,\qquad
   B_t=\binom{2t}{t+1}.
 \end{aligned}                                                       \tag{4}
$$
The three dimensions refer to the $F_t$ factors at $s=0,1,2$. In $\bigwedge^n W_t$ take the joint kernel of the derivations induced by the one-site contractions $\partial_{F_i}\partial_{X_l}$. Count the types
$$
                   (\det^c\otimes(\mathbb S_\delta F_t)^*,
                                           \mathbb S_\alpha X),       \tag{5}
$$
padding $\delta$ to $t$ parts. These give $S,T$ in order. This follows from the [mixed Cauchy identity](../mixed-center/Mixed.md) by subtracting $c$ and dualizing the site factor, then using the [harmonic model](../harmonic-products/Algebra.md). The positive degree minus the $X$ degree at one site is $t-1$. The determinant character on permutations is alternating since $c$ is odd. For the dimension condition take $\dim X=\ell(\alpha)\le a-j$, so $t+\dim X\le n$. We can calculate the specified type first as a polynomial functor of $X$ and then evaluate at this dimension. The joint kernel is the kernel of a natural map with one removed letter retained as a tensor factor, as explained in Section 4.

Call $s$ the degree of the site in $X$. If $m_s$ sites have degree $s$, the zero-degree sites are distinct in an exterior power. Thus
$$
 (G_t-m_0)+\sum_{s\ge2}(s-1)m_s=|\alpha|-n+G_t
                =\begin{cases}
                     L_0=G_j+j(p-1)-E & (t=j),\\
                     L=G_p+(j-1)p-E & (t=p).
                  \end{cases}                                        \tag{6}
$$
In particular $S>0$ forces $E\le G_j+j(p-1)$. This bound is independent of $a$. We may fix $\delta$ along a subsequence.

**Source bound.** Set $d=D_j$. A constant $C$ depending only on $j,q$ satisfies
$$
 \ell(\tau)\le d+2L_0,\quad \sum_{i>d}\tau_i\le2L_0,\qquad
                  S\le C\prod_{1\le i<l\le d}(1+\tau_i-\tau_l).       \tag{7}
$$
Indeed, drop the contraction equations. At most $2L_0$ letters of $X$ occur outside the linear sites. Exterior Cauchy on those linear sites pairs a type $\nu'$ in $X$ with $\mathbb S_\nu(\operatorname{Sym}^j F_j)$, $\ell(\nu)\le d$. Littlewood–Richardson gives $\nu\subseteq\tau$ with at most $2L_0$ missing boxes. Thus there are boundedly many choices of $\nu$ and bounded multiplicities from the remaining sites. For the latter one may add the bounded number of individual letters by Pieri. Taking dimensions and using Weyl's formula gives (7).

For $j=2$ we have the sharper bound $S\le C$. The required binary special linear types in $\mathbb S_\nu(\operatorname{Sym}^2\mathbb C^2)$ are bounded since (5) and all other factors have bounded special linear types. Remove full columns of height three from $\nu$ and write the result as $(u+v,v)$. By Pieri, on $\operatorname{SL}_2$ the character in question is
$$
       H_u H_v-H_{u-1}H_{v-1},\qquad
       H_s=\sum_{i=0}^{\lfloor s/2\rfloor} U_{2s-4i},
       \qquad U_m=\operatorname{Sym}^m\mathbb C^2 ,
$$
with $H_{-1}=0$. Indeed $H_s=\operatorname{Sym}^s U_2$ by the weights, and $U_2$ is self-dual. For fixed $U_m$, the first product counts pairs $x=u-2i,y=v-2l$ with $x,y\ge0$ and $2|x-y|\le m\le2(x+y)$ for even $m$. The second subtracts the pairs with $x,y\ge1$ and $m\le2(x+y-2)$. Only boundedly many pairs remain. Odd $m$ never occurs.

In (2) we have $E=6$, $L_0=0$, $\tau=(h+3,h,h)$. The source fills its two zero-degree sites and all other sites are linear. The contractions vanish since they would repeat a zero-degree site. The two filled sites give $\det$ and the other factor is $\det^{3h}\otimes\operatorname{Sym}^3 U_2$ with the usual binary degree restored. Its type with difference six occurs once, proving $S=1$.

## 3. Strategy on the target

Set $F=F_p$, $G=G_p$, $D=D_p$, $B=B_p$. We will use just three kinds of sites in the target. Fill all $G$ zero-degree sites and take $L$ quadratic sites. The remaining $b-G-L$ sites are linear. This is consistent with both degrees by (6). The following bounds will be useful:
$$
 \begin{aligned}
   0\le L&\le B-2p,\qquad
   w=\sum_{i>D}\tau_i\le L,\qquad D>d,\\
   D-d&>p^2\qquad(p\ge4).
 \end{aligned}                                                       \tag{8}
$$
Indeed $L-L_0=G_p-G_j-q>0$. We have $B-G\ge p^2$ and $D_p-D_{p-1}>p^2$ for $p\ge4$. For the first inequality include $p=3$, with equality. These follow by starting at $p=3,4$ respectively and using $G_{s+1}/G_s=4-2/s$, $D_s/G_s=2-1/s$, $B_s/D_s=2s/(s+1)$. Each difference at least doubles at the next index. If $w>0$, (7) gives $w\le2L_0-(D-d)$. This is at most $L$, since $G_p\ge2G_j$ and $D-d\ge(j+1)p-2j$, the latter checked directly for $p=3$.

Work along a sequence with $S>0$, $\tau_2\to\infty$. Pass to a subsequence on which each difference $\Delta_i=\tau_i-\tau_{i+1}$ is fixed or tends to infinity. Let $k$ be the **largest index** of a diverging difference. Then $2\le k\le d$ by (7). The tail $\sigma=(\tau_{k+1},\ldots)$ is fixed. Any further subsequence has the same properties.

The proof will transpose the $X$ label so that linear sites become a polynomial algebra. We construct one highest vector for the fixed tail and prescribed residues of the diverging differences. Multiplying by invariant polynomials of the linear sites then preserves all the equations. The extra variables in the target provide enough independent multipliers to dominate (7). For $p=3$ we use the bounded binary multiplicity in place of (7).

## 4. Transposing the contraction equations

Use an auxiliary space $W$ of dimension at least $\ell(\tau)$, fixed along the subsequence. Set
$$
                    H=\operatorname{Sym}^p F,\qquad
                    K=\operatorname{Sym}^{p+1}F.
$$
After transposing the $X$ label, use the following algebra, omitting the fixed line $\bigwedge^G(\operatorname{Sym}^{p-1} F)$:
$$
              \mathcal A=\operatorname{Sym}(W\otimes H)
                       \otimes\bigwedge(\bigwedge^2 W\otimes K).       \tag{9}
$$
Write $u_i(h)$ for the commuting generator corresponding to $e_i\otimes h$, and $v_{il}(z)=-v_{li}(z)$ for the exterior generator corresponding to $(e_i\wedge e_l)\otimes z$. Use antiderivations $C_{\xi,s}$, for $\xi\in F^*$ and a row index $s$ of $W$, given by
$$
 \begin{aligned}
 C_{\xi,s}u_i(h)&=0,\\
 C_{\xi,s}v_{il}(z)
     &=\mathbf1_{s=l}u_i(\partial_\xi z)
                  -\mathbf1_{s=i}u_l(\partial_\xi z).
 \end{aligned}                                                       \tag{10}
$$
The sign on passing a generator $v$ is negative. Denote the joint kernel by $\mathcal H$. It is a module over all polynomials in $u$.

**Lemma 2.** The multiplicity of $W$ type $\tau$ and $\operatorname{SL}(F)$ type $(\mathbb S_\delta F)^*$ in $\mathcal H$ at exterior degree $L$ is a lower bound for $T$.

The $W$ degree forces the number of $u$ factors to be $|\tau|-2L=b-G-L$. The omitted line is special linear invariant. The total $F$ degree including that line is $p|\tau|+(p-1)(G-L)=pc-E$, so the special linear type determines precisely (5).

To verify the transposition, first retain the removed $X$ letter in a separate last tensor factor and take all $F$ partial derivatives. This is an equivariant map in $X$, whose kernel imposes all the contractions. A linear site lowered to a zero-degree site vanishes against the full exterior product of the latter. A quadratic site becomes a linear site and supplies the separate letter.

One can work on $X^{\otimes|\alpha|}$ before any dimension specialization. Each of the symmetries of the $X$ letters is imposed by a permutation average, jointly with permutations of the corresponding $F$ factors. Tensoring the permutation representation on the multilinear slots by sign replaces a Schur label by its transpose. Equivalently, in the matrix of permutation sums on the tensor power replace each permutation by its sign times itself, and evaluate on $W$. By Schur–Weyl duality this preserves the matrices on the corresponding multiplicity spaces, including the matrix taking the separate letter out. In particular it preserves the kernel there. This argument only compares labels which fit their respective spaces.

Swapping two linear sites now has positive sign, swapping two quadratic sites retains negative sign, and interchanging the two letters within a quadratic site gives negative sign. This gives (9). Order linear sites before quadratic sites. Lowering the $i$th quadratic site moves the new linear site across $i-1$ quadratic sites in the original exterior product. Moving its remaining letter past $2(i-1)$ letters gives no additional sign. Moving the removed letter to the end crosses an even number of later letters and gives opposite signs for the two choices within the pair. These are exactly (10), up to an immaterial common normalization. This proves Lemma 2.

## 5. A highest vector over a fixed plane

Consider a point of the commuting variables as a list of rows $u_i\in H^*$, homogeneous forms of degree $p$. We need a construction at a prescribed general $k$-plane spanned by the first $k$ rows. Only the following open condition will be needed on that plane:
$$
  (l_1,\ldots,l_k)\longmapsto (u_i l_j-u_j l_i)_{i<j}
           \quad\text{is injective on }(F^*)^k.                     \tag{11}
$$
Here the products are in the polynomial ring on $F^*$. It suffices that the first two forms are coprime. Thus the open condition is nonempty and is independent of the choice of basis of the plane.

**Lemma 3.** At any such plane there is an element of $\mathcal H$ of exterior degree $L$, highest for $W$ with weight
$$
                              (t^k,\sigma)                            \tag{12}
$$
for some fixed $t\ge\sigma_1$ (zero for an empty tail in the lower bound). Its specialization at some list of rows spanning that plane in the first $k$ positions is a nonzero exterior element. We may increase $t$ arbitrarily.

**Normalizing the first rows.** Choose $k$ pivot columns of the matrix of the first $k$ rows, with invertible minor $M$. On this open set replace the first rows by $M^{-1}$ times those rows, and subtract from every later row the combination of those normalized rows that clears its pivot entries. Perform the same row transformation on both indices of $v$. The normalized variables are invariant under changes of basis of the first $k$ rows and under adding these rows to later rows. They transform in the ordinary way under changes of basis among the later rows. Equations (10) are unchanged as a system, since the operators annihilate rational functions of $u$ and the set of equations is equivariant for row operations. We now use the normalized coordinates. The later rows of $u$ range freely in $D-k$ coordinates.

**Linear exterior generators in the kernel.** At fixed $u$, the linear equations on an exterior generator supported on pairs of the first $k$ rows have rank $pk$. Indeed their transpose is (11), by the duality between differentiation and multiplication with the factorial pairing. Thus there are
$$
                          B k(k-1)/2-pk\ge L,                      \tag{13}
$$
independent solutions by (8). Choose a basis by a nonzero pivot minor, using rational functions of the first rows regular at the chosen plane. The same pivot gives a right inverse for the $pk$ equations.

For a later row $l$, consider generators on pairs $i,l$ with $i\le k$. The $p$ conditions indexed by $l$ have rank $p$ since multiplication by a nonzero $u_i$ is injective on linear forms. Choose $Bk-p\ge L$ independent solutions using the same formulas for every later row. The unsatisfied equations are indexed by the first $k$ rows and depend linearly on $u_l$. Cancel them with the right inverse just chosen, adding first-row pairs only. For each solution this gives one copy of the later row space, equivariantly. These copies are mutually independent and independent of (13), as seen by retaining their mixed pairs before correction.

**Producing the tail.** In the free later $u$ rows take the type $\zeta$ consisting of the first $D-k$ parts of $\sigma$. It is available by Cauchy. The remaining $w=|\sigma|-|\zeta|$ boxes can be added individually by Pieri, taking one generator from each of $w$ distinct copies of the later row space above. Exterior multiplication on distinct copies realizes their tensor product. Fill the last $L-w$ exterior positions with independent elements from (13).

For precision, over the field of functions of the first rows we have an injection of the free polynomial algebra in the later $u$ entries tensored with the exterior algebra on the selected generators. Linear independence over the further field of the later entries gives this assertion, by extending the selected generators to a basis. It holds also at the prescribed first rows, since the chosen minors there remain nonzero. Thus the indicated Pieri construction gives a nonzero highest vector in the later rows, without cancellation from the corrections.

Return to the original variables. All denominators other than powers of $\det M$ are functions of the normalized first rows, nonzero at the chosen plane. Clear these first, keeping invariance under the first row operations. A sufficiently high power of $\det M$ then clears the remaining denominators and gives weight $(t^k)$ on the first rows. Increasing the power makes $t\ge\sigma_1$. Invariance under additions from the first rows and the later highest conditions give the full highest property in (12). Nonvanishing and (10) persist. This proves Lemma 3.

## 6. Balanced planes of forms

To select the required special linear type we use an averaging argument on a Grassmannian. Give $F$ the standard Hermitian metric and all other spaces the induced metrics. Call a $k$-plane of $H^*$ balanced if a unit vector $P$ on its Plücker line satisfies
$$
                    \langle P,AP\rangle=0                           \tag{14}
$$
for every traceless Hermitian matrix $A$ acting infinitesimally on $\bigwedge^k H^*$. For orthonormal rows spanning the plane the left side is the sum of the corresponding matrix coefficients on those rows.

**Lemma 4.** For $2\le k\le D_{p-1}$ there is a balanced plane satisfying (11) whose stabilizer in $\operatorname{SU}(F)$ consists of the center.

We first produce a balanced plane with injective infinitesimal action on its Plücker line, in the sense that no nonzero traceless skew-Hermitian matrix preserves the plane. Include the normalized Fermat form $\sum x_i^p$. For $p\ge4$ use the subspace of monomials other than $x_i^{p-1}x_l$ (including $l=i$ among the exclusions). It has dimension $D-p^2\ge D_{p-1}$. On each orbit of the cyclic permutation of coordinates take the orthonormal Fourier basis of the normalized monomials. Each such vector is balanced by itself. Its diagonal expectation is constant by cyclic symmetry, and distinct monomials in its orbit cannot differ by a single letter replacement. Indeed the shift taking one to the other has cycles of a common length $s$ dividing $p$. A change at just two positions forces them to lie on one cycle. The exponents on that cycle consist of two consecutive values, both used, with every other cycle constant. Their total cannot be divisible by $s$.

Use any $k-1$ of these vectors alongside the Fermat form. The infinitesimal action on the Fermat form is supported in the excluded monomials. For the result to stay in the plane the off-diagonal entries must vanish and the diagonal entries must be equal. For $p=3$ we need only $k=2,3$. Include $x_1x_2x_3$ and for $k=3$ the normalized sum $x_1^2x_2+x_2^2x_3+x_3^2x_1$. All rows are orthogonal and balanced. A skew-Hermitian matrix supported off the diagonal on just the indicated directed cycle has zero off-diagonal part. Testing on the Fermat form again gives the claim.

At any such plane we can balance every sufficiently small perturbation by acting with $\exp A$ for small traceless Hermitian $A$. Indeed the derivative of (14) in the balancing variable, paired with a traceless Hermitian $B'$, is
$$
                     2\operatorname{Re}\langle AP,B'P\rangle .
$$
It is positive definite by the infinitesimal test, so the real implicit function theorem applies. Normalization does not affect the derivative since (14) holds at the starting plane. The infinitesimal test persists nearby, and the resulting compact stabilizers are finite.

We can choose the perturbed plane before balancing to satisfy (11) and to have no nonscalar finite-order stabilizer even under the complex general linear group on $F$. To verify the second assertion it suffices to exclude a countable collection of proper algebraic closures, one for each possible finite-order conjugacy class. Such elements are diagonalizable. If their eigenspaces on $H^*$ have dimensions $d_l$, a fixed plane splits into subspaces of dimensions $k_l$, and for this split the dimension of the fixed locus is $\sum_l k_l(d_l-k_l)$.

For a nonscalar element choose two coordinates with different eigenvalues. In each string varying just those two exponents, consecutive eigenvalues differ. For total exponent $h$ in the pair the string has length $h+1$, so any eigenspace misses at least $\lfloor(h+1)/2\rfloor$ entries. It therefore misses at least
$$
 K_0=\sum_{h=0}^p\binom{2p-h-3}{p-3}\left\lfloor\frac{h+1}{2}\right\rfloor
       \ \ge\ \tfrac12\left(D-\binom{2p-2}{p}\right)=D_{p-1}
$$
dimensions. Indeed the other $p-2$ exponents sum to $p-h$, and there are $\binom{2p-2}{p}$ strings in all. The fixed locus has codimension at least $k(K_0-k+1)$ since $\sum_l k_l^2\ge k$. For $p\ge5$ this is at least $D_{p-1}>p^2-1$ by concavity on $2\le k\le D_{p-1}$ and growth from $D_4=35$ by a factor greater than three. For $p=4$, $K_0=13$ gives codimension at least $24$ throughout $2\le k\le10$. For $p=3$, $K_0=4$.

For $p=3$, $D=10$, each eigenspace has dimension at most six. For $k=2$ the fixed locus has dimension at most eight, whether the split is $2$ or $1+1$. For $k=3$ the splits $3,2+1,1+1+1$ give bounds $9,11,7$. In both cases the codimension exceeds the maximum conjugacy class dimension six. Thus in every case allowing conjugation still leaves a lower-dimensional set. Countably many such closures cannot contain a Euclidean open set, for instance by measure zero. Condition (11) is open dense and persists under the balancing change of variables. A finite stabilizer after balancing would conjugate to one before it. This proves Lemma 4.

## 7. Selecting the special linear type

Let $P$ be as in Lemma 4. For the Plücker vector of the first $k$ rows use the linear functional given by inner product with $P$, taken linear in the second argument. This gives a polynomial $Q(u)$ of $W$ highest weight $(1^k)$. At a list of rows giving $P$, multiplication by a high power of $Q$ permits projection to the $\operatorname{SL}(F)$ type in (5).

More precisely, let $A_0$ be a fixed highest vector from Lemma 3, possibly multiplied by further fixed initial minors of the $u$ rows so that some exterior coefficient is still nonzero at the chosen point. Choose the first $k$ rows orthonormal, changing their basis if necessary. All constructions in Lemma 3 are equivariant up to a determinant under such changes. Choose a linear evaluation $\varphi$ taking a nonzero exterior coefficient at these rows and some later rows. Put $\chi$ equal to the character of $(\mathbb S_\delta F)^*$ on $\operatorname{SU}(F)$. The central characters agree because the $u$ rows have degree $p$, the $v$ rows have degree $p+1$, and
$$
                     (p-1)G+L\equiv -E\pmod p .
$$
Here the omitted exterior line is included. In fact $p$ divides $(p-1)G$ since the line is a determinant power.

By compact group projection, an evaluation of the required isotypic component of $Q^m A_0$ is, up to the dimension of the type,
$$
  \int_{\operatorname{SU}(F)}
    \overline{\chi(g)}\langle P,g^{-1}P\rangle^m
                                   \varphi(g A_0)\,dg.                \tag{15}
$$
The coefficient has modulus one only at the center. At $g=\exp Z$ near the identity, (14) gives
$$
          \langle P,\exp(-Z)P\rangle=
                   1-\tfrac12\|ZP\|^2+O(\|Z\|^3)
$$
with positive definite quadratic form. Each central neighborhood contributes equally. After scaling $Z$ by $1/\sqrt m$, Gaussian domination gives a nonzero limit of (15) multiplied by $m^{(p^2-1)/2}$. Indeed the limit is a positive constant times $\chi(1)\varphi(A_0)$, and the rest of the compact group contributes exponentially little. This proves nonvanishing for all sufficiently large $m$. The projection commutes with the $W$ action and preserves the joint kernel. We may retain a nonzero special linear highest vector of the desired type in the projection.

We also need some invariant of $W$ weight $(J^i)$ in the commuting variables alone for every $1\le i\le d$. For $i\ge2$ apply the same argument to the balanced $i$-plane with $A_0=1$ and trivial type. For $i=1$ use the normalized Fermat form. Its projective unitary stabilizer in $\operatorname{SU}(F)$ is finite by the same infinitesimal test. Choose $m$ a multiple of its order so that all maximal contributions agree in phase. The same Gaussian argument works. Taking powers, we may use one common $J>0$ for all heights.

It follows that there is a **fixed** highest vector in $\mathcal H$ of the required special linear type and exterior degree $L$ whose $W$ differences match the fixed differences of $\tau$ and agree with all diverging differences modulo $J$. Pass first to a subsequence fixing these residues. Lemma 3 gives the entire tail after row $k$. For each $i<k$ multiply by the required fixed power of a nonvanishing initial $i$-row minor, using the least residue for a diverging difference. These choices are possible since the first $k$ rows are independent. Finally use (15) with a sufficiently large fixed $m$ giving the required residue at $k$. Call the resulting weight $\mu$. Along our subsequence every $\Delta_i-(\mu_i-\mu_{i+1})$ is eventually nonnegative.

## 8. Simultaneous growth on partial flags

For a set $I$ of row indices in $[1,d]$ define
$$
               f_N(I)=\sum_{i\in I}(i-i^-)(N-i) ,
$$
where $i^-$ is its predecessor in increasing order, or zero. This is the dimension of the variety of nested subspaces of dimensions in $I$ in dimension $N$. Indeed choose the largest plane first, then the others inside it. Equivalently a chart of flags consists of the initial row spaces of a matrix in block echelon form. It has identity diagonal blocks, zeros below them, and $f_N(I)$ free entries above the blocks including the last rectangular block. We allow $i=N$.

**Lemma 5.** On the flags of the commuting rows $u$ with dimensions in $I$, there are at least $f_D(I)-p^2$ algebraically independent rational functions invariant under $\operatorname{SL}(F)$. Each can be written as a ratio of invariant polynomials in $u$, highest for $W$ of the same weight, whose differences are supported on $I$.

Here are details of the rational-function count. Let $z$ consist of the $f_D(I)$ free chart coordinates, each a ratio of minors of the row matrix. Write $gz$ for the chart coordinates after the special linear action. They are rational functions of the $p^2$ entries of $g$ of bounded degree over $\mathbb C(z)$. Evaluate all monomials through degree $m$ at $gz$. The dimension of their span as functions of $g$ over $\mathbb C(z)$ is $O((1+m)^{p^2})$, by clearing a common denominator to power $m$. Choose a maximal independent sublist and express the others in it. The coefficients are invariant rational functions of $z$, since changing $z$ by a fixed group element amounts to right translation in $g$ and preserves the relations and their uniqueness. These are identities on dense open sets, so chart boundaries do not affect the argument.

Let $K_0$ be the field generated by all these coefficients as $m$ varies. Evaluating the relations at the identity bounds the dimension of monomials through degree $m$ in $z$ over $K_0$ by the same estimate. At most $p^2$ coordinates can be algebraically independent over $K_0$. This proves the transcendence bound by the tower law.

Pull each invariant fraction back to the full row matrix and reduce it to coprime polynomials. By unique factorization, numerator and denominator transform by a common character under both $\operatorname{SL}(F)$ and the block lower triangular row operations preserving the initial flag. That character is trivial on elementary unipotents since a polynomial without zeros on the affine line is constant. It is therefore trivial on the special linear group, and on the row group it is a product of powers of the determinants of the successive diagonal blocks. No later rows are needed. Thus the two polynomials are highest of the same weight, with differences supported on $I$, proving Lemma 5.

**Ordering the differences.** List the diverging indices $i_1,\ldots,i_s$ in decreasing order of $\Delta_i$, passing to a subsequence to keep the order fixed. Put $I_l=\{i_1,\ldots,i_l\}$, $I_0=\varnothing$, $x_l=\Delta_{i_l}$. The ordered list need not be increasing in the row indices. By (7),
$$
              S\le C'\prod_{l=1}^s x_l^{a_l},
        \qquad a_l=f_d(I_l)-f_d(I_{l-1}).                            \tag{16}
$$
Indeed each pair of positions in the dimension product is charged to the largest diverging difference between them if one occurs. The number charged to a new cut $i_l$ is the product of its distances to the previous cuts on its left and right, using endpoints zero and $d$. This is the dimension increment in (16). A cut at $d$ contributes zero there. For $j=2$ instead take all $a_l=0$ by the sharper bound.

For $p\ge4$ set $m_l=f_D(I_l)-p^2$, $m_0=0$. Then
$$
                   m_l-\sum_{z=1}^l a_z
                        \ \ge\ (D-d)\max I_l-p^2>0 .                 \tag{17}
$$
For $p=3$ we have $j=2$, $d=3$, $D=10$. Take $m_l=\max(0,f_D(I_l)-9)$, $m_0=0$. These bounds are nonnegative and $m_s>0$ since $k\ge2$. Here it is enough that the final bound is positive.

**Making polynomial multipliers.** Use Lemma 5 successively to choose $m_l-m_{l-1}$ more rational functions at step $l$ algebraically independent jointly with all earlier choices. Earlier flags are obtained by forgetting subspaces, so earlier functions remain invariant on the new flag variety and independent by dominance. Raise each chosen fraction to power $J$, preserving algebraic independence. Its numerator and denominator then use only differences in $I_l$, all multiples of $J$.

Choose a fixed sufficiently small $\eta>0$. For every fraction $A/B'$ selected at step $l$ take all products
$$
            A^z (B')^{n_l-z},\qquad 0\le z\le n_l,\qquad
                          n_l=\lfloor\eta x_l\rfloor .
$$
The weight spent is independent of $z$. A cut $i_h$ can be used only at steps $l\ge h$, where $x_l\le x_h$. Thus the total at that cut is at most $x_h/2$ by choosing $\eta$ using the finitely many fixed weights. After subtracting the fixed weight $\mu$ from Section 7 as well, the differences still to be supplied are nonnegative multiples of $J$. Fill each by powers of its one invariant of height $i_h$.

All these products, multiplied by the fixed vector of Section 7, are independent. Divide first by the product of all denominators to the prescribed powers in the fraction field. Distinct monomials in algebraically independent functions are independent. The common fillers are nonzero and the fixed exterior vector has a nonzero polynomial coefficient. Thus neither multiplication can create a relation. Every multiplier uses only $u$, so (10) continues to hold. The resulting weights are exactly $\tau$, and the site count and the central degree are then automatic by Lemma 2. We have proved
$$
                        T\ge c_0\prod_{l=1}^s x_l^{m_l-m_{l-1}}      \tag{18}
$$
for a fixed $c_0>0$ along the subsequence.

When $p\ge4$, divide (18) by (16). Writing $x_{s+1}=1$, the lower bound up to a fixed positive factor is
$$
            \prod_{l=1}^s (x_l/x_{l+1})^{m_l-\sum_{z\le l}a_z}.
$$
Every ratio is at least one and the last tends to infinity, so (17) proves divergence. For $p=3$ the bounded source and $m_s>0$ give the same result. Starting with any sequence with bounded ratio would give a contradiction on this subsequence. This proves the stronger assertion of Section 1.

## 9. Growth and the bounded case

**A quantitative consequence.** The argument gives constants $C_1>0$ and $R_0$ depending only on $j,q$. Under the hypotheses in (1), for $R\ge R_0$ we have
$$
        T\ge C_1 S
          \begin{cases}
           R^7 & p=3,\\
           b^{D_p-D_j-p^2} & p\ge4 .
          \end{cases}                                                \tag{19}
$$
Indeed for $p\ge4$ every cumulative exponent in (17) is at least $D_p-D_j-p^2$. The product of the successive ratios is $x_1$, comparable to $b$ by (3) and (7). For $p=3$ let $l$ be the first step with $i_l\ge2$. Then $x_l$ is comparable to $R$ since $R=\sum_{i\ge2}\Delta_i$ and the number of differences is bounded. Already $f_{10}(\{i_l\})\ge16$, so $m_l\ge7$. The first $l$ factors in (18) give the stated bound. If uniform constants failed, one could choose $R\to\infty$ with the ratio to the proposed bound tending to zero. The subsequence argument gives a fixed positive lower bound on that subsequence, a contradiction.

In (2) the only growing difference is at index three. Here $m_1=3(10-3)-9=12$, so in this family $T\ge C_2 b^{12}$ eventually for some $C_2>0$. The [exact character calculation](../exterior-rectangle/examples.py) gives $(S,T)=(1,1234)$ at $b=12$ and $(1,207333)$ at $b=18$. These values are examples and give no onset for (19).

**Bounded $R$.** Suppose there were failures of (1) at arbitrarily large $a$. Their sources are positive. By the preceding argument we may take $R=\tau_2$ bounded. By (7) the total number of boxes in $\tau$ after the first row is bounded. Since $|\tau|=a+j(p-1)-E$ and $E$ is bounded, $\tau_1=a+O(1)$. Thus all but boundedly many of the padded parts of $\alpha$ are exactly one. All but boundedly many parts of $\lambda$ are $c+1=b+j$, which is even.

This is the bounded-excess, reversed-alphabet case of the [earlier comparison](../reverse-growth/Theorem.md). More precisely its source site degree is $j$, its target site degree is $p$, and exactly $p$ positive target parts grow. The excess over $c+1$ is bounded. For $p\ge4$ use the [construction at a fixed form](../reverse-growth/Seed.md) and [balanced projection](../reverse-growth/Balanced.md). For $p=3$ use the [binary and ternary argument](../reverse-growth/Product.md). Those results exclude the remaining sequence of failures, proving (1) subject to the cited drafts.

The proof of growth for $R\to\infty$ does not use these bounded-excess comparisons. Its averaging and rational-function arguments adapt the ideas of the earlier [balanced form](../reverse-growth/Balanced.md) and [multipliers](../reverse-growth/Multipliers.md) to planes and partial flags. Here the variables used for multiplication come from transposing an exterior power.

**Limits.** Both $j$ and $q$ are fixed, and the parity condition on $c$ supplies the exterior power. For $j=2$ and $q=1$, for example, the hypothesis is $b$ even and $\lambda_{a-2}\ge b+1$. The argument gives no onset uniform in the parameters and does not cover all shapes with two rows shorter than $b$. The unrestricted ordinary Foulkes conjecture remains open in this work.
