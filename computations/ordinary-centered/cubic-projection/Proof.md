# Two short rows and a projection from binary quadratics

Research draft of 24 December 2026, developed with OpenAI Codex. We work over the complex numbers. The argument and its checks await independent review and formal verification.

## 1. Result

Let $a\ge2$ and let $b=a+g$ be odd with $g\ge1$. Take $\lambda\vdash ab$ of length at most $a$, pad to $a$ rows and suppose
$$
 \lambda=(b+\alpha_1,\ldots,b+\alpha_{a-2},u,v),\qquad
 b\ge u\ge v\ge0,\qquad |\alpha|=2b-u-v,                       \tag{1}
$$
where $\alpha$ is a partition padded by zeros. Let $L=\ell(\alpha)$ count the rows strictly above $b$. In particular no row among the first $a-2$ falls below $b$.

**Theorem 1.** Assume $g\ge2$ or $u\ge1$. Put
$$
 d=g+2,\qquad H=8L+3(g+1)-u-v,\qquad
 C_d=\begin{cases}4&d=3,\\ d(d-1)&d\ge4.\end{cases}
$$
If $H<0$ the source vanishes. For $H\ge0$ the proposed ordinary comparison is
$$
 \boxed{
 b\ge (9d-6)H+3+3(d-1)(2C_d-1)
 \quad\Longrightarrow\quad
 [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a].
 }                                                               \tag{2}
$$
Here $h_i$ denotes a complete symmetric function and $s_\lambda$ a Schur function. Rows, including the two short ones, can coincide.

**At gap one.** For even $a$ with $b=a+1$ and $u\ge1$, the bound $b\ge168L+150$ suffices. With $u=v=1$ it suffices that
$$
                             b\ge168L+129.                         \tag{3}
$$
In particular the inequality holds on the [family of nearly square diagrams](../three-directions/Proof.md#9-how-many-derivatives-can-a-repeated-argument-miss) of Section 8 for all even $a\ge57000$. Those diagrams have positive source. The previous [evaluation away from the diagonal](../three-directions/Proof.md#10-detecting-the-near-square-vectors-off-the-diagonal) recovered particular vectors. Here we count all copies at the indicated weights, with a larger size requirement. The linear comparison concerns an auxiliary projection and does not assert injectivity for the canonical Foulkes–Howe map.

The proof uses all but a controlled number of sites as binary quadratics. Multiplying such a quadratic by a product of new letters gives a form of degree $d$. A single repeated quadratic, chosen to be $xy$, gives the product of the $d$ coordinate letters. On this product a signed permutation test suffices. The main point is to reduce arbitrary tensors of many quadratics to that test without a bound on their permutation types.

The result permits $L$ to be a small positive fraction of $a$ at fixed gap. It does not treat arbitrary deviations on the deficit side. In particular the proof omits $g=1$, $u=v=0$. The unrestricted ordinary conjecture remains open in this work.

## 2. The two spaces

Write $D=\mathbb C^d$ with ordered basis $x,y,z_1,\ldots,z_g$ and $B=\langle x,y\rangle$. Put $A(E)=\mathbb S_{(u,v)} E$ and $\Delta=u+v$. Use the symbols of a basis as polynomial generators. Write $Y$ for a matrix of these generators in $n$ columns (sites), with a row for each basis element of $E$, and $X$ for a second matrix of $L$ rows in the same columns. Impose the relations
$$
                              Y X^{\mathsf T}=0 .                  \tag{4}
$$
In the quotient take polynomials alternating in the sites and highest of type $\alpha$ in the $X$ letters. Tensor with $A(E)$ and take $\mathrm{SL}(E)$ invariants at total $E$ degree $b\dim E$, including $A(E)$. Only the matrix variables enter (4). At each site prescribe the difference of the two degrees as follows.
$$
\begin{array}{c|ccc}
       & n&E&\deg Y_i-\deg X_i\\ \hline
 S     & a&B&0\\
 T     & b&D&g
\end{array}                                                       \tag{5}
$$
These dimensions are the left and right multiplicities in (2).

Indeed, subtract $b$ from the padded parts and dualize the site representation in the [mixed Cauchy identity](../mixed-center/Mixed.md#1-rational-cauchy-identity). The degree differences become $0,g$. The twist gives the alternating character since $b$ is odd. The two $Y$ types are $(b-v,b-u)$ and $(b^g,b-v,b-u)$, exactly $\det^b\otimes A(E)^*$. Pairing with $A(E)$ gives (5). The two alphabet lengths sum to at most the number of sites. For the quotient argument and the dual convention see [the matrix model](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices).

We record a fact about (4). For $n\ge L+\dim E$ the quotient can be tested by taking general $X$ of rank $L$ and $Y$ with rows in its kernel. Here and below the kernel of $X$ uses the coordinate pairing. Indeed for any solution one can approximate $X$ by full-rank matrices in the annihilator of the rows of $Y$. That annihilator has dimension at least $L$. The stratum of full rank $X$ is a vector bundle over the full-rank locus, hence irreducible, and any fixed maximal minor of $X$ can be taken nonzero on a dense open subset. The ideal is radical. For example the entries of (4) have relatively prime squarefree initial monomials in the [order for the harmonic model](../harmonic-products/Algebra.md#1-harmonic-realization). A nonzero reduced remainder has an initial monomial no power of which lies in the initial ideal. This proves the assertion, also with a fixed tensor factor.

## 3. Splitting according to empty sites

Call a site empty if its $X$ degree is zero in a given monomial. In the source an empty site is constant. There is at most one in any nonzero alternating sum. Choose alternating representatives of the stated types, which exist by complete reducibility at fixed total degrees.

It is important to perform this separation also **after** imposing the relations. We use it when $a\ge 3L+4$, which follows from (2) in the nonzero case as explained below.

**Lemma 2.** Under this size condition the kernel of the restriction at $X_a=0$ in the source has representatives positive at every site. The image has representatives on $a-1$ sites positive at every site. In both statements vanishing of classes can be tested on (4) with $X$ of full rank.

**Proof.** Before imposing (4), denote the alternating space at site difference zero on $m$ sites by $F_m$. Use all degrees, with $E=B$, before tensoring with $A(B)$ and extracting any types. Let $P_m$ be the subspace positive at every site. Regard these as modules over the polynomial algebra in $2L$ symbols, acting by multiplication by the entries of (4), summed over the available sites. There are exact sequences of modules
$$
              0\longrightarrow P_m\longrightarrow F_m
                \longrightarrow P_{m-1}\longrightarrow0.          \tag{6}
$$
The last map sets $X_m=0$. At difference zero this deletes a constant site. Surjectivity follows by alternating the extension with a constant at the last site. The module actions are compatible because the deleted site's contribution to each relation vanishes.

Write $H_i$ for Koszul homology on these $2L$ symbols, so $H_0$ imposes the relations. For $m\ge L+2$, $H_i(F_m)=0$ for $i>0$. Indeed the regular sequence used in Section 2 gives exactness in the whole polynomial ring. The site differences and alternating character can be extracted exactly because the relations have site difference zero and are invariant in the sites. In particular $H_0(F_m)$ is the alternating part of the ordinary quotient. Applying the long exact sequences to (6) gives
$$
 H_i(P_m)\simeq H_{i+1}(P_{m-1})\qquad(i\ge1,\ m\ge L+2).
$$
Thus $H_1(P_{a-2})=0$ by $2L$ iterations, since the complex has length $2L$. For $L=0$ the vanishing is immediate. It follows from (6) at $m=a-1$ that $H_0(P_{a-1})$ injects into $H_0(F_{a-1})$. Now (6) at $m=a$ identifies the kernel of restriction to $H_0(F_{a-1})$ with the image of $H_0(P_a)$. Tensor and take the required types. This proves both assertions using Section 2. $\square$

**Counting the exceptional degrees.** Before restriction, any nonzero representative needs at least $a-1$ positive sites. The singletons, meaning sites with $X$ degree one, are distinct in the alternating product and there are only $2L$ basis choices there. Consequently $2b-\Delta\ge2(a-1)-2L$. Thus
$$
                 \Delta\le 2L+2(g+1),\qquad H\ge 6L+g+1           \tag{7}
$$
whenever $S>0$. This proves the vanishing assertion in Theorem 1 and makes $a\ge3L+4$ immediate from (2) when needed.

For $p=0,1$ take the kernel and image of Lemma 2 respectively. A class in the corresponding space is represented on
$$
                              n=a-p
$$
positive sites, with $\mathrm{SL}(B)$ invariance including the auxiliary tensor $A(B)$. We choose representatives linearly. A nonzero class has nonzero restriction to the full-rank chart of (4). To compare dimensions it suffices to construct independent target classes for each of these two spaces and to separate their images. We will use exactly $g+p$ empty sites in the target representatives.

## 4. A projection with one repeated quadratic

Put $Z=z_1\cdots z_g$ and $P_0=xyZ\in\operatorname{Sym}^dD$. The natural map on each binary quadratic is $q\mapsto Zq$. We first treat a repeated input $q$.

Use a polynomial $\mathrm{GL}(B)$ module $U$ of degree $2h$, a polynomial $\mathrm{GL}(D)$ module $W$ of degree $dh$, and a linear map $J:U\to W$ intertwining $\mathrm{GL}(B)$ acting on the first two letters. Require that every $z_i$ has weight $h$ on the image. For $e\in\{0,1\}$ we use the following condition on weight $(h,h)$ of $U$:
$$
 w\mapsto \frac1{d!}\sum_{\pi\in S_d}(\operatorname{sgn}\pi)^e\pi Jw
 \quad\text{is injective on }\quad
         \{w:(xy)w=(-1)^e w\}.                                    \tag{8}
$$
The notation $(xy)$ acting on a vector denotes the transposition of letters. Permutations in (8) act on the $d$ letters, independently of site permutations.

**Lemma 3.** Assume (8) for $e\equiv t+h\bmod 2$ and
$$
                     t\ge d(d-1),\qquad t\ge(d-1)h .              \tag{9}
$$
Then every binary invariant functional $f(q,w)$, homogeneous of degree $t$ in a binary quadratic $q$ and linear in $w\in U$, is the restriction of an $\mathrm{SL}(D)$ invariant functional of the same degrees under $(q,w)\mapsto(Zq,Jw)$.

**Proof.** By homogeneity $f$ transforms under $\mathrm{GL}(B)$ by $\det^{t+h}$. The linear functional $f(xy,-)$ is supported on the weight $(h,h)$ and has transposition character $(-1)^{t+h}$. Indeed apply diagonal matrices and the transposition to $xy$. By (8) there exists a linear functional $\phi$ on $W$, supported on weight $(h^d)$ and transforming under permutations by $\operatorname{sgn}^{t+h}$, such that $\phi(Jw)=f(xy,w)$. To obtain it, define the desired functional on the image of the injective map in (8), extend it linearly and precompose with the weight and permutation projections. The opposite transposition eigenspace is killed by the permutation projection.

For an invertible $d$ by $d$ matrix $M$ consider
$$
       \det(M)^{t+h}\,\phi\big(W(M^{-1})\,w'\big),\qquad w'\in W .  \tag{10}
$$
This is polynomial in $M$ because the inverse costs at most $dh$ determinant factors. Scaling its columns shows degree $t$ in each, and permuting them shows symmetry. By [OpenAI, Quadratic stabilization, Theorem 1](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L77-L98), (10) is the evaluation of a polynomial of degree $t$ on the product of the $d$ columns in $\operatorname{Sym}^dD$, linear also in $w'$. This is exactly the restriction map in that theorem applied with letter space $D^*$. Complete reducibility allows an $\mathrm{SL}(D)$ invariant lift, since (10) is invariant under simultaneous left action on $M,w'$.

At $M=I$ the lift gives $\phi(w')$. Restricted to $Zq,Jw$ it therefore agrees with $f$ at $q=xy$. Both restrictions transform by $\det^{t+h}$ on $B$. The orbit of $xy$ contains all nonsingular binary quadratics, proving equality everywhere. $\square$

**A quartic at $d=3$.** For every even $t\ge C_d$ an invariant of a single form of degree $d$ restricts on $Zq$ to the $t/2$ power of the discriminant of $q$. Lemma 3 with $h=0$ and trivial modules gives this except for $d=3$, $t=4$. For that case put four symmetric cubic tensors at four vertices. Each supplies one index to each of the other three vertices. At each vertex contract the incoming indices in increasing order of sender by the alternating three-tensor. This gives an invariant quartic on setting the inputs equal.

Use for $xyz$ the tensor equal to one on distinct triples of indices and zero elsewhere, up to a scalar. The four outgoing words are permutations of $123$, with destinations in increasing order. Fix the first to be $123$. Requiring distinct indices at every destination gives the following possibilities for the other three words, by filling one destination at a time.
$$
 (132,231,321),\quad(132,321,231),\quad(231,132,321),\quad(312,231,123).
$$
Each has product of the four signs equal to $+1$. Relabeling preserves this product, giving value $24$ with the chosen normalization. Thus restriction to $zq$ is nonzero at $q=xy$, and rescaling gives the desired discriminant square by the open binary orbit.

**Optional independent check for $d=3$.** We can also use $t\ge3$ in place of $t\ge6$ in (9). Here is a small independent check with [integer matrices reduced modulo 10009](products.py). Let $R_j$ be the polynomials of degree $j$ in each of three ordered ternary columns. Let $V\subset R_1$ be the ten coefficients of their product. The ranks are
$$
 \begin{array}{c|rr}
             &\text{columns}&\text{rank}=\text{dimension of target}\\ \hline
 \operatorname{Sym}^3 V\longrightarrow R_3^{S_3}&220&220\\
 V\otimes R_3\longrightarrow R_4&10000&3375 .
 \end{array}                                                       \tag{11}
$$
For the matrix rule use monomial coordinates. A basis vector of $V$ sums the distinct assignments of three given letter indices to the three columns. At the first line keep one coefficient per orbit. The [record](products.txt) checks surjectivity in every letter weight. Higher ordered degrees follow by multiplying by $R_1$, since $R_1 R_j=R_{j+1}$. Averaging in the columns gives $V R_j^{S_3}=R_{j+1}^{S_3}$ for $j\ge3$, as $V$ is fixed. Thus the first line propagates. This gives a second route for gap one. The general proof of (2) uses (9) and the quartic argument, independently of (11).

## 5. Many independent quadratics

**Lemma 4.** Suppose there are $k$ binary quadratic factors and the modules $U,W$ and map $J$ of Section 4. Put $b=k+h$. Require (8) with $e\equiv b\bmod 2$ also after adjoining any number $j$ of extra quadratic factors on the binary side and the corresponding degree-$d$ factors on the other side. This replaces $h$ by $h+j$ and $J$ by $J\otimes(q\mapsto Zq)^{\otimes j}$.

If
$$
                   k\ge 2h+3+3(d-1)(3h+2C_d-1),                  \tag{12}
$$
then the map
$$
   (\operatorname{Sym}^2 B)^{\otimes k}\otimes U
       \ \longrightarrow\ (\operatorname{Sym}^d D)^{\otimes k}\otimes W,
        \qquad (q_i,w)\longmapsto (Zq_i,Jw)                       \tag{13}
$$
followed by projection on the $\mathrm{SL}(D)$ invariants is injective on the $\mathrm{SL}(B)$ invariants.

**Proof.** We prove that every invariant functional on the binary side extends to an invariant functional on the other side. This proves injectivity by averaging on the compact groups.

First reduce to polynomials in **three** binary quadratics $q_1,q_2,q_3$, of combined degree $k$, linear in $w\in U$. Indeed the degree-$k$ polynomials on an arbitrary list of binary quadratics are spanned by $k$th powers of linear forms. Each such linear form uses at most three linear combinations of the quadratics by expanding in a basis of the dual of $\operatorname{Sym}^2 B$. Average over $\mathrm{SU}(B)$ to retain the invariant polynomials with the extra argument. The linear combinations commute with both the group action and $q\mapsto Zq$. After extension, substitute back the same combinations and extract degree one at each original position. Thus the reduction is valid also for unsymmetrized tensors.

**Contractions.** Each binary invariant under consideration is a sum of products of scalar pairings of the three quadratics times an invariant of degree
$$
                                  r\le 2h+3                        \tag{14}
$$
in the quadratics, still linear in $U$. We include details to control the constant. Embed $U$ as a summand of a sum of tensor powers $B^{\otimes 2h}$ by Schur–Weyl duality. Polarize. By the binary invariant theorem the functionals are spanned by pairings of the individual letters by the two-row determinant. Equivalently the invariant tensors correspond to shape $(k+h,k+h)$ and permuting the factors of a product of determinants spans that Specht module.

Think of a quadratic as a vertex of degree two. The $2h$ single letters give $h$ paths and the remaining components are cycles. Contract one index of a symmetric two-tensor with the alternating form to make a traceless two by two matrix $A$. Up to signs, paths are matrix words between two end letters and cycles are traces of words. For traceless matrices,
$$
 AB+BA=\operatorname{tr}(AB)I,\qquad
 2ABC=\operatorname{tr}(AB)C-\operatorname{tr}(AC)B+
                 \operatorname{tr}(BC)A+\operatorname{tr}(ABC)I .
$$
The first identity follows by polarizing Cayley–Hamilton. For the second one can add and subtract $CBA$, using the first identity and the two by two adjugate. Each word reduces to length at most two with scalar pairings and triple traces factored off. The triple trace is alternating in its arguments. With only three matrices it is unique up to a scalar and its square is proportional to the Gram determinant of the trace pairing, by the formula for the square of a volume form. At most one triple trace need remain. The paths now use at most $2h$ quadratics. This proves (14).

**Collecting repeated quadratics.** There are $(k-r)/2$ scalar pairings in such a product. By polarization the product is a linear combination of powers of single linear combinations of the pairings. Each linear combination is a sum of at most three discriminants of linear combinations of $q_1,q_2,q_3$, by diagonalizing a symmetric three by three coefficient matrix over $\mathbb C$. Here the discriminant is proportional to $\operatorname{tr}(A^2)$. Expand the power. Each term uses at most three discriminant powers. Choose a largest one, of degree $t$ in its quadratic argument. Then
$$
                       t\ge(k-r)/3 .
$$
Of the other two powers, lift each of degree at least $C_d$ separately by Section 4. Include the remaining powers with the invariant of degree $r$. The enlarged remainder uses $j$ quadratic positions where
$$
                  j\le r+2(C_d-2)\le 2h+2C_d-1 .
$$
Polarize just this remainder in those positions and regard them as extra factors of $U$. Treat the chosen quadratic as an independent variable. The parity of $t+h+j$ is that of $b$, since all removed powers have even degree. Moreover
$$
     t\ge (k-2h-3)/3\ge (d-1)(3h+2C_d-1)\ge(d-1)(h+j),
$$
and the middle lower bound is at least $d(d-1)$. Lemma 3 therefore lifts the product of the chosen discriminant power and the enlarged remainder. Multiply the lifts and specialize the independent quadratics back to their prescribed combinations. This proves the assertion. $\square$

## 6. Empty sites and the signed average

In (5) insert the following map on the auxiliary tensor, with $p$ as in Section 3:
$$
        K_p:A(B)\longrightarrow
              \bigwedge^{g+p}(\operatorname{Sym}^g D)\otimes A(D).
$$
The wedge uses the new empty sites. Write $M=z_1^g\wedge\cdots\wedge z_g^g$.

* For $p=0$ use $M\otimes w$ on $w\in A(B)$.
* For $p=1$, $g\ge2$ use $(M\wedge Z)\otimes w$. The extra exterior factor differs from every pure power since $g\ge2$.
* For $p=1$, $g=1$ write $z=z_1$ and use
$$
         (z\wedge x)\otimes E_{zx}w+(z\wedge y)\otimes E_{zy}w .    \tag{15}
$$
Here $E_{ij}$ replaces a letter $j$ by $i$ by the Lie algebra action. This is where we need $\Delta>0$.

All three maps are $\mathrm{GL}(B)$ equivariant. In (15) the sum pairs the basis of $B$ with its dual. It is injective since
$$
       (E_{xz}E_{zx}+E_{yz}E_{zy})w=(E_{xx}+E_{yy})w=\Delta w
$$
on $A(B)$ by the commutator identity. Each $z_i$ has total weight $g+p$ on the image of $K_p$.

In addition to $K_p$, use a list of independent maps
$$
       \operatorname{Sym}^{m_i} B\longrightarrow
       \operatorname{Sym}^{m_i+g c_i}D,\qquad f_i\mapsto Z^{c_i}f_i,
                         \qquad c_i\ge0.                           \tag{16}
$$
This list may include quadratic factors with $m_i=2,c_i=1$. Assume
$$
                 2h=\sum_i m_i+\Delta,\qquad
                   h=\sum_i c_i+g+p .
$$
Then the tensor product map $J$ has the degrees of Section 4.

**Lemma 5.** These maps satisfy (8) with $e=1$, also upon adjoining any number of quadratic factors as in Lemma 4.

**Proof.** Use a tensor-word realization of $A(D)$, the ordinary monomial bases in (16), and monomial wedges at the empty sites. In the first two cases for $K_p$ the set of $g$ pure powers in the wedge determines the set of $z$ letters. A permutation taking one basis element of the indicated support to another must preserve that set. A permutation of the $z$ letters acts by its sign on $M$, fixes $Z$ and leaves the binary tensor unchanged. The transposition of $x,y$ acts by its sign on the input under consideration. Thus all contributions in the signed average returning to the support agree, and the original map before averaging is injective.

In the case (15), the support in the two empty positions has one wedge $z\wedge i$, $i=x$ or $y$. Other site monomials have prescribed $z$ exponents $c_i$ and each auxiliary word has exactly one $z$. Consider a permutation that carries a basis element occurring in the image back into this support. If it fixes $z$ there is only the binary transposition to consider. Otherwise the preimage of $z$ must be the other letter of the wedge, say $x$. In every monomial of (16) that letter must have the prescribed exponent of $z$. The auxiliary word must now contain one $x$ and one $z$. Their positions require a separate check.

Indeed an auxiliary word with a single $z$ in $E_{zx}w$ gets its coefficient from the unique word obtained by changing that $z$ to $x$. Interchanging the positions of the unique $x$ and $z$ makes no difference to this predecessor. Thus swapping the two letters, whenever it can contribute, keeps the other coefficients and reverses the wedge. This cancels the permutation sign in the average. The same holds for $y$. Every returning permutation is this swap followed by a permutation fixing $z$, or already fixes $z$. Consequently the coefficient of each nonzero input term in the image of $J$ survives, up to a positive multiple, in the signed projection. This proves (8). $\square$

The nonzero auxiliary weight required for (15) is a real limitation of this construction. With $g=1$ two empty sites both occupied by the same letter give a zero wedge, and (15) itself is zero for a trivial auxiliary tensor.

## 7. Restriction to the matrix equations

Take a representative $F$ from one of the two spaces of Lemma 2, with $n=a-p$ positive sites. In the letters of $D$ multiply by
$$
                     \prod_{i=1}^{n} Z_i ,
          \qquad Z_i=\prod_{\nu=1}^g z_{\nu,i}.                   \tag{17}
$$
Apply $K_p$ to the auxiliary tensor, using $g+p$ additional empty sites. Project the entire result onto the $\mathrm{SL}(D)$ invariants and alternate over all $b$ sites. This gives a target class by (5). All operations preserve the required $X$ highest type. Choosing representatives linearly suffices. We do not need an operation on arbitrary representatives that descends through the source ideal.

Test at $X=0$ on the last $g+p$ sites, retaining their $Y$ variables. Only permutations preserving the two groups of sites can contribute. Indeed each positive site carries a positive $X$ degree and all empty sites together already number $g+p$. Within each group the expression was alternating, so up to a nonzero scalar we test exactly the indicated projection on (17) and $K_pF$, with (4) imposed on the $n$ old sites. The test at $g+1$ empty sites kills the entire image for $p=0$. Hence injectivity in the two separate tests proves independence of the combined images.

**A specialization with a leading coefficient.** Assume $F$ is nonzero in its quotient. We show that the projected expression does not vanish under this test. On the old sites take the first $L$ columns of $X$ invertible and solve (4) for the first $L$ columns of $Y$. Explicitly use
$$
                  X=G[\,I_L\mid -C\,],\qquad
                  Y=[\,R C^{\mathsf T}\mid R\,],                  \tag{18}
$$
where $G$ is invertible and $R$ has $n-L$ columns. The same formula applies to the binary rows and to all the rows of $D$. Let $C_0=[\,I_L\mid0\,]$, possible by (7) and (2). Substitute $C=C_0+sC_1$ using independent parameters in $G,C_1$.

The binary restriction of $F$ is a nonzero polynomial in $s$ by Lemma 2 and the density in Section 2. Let $F_*$ be its first nonzero coefficient, which need not be the constant term. Since (18) is a simultaneous substitution in the rows, it commutes with the determinant projection on the $D$ letters. At this same order in $s$, the multiplier (17) uses only $C=C_0$. That multiplier is
$$
        \prod_{i=1}^{n-L} Z_i(R)^{c_i},\qquad
        c_i=\begin{cases}2&i\le L,\\1&i>L.\end{cases}             \tag{19}
$$
All coefficients of $F_*$ of prescribed column degrees $m_i$ in $R$ are binary invariant tensors, including $A(B)$. Their images after multiplying have distinct column multidegrees $m_i+gc_i$ and the projection preserves these. Thus it suffices to prove injectivity on each occurring list $(m_i)$. Coefficients involving $G,C_1$ are spectators.

**Counting binary quadratics.** All free columns were positive before the substitution. Their degree in the binary rows cannot decrease when replacing the pivot columns by linear combinations. At most $2L$ free columns had degree one before substitution. Therefore there are at most $2L$ ones among the $m_i$ and no zeros. Since their sum is $2b-\Delta$,
$$
    \sum_i(m_i-2)_+
       =2(g+p+L)-\Delta+\#\{i:m_i=1\}
       \le 2(g+p)+4L-\Delta .
$$
At most $2(g+p)+6L-\Delta$ free columns differ from degree two. Discard also the $L$ columns where $c_i=2$. The number $k$ with $m_i=2,c_i=1$ satisfies
$$
                      h=b-k\le 8L+3(g+p)-\Delta\le H .             \tag{20}
$$
These $k$ columns are precisely of the form required on the left of (13). All other free columns use (16). On those columns $\sum m_i+\Delta=2h$ and $\sum c_i+g+p=h$, by (19) and $n+g+p=b$. Lemma 5 gives the signed test, with odd $b$. Finally (2) implies
$$
 k=b-h\ \ge\ 2h+3+3(d-1)(3h+2C_d-1).
$$
Lemma 4 gives the desired injectivity. The first nonzero coefficient therefore survives the target projection. This proves Theorem 1. $\square$

## 8. The nearly square family

Take even $a$, $g=1$, $u=v=1$. Let $\alpha$ be the sum of the weights of the first $a$ quadratic monomials $x_i x_j$, $i\le j$, ordered by increasing $j$ and then by $i$. Then $L$ is the least integer with $L(L+1)/2\ge a$, so $L\le\sqrt{2a+1/4}+1/2$. For $a\ge57000$ we have $a+1\ge168(\sqrt{2a+1/4}+1/2)+129$, by checking the first endpoint and differentiating the difference. This proves (3) throughout the stated range.

For clarity, positivity of the source here can also be seen directly. On $a$ columns take the sum over perfect matchings of the products of squared $(a-2)$-row maximal minors omitting each matched pair. It is positive on a real matrix with all those minors nonzero. Multiply it by the alternating determinant evaluating the listed quadratic monomials and by the full determinant. The product is symmetric of degree $a+1$ in each column and has weight (1). It is nonzero since the monomials are linearly independent. Each elementary raising annihilates it, since it either annihilates the minors or replaces a quadratic by one already in the list. This is the [construction in the earlier draft](../three-directions/Proof.md#9-how-many-derivatives-can-a-repeated-argument-miss).

In the present proof we never choose a spanning family of such products. The comparison includes the classes with an empty site, those requiring a nonconstant leading coefficient in (18), and all other representatives covered by Lemma 2. As checks at smaller degrees, the [mixed character calculation](counts.py) gives $(S,T)=(129,5751)$ for $a=8$, $\alpha=(5,5,4,2)$ and $(201,61505)$ for $a=10$, $\alpha=(5,5,5,5)$. These computations do not verify the general argument.
