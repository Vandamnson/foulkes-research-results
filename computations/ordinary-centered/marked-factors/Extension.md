# Extending functions in the presence of marked linear factors

Research draft of 25 December 2026. This is the invariant-theoretic input to [the ordinary comparison](Proof.md). We work over $\mathbb C$. The argument awaits independent review.

## 1. Statement of the extension result

Fix $r,g\ge1$, put $d=r+g$ and take
$$
        D=B\oplus\langle z_1,\dots,z_g\rangle,\quad \dim B=r,
        \qquad Z=z_1\cdots z_g .
$$
Fix the number $l$ of forms. The spaces of lists and the groups are
$$
 \begin{aligned}
  X&=(\operatorname{Sym}^d D)^{\oplus l},&
  F&=(Z\operatorname{Sym}^r B)^{\oplus l}\subset X,\\
  G&=\{A\in\mathrm{GL}(D):\det(A)^2=1\},&
  H&=G\cap(\mathrm{GL}(B)\times\operatorname{Mon}_g).
 \end{aligned}
$$
Here $\operatorname{Mon}_g$ consists of monomial matrices in the new letters. Including determinant $-1$ ensures that all permutations of common coordinate factors are available. Use a marker space $M$ and a subspace $M_0$ from the following table. The spaces include the indicated determinant twist on both sides, restricted to the relevant group.
$$
 \begin{array}{c|c|c}
       &M&M_0\text{ before the twist}\\ \hline
  1&\bigwedge^g(\operatorname{Sym}^g D)\otimes\det_D^{-1}
       &\langle z_1^g\wedge\cdots\wedge z_g^g\rangle\\
  2\ (g\ge2)&\bigwedge^{g+1}(\operatorname{Sym}^g D)\otimes\det_D^{-1}
       &\langle z_1^g\wedge\cdots\wedge z_g^g\wedge Z\rangle\\
  3\ (g=1)&\bigwedge^2 D\otimes\det_D^{-1}&z\wedge B .
 \end{array}                                                       \tag{1}
$$
For fixed integers $e\ge1$ and $p\ge0$ the following variant of row 1 is also allowed.
$$
 M=\bigwedge^{g+p}\operatorname{Sym}^{g+e}D\otimes\det_D^{-1},
 \qquad
 M_0=(z_1^{g+e}\wedge\cdots\wedge z_g^{g+e})\wedge
             \bigwedge^p(Z\operatorname{Sym}^e B)\otimes\det_D^{-1}.
$$
In this variant the constant may depend also on $e,p$. We only need finitely many such spaces at fixed $r,g,e$, since $M_0=0$ when $p>\dim\operatorname{Sym}^e B$.

In row 3 put $z=z_1$, choose a coordinate $x$ of $B$ and let $B'$ be the complementary coordinate space. Put
$$
           F_2=(zx\operatorname{Sym}^{r-1} B')^{\oplus l},
                \qquad \sigma=(xz).
$$
Use $\operatorname{Sym}^0(0)=\mathbb C$. Take polynomial functions of degree $k$ on the list, linear in the marker and in a further polynomial $\mathrm{GL}(D)$ representation $T$ homogeneous of degree $t$. The latter is the same on both sides.

**Theorem A.** There is a constant $C$ depending only on $r,g,l$ such that for $k\ge C(t+1)$ every $H$-invariant function on $F\times M_0\times T$ of the indicated degrees extends to a $G$-invariant function on $X\times M\times T$, subject in row 3 to the additional condition
$$
                  f(q,z\wedge x,v)=f(q,z\wedge x,\sigma v)
                   \qquad(q\in F_2).                              \tag{2}
$$
Here and below the wedge in a twisted space uses a fixed determinant basis. This condition is necessary since $\sigma$ fixes $q$ and the twisted marker. There is no numerical estimate for $C$.

It suffices to use $Y=D^{\oplus d}$ in place of $T$ and functions of degree $t$ on $Y$. In fact $\operatorname{Sym}^t Y$ contains every irreducible polynomial representation of degree $t$ by Cauchy. Split $T$ into irreducibles and work one summand at a time, using a linear equivariant projection and inclusion. A polynomial identity including (2) can be polarized within the degree-$t$ factor. All constants below are for the fixed space $Y$.

## 2. Common factors at a closed orbit

We recall the standard results used in the proof. For finite generation, affine quotients, unique closed orbits in quotient fibers and homogeneous spaces we use reductive invariant theory over $\mathbb C$ as in [Brion, Kraft and Schwarz, *Luna's slice theorem and applications*](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/LunaSlice.pdf). We use the minimum criterion of [Kempf and Ness, as presented by Hoskins, Sections 2 and 3](https://www.math.ru.nl/~vhoskins/Kempf_Ness.pdf). A nonzero vector with zero infinitesimal norm derivative along all Hermitian group directions has closed orbit, and two minimum vectors in the same orbit differ by the compact group. The affine statement uses the linearization on projective space with the given representation as its cone. For the groups here one may first work with the identity component and then take finitely many unitary translates.

The torus
$$
       \Lambda=\{\operatorname{diag}(c I_B,t_1,\ldots,t_g):
                                    c^r\prod_i t_i=1\}
$$
has fixed space $F$ on $X$. Indeed each monomial must use each $z_i$ once and have degree $r$ in the remaining letters. Its centralizer in $G$ has the Lie algebra of $H$. Use standard unitary tensor norms. A minimum vector $s\in F$ for $H$ is a minimum vector for $G$. To check the infinitesimal condition, average any Hermitian direction under the compact part of $\Lambda$ without changing its pairing with $s$. This leaves just a direction of $H$.

Suppose $s\ne0$ is such a minimum. Every unit vector $v\in D$ has average exponent one in the list, with the squared monomial norms as weights, by differentiating in the direction of the projection onto $v$ minus $I/d$. If $v$ is a common linear factor, all monomials in an orthonormal basis starting with $v$ therefore have exponent exactly one there. Any other common factor, up to proportionality, lies in $v^\perp$ by unique factorization of each nonzero entry. Repeating, the distinct common factors form an orthogonal list of lines, each occurring once, and after their product is removed the remainder uses only the orthogonal complement. Denote by $m$ the number of these lines. They include the $g$ marked ones.

Write $K=G_s$, $K_0=K\cap H$. The group $K$ preserves the remaining space and permutes the common lines, and contains all their permutations in an adapted orthonormal basis. For preservation of the remaining space it suffices to check unitary stabilizers. Indeed for $k=u\exp A$ in the stabilizer, polar decomposition and convexity of the squared norm of $\exp(tA)s$ give $As=0$ and $us=s$. The one-parameter unitary group from $iA$ also stabilizes $s$. This proves the assertion for $k$ and shows that $K$ is the complexification of its compact subgroup. The subgroup $K_0$ is the subgroup preserving the marked set of lines. In particular its index is finite.

Two $H$-closed orbits in $F$ that map to the same quotient point for $G$ coincide. Take minima. Both are $G$ minima in a common orbit. A unitary transporter can be adjusted by a permutation in the stabilizer to carry the marked set to itself. It then belongs to $H$. Also intersection of the $G$ null cone with $F$ equals the $H$ null cone, by taking the closed $H$ orbit in a fiber and using the minimum criterion.

Write $A_0=\mathbb C[X]^G$ and $B_0=\mathbb C[F]^H$. The ring $B_0$ is finite over $A_0$. Indeed the null cone assertion and the Nullstellensatz show that each positive-degree generator has a power in the ideal generated by positive-degree restrictions, using reductive averaging on the multipliers. The quotient by that ideal is finite dimensional, giving module finiteness by graded induction. Every nonzero point of $\operatorname{Spec} A_0$ therefore has at most one point over it in $\operatorname{Spec} B_0$ on closed points. This uses the orbit assertion above.

## 3. Normal coefficients along a closed orbit

We describe the local argument using polynomials and powers of orbit ideals. For the closed smooth orbit $Gs\subset X$ let $\mathfrak a$ be its ideal and $N=(T_s Gs)^\perp$. The space $N$ is $K$-stable by the compact description in Section 2. The corresponding normal space in $F$ is $N_0=N\cap F$. In fact the $\Lambda$-fixed tangent directions to $Gs$ are precisely the $H$ tangent directions, by taking fixed vectors in the map from the Lie algebra to the tangent space.

For a fixed coefficient module $V$, a $K$-equivariant homogeneous map $N\to V$ of degree $j$ occurs as the degree $j$ normal coefficient of a $G$-equivariant polynomial map $X\to V$ vanishing to order at least $j$ on $Gs$. Indeed
$\mathfrak a^j/\mathfrak a^{j+1}$ is the module of sections of the $j$th symmetric power of the conormal bundle. The identification follows in parameters for the smooth closed embedding, and sections on this affine orbit are exact. Equivariant sections after tensoring with $V$ correspond to the $K$-fixed fiber at $s$ by the homogeneous bundle description on $G/K$. Exactness of reductive invariants lifts the section to $\mathfrak a^j\otimes V$. One can use $V$ consisting of polynomials of specified degrees on the other arguments. The same observation applies for $H$ on $F$. Normal coefficients restrict along $N_0\subset N$, by evaluating on $s+n$.

We also need the following finite-order observation. For fixed auxiliary degrees, an $H$-invariant polynomial vanishing to sufficiently high order on $Hs$ belongs to the maximal ideal of $B_0$ at $Hs$ times the corresponding module of covariants. To see it, take the Rees algebra for the ideal $\mathfrak b$ of $Hs$ in $\mathbb C[F]$, including the other arguments as separate polynomial variables of order zero. Its $H$ invariants are finitely generated. Take generators homogeneous in the order and auxiliary degrees. In any product of fixed auxiliary degrees and sufficiently high order there must be a positive-order factor of auxiliary degree zero. Such a factor belongs to that maximal ideal after forgetting the order. The argument applies as well with marker degree one. For an ideal $\mathfrak m$ of $A_0$ of a closed point with preimage $Hs$, high order gives membership in $\mathfrak m$ times the module. By finiteness and uniqueness some power of the maximal ideal of $B_0$ is contained in $\mathfrak m B_0$, so ask for that many positive-order factors.

## 4. Extension of a normal coefficient

Fix the degree $t$ on $Y$. At an adapted minimum use coordinates for the $m$ common lines. For each such line $i$ let $\pi_i$ project onto monomials with exponent one there. This projection preserves $N$. Indeed it is averaging by the compact torus scaling that line and scaling its complement by a common scalar with total determinant one. This torus fixes $s$. The projections commute, and the stabilizer permutes them. For the marked set $I$, $\pi_I=\prod_{i\in I}\pi_i$ projects $N$ onto $N_0$. The same construction works for every choice of the marked set among the common lines.

Suppose a polynomial on $F$ of the type required in Theorem A vanishes along $Hs$ to order at least $j$. Its normal coefficient is a $K_0$-invariant function on $N_0$ with the other arguments retained. We show that this coefficient extends to a $K$-invariant one on $N$ with marker in $M$.

For rows 1 and 2, including the variant, precompose by $\pi_I$, and extend the marker coefficient by zero on the orthogonal complement of $M_0$. These operations are $K_0$-equivariant. Sum the translates over $K/K_0$. All translates except the original vanish on $M_0$, since the distinct subsets give distinct orthogonal monomial wedges. For row 2 this uses $g\ge2$. For the variant, every extra monomial uses a letter outside the marked set as $e>0$, as well as the full product $Z$. Thus the pure powers recover the marked set, even on the whole extra wedge.

For row 3, let $D'$ denote the orthogonal complement of all common lines. At each common line $i$, transport the given coefficient to the marker space $i\wedge D$ and to $N_i=\pi_i N$ using a permutation in $K$, keeping the determinant twist. This is well-defined by $K_0$ invariance. For components $i\wedge D'$ precompose by $\pi_i$. Components in $\bigwedge^2 D'$ can be zero. For the component on a pair of common lines $i,j$ we have two prescriptions, say $p_i,p_j$, on $N_i,N_j$ respectively. They agree on the intersection. Indeed a swap of the lines acts identically there, since both exponents are one, and fixes the twisted pair marker. Equality of the two prescriptions is precisely (2) on the normal coefficient. To see it for the original marked line and another common line, choose the second as $x$ in the adapted coordinates. Both $s$ and the intersection of normal spaces lie in $F_2$. Apply (2) to $s+n$ and extract order $j$ in the normal argument (with the order index independent of the line labels). The adapted coordinates can be obtained by an $H$-unitary change, adjusting the phase on the marked line for the determinant condition. For the other pairs transport this equality by the permutations in $K$.

On this pair use the common extension
$$
           p_i(\pi_i n)+p_j(\pi_j n)-p_i(\pi_i\pi_j n).             \tag{3}
$$
All other arguments are understood, including the oriented twisted marker. Commutativity and agreement on the intersection give both restrictions. The formula is symmetric in the two prescriptions, so the collection is $K$-equivariant. This gives the desired extension for row 3.

By Section 3 we can now subtract a restriction of a $G$ invariant to raise the order on $Hs$ by one. The difference continues to satisfy (2). We justify termination for the **compatible submodule** next, since high order in the full space alone would not directly give this assertion for a submodule.

## 5. Surjectivity away from the origin at fixed auxiliary degree

For fixed $t$ let $P_t$ be the $B_0$ module of all $H$-invariant functions on $F,Y,M_0$ in the indicated auxiliary degrees, $C_t$ the compatible submodule (all of $P_t$ in rows 1 and 2), and $D_t$ the image of restriction. These are finite $A_0$ modules. Finiteness of $P_t$ follows from finite generation in all degrees and Section 2. Both $C_t$ and $D_t$ are $A_0$ submodules, as compatibility is unchanged by multiplication by a restricted invariant.

Fix a nonzero closed point of $\operatorname{Spec} A_0$ with maximal ideal $\mathfrak m$. If there is no preimage there is nothing to prove after localization. Otherwise use the unique closed $H$ orbit from Section 2. Apply Section 4 successively. For each $q\ge1$ the Rees argument of Section 3 gives
$$
                         C_t\subset D_t+\mathfrak m^q P_t .
$$
This uses the full module $P_t$ on the right. Apply the Krull intersection theorem to the finite module $P_t/D_t$ localized at $\mathfrak m$. Thus $C_t/D_t$ vanishes there. No assertion is made about a uniform order in $t$ in this step.

## 6. A linear degree allowance

Put $A=\mathbb C[X,Y]^G$ and $B_*=\mathbb C[F,Y]^H$, with an action by restriction of $A$ on $B_*$. Degrees are written $(k,t)$ for $X$ or $F$, and $Y$, respectively. Thus $A_0,B_0$ denote the subrings of $Y$ degree zero. Let $A_+$ be the ideal of strictly positive degree in $Y$. Write $\mathfrak u\subset A_0$ for the ideal of the origin.

**Claim.** For some $T$ and $c$,
$$
       \mathfrak u^c(B_*)_t\ \subset\ (A_+ B_*)_t
                    \qquad\text{for every }t\ge T .                 \tag{4}
$$
First localize at a closed point of $\operatorname{Spec} A_0$ away from the origin. Again it suffices to consider a preimage with minimum $s$. The normal coefficient algebra $\mathbb C[N_0,Y]^{K_0}$ is finite over the restrictions of $\mathbb C[N,Y]^K$. Indeed every $K_0$ invariant extends to $N,Y$ as a $K_0$ invariant by projection onto $N_0$. The product of the linear factors using its finitely many translates by $K/K_0$ gives a monic equation over the $K$ invariants. This integrality and finite generation give module finiteness. Choose generators homogeneous in the normal and $Y$ degrees. Above their maximum $Y$ degree every normal coefficient is a sum of products of a restricted $K$ invariant of **positive** $Y$ degree and a $K_0$ invariant on $N_0,Y$. One may use homogeneous products of the prescribed normal degree.

Use Section 3 on both factors to lift each product to $A_+ B_*$. Subtraction raises the order on $Hs$. Iterating at fixed $t$ and using the Rees argument and Krull intersection as in Section 5 proves that $(B_*/A_+ B_*)_t$ vanishes after localization in all sufficiently high $Y$ degrees at this point. This step concerns ordinary invariant functions with no marker.

For the uniform assertion let $b_i$ be a finite list of bihomogeneous generators of $B_*$ of positive $Y$ degree over $B_0$. At each of the indicated localizations the images of all $b_i$ in $B_*/A_+ B_*$ are nilpotent. The same powers vanish in a neighborhood, by clearing the denominators for the finitely many equations. The union of these open neighborhoods contains the punctured spectrum, since the rings are of finite type over $\mathbb C$ and closed points detect a nonempty locally closed subset. By quasi-compactness there is a common power $e$ such that the classes of $b_i^e$ vanish there. The annihilator in $A_0$ of each such class then contains a power of $\mathfrak u$. Choose $c$ common to the list. Every monomial of $Y$ degree greater than $\sum_i(e-1)\deg_Y b_i$ uses such a power, proving (4).

**From (4) to the slope.** Let $P=\bigoplus_t P_t$, $C'=\bigoplus_t C_t$, $D'=\bigoplus_t D_t$. The latter two are $A$ modules. For row 3 this uses invariance of the restricted multiplier under $\sigma$ at $F_2$, including on the $Y$ argument. The full module $P$ is finite over $B_*$ by taking marker degree one in the invariant ring.

Choose a finite $A_0$ generating set for the degrees $(B_*)_t$ with $0\le t<T$, taking $T\ge1$. Let $L_0$ be the $A$ module they generate. By induction on $t$,
$$
                 \mathfrak u^{c(t+1)}(B_*)_t\subset L_0 .
$$
Indeed for $t\ge T$, use $c$ powers in (4), which leaves the second factor at a smaller $Y$ degree. Multiplying $L_0$ by fixed homogeneous $B_*$ generators of $P$ gives a finite $A$ submodule $L\subset P$ with $\mathfrak u^{c(t+1)}P_t\subset L$.

For $k\ge C_1(t+1)$ the entire component $P_{k,t}$ is already in $L$. To check this, take monomials in finite bihomogeneous generators for $B_*$ over $A_0$, with one of the fixed generators of $P$. We may use the positive $Y$ generators above and one member of a fixed **module** generating set for $B_0$ over $A_0$. Their total first degree is bounded by a constant times $t+1$. The remaining degree is supplied by products of positive-degree generators of $A_0$. Their degrees are bounded, so there are at least $c(t+1)$ such factors for sufficiently large $C_1$.

Finally $L\cap C'$ is a finite $A$ module by Noetherianity. Its image modulo $D'$ is annihilated by a power of $\mathfrak u$. Indeed Section 5 gives this separately on each of its finitely many homogeneous generators, using the Nullstellensatz in $A_0$. In such a module the first degree of any nonzero component is bounded by a constant times $t+1$. Products of generators of $A$ positive in $Y$ contribute at most a constant times $t$, and only boundedly many positive first-degree factors of $A_0$ can occur. This proves Theorem A. $\square$

## 7. Correcting the pair condition

Here is the version of row 3 needed for the application. Take $r\ge2$, $d=r+1$, and let $V\subset T$ be any $H$-submodule. Prescribe the $H$-invariant polynomial only on $F\times M_0\times V$. Suppose (2) holds for
$$
                            v\in V\cap\sigma V .                   \tag{5}
$$
Then the same extension conclusion holds after increasing the constant by a quantity depending only on $r,l$.

First extend the coefficient on $V$ to $T$ by an $H$ projection. On $F_2$ with marker $z\wedge x$ prescribe the value on $\sigma V$ by transport from $V$, keeping $q$ fixed. This gives a well-defined linear prescription on $V+\sigma V$ by (5). Take the block diagonal subgroup on $B',\langle x\rangle,\langle z\rangle$. Together with $\sigma$ it is reductive, preserves $V+\sigma V$, and the prescription is invariant for the simultaneous action, with the character of the twisted marker included. Extend by an equivariant projection to $T$. The difference between this compatible value and the first extension now vanishes on $V$. It is a function of $q\in F_2$ with coefficient in $(T/V)^*$ and the dual of the marked line.

It remains to realize the difference on $F$ while still vanishing on $V$. This is row 1 of Theorem A in the space $B$ with one new letter $x$. We spell out the character bookkeeping. Decompose $T/V$ by $z$ degree $j$. On this part the degree in $B$ is $t-j$. Taking the subgroup acting on $B$ with determinant $\pm1$ and fixing $z$, the list $Zq$ becomes a list of $r$-forms $q$ on $B$, and the twisted marker $z\wedge x$ becomes $x\otimes\det_B^{-1}$. Thus the prescribed difference obeys the hypothesis for row 1, with $r-1$ old letters. The resulting correction on the full list is invariant also under the central scalings of $B$ and $z$ satisfying the determinant condition, because these act by a single character on the given degree block, already trivial for a nonzero prescribed value. Together with the indicated subgroup they generate $H$. A zero component uses the zero lift. This produces the correction on $T/V$ with the required bound since $t-j\le t$. Adding it on the quotient preserves the values on $V$ and imposes (2) on all of $T$. Now use row 3. $\square$
