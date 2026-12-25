# Linear sites and a one-sided bound in the ordinary Foulkes conjecture

Research draft of 25 December 2026, developed with OpenAI Codex. The argument, its [normalization step](Slice.md) and the project results cited below await independent review and formal verification. We work over $\mathbb C$.

## 1. Statement

Fix integers $r\ge2$ and $g\ge1$. Write
$$
        b=a+g,\qquad d=r+g,\qquad c=b+r-1=a+d-1 .
$$
Take $c$ odd. Pad $\lambda\vdash ab$ of length at most $a$ to $a$ rows. Define
$$
 E=\sum_{i\le a-r}(c-\lambda_i)_+,\qquad
 R=\#\{i\le a-r:\lambda_i\ge c+2\}.
$$
Thus $E$ measures deficits only. Put $S=[s_\lambda]h_a[h_b]$ and $T=[s_\lambda]h_b[h_a]$ for the ordinary plethysm multiplicities.

**Theorem 1.** There exists $\eta>0$ depending only on $r,g$ such that for all sufficiently large $a$ with the indicated parity,
$$
          \boxed{\qquad E\le\eta a
             \quad\Longrightarrow\quad
             T\ge\left(1+\left\lfloor\frac{b}{16d^3}\right\rfloor\right) S .
                 \qquad}                                           \tag{1}
$$
There is no additional condition on the number or sizes of the rows exceeding $c$. All $r$ final rows may be empty. The argument gives no numerical value of $\eta$ or onset.

For any fixed $\epsilon>0$, there are $\eta_\epsilon>0$ and $C_\epsilon>0$ such that for all sufficiently large $a$ as above,
$$
            E\le\eta_\epsilon a,\quad R\ge\epsilon a
                     \quad\Longrightarrow\quad
                     T\ge C_\epsilon a^4 S .                        \tag{2}
$$
The constants may depend on $r,g$. In [Section 7](#7-positive-sources) and [Section 8](#8-a-finite-nonvanishing-statement-for-two-missing-rows) we construct examples with all $r$ rows missing, $E$ growing linearly, $R$ of order $a$ and $S>0$.

For instance at $b=a+1$ even use $r=2$ and count missing boxes at $b+1$ through row $a-2$. At $b=a+1$ odd use $r=3$ and count them at $b+2$ through row $a-3$. The unrestricted ordinary conjecture remains open in this work.

**Idea.** At the odd reference length almost every site in a nonzero source has degree one in the excess alphabet, with at most $O(1+E)$ exceptions. Transposing the excess partition makes the degree-one sites commute. A few long rows of the transpose then supply a polynomial ring with many more variables on the target. We use part of that ring to impose all equations on the other sites, retaining their multiplicity spaces. We use the remaining degrees to produce independent copies.

This builds on the [exterior comparison](../exterior-rectangle/Comparison.md#1-a-bound-from-below-on-the-long-rows) at $E=0$. For $E$ growing with $a$, even the part outside the degree-one sites can carry large multiplicities. The [simultaneous normalization](Slice.md#3-solving-the-equations) and a linear degree estimate for averaging address this issue. When $R$ is small we use the even reference length $c+1$ and the earlier [normal derivative bound](../hessian-slice/Jets.md#1-statement).

## 2. The transposed model

It suffices for now to consider sequences with $E=o(a)$ and $S>0$. The last $r$ parts must be smaller than $c$ for large $a$. Indeed if $\lambda_{a-r+1}\ge c$, the total excess over $c$ is at most $(r-1)(d-1)$, and the number of rows below $c$ is at most $r-1$. In the mixed alternating model at width $c$ there are then boundedly many different sites with zero excess degree, and every other site needs at least one excess letter. This is impossible as $a$ grows.

Let $\alpha$ list the positive excesses and $\beta$ the positive deficits relative to $c$ through row $a-r$, both in decreasing order. Let $\delta$ be the list of the last $r$ parts and $\Delta=|\delta|$. Write
$$
         J=|\alpha|=a+r(d-1)+E-\Delta,\qquad
         \tau=\alpha',\qquad \tau_2=R .                             \tag{3}
$$
Use zeros for missing parts. In what follows $t=r,n=a$ for $S$, and $t=d,n=b$ for $T$. Take a core space $F$ of dimension $t$, a space $W$ for $\beta$, and initially a space $X$ for $\alpha$ of dimensions $\ell(\beta),\ell(\alpha)$ respectively.

At one site of $X$ degree $i$ take
$$
          \operatorname{Sym}^{t-1+i}(F\oplus W)\otimes
                                \operatorname{Sym}^i X .
$$
Use the exterior power of order $n$ of the sum of these spaces. Impose the joint kernel of the one-site contractions between $X$ and $F\oplus W$, summed over sites, and of the replacements $W\to F$. Tensor with $\mathbb S_\delta F$ external to all these operators. Take highest types $\alpha,\beta$ on $X,W$ and $\mathrm{SL}(F)$ invariants including the auxiliary factor. This gives $S,T$.

Indeed the [mixed Cauchy identity](../mixed-center/Mixed.md#1-rational-cauchy-identity) after subtracting $c$ and dualizing has positive label $(c-\delta_t,\ldots,c-\delta_1,\beta)$ with $\delta$ padded to $t$ parts, and negative label $\alpha$. Alternation comes from odd $c$. The [harmonic model](../harmonic-products/Algebra.md#1-harmonic-realization) applies as $t+\ell(\beta)+\ell(\alpha)\le n$. The joint kernel of replacements selects the top constituent for the two blocks of letters. A highest vector there for the two blocks is highest for their union. Pairing the first block with $\mathbb S_\delta F$ gives the determinant condition. The total core degree including that factor is $tc$ by (3).

**Transposition.** Replace $X$ by a space $Y$ of dimension $\ell(\tau)$, and take highest type $\tau$ instead. The corresponding free supercommutative algebra has generators
$$
   [p\,w\,;\,y]\in
   \operatorname{Sym}^{t-1+i-j}F\otimes\operatorname{Sym}^j W
                    \otimes\bigwedge^i Y,\qquad
           i\ge0,\quad 0\le j\le t-1+i,                             \tag{4}
$$
of parity $i+1$ modulo two. The notation is linear in the displayed factors. Even generators commute and odd generators anticommute and square to zero. Keep $n$ generators and total $Y$ degree $J$. The replacements $A$ from $W$ to $F$ are even derivations. A contraction $C$ is an odd derivation, acting on a generator by differentiation in $F$ or $W$ and interior multiplication on $\bigwedge^i Y$. Its product rule on a homogeneous first factor $f$ is
$$
                       C(fh)=(Cf)h+(-1)^{|f|}f(Ch).
$$
Use the same auxiliary factor and remaining highest and kernel conditions. These multiplicities are unchanged.

For detail, retain a removed $X$ letter as a separate tensor factor at the front of the contraction output. This expresses the kernel conditions as kernels of natural maps on homogeneous polynomial functors in $X$. On multilinear slots tensor the permutation action by sign, which transposes Schur labels and keeps the multiplicity matrices by Schur–Weyl duality. The required labels fit the respective spaces. Within a site, symmetry becomes alternation. For ordered sites with degrees $i_1,\ldots,i_n$ change the sign of the identification by
$$
                            (-1)^{\sum_{h=1}^n(h-1)i_h}.
$$
For adjacent degrees $i,l$ the interchange sign is now $(-1)^{1+il+i+l}$ as in (4). When contracting at site $h$, the removed letter crosses $\sum_{m<h}i_m$ letters from earlier sites and acquires the interior sign within its own site. The sign adjustment supplies $(-1)^{h-1}$. This gives precisely the odd product rule. One may use unnormalized differentiation with the sum over choices of the removed letter on both sides. The other conditions are unchanged. This extends the [transposition for linear and quadratic sites](../exterior-rectangle/Comparison.md#4-transposing-the-contraction-equations) to the full list.

## 3. A source estimate keeping the smaller factors

Write
$$
 G_t=\dim\operatorname{Sym}^{t-1}F=\binom{2t-2}{t-1},\quad
 D_t=\dim\operatorname{Sym}^t F=\binom{2t-1}t,\quad
 B_t=\dim\operatorname{Sym}^{t+1}F=\binom{2t}{t+1}.
$$
Call a generator pure if $j=0$ and linear if $i=1$. Among the $a$ source sites the number with $i=0$ is at most $G_r+E$, since pure ones are exterior and the others use $W$. Thus
$$
       \sum_{i\ge2}(i-1)n_i=J-a+n_0,\qquad
       \Delta+\sum_{i\ge2}(i-1)n_i\le r(d-1)+G_r+2E,                \tag{5}
$$
where $n_i$ counts sites of degree $i$. In particular the total $Y$ degree outside the pure linear sites is $O(1+E)$.

Cauchy on the pure linear sites gives only $Y$ labels of length at most $D_r$. Adding the remaining letters by Pieri gives
$$
                          \sum_{l>D_r}\tau_l=O(1+E).                \tag{6}
$$
Pass to a subsequence on which the first $D_r$ normalized parts $\tau_l/a$ converge. Their limits sum to one by (3), (5) and (6). Let $k$ be the last positive index. Then
$$
       \tau_k\asymp a,\qquad H=\sum_{l>k}\tau_l=o(a),
                \qquad M=1+E+H=o(a).                              \tag{7}
$$
If $k=1$, the total absolute deviation through row $a-r$ from $c+1=b+r$ is $o(a)$. Indeed exactly $\tau_1=a+o(a)$ rows exceed $c$, the excess beyond one on these rows sums to $H$, and the other rows cost $a-r-\tau_1+E$. Since $c+1$ is even, [Theorem 1 of the normal derivative draft, equations (2) and (3)](../hessian-slice/Jets.md#1-statement) proves (1) on this subsequence. In the rest of the proof $2\le k\le D_r$.

Split $Y=U\oplus V$ into its first $k$ and remaining rows. Let $\sigma=(\tau_{k+1},\ldots)$. Set aside the exterior factors of pure degree zero and the polynomial variables
$$
                         U\otimes\operatorname{Sym}^r F
$$
of pure linear degree. Call all other generators residual. On the residual algebra define the defect of a product to be the sum of $i-1$ over its generators.

For $0\le p\le G_r$, let $N_p$ be the dimension of the following space in the free residual algebra tensored with $\mathbb S_\delta F$. Keep highest type $\sigma$ on $V$, highest type $\beta$ on $W$, and defect $J-a+p$. Put no conditions on $F,U$ or on contractions. This space is finite. Every degree zero residual site uses $W$, every residual linear site uses $W$ or $V$, and the remaining sites are bounded by their contributions to the defect. In particular the number of factors and total $Y$ and core degrees there, including the auxiliary factor, are all $O(M)$, by (3) and (5).

Set $N=\max_p N_p$. Then
$$
                         S\le C a^{k(D_r-1)} N .                    \tag{8}
$$
Indeed there are at most $2^{G_r}$ basis choices in the pure degree zero wedge. For a fixed residual $U$ weight the missing weights among pure linear sites must be supplied by one monomial in $D_r$ variables per row of $U$, of prescribed degree at most $J$. There are $O(a^{D_r-1})$ possibilities per row. The $V,W$ highest conditions commute with the $U$ weights, and pure linear $U$ factors contribute no $V,W$ letters. Dropping the other conditions gives (8). The constant here and in the degree estimates depends only on $r,g$.

## 4. Retaining the residual space on the target

Choose $p$ attaining $N$ in Section 3. Pass to dimension $d$ with the same $U,V,W$. Use the [normalization lemma](Slice.md#1-variables-and-the-normalization-lemma) at a choice of $k$ rows to be specified in Section 5. It sets aside the full target pure degree zero wedge $\Theta$ and gives a free algebra $\mathcal L$ of remaining coordinates after the equations have been solved. Its generator counts are in (S1) and the table there.

We can inject all the source residual generators into those of $\mathcal L$, preserving the triple $(i,j,v)$ of $Y,W,V$ degrees, the parity, and the $\mathrm{GL}(V)\times\mathrm{GL}(W)$ action. Moreover in the pure quadratic generators on the first $k$ rows alone we can leave unused at least
$$
                              h=G_d-g-p\ge0                         \tag{9}
$$
additional coordinates. In the order in the normalization table the inequalities we need are
$$
 \begin{array}{rlrl}
              D_d-D_r&\ge k,& k(G_d-G_r)&\ge d,\\
        \binom{k}2(B_d-B_r)&\ge kd+G_d-g,& k(B_d-B_r)&\ge d,\\
        \binom{k}2(D_d-D_r)&\ge k,& k(D_d-D_r)&\ge1 .
 \end{array}                                                       \tag{10}
$$
For all other degrees use the inclusion of old core letters into the new core multiplied by the $g$th power of one fixed core letter. No equivariance for either core or $U$ is needed in this step.

Here is a check. Write $o=D_{d-1}=G_d/2$. Then $D_d=(4-2/d)o$, $k\le D_r\le o$, $G_d\ge2d$ and $G_d\ge3G_{d-1}$. In particular $G_d-G_r\ge d$ and $D_d-D_r\ge2o$. For $d\ge4$,
$$
              B_d-B_{d-1}
              =G_d\left(\frac{4d-2}{d+1}-\frac{d-1}{d}\right)
              \ge2G_d .
$$
For $d=3$ the difference is $11=2d+G_d-1$. These bounds give (9) and (10), since the pure quadratic inequality holds at $k=2$ and its left side increases by at least $d$ per step.

The generator injection induces an injection of free supercommutative algebras. Include $\mathbb S_\delta\mathbb C^r$ in $\mathbb S_\delta\mathbb C^d$ by the coordinate inclusion. Multiply by the exterior product of $h$ distinct unused coordinates from (9). This multiplication is injective on the image, since that image uses none of the $h$ coordinates. The resulting defect is
$$
                         J-a+p+h=J-b+G_d .
$$
Apply the normalization lemma and insert $\Theta$. This reduces the defect to $J-b$. All inputs to normalization have cost $O(M)$ by Section 3. We obtain $N$ polynomials $f_j$, with possible auxiliary tensor coefficients, satisfying all the contraction and replacement equations, of $V,W$ highest types $\sigma,\beta$, and invariant under adding first rows to later ones. They have a common first-row character $\det_U^l$ with $l=O(M)$ and are independent on setting the pure linear first rows equal to the chosen tuple $u^0$. In particular their $Y$ degree is $kl+H=O(M)$. Their number of sites is this degree minus $J-b$, hence $O(M)$ by (3) and (5). The core degree including the auxiliary tensor is $O(M)$ as well.

From now on all multipliers in pure linear first rows are applied in the quotient of the normalization lemma before inserting $\Theta$, or equivalently to polynomials already divisible by $\Theta$. Thus they preserve the equations. Such multipliers add equally to the site count and $Y$ degree. Once the full $Y$ weight is $\tau$, the defect gives precisely $b$ sites.

## 5. Averaging with prescribed values

Use $F=\mathbb C^d$, $G=\mathrm{SL}(F)$ and $K=\mathrm{SU}(F)$. A tuple of $k$ pure linear rows is a point of $(\operatorname{Sym}^d F^*)^k$. Write $P(u)=u_1\wedge\cdots\wedge u_k$.

**Choice of plane.** We use [Lemma 4 of the exterior comparison](../exterior-rectangle/Comparison.md#6-balanced-planes-of-forms). Its hypotheses hold because $d\ge3$ and $2\le k\le D_{d-1}$. Choose a balanced plane whose projective unitary stabilizer in $K$ consists of the center, and which satisfies both open rank conditions of the normalization lemma. In that lemma of the earlier draft, the perturbation before balancing can be taken in any additional dense open set preserved by $G$, including the injective directional derivative condition. Alternatively, forms all independent of one variable could not be balanced because their total weight in that direction is zero. Choose $u^0$ spanning the plane with the pivot normalization of the [row operations](Slice.md#2-the-row-operations).

For $P_0=P(u^0)$ the orbit $G P_0$ is closed by the [Kempf–Ness minimum criterion](https://www.math.ru.nl/~vhoskins/Kempf_Ness.pdf#page=7). Its projective stabilizer in $G$ is the center. Indeed balancing gives a minimum along all traceless Hermitian directions. If an element sends $P_0$ to a scalar multiple, the inverse and minimality force that scalar to have modulus one. In the polar decomposition the positive part must then fix $P_0$ by convexity of the squared norm along its powers. Its infinitesimal generator multiplied by the imaginary unit would yield a unitary stabilizing one-parameter group, hence vanishes. The center acts trivially on $P_0$ since the forms have degree $d$.

**Prescribed evaluation.** For polynomials $f$ in the site algebra with auxiliary coefficients, suppose the core degree is at most $m$ and the center acts trivially. There is a homogeneous polynomial $Q$ on the Plücker space of any prescribed degree $l'\ge C(m+1)$ such that the projection
$$
                 \mathcal R(Q(P(u))f)=\int_K g\cdot(Q(P(u))f)\,dg    \tag{11}
$$
has the same value at $u^0$ as $f$, keeping all other variables free. The polynomial $Q$ can be chosen simultaneously for the whole space at this degree bound. Here $dg$ is probability Haar measure.

To prove this, for $g\in K$ consider polynomial functions of its matrix entries of degrees at most $m$ divisible by $d$, and their linear span. On this finite-dimensional space of functions, integration against the conjugate of some member gives evaluation at the identity by the positive definite integral inner product. Write this kernel as $L(g^{-1})$ since the conjugate of an entry is a transposed inverse entry. Each component of $(g\cdot f)|_{u^0}$ as a function of $g$ belongs to the specified span by the polynomial core action and the center hypothesis. It suffices to extend $L(g^{-1})$ to $Q(g^{-1}P_0)$.

Every monomial of degree $d$ in the entries of an element of $G$ descends to a regular function on $G P_0$. Indeed this orbit is the quotient of $G$ by its finite central stabilizer, and the monomial is invariant under that stabilizer. For the orbit and affine quotient facts used here see [Brion, Kraft and Schwarz, Sections 4 and 5](https://www-fourier.univ-grenoble-alpes.fr/~mbrion/LunaSlice.pdf#page=31). The closed embedding into Plücker space extends each such function by a polynomial. There are finitely many monomials of degree $d$. Taking products gives an extension of degree at most $C_0(m+1)$.

To make the extension homogeneous, the positive degrees of homogeneous invariants nonzero at $P_0$ have gcd one. Otherwise a nontrivial root of unity of that order would multiply $P_0$ into another point with the same invariant values. Both orbits are closed and so would coincide, contrary to the projective stabilizer calculation. There is at least one positive degree by separation from zero. A finite subcollection with gcd one generates every sufficiently large integer additively. Multiplying each homogeneous piece of the extension by invariant products normalized to one at $P_0$ now gives $Q$ of the indicated degree. This proves (11).

**Filling first-row differences.** For every $i<k$ there is a nonzero $G$ invariant on the first $i$ rows of highest weight $(J_0^i)$ for a common fixed $J_0>0$. For $i\ge2$ use a balanced $i$-plane as above and separation from zero on its Plücker space. For $i=1$ the Fermat form is balanced by coordinate symmetries and gives the same conclusion. Take a common multiple of the degrees.

Write $\tau_i-\tau_{i+1}=J_0 m_i+e_i$ with $0\le e_i<J_0$ for $i<k$. Multiply the $f_j$ of Section 4 first by initial $i$-row minors to powers $e_i$, chosen nonzero at $u^0$. They remain independent at $u^0$ and have core degree $O(M)$. The center acts trivially. In fact for any current $Y$ degree $J'$ the site count is $b+J'-J$ by the defect. The total core degree is therefore
$$
          (d-1)(b+J'-J)+J'-E+\Delta=dc+d(J'-J).                    \tag{12}
$$
Take $l'=O(M)$ sufficiently large for (11) and also $l+l'\ge\sigma_1$, using zero for an empty tail. Apply (11) to all the products. The projection preserves all kernel and row conditions, adds $l'$ to each of the first $k$ weights, and retains independence at $u^0$. Hence the results are independent over the field of rational functions of the first pure rows. Indeed, expand in a basis on the remaining variables including the exterior and auxiliary factors. Some coefficient minor is nonzero at that specialization.

Multiply by the fixed invariants of height $i$ to powers $m_i$ for $i<k$. These factors need only be nonzero polynomials, since field independence is already established. We have obtained the required first-row differences inside the block. It remains to add a rectangle of height $k$ and width
$$
                             n_*=\tau_k-l-l'\asymp a                \tag{13}
$$
by (7). The factors used so far are highest for the full row group because additions from the first block to later rows act trivially and the two blocks separately satisfy the highest conditions.

## 6. Counting the independent copies

The number of independent $G$-invariant polynomial multipliers of rectangular weight $(n_*^k)$ is bounded below by a positive constant times
$$
                 n_*^{\,m_*},\qquad
                 m_*=k(D_d-k)-(d^2-1).                             \tag{14}
$$
Here the coefficient is independent of the residual factors. We include the argument to keep the dimension loss precise.

On a chart of the Grassmannian of $k$-planes in dimension $D_d$, with $f=k(D_d-k)$ independent coordinates $z$, there are at least $f-(d^2-1)$ algebraically independent invariant rational functions. Use the [flag argument](../exterior-rectangle/Comparison.md#8-simultaneous-growth-on-partial-flags) with the determinant relation. In detail, evaluate monomials of degree at most $n$ in the chart coordinates at $g z$ and take their span as functions of $g$ over $\mathbb C(z)$. This has dimension $O((n+1)^{d^2-1})$, since on a dense chart of $G$ one entry is a rational function of the other $d^2-1$ entries by the determinant equation. After a common denominator to power $n$, the numerator degrees are $O(n)$. Express the monomials in a maximal independent sublist. The resulting coefficients are invariant rational functions of $z$ by uniqueness under right translation of $g$. Over the field generated by these coefficients for all $n$, the original monomials have the same upper bound on span dimension by setting $g=1$. At most $d^2-1$ of the chart coordinates can therefore be algebraically independent over that field. The tower law proves the claim.

Pull each of $m_*$ independent fractions back to the matrix of first rows and write it in coprime form $A_i/B_i$. By uniqueness of reduced fractions, the numerator and denominator transform by the same character of $G\times\mathrm{GL}(U)$. This is a power of the row determinant, say of exponent $w_i>0$, since $G$ has no nontrivial character. Take
$$
           \prod_i A_i^{j_i} B_i^{q-j_i},\quad 0\le j_i\le q,\qquad
               q=\left\lfloor n_*/(2\sum_i w_i)\right\rfloor .
$$
They are independent by division by the common denominator product. Complete the weight by a common invariant of the remaining height-$k$ rectangle, available in every sufficiently large degree by the gcd argument in Section 5. This proves (14).

Applying these multipliers to the field-independent list gives
$$
                   T\ge C' n_*^{\,m_*} N .                         \tag{15}
$$
Indeed a relation would first give a vanishing polynomial coefficient for each member of the list, then a relation among the multipliers. All products have the desired $Y,W$ highest types, satisfy the kernel conditions, have core type $\det^c$ by (12), and have precisely $b$ sites.

The gain over (8) has exponent at least four. With $o=D_{d-1}$ as before,
$$
 \begin{aligned}
     m_*-k(D_r-1)
       &\ge k(D_d-o+1-k)-d^2+1\\
       &\ge 2(D_d-o-1)-d^2+1\ \ge\ 4 .
 \end{aligned}                                                      \tag{16}
$$
The quadratic is concave for $2\le k\le o$. The value at $o$ exceeds or equals the value at two because $(o-2)(D_d-2o-1)\ge0$. For the last inequality substitute $D_d=(4-2/d)o$. Equality holds at $d=3$, and $o$ grows by a factor of at least three per step, faster than $d^2+5$.

We have proved (1) eventually along the subsequence, and $T/S\ge C''a^4$ there when $k\ge2$, with $C''>0$ allowed to depend on the limiting $\tau_k/a$. To obtain the uniform statement, if (1) failed for every proposed constant and onset, choose failures with $a\to\infty$ and $E/a\to0$. Extracting the subsequence in Section 3 contradicts either the even reference result or (15). For (2), if no constants worked we could similarly choose $S>0$, $E/a\to0$, $R/a\ge\epsilon$ and $T/(a^4 S)\to0$. Then $k\ge2$ necessarily, contradicting the positive lower bound on the extracted subsequence. This proves Theorem 1. $\square$

## 7. Positive sources

For fixed $r\ge3$ and $g\ge1$ take large $a$ with $c$ odd. Put
$$
                C_0=G_r+r(d-1).
$$
For a sufficiently small fixed $\rho>0$ take $E$ within two of $\rho a$ with $E+C_0$ even. Put $v=(E+C_0)/2$ and take the partition
$$
          \tau=\left(\left\lceil\frac{a+v-G_r}{2}\right\rceil,
                      \left\lfloor\frac{a+v-G_r}{2}\right\rfloor,v\right).
$$
Use $\alpha=\tau'$, one further deficit of size $E$, and $r$ empty rows. Explicitly, with $L=\tau_1$,
$$
        \lambda=(c+\alpha_1,\ldots,c+\alpha_L,
                   c^{a-r-L-1},c-E,0^r).
$$
Then $|\tau|=a+2v-G_r=a+r(d-1)+E$ as required, and $R=\tau_2\ge a/3$ for large $a$. Choose $\rho$ small enough also for (2) at $\epsilon=1/3$.

To prove positivity use the normalization lemma on the **source** with $t=r$ and $k=2$. The plane and averaging argument of Section 5 applies with $r$ in place of $d$ since $r\ge3$ and $2\le D_{r-1}$. Both $V$ and $W$ have dimension one. Use $v$ generators of $Y$ degree three, with both first indices and one later index. They are even and unaffected by the subtractions in the table. Choose their $W$ degrees to sum to $E$, using degrees two, one or zero, possible since $2v\ge E$. Their symmetric core degrees are $r+2-j\ge0$. Their product in $\mathcal L$ is nonzero, has later weight $v$ and defect $2v$. Normalize and multiply by the full omitted wedge to obtain defect $2v-G_r=J-a$. The weight cost on the first two rows and the core degree are $O(1+E)$ with fixed constants.

Apply Section 5 with the source parameters, adding a first-row minor when the first two parts differ by one. The counterpart of (12) is $rc+r(J'-J)$. The averaging and matching of the later weight therefore cost at most $C(1+E)$ columns of height two for some fixed $C$. By choosing $\rho$ small enough this leaves a rectangle of width tending to infinity. Fill it by a nonzero invariant as in Section 5. The result is nonzero and has the required type and site count. Thus $S>0$ on this family. Neither its construction nor the theorem gives a numerical admissible $\rho$.

## 8. A finite nonvanishing statement for two missing rows

For $r=2$ the source plane used in Section 7 would be a plane of binary quadratics. We can instead take **three** rows and bound the denominators directly. This gives the following independent statement for $S$.

Let $b=a+g$ be even with $g\ge1$, $c=b+1$, $d=g+2$. Let $E$ be a positive multiple of four. Assume
$$
         m=\frac{a+2d-2+E}{3}\in\mathbb Z,\qquad
         a\ \ge\ d+\frac{7}{2}E+56 .                               \tag{17}
$$
Then
$$
           \lambda=((c+3)^m,c^{a-3-m},c-E,0,0)
               \qquad\text{satisfies}\qquad S>0 .                   \tag{18}
$$
In particular $g=1$, $a=101$, $E=12$ give $m=39$ and $\lambda=(106^{39},103^{59},91,0,0)$. For fixed $g$ and sufficiently small fixed $\rho>0$, we may take $E$ within twelve of $\rho a$ satisfying the divisibility conditions. In this family $R=m\ge a/3$, so (2) applies eventually. The finite bound (17) concerns source positivity alone. An [exact source formula](Stable.md#1-the-identity) at a full rectangular excess gives $S=199\,064\,406$ in the displayed example.

**Proof.** We have $\tau=(m,m,m)$, $\dim W=1$, $\Delta=0$ and no later rows. Put $v=d+E/2$. Use the quotient of the [normalization lemma](Slice.md#1-variables-and-the-normalization-lemma) in dimension two with $k=3$. The pure linear entries form a square matrix $P$ on binary quadratics. Write $D=\det P$. Normalize to the identity. The rows span all quadratics, so both rank hypotheses hold. After normalization the three families of parameter matrices use constants only.

Use $v$ commuting generators of $Y$ degree three. In the normalized coordinates take $E/2$ of $W$ degree two and $d$ of $W$ degree zero. The first kind has binary core degree two, the second four. All are free on the normalized locus. Form a nonzero $\mathrm{SL}_2$ invariant $f$ in these two kinds of generators of the specified degrees. For binary quadratics use a power of the degree-two discriminant. For binary quartics use products of invariants of degrees two and three, possible since $d\ge3$. Explicitly, with entries $z_i$ corresponding to $x^{4-i}y^i$, one can take
$$
              z_0z_4-4z_1z_3+3z_2^2,\qquad
                  \det (z_{i+j})_{0\le i,j\le2}.
$$
Invariance follows by differentiation under $x\partial_y$ and $y\partial_x$. Here $f$ is a polynomial formula on the indicated free coordinates. We check its behavior under the core action after pulling back.

**Denominator count.** After changing rows by $P^{-1}$, every generator needs at most one factor $D$ to clear denominators, by the complementary-minor formula for exterior powers of the inverse. A zero-degree generator needs none. The $B$ parameters therefore need at most one factor each. The $A$ parameters also need at most one, since a $B$ term on a linear site has an empty coordinate as its other factor. For the $C$ parameters one starts with a quadratic coordinate of $W$ degree one, uses at most two $B$ parameters and one $A$ parameter, and so needs at most four factors per parameter. There are six odd $B$ parameters and three odd $C$ parameters. In a product no particular odd parameter can occur twice, even when it is itself a polynomial in odd variables. There are at most $E$ uses of the $A$ parameters in substituting into $f$ before expanding those parameters. Thus it suffices to clear
$$
                        v+6+4\cdot3+E=v+E+18
$$
factors of $D$. This counts the $C$ denominators in full, including the operations used to form the $C$ parameters. Inequality (17) says precisely $m\ge v+E+18$.

Multiply the pullback by $D^m$ and insert the full pure degree zero wedge. The row weight is $(m,m,m)$, the $W$ weight is $E$ and the defect is $2v-2=J-a$. Project to $\mathrm{SL}_2$ invariance. To see that this projection is nonzero, keep the component with $v$ degree-three sites and all $E$ letters of $W$ on them. The three families of parameters involve only sites of degrees at most two. A contraction on one of the chosen sites therefore loses a degree-three site permanently. A replacement there loses a $W$ letter on the degree-three sites. Thus this component before insertion of the wedge is exactly
$$
                              D^{m-v} f
$$
in the original coordinates, since $\bigwedge^3(P^{-1})$ multiplies each of these sites by $D^{-1}$. It is nonzero and invariant, as $D$ is invariant under the core special linear group. The component condition commutes with that group. The pure degree zero wedge is also invariant. This proves (18). $\square$
