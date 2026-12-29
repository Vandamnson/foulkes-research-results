# A squarefree row in every fixed rank

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Use brackets of $r$-component columns, writing $V_r(d)$ for products of $k$ brackets and their linear combinations of fixed multidegree $d$, with $\sum_i d_i=rk$. For $r=1$ a bracket means one coordinate. Designate one row by $x$, and keep the entire polynomial modulo the squares in that row,
$$
               R_r f=f\bmod (x_i^2:i\text{ a column label}).
$$
Thus we keep **all** coefficients for choosing $k$ distinct labels in that row. When $r>1$ each coefficient is a bracket polynomial of rank $r-1$. Let $I_r(d)=\ker R_r$ in this multidegree.

On the ordinary comparison take $b=a+1$ and suppose
$$
                   [s_\lambda]h_a[h_b]>[s_\lambda]h_b[h_a].
$$
Pad $\lambda$ to $a$ parts. Let $F$ be any nonzero letter highest vector of this type in the kernel of the averaged one-letter transfer. For each ordered $r$-set use as bracket the determinant differential on the first $a-r$ letter coordinates and all slots except that set, in increasing order. Multiply by the sign of the omitted list followed by the included list. We write $f(\partial)$ for this substitution, always without projection.

**Theorem 1.** For each fixed $r\ge1$ there are constants $A,H,L$ such that for $a\ge A$ the following hold.

1. For $H$ polynomials in $I_r(d)$ on mutually disjoint label sets, with arbitrary and possibly different multidegrees, the product of their differential operators kills $F$.
2. One can choose a bracket polynomial $B$ of at most $L$ brackets with $B(\partial)F\ne0$, such that on labels disjoint from $B$ the map
$$
                          f\longmapsto (B f)(\partial)F                 \tag{1}
$$
factors linearly through $R_r$ in **every** multidegree. The polynomial $B$ may depend on $F$.

There is no hypothesis on a row length or on parity. The constants are nonexplicit. This is a necessary condition on a failure, leaving the unrestricted comparison open.

For a monomial, having no system of distinct representatives for the omitted sets suffices for $R_r f=0$. This recovers the [disjoint Hall restriction](../bounded-pieri/Proof.md#1-results). The theorem also detects cancellations. In rank two the triangle $[12][23][31]$ and the difference $[12]^2[34]^2-[13]^2[24]^2$ are examples. For rank three and six columns of degree three the map in (1) has rank at most 15 on a space of dimension 40, by the [exact coefficient calculation](descent.txt). The theorem does not allow us to replace $R_3$ by two successive extractions. Five columns of degree three already give rank six for the first extraction and zero for the two together.

The key construction recovers a hyperplane from second derivatives. It makes an extra column supply a prescribed mark in **every** squarefree term, while specifying one of the coefficients. We prove the construction first.

## 2. A test for the missing coefficients

Put $U=\mathbb C^r$. Regard a polynomial of degree $d_i$ at column $i$ as a functional on $\operatorname{Sym}^{d_i}U$, evaluated on the $d_i$th power of that column. Write $\widehat f$ for the resulting multilinear functional. For $\eta\in U^*$ let $\partial_\eta$ denote contraction as a derivation on symmetric tensors.

The condition $R_r f=0$ is equivalent to
$$
        \widehat f(q_1,\ldots,q_l)=0
      \quad\text{whenever some }0\ne\eta\in U^*
              \text{ satisfies }\partial_\eta^2 q_i=0\text{ for all }i.  \tag{2}
$$
Indeed take $U=\mathbb C y\oplus\ker\eta$ with $\eta(y)=1$. Each test tensor is a sum of terms of degree zero and one in $y$, with all other letters in $\ker\eta$. Polarize the other letters at each column. The nonzero candidates have one $y$ at exactly $k$ positions by the determinant character. These are exactly the tests in $R_r$, up to nonzero binomial factors. The choice of splitting is immaterial by the same character.

Assign marks $m_i\in\{0,1\}$ with $\sum m_i=k$, adding degree-zero columns if needed. Put $D=\mathbb C z\oplus U$ and let $\xi$ be the coordinate dual to $z$ vanishing on $U$. On form lists use the representations
$$
 \begin{aligned}
 X_i&=\operatorname{Sym}^{d_i+m_i}D\otimes\det_D^{-m_i},&
 X&=\bigoplus_i X_i,\\
 Y_i&=z^{m_i}\operatorname{Sym}^{d_i}U\otimes\det_D^{-m_i},&
 Y&=\bigoplus_i Y_i .
 \end{aligned}
$$
Omit the type $(0,0)$. Use $G=\mathrm{GL}(D)\times\{1,-1\}$ with the extra sign acting by $\zeta^{m_i}$. Within Sections 2–4 let $H$ denote the centralizer of the torus scaling $z$ alone. The torus has fixed space $Y$ in $X$. Write
$$
               \mathcal A=\mathbb C[X]^G,\qquad
               \mathcal B=\mathbb C[Y]^H .
$$
We need two facts from the [bounded-multiplicity proof, Sections 2–4](../bounded-pieri/Proof.md#2-a-restriction-of-invariant-functions). For each finite list the image of $\mathcal A$ in $\mathcal B$ contains every sufficiently high homogeneous degree. Also every $H$-minimum in $Y$ for compatible tensor norms is a $G$-minimum in $X$, with stabilizer the complexification of its compact part. We use the same affine quotient and reductive invariance facts as in that proof. Determinant bases will be suppressed.

## 3. Recovering a direction

Call a polynomial map $P:X\to\operatorname{End}(D)$ admissible if
$$
    0\ne\ell\in D^*,\qquad \partial_\ell^2 S_i=0\quad\text{for every }i
              \quad\Longrightarrow\quad P(S)|_{\ker\ell}=0.            \tag{3}
$$
Take the target action by conjugation. For an equivariant admissible map its restriction to $Y$ has the form
$$
                P(s)=p(s)\,z\otimes\xi,\qquad p\in\mathcal B .            \tag{4}
$$
Indeed (3) kills $U$ there, and the torus forces $P(s)z$ into $\mathbb C z$. In particular $p$ is the restriction of the trace.

Consider the ideal $\mathfrak b\subset\mathcal B$ of functions vanishing on both of the following sets in $Y$, writing $s_i=z^{m_i}q_i$.

* There is a nonzero $\eta\in U^*$ with $\partial_\eta^2 q_i=0$ for every $i$.
* There is a nonzero $\eta\in U^*$ with $\partial_\eta q_i=0$ for every **marked** $i$.

**Lemma 2.** For a fixed finite list some power $\mathfrak b^N$ consists of restrictions (4) of equivariant admissible maps.

**Proof.** First take an $H$-minimum $s$ outside both sets. The projective equations
$$
                          \partial_\ell^2 s_i=0\quad\text{for all }i     \tag{5}
$$
have the unique solution $[\xi]$, and this solution is reduced. For $\ell=c\xi+\eta$ the marked equations are
$$
                     z\partial_\eta^2 q_i+2c\partial_\eta q_i=0,
$$
and the other equations are $\partial_\eta^2 q_i=0$. The two terms in the marked equation have distinct $z$ degrees. This gives uniqueness by the first exclusion. In the chart $c=1$ the linear parts span all coordinates of $\eta$ by the second exclusion. Thus the local ring is a field by Nakayama's lemma.

There is an admissible map, without the equivariance requirement for now, with value $z\otimes\xi$ at $s$. Here are details. Form the matrix of the degree-$q$ multiples of the equations $\partial_\ell^2 S_i=0$, in monomials of $\ell$, using all monomials of degree $q-2$ as multipliers. At $S=s$ its rank for sufficiently large $q$ is the number of columns minus one. Indeed the saturation of the homogeneous ideal of (5) is the ideal of the reduced point. The two ideals agree in high degrees, by using a common power of the irrelevant ideal on the finitely many generators of the saturation. Select a full independent set of rows at $s$ and use the vector of signed maximal minors for the variable list $S$. Whenever $\ell$ satisfies the hypotheses in (3), this vector is zero or proportional to the monomial vector of $\ell^q$. This follows from the kernel of the selected rows, also when their rank drops. Keep just the coordinates corresponding to $\ell(z)^{q-1}\ell(e_j)$ for a basis $e_j$ starting with $z$. They give a covector proportional to $\ell$, possibly zero. Tensor with $z$ and normalize by a nonzero constant at $s$. This proves the assertion.

The space of admissible maps is a $G$-stable polynomial submodule of $\mathbb C[X]\otimes\operatorname{End}(D)$. On the closed orbit $Gs$ the images of its evaluations form a vector subbundle of the trivial bundle. Indeed take finitely many module generators. Their columns have constant rank on the orbit by transitivity, so locally a nonvanishing minor gives a frame for the image. The compact stabilizer preserves $\mathbb C\xi$ by uniqueness in (5), hence also $\mathbb C z$ by unitarity. Thus the full stabilizer fixes $z\otimes\xi$. This element of the image fiber determines an equivariant section on the orbit by the homogeneous bundle description. Affineness gives a lift through the generators to a polynomial admissible map, using that the orbit is closed. Exactness of reductive invariants gives an equivariant lift. Its trace at $s$ is one.

Let $\mathcal J$ be the set of scalar restrictions in (4). This is closed under addition and multiplication by the image of $\mathcal A$. Every closed point of $\operatorname{Spec}\mathcal B$ at which $\mathfrak b$ does not vanish has an $H$-minimum representative outside both sets. The preceding construction shows that $\mathcal J$ does not vanish there. Hence $\mathfrak b^q\subset\mathcal B\mathcal J$ for some $q$ by the Nullstellensatz and finite generation. The ideal $\mathfrak b$ vanishes at zero. For a further sufficiently large $t$, $\mathfrak b^t$ lies in the image of $\mathcal A$ by the high-degree restriction result. Multiplication gives $\mathfrak b^{q+t}\subset\mathcal J$, as required. $\square$

## 4. Many disjoint copies

Fix a bound on the degrees $d_i$. A single $N$ in Lemma 2 works for **every list length**. To see this, take a list with $\dim\operatorname{Sym}^{d}U$ entries of each type $(m,d)$ and apply the lemma. For a longer list the space of scalar restrictions $\mathcal J$ and the ideal $\mathfrak b$ are stable under linear changes of list indices within each type, as follows directly from their definitions. Setting extra entries equal to zero carries $\mathfrak b^N$ into the corresponding ideal power for the short list. A map for the short list can ignore the extra entries and still satisfy (3).

Work at any fixed homogeneous polynomial degree. Take the factorial inner product for unitary coordinates on the list, so that setting extra entries equal to zero is adjoint to ignoring those entries. If an element of $\mathfrak b^N$ is orthogonal to $\mathcal J$, its restriction to the short list belongs to the short $\mathcal J$ and is orthogonal to it. Thus this restriction is zero. The same applies after all unitary changes within types. Every point of $Y$ can be put in the short list by such changes, by matrix rank. To conclude the inclusion without assuming $\mathcal J\subset\mathfrak b^N$, apply the same argument to the orthogonal projection of an element of $\mathfrak b^N$ onto $\mathcal J^\perp$. After each change and truncation it still belongs to the short $\mathcal J$, since elements of $\mathcal J$ themselves truncate into the short $\mathcal J$. This proves the inclusion. Shorter lists can be padded with zeros. All maps may be taken homogeneous in each list entry by extracting the specified multidegree. Indeed (3) is stable under separate scalings.

Now fix $0\ne f\in I_r(d)$ with $k>0$ brackets and $m$ labels of positive degree. Take an even number $e\ge r$ of disjoint copies. Mark $ek$ positions, using **every label of the first copy**, which is possible since $m\le rk$. If there are too few positions, add marked positions of old degree zero. Extend the product of the multilinear functionals $\widehat f$ to these scalar positions by multiplication. On $Y$ this product belongs to $\mathcal B$. Its determinant character is cancelled by the $ek$ twists, and $ek$ is even.

This product lies in $\mathfrak b$. The first vanishing follows from (2). In the second test, the first copy uses only tensors in $\operatorname{Sym}^{d_i}(\ker\eta)$, so a positive determinant power vanishes on it, by polarization. The same argument works for this product viewed on a larger disjoint union of lists, ignoring the other entries. Take $N$ such groups. We get an equivariant admissible map $P$, multilinear in the list entries, with
$$
       P((z^{m_i}q_i)_i)
            =\left(\prod_{\text{copies}}\widehat f\right)
                 \left(\prod_{\text{scalars}}q_i\right)z\otimes\xi .    \tag{6}
$$
Here the product has $eN$ copies in total. The use of whole marked copies is important. A system of equations (5) can have a unique projective point with nonzero tangent space.

## 5. From the map to an output polynomial

Let $p=keN$ be the number of marks for one list as above. Give each label a column $w_i=x_i z+v_i$ of $D$. Write $P(w)$ for evaluation at the tensors $w_i^{d_i+m_i}$ in fixed determinant bases. With one special column $w_c$ and $r$ new columns $w_{j_1},\ldots,w_{j_r}$ make the polynomial
$$
          Q_c=\det\big(P(w)w_c,w_{j_1},\ldots,w_{j_r}\big).             \tag{7}
$$
It has determinant character $\det_D^{p+1}$ by equivariance and the twists, and hence is a linear combination of products of $p+1$ brackets, by the invariant theorem for vectors.

There are two useful properties.

1. Reduce modulo $x_i^2$ on all list entries. Then $Q_c$ is divisible by $x_c$. Indeed each input power has just the two terms $v_i^{d_i+m_i}$ and $(d_i+m_i)x_i z v_i^{d_i+m_i-1}$ in this reduction. Every choice of terms satisfies (3) with $\ell=\xi$. Multilinearity gives the assertion. When $w_c=z$ we retain the coefficient multiplying $x_c$.
2. Choosing the list marks specified in (6), $x_c$ and no other $x$ gives up to a nonzero scalar the product of the $eN$ copies of $f$ and the old bracket $[j_1\cdots j_r]$. This follows from (6), with scalar $\prod_{m_i=1}(d_i+1)$.

We use the [coefficient rule](../bounded-pieri/Proof.md#7-three-disjoint-sets) for the transfer
$$
           M=\operatorname{Av}_{a+1}\prod_{j=1}^a E_{uj},\qquad
                     E_{ij}=z_i\cdot\partial_{z_j},
$$
where $z_i$ now denotes a slot vector independent of the formal columns $w_i$. An ordinary failure supplies $F\ne0$ in $\ker M$ by equivariance. Signed complementary minor substitution respects the bracket identities by exterior duality. A rank $r+1$ output bracket omits its $r+1$ indicated labels. At a possible receiver $v$ set $w_v=z$ in the output polynomial and reduce modulo $x_i^2$ elsewhere. In each coefficient, substitute old signed minors on the remaining slots, then transfer to $v$ once from every unmarked old label. With the signs for the receivers the sum is zero. At any fixed receiver the overall sign is common for a fixed multidegree.

Use six polynomials (7) with disjoint lists and disjoint new $r$-sets. In three take $c=u$ and in the other three take $c=t_1,t_2,t_3$ respectively, distinct further labels. Put
$$
 \begin{aligned}
       K&=6(p+1),& D_0&=b-K,\\
       S&=\{\text{all six lists and all six new }r\text{-sets}\},&
       Z&=[a]\setminus S .
 \end{aligned}
$$
Take $a$ sufficiently large with these sizes fixed. Here $[a]$ denotes the old labels. The $t_i$ range over distinct elements of $Z$. Any receiver other than $u$ misses at least two of the three lists through $u$ and their new $r$-sets. Thus two factors of $x_u$ are forced and the contribution is zero. At $u$ the three $t_i$ are forced marks with no old degree. There remain $K-6$ marks in $S$ and therefore
$$
                     h=|S|-K+6
$$
donors in $S$. This is nonnegative, since the lists contain their specified marks.

Let $g(u)$ be the sum of the contributions at $u$ after transferring just from the donors in $S$, a polynomial of degree $h$ at the receiver. This expression is independent of the choices of $t_i$, since they are marks of degree one and have no old degree. On $Z$ it has degree $D_0$ per slot and is symmetric since $K$ is even. We have
$$
         |Z|=D_0+5-h,\qquad
         \prod_{j\in J}E_{uj}g(u)=0
                  \quad(J\subset Z,\ |J|=D_0+2-h).                    \tag{8}
$$

## 6. Transfers and isolation

We recall the [argument with an initial receiver degree](../common-receiver/Proof.md#4-consequences-on-the-other-slots). In (8) we may assume $D_0\ge h$. Transfer from $D_0+1-h$ positions in $Z$. Every further transfer into $u$ from the four remaining positions kills the result. On these positions together with $u$ only types of first part at most $D_0+1$ occur, by taking highest vectors in the common kernel with $u$ first. Thus $E_{xy}E_{xz}$ kills this result for remaining positions with $y,z\ne x$, allowing $y=z$.

For distinct $i,j$ also outside $x,y,z$, choose $D_0-h$ common donors in $Z$ avoiding all five and use either $i$ or $j$ for the last position. Commute the two operators just obtained back through these transfers. The last transfers from $i$ or $j$ vanish at equal degrees, so their reverses also vanish by adjunction in the factorial norm and the commutator. Commuting a reverse with the other forward transfer, then cancelling the $D_0-h$ strict steps gives
$$
                         E_{ij}E_{xy}E_{xz}g=0 .                       \tag{9}
$$
Strict steps are injective since the donor degree exceeds the current receiver degree.

In (9) the cross transfers $E_{ij}$ and $E_{xy}E_{xz}$ act on disjoint positions. On a symmetric equal-degree pair of degree $D_0$ the two-row types $(2D_0-l,l)$ have $l$ even. For even $b$ also $D_0$ is even, so vanishing of a square of a transfer implies vanishing of that transfer. Taking $z=y$ in (9), either $g$ or a nonzero $E_{ij}g$ therefore transforms by $\det^{D_0}$ on at least $|Z|-2$ positions if $g\ne0$. Every old cofactor uses those positions, and the internal transfers are separate. Twisting back, some component of $F$ on them has character $\det^b$. Matrix Cauchy gives full slot type $\lambda$. By interlacing all but boundedly many parts of $\lambda$ equal $b$.

For odd $b$, the first transfer on such a pair is injective. Thus $E_{xy}E_{xz}g=0$ throughout $Z$. Every type there has first part at most $D_0+1$. Indeed exponentials of transfers to $x$ raise its degree by at most one, and following by block lower triangular transformations with $x$ first cannot further increase this degree. Such products are dense. Complementing at width $D_0+1$ gives a multilinear weight with trivial permutation character, since this width is even. By Schur–Weyl duality the complement is a single row if nonzero. Hence all but at most one part on $Z$ equal $D_0+1$. The same twist and interlacing give all but boundedly many parts of $\lambda$ equal to $b+1$.

Both conclusions are impossible for sufficiently large ordinary failures by the [bounded-exception comparison](../reverse-growth/Theorem.md#1-statement). We conclude that $g=0$.

Prescribe the marks of (6) on each list. Let $R\subset S$ be the resulting $h$ donors. For each $i\in R$ take a fresh $r$-set $L_i$ outside $S$, mutually disjoint. Put $n=a-r$ and let $\partial_j^0$ be the first $n$ derivative coordinates at $j$. Define a vector $v_i'$ of commuting differential operators by
$$
         v_i'\cdot w=\pm\det\big(w^0,(\partial_j^0)_{j\notin\{i\}\cup L_i}\big)
$$
on slot vectors $w$, orienting so that $v_i'\cdot\partial_i=[L_i]$. For $j\in S\setminus\{i\}$ we have $v_i'\cdot\partial_j=0$ by column repetition. Substitute $\sum_{i\in R}\tau_i v_i'$ for the independent receiver variable in $g=0$, acting on coefficients. The coefficient of $\prod_{i\in R}\tau_i$ keeps just the prescribed donor set. By (7) this gives
$$
                 \left(\prod_{\nu=1}^{6eN} f_\nu\right)
                 \left(\prod_{\mu=1}^{6+h}[J_\mu]\right) F=0,          \tag{10}
$$
with differential substitution understood. The $f_\nu$ are copies of $f$, and the $J_\mu$ are disjoint fresh $r$-sets, including those in (7). All labels of degree zero can be placed separately.

Each extra bracket in (10) can be supplied by one further copy of $f$. Indeed expand these copies into bracket products and take one bracket in each term, with all remaining factors applied afterwards by commutation. Thus a bounded number of disjoint copies of **this** $f$ kills $F$ for every sufficiently large ordinary failure.

## 7. Uniformity over all polynomials

Use the ordinary polynomial ring on $r$ rows and countably many columns. The ideal generated by all elements of the $I_r(d)$ is generated by relabelings of a finite list of such elements. This is the same [fixed-row Noetherianity argument](../bounded-pieri/Proof.md#6-a-finite-list-of-hall-violations) using [Hillar and Sullivant](https://arxiv.org/abs/0908.1777), see [Draisma, Theorem 2.3](https://arxiv.org/pdf/1310.1705#page=10). One may start with finitely many basis elements for each degree list, then use all their relabelings, so the initial sequence of choices is countable. Take the given multidegree in a generating expression, then average the multipliers over the compact special unitary group in the rows. This expresses each element as a sum of products of a relabeled generator and a bracket polynomial using only the original labels. Nonnegative degrees exclude any new labels. All expressions survive cofactor substitution as polynomial identities.

Apply the conclusion of Section 6 to each generator. Take $A$ large enough for all these tests and choose $H$ so that among $H$ choices of generators some generator reaches its required count. Expanding $H$ arbitrary polynomials on disjoint label sets now gives zero term by term. This proves part 1.

Choose a product $B$ of the largest possible number of disjoint relabeled generators acting nontrivially on $F$, with the empty product allowed. Its bracket count is bounded by $(H-1)$ times the largest generator count in brackets. On disjoint further labels each element of $I_r(d)$ kills $B(\partial)F$ by expansion and maximality. This is exactly the factorization in part 2. No transfer-kernel condition on the derivative $B(\partial)F$ has been assumed. $\square$
