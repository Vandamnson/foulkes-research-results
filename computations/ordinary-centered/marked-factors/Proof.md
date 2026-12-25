# Any fixed number of missing rows at an odd reference length

Research draft of 25 December 2026, developed with OpenAI Codex. The proposed argument, including the [extension theorem](Extension.md) and [projection step](Projection.md), awaits independent review and formal verification. We work over $\mathbb C$.

## 1. Main result

Let $b=a+g$ and let $\lambda\vdash ab$ have at most $a$ rows. Pad with zeros to length $a$. Use fixed integers
$$
                g\ge1,\qquad r\ge2,\qquad 0\le e\le r-2 .
$$
Take $a\ge r$ such that $c=b+e$ is odd. Write $s=r-e\ge2$ and set
$$
       L=\#\{i:\lambda_i>c\},\qquad
       E=\sum_{i=1}^{a-r}(c-\lambda_i)_+ .
$$
Thus $L$ counts long rows while $E$ counts missing boxes in the first $a-r$ rows. The bottom $r$ rows are unrestricted in length subject to ordering and total size. Measure the excess by
$$
 \Psi_s=\min_{0\le u\le L}\left(
        u^{s-1}+\sum_{i=u+1}^{L}(\lambda_i-c)\right).
$$
Equivalently, sum the smaller of $\lambda_i-c$ and $i^{s-1}-(i-1)^{s-1}$ over $1\le i\le L$. The first sequence is nonincreasing and the second is nondecreasing, so one cut suffices. In particular $L\le\Psi_s\le L^{s-1}$.

**Theorem 1.** There is a constant $\eta>0$ depending only on $r,g,e$ such that for all sufficiently large $a$ as above,
$$
 \boxed{\quad \Psi_s+E\le\eta a
       \quad\Longrightarrow\quad
       S=[s_\lambda]h_a[h_b]\ \le\ T=[s_\lambda]h_b[h_a].\quad}      \tag{1}
$$
Here $s_\lambda$ is a Schur function and $h_j$ a complete symmetric function. The theorem concerns ordinary multiplicities. The proof gives no numerical onset or numerical $\eta$.

* For $b$ odd take $c=b$. Then $L^{r-1}+E=o(a)$ suffices for each fixed $r,g$. In particular **any fixed number $r$ of whole rows** can be removed from $(b^a)$ and their boxes distributed among $o(a^{1/(r-1)})$ rows.
* At gap one with three missing rows, $a$ even and $b=a+1$, one sufficient condition is $L^2+E\le\eta a$. A sharper one is $u^2+E+\sum_{i=u+1}^L(\lambda_i-b)\le\eta a$ for some $u$. There is no restriction on individual long row sizes.
* For $b$ even take $c=b+1$ and $r\ge3$. Then $L^{r-2}+E=o(a)$ suffices. In this statement the missing boxes and long rows are both measured from $b+1$.

[Section 7](#7-positive-examples) gives positive sources with all $r$ bottom rows empty and a positive fraction of the rows long. For $r=2$ the [binary result](../two-deficits/Proof.md#1-statement) gives explicit bounds. The present proof uses the geometry of lists of forms to pass to arbitrary fixed $r$. The unrestricted ordinary conjecture remains open in this work.

## 2. Model at the reference length

We prove that $a\ge C(1+\Psi_s+E)$ suffices for some fixed large $C$, increasing it below as necessary. In particular the last $r$ rows are at most $c$, since otherwise $L\ge a-r+1$. Let $\delta$ be those last rows and $\Delta=|\delta|$. Let $\alpha$ and $\beta$ be the positive excesses and positive deficits from $c$ through row $a-r$, sorted in decreasing order. Put $w=\ell(\beta)\le E$. The size equation is
$$
                   |\alpha|=sa+r(g+e)+E-\Delta .                   \tag{2}
$$
Use $B$ of dimension $r$, $D=B\oplus\langle z_1,\ldots,z_g\rangle$ of dimension $d=r+g$, and $W$ of dimension $w$. Use $Y$ rows on $V\oplus W$ and $X$ rows on $L$ other letters, with columns called sites. In both models take the quotient by the entries of
$$
                             YX^{\mathsf T}=0 .                    \tag{3}
$$
Require alternation in the sites and highest type $\alpha$ in $X$. Tensor with $A(V)=\mathbb S_\delta V$, external to the equations. Use the following data.
$$
 \begin{array}{c|ccc}
      &\text{sites}& V & \deg Y_i-\deg X_i \\ \hline
    S & a & B & e \\
    T & b & D & e+g
 \end{array}                                                       \tag{4}
$$
Require highest type $\beta$ on $W$, annihilation by replacements of $W$ letters with $V$ letters in the matrix factor, and total type $\det^c$ on $V$, including $A(V)$. These give the stated dimensions. Indeed, subtract $c$ from the site label padded to the indicated site count, then dualize in the [mixed character formula](../mixed-center/Mixed.md#1-rational-cauchy-identity). The site differences are those of (4) and the twist is alternating. The positive label starts with $\det^c\otimes A(V)^*$ in highest-weight notation and ends with $\beta$. The negative label is $\alpha$. The sum of the matrix row counts fits into the site count. For details on the joint kernel and projections see [the two-row model](../two-deficits/Proof.md#2-matrix-model-and-the-choice-of-representatives).

We choose linear representatives in each total degree by complete reducibility. Projection to the determinant type and joint kernel commutes with substitutions in the column space. Indeed the joint kernel has as a complementary subspace the sum of images of the reverse replacements, by unitary tensor metrics. Both subspaces and the subsequent group projections are natural under intertwiners. We will construct a linear injection using representatives.

## 3. Reserving sites of one degree

Call the $X$ degree of a site its degree in this section. Let $n_i$ be the number of sites of degree $i$ for $0\le i<s$. Put $p=n_0$, $m_0=\sum_{0\le i<s} n_i$ and
$$
                            A_*=1+\Psi_s+E .
$$
All implied constants depend only on $r,g,e$. Take a minimizing $u$ for $\Psi_s$. In any monomial of the prescribed weights, at most $E$ sites involve $W$, and at most $\sum_{\ell>u}\alpha_\ell$ sites use any $X$ letter past the first $u$. Among the other sites each low-degree monomial occurs at most once by alternation. Thus
$$
            m_0\le E+\sum_{\ell>u}\alpha_\ell+\sum_{i=0}^{s-1}
               \binom{r+e+i-1}{e+i}\dim\operatorname{Sym}^i\mathbb C^u
                          =O(A_*).                                \tag{5}
$$
If $e=0$ we have $p\le1$. On the remaining $m=a-m_0$ sites the sum of the degrees above $s$ is
$$
             t=r(g+e)+E-\Delta+\sum_{i=0}^{s-1}(s-i)n_i .          \tag{6}
$$
In particular $t,\Delta=O(A_*)$ for any nonzero source. For $L=0$ every site would have degree zero, impossible for the chosen $C$. We assume $L>0$.

**Taking the top coefficient.** Filter representatives in lexicographic order of $(n_0,\ldots,n_{s-1})$, taking images in the quotient of the spaces supported at lists at most the stated list. Choose linear sections of the successive spaces. In a nonzero successive class prescribe the low degrees at fixed positions. Its top coefficient is nonzero modulo the relations (3) on the other $m$ sites, with the indicated low positions as free variables.

Here are details of this passage through the quotient. In the polynomial ring on the other sites use the product $M$ of the $s$th powers of the individual column ideals of $X$, and write $I$ for (3). In $W$ degrees at most $E$ one has $M\cap I=IM$ provided
$$
                       m\ge rL+E+L+r+w.                            \tag{7}
$$
Indeed the augmented complex for the quotient by $M$ has in position $j\ge1$ the sum of the quotients truncating $j$ columns at $X$ degree less than $s$. It is exact on monomials by the augmented simplex complex on the positions below $s$. Use Koszul homology for the entries of (3), grading the exterior symbols as their relations. The complex has length at most $rL+E$ in the given degrees. For $j$ through this length the truncated ring has zero positive homology. Filter by the total $X$ degree on the truncated columns in decreasing order. On the associated graded the relations use just the other $m-j\ge L+r+w$ sites, where they are a [regular sequence](../harmonic-products/Algebra.md#1-harmonic-realization). The filtration is finite. The long exact sequences of the augmented complex shift the first homology of the quotient by $M$ past the length bound. This proves the equality as in [the case of squared column ideals](../two-deficits/Proof.md#3-separating-the-empty-sites-and-the-singletons).

By (5) the hypothesis (7) holds. If the top coefficient vanished, write it in $IM$ with the given site differences. Replacing the partial relations by the full ones produces extra terms at smaller lists. Indeed an added term increases one low degree by one, and the other $m$ degrees stay at least $s$. Alternate the expression and project back to the designated types. This would eliminate the top coefficient, proving the assertion.

**Independent positions.** On these $m$ sites choose $L$ pivot columns with invertible $X$ minor. This chart detects nonzero classes, since the equations have squarefree relatively prime leading terms and the full-rank locus is dense and irreducible. For density, perturb $X$ in the annihilator of the rows of $Y$ and note that over full-rank $X$ the fibers are vector spaces of constant dimension. Scale each nonpivot $X_i$ by a separate $\tau_i$ and solve for the pivot columns of $Y$. Each solved column is linear homogeneous in the scalars. Divide by the product of $\tau_i^s$. The result is a nonzero polynomial of degree $rL+t$, by (4) and (6). Keep the pivots and the support of a nonzero monomial, a set $J$ with
$$
                 |J|\le (r+1)L+t=O(A_*) .
$$
Put the other scalars to zero after division. This keeps precisely degree $s$ at each of the $k=m-|J|$ removed positions, whose $Y$ degree is $r$. These positions no longer occur in the equations. One can fix $X$ and the unscaled directions so that the resulting coefficient is nonzero under the equations on $J$ with full $X$ rank there. We have
$$
                       h=c-k=O(A_*).                              \tag{8}
$$
The $k$ free positions supply the $k$ independent forms in the projection step.

## 4. Transfer and the empty sites

Write $Z=z_1\cdots z_g$. At the prescribed $p$ sites of $X$ degree zero the marker space of the source is $\bigwedge^p\operatorname{Sym}^e(B\oplus W)$. Keep the whole component with $p$ such sites in fixed positions. We call them empty, allowing $Y$ degree $e$. Multiply by $Z$ in every nonempty site. Except in the case $(e,g,p)=(0,1,1)$, take on the empty wedge the map
$$
   f_1\wedge\cdots\wedge f_p\longmapsto
         z_1^{g+e}\wedge\cdots\wedge z_g^{g+e}
             \wedge (Z f_1)\wedge\cdots\wedge (Z f_p).              \tag{9}
$$
Include $A(B)$ unchanged in $A(D)$. Formula (9) is injective. The pure powers are independent of the multiplied space for $e>0$, or for $g\ge2$ when $e=0$. For $p=0$ just the pure powers are used.

**Exceptional marker.** For $(e,g,p)=(0,1,1)$ the original empty site is constant. Write $z=z_1$ and take each part $F$ of fixed degrees $m_i>0$ on the $a-1$ nonempty sites. Before multiplying by the prescribed $z$ on those sites use
$$
 \sum_{j\in\mathcal B}(z\wedge j)\otimes E^A_{zj}F
  +\sum_i \frac{m_i-r}{m_i}
       \sum_{j\in\mathcal B\cup\mathcal W}(z\wedge j)\otimes
                                z_i\,\partial_{j_i}F.               \tag{10}
$$
Here $\mathcal B,\mathcal W$ are bases of $B,W$, $E^A_{zj}$ replaces one $j$ in the auxiliary Schur tensor by $z$, and subscripts $i$ denote site variables in the second sum. This is the occupied-site operation of [the two-row proof](../two-deficits/Proof.md#5-the-target-construction) with $r$ in place of two. It leaves all $k$ sites of degree $s=r$ untouched except for the prescribed multiplication.

In both cases alternate in all $b$ sites and project to the target conditions. All $X$ degrees are unchanged on the old sites. The $X$ highest type and $W$ type are preserved. The operations are equivariant for these groups, using the sum over the whole $W$ basis in (10). The new degree difference is $e+g$. There are $c$ occurrences of each added letter in the ordinary transfer. In (10) the two empty sites and the additional replacement contribute two new letters in total beyond the common multipliers. The total $D$ degree including the auxiliary factor is $dc$ throughout.

To test independence of the images, consider a nonzero linear combination and choose its greatest list. First set $X=0$ at precisely the designated $p+g$ empty positions, leaving their $Y$ variables free. Terms with fewer empty positions vanish. At the correct number of empty positions we already alternate within both groups, so the test recovers the indicated construction up to a common nonzero scalar.

On the remaining sites use the chosen low positions and the $k$ independent ones of Section 3. Scale their $X$ columns by powers of a common scalar, using exponent $(1+|\alpha|)^{s-i}$ at positions assigned degree $i$, $1\le i\le s$, including exponent one at $i=s$. Solve for $Y$ at the pivots in $J$. At order zero the equations are just on $J$. The least possible order among the chosen and smaller lists is the sum of those exponents times their assigned degrees. Indeed the smallest available degrees must be put first to minimize the successive group sums. At the first smaller count, after earlier groups have attained their minima, some position in that group must use a larger degree. The exponents implement the lexicographic comparison since each sum is at most $|\alpha|$. Equality requires all the prescribed low degrees and degree $s$ at each of the selected $k$ sites. The pivot substitution has no negative orders. At the specified order we therefore obtain the transfer of the nonzero coefficient on the equations of $J$, with the derivatives in (10) taken **before** the substitution. These simultaneous column substitutions commute with the projections in the letter groups.

## 5. The factors outside the independent positions

We describe the maps needed to apply [the projection lemma](Projection.md#1-projection-criterion). Put $Q_B=\operatorname{Sym}^r(B\oplus W)$, $Q_D=\operatorname{Sym}^d(D\oplus W)$, $I(q)=Zq$. On the $k$ independent factors the map is $I^{\otimes k}$. On the other nonempty sites let $P$ denote the column space of generators after (3) on $J$. This space is the quotient of the free column space by the relations from the fixed $X_J$. The low positive sites remain independent there. Each of these column generators is nonzero since the chosen coefficient is nonzero and uses positive degrees there. Write $G_Z$ for the product of the $Z$ monomials on these remaining nonempty sites. It is nonzero. Put $N=rh+E-\Delta-ep$. The space for the original coefficient outside the $k$ factors is
$$
 U_0=\bigwedge^p\operatorname{Sym}^e(B\oplus W)
      \otimes\operatorname{Sym}^N((B\oplus W)\otimes P)\otimes A(B).
$$
The target space $T_0$ uses the empty wedge of $g+p$ factors of degree $e+g$, the polynomial degree $N+gm_+$ on $(D\oplus W)\otimes P$ and $A(D)$. Here $m_+=a-p-k$ counts the remaining nonempty sites before imposing the linear relations. Thus the total degrees of $U_0,T_0$ are $rh+E,dh+E$. The $W$ degree $E$ is to be taken across the entire tensor, including the independent forms.

We need maps $J_0:U\to T_0$ and $R:U\to U_0$. In case (9) use $U=U_0$, $R=1$, with $J_0$ given by (9), multiplication by $G_Z$ and inclusion on the auxiliary tensor. In case (10) put $P_B=(B\oplus W)\otimes P$ and take
$$
 \begin{aligned}
 U=(B\oplus W)\otimes \big(&\operatorname{Sym}^N(P_B)
                                   \otimes A(D)_{z=1}\\
       &{}\oplus P\otimes\operatorname{Sym}^{N-1}(P_B)
                                   \otimes A(B)\big).
 \end{aligned}                                                      \tag{11}
$$
The auxiliary subscript refers to degree one in $z$. A negative symmetric power denotes zero. The operations in (10) produce a vector in this model before multiplication by $G_Z$. Retain the moved letter $j$ as first factor and, for a move from the polynomial, retain the column index as an element of $P$. Then $J_0$ maps $j$ to $z\wedge j$ and multiplies by $G_Z$. In the second summand it also multiplies by the single $z$ in the retained column. This is injective on (11), since the two auxiliary degrees distinguish the summands and the remaining factors outside $G_Z$ involve no ordinary $z$ before the single multiplication.

Define $R$ on the first summand by replacing the auxiliary $z$ with the projection of $j$ to $B$. On the second summand multiply $j$ back in the retained column. This gives $U_0$. On the coefficient in (10) it returns a nonzero scalar times the original coefficient. Indeed Euler's identity before the column substitution gives
$$
       \Delta+\sum_i (m_i-r)
              =\Delta+(rb+E-\Delta)-r(a-1)=2r+E .                \tag{12}
$$
All maps intertwine $\mathrm{GL}(B)\times\mathrm{GL}(W)$ and the substitutions adding $W$ letters to $B$ on ordinary factors. Such substitutions never change the auxiliary tensor. In (11) projection to $B$ kills added $W$ letters. Each new letter has total degree $h$ on the image of $J_0$.

## 6. Conclusion

By (8), choosing the constant in $a\ge C A_*$ sufficiently large makes $k$ greater than any prescribed fixed multiple of $h+E+1$. The [projection lemma](Projection.md#1-projection-criterion) shows that vanishing of the projected coefficient on the target forces the projection of the recovered source coefficient to vanish. This recovered coefficient is the original one, up to the scalar in (12) when needed. It is nonzero and already satisfies the required highest conditions. The projection step is therefore injective in the test of Section 4. This proves independence on the entire source. Taking $\eta$ sufficiently small and $a$ sufficiently large proves (1). $\square$

## 7. Positive examples

Fix $r,g,e$ as in Theorem 1 and take large $a$ with $c$ odd. Set $p=1$ when $e=0$ and $g=1$, and $p=0$ otherwise. Let
$$
           n=a-p,\qquad N=n-r,\qquad m=g+e+p\ge2 .
$$
List all degree-$s$ monomials in variables $X_1,X_2,\ldots$ by increasing largest index, then by increasing next largest index and so on, including repetitions. Choose any integer $0\le v\le\epsilon a$, where $0<\epsilon<\min(\eta/2,1/(2r(r+2)))$. Take the first $N-v$ monomials. They use $u$ letters, with $u$ minimal such that $\binom{u+s-1}{s}\ge N-v$. Adjoin the $v$ monomials
$$
                   X_1^{s-1} X_{u+1},\ldots,X_1^{s-1}X_{u+v}.
$$
This keeps the list closed under replacing a letter by any earlier letter, since the initial list contains $X_1^{s-1}X_i$ for every $i\le u$. Let $\rho$ be the total weight and put $L=u+v$. Define
$$
        \alpha=\rho+\big(r(s+m)\big),\quad
        \lambda=(c+\alpha_1,\ldots,c+\alpha_L,c^{a-r-L},0^r),
$$
adding the displayed integer only to the first part of $\rho$. Then $|\alpha|=ns+rm=sa+r(g+e)$. We have $E=0$ and $\Psi_s\le u^{s-1}+v$ with $u=O(a^{1/s})$, so (1) holds eventually. Taking $v=\lfloor\epsilon a\rfloor$ gives linearly many long rows, beyond the simple power bound for $s>2$. We prove $S>0$.

Distinguish $r$ of the $n$ positive columns. On the $X$ side use $X_1^{s+m}$ in each distinguished column, multiplied by the determinant evaluating the $N$ listed monomials on the others. This is a nonzero highest vector by closure of the list under replacing any letter by an earlier letter. On the $Y$ side we want an alternating factor of degree $r+m$ per distinguished column, symmetric in the rest of degree $r$ per column, of type $\det_B^c$.

First take the determinant of the distinguished columns. To obtain the remaining factor, let $u_1,\ldots,u_r$ be the distinguished arguments and $P$ a single symmetric tensor of degree $r$. We need a polynomial of degree $N$ in $P$ and degree $r+m-1$ in each $u_i$, transforming by $\det^{c-1}$ and symmetric in the $u_i$. On $P$ equal to the product of the columns of an invertible matrix $A$, prescribe
$$
             \det(A)^{c-1}
           \sum_{\pi\in S_r}\prod_{i=1}^r
                                 ((A^{-1}u_i)_{\pi(i)})^{r+m-1}.
$$
The exponent $c-1$ is even, large enough to clear the inverse factors. The expression is symmetric in the columns of $A$, of degree $c-1-(r+m-1)=N$ in each. It is nonzero by taking $A=1$ and $u_i$ the coordinate basis. The [quadratic stabilization theorem](https://github.com/openai/math/blob/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026/build/paper.tex#L77-L98) gives a polynomial lift for $N\ge r(r-1)$, preserving equivariance and symmetry by complete reducibility. Polarize in $P$ and use the $r$th powers of the $N$ ordinary columns. These powers span, so the result is nonzero. This gives the required factor after the distinguished determinant is included.

Multiply and alternate on $n$ columns. For nonvanishing on the equations, take general columns and scale $X_i$ by $\tau_i$ with $\sum_i\tau_i Y_iX_i^{\mathsf T}=0$. After removing the product of all $\tau_i^s$, each distinguished set $I$ contributes a generically nonzero coefficient times $\prod_{i\in I}\tau_i^m$. The coefficients within one choice agree under alternation since the original product already alternates inside both groups. These monomials are independent on the kernel for general columns. To see it, specialize the rank-one coefficient columns to the $rL$ coordinate basis vectors, repeating each at least $r+2$ times. This is possible for large $a$ because $r(r+2)L\le n$ by the choice of $\epsilon$. This gives one sum-zero equation per group. Within a group eliminate the last variable. To detect a subset of size $j\le r$ containing that last variable, let $J$ be the other $j-1$ indices. In the expansion take exponent $m$ at every member of $J$ and exponents $1,m-1$ at two distinct remaining free indices. Only this subset contributes and its coefficient is nonzero since $m\ge2$. The other monomials are distinct after those subsets are removed. Tensoring across the groups and separating degrees gives independence. This full-rank condition and the existence of a kernel vector with every coordinate nonzero hold on an open chart, so they can be combined with nonvanishing of the coefficients. The alternation therefore survives the equations.

When $p=1$, insert a constant site and alternate. Setting its $X$ column to zero recovers a nonzero multiple of the preceding restriction. This proves positivity in all the stated examples.

### A determinant formula for the finite examples

For $r=3$, $m=2$ and $4\mid N$ there is a direct choice of the $Y$ factor in Section 7. Use the fifth power of the determinant on the distinguished triple. Sum over partitions of the other $N$ columns into four-element sets. For each partition multiply, over its sets, the products of the four three-column determinants within that set, taking each determinant in increasing column order. Each set contributes a symmetric polynomial since an adjacent transposition reverses exactly two of the four determinant signs. Each column has degree three and the product transforms by $\det^N$. This sum is nonzero, as seen by repeating four vectors in general position equally often. A contributing set must take one of each kind, so all nonzero summands agree. The result with the fifth power included has the required character $\det^{N+5}=\det^c$.

The [direct evaluations](positive.txt) use this formula for the two choices $e=0,1$ at gap one, including lists with three extra one-box excesses. They also test the coefficient obtained by setting some of the scalars to zero after division. These finite nonvanishing checks do not need an onset for Theorem 1.
