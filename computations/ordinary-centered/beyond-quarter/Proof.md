# Beyond a quarter of a second row at fixed gap and odd width

Research draft of 27 December 2026, developed with OpenAI Codex. We work over $\mathbb C$. This argument and the earlier drafts on which it depends await independent mathematical review and formal verification.

## 1. Result

Let $1\le a<b$, $d=b-a+1$, $\lambda\vdash ab$. Write
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 M=\sum_i(\lambda_i-b)_+ .
$$

**Theorem.** For each fixed $d\ge2$ there are $\eta_d>0$ and $b_d$ such that, at **odd** $b\ge b_d$,
$$
              \boxed{\quad M\le(5/4+\eta_d)b
                                 \quad\Longrightarrow\quad S\le T .\quad}       \tag{1}
$$
The allowance and the onset are nonexplicit. We do not get a common positive allowance over all gaps, or this improvement at even widths. The [bound approaching $5/4$ from below](../pencil-lift/Proof.md#1-the-bounds) there and at growing gaps still applies. The unrestricted ordinary Foulkes conjecture remains open in this work.

Take length at most $a$ by Pieri and pad by zeros. Put $c=b+1$, $e=\lambda_a$, $g=\sum_{i<a}(b-\lambda_i)_+$, so $M=b-e+g$. Let $\sigma,\theta$ be the decreasing lists of strictly positive deficits and excesses from $c$ among the first $a-1$ parts. Put
$$
    \ell=\ell(\sigma),\quad r=\ell(\theta),\quad D=2g+d-e-\ell,\qquad
                           f=b-d-\ell-r\ge0 .
$$

Two results give the proof.

* [The estimate with a saving](Saving.md) proves $S\le T$ for $D\ge0$ if $b\ge 4g-D/4+O_d(1+\sqrt g)$, with the meaning that a sufficiently large positive constant depending only on $d$ suffices in the last term.
* **Theorem 2.** Along any sequence at fixed $d$, odd $b$, $g\to\infty$, with $e$ bounded, $D\ge0$ and
$$
                 J=1+D+|\ell-r|+f=o(g),                                      \tag{2}
$$
we have $S\le T$ eventually. This includes $f=0$ where the two lists exhaust all the first $a-1$ rows.

To deduce (1), otherwise take failures with $b\to\infty$ and $M/b\le5/4+o(1)$. Take $e<13(d-1)$ by [disjoint transfer](../disjoint-transfer/Surplus.md). We have $D\ge0$ by the [source estimate](../pencil-lift/Proof.md#2-the-spaces-and-the-counts). The saving forces $g\sim b/4$ and $D=o(g)$. Then $\ell\sim2g$. By [the shared determinant estimate](../shared-columns/Proof.md#1-statements) failure requires
$$
              b<\ell+\max(r,g)+7D+66d+2\lceil\sqrt g\rceil .
$$
As $\ell+r\le b-d$, this forces $r\sim2g$ and $f=o(g)$. Theorem 2 excludes the failures.

The main idea for (2) is to change the reference width from $c$ to $c+1$ **only in the target**. A site using the first excess column in the source will omit one of two designated letters in the target. This preserves the signs of all products. Almost the entire source is then described by powers of two individual variables. We retain the other factors in independent coordinates, using the two long columns for the equations and the necessary determinant powers.

## 2. Removing two columns in the source

Use the formal upper bound $A\ge S$ of [the one-letter calculation](../pencil-lift/Proof.md#2-the-spaces-and-the-counts). It takes multiplicities of $\sigma,\theta$ in the polynomial algebra on site types
$$
             (s,t)=(2,1)\quad\text{or}\quad t\ge2,\quad 0\le s\le t+1 .
$$
The two degrees specify symmetric powers of two ordinary letter spaces. Each contributing list of $k_{\rm sites}$ sites has, with $n$ low sites of type $(2,1)$,
$$
   x_0=k_{\rm sites}-\ell\ge0,\quad y=g-n\ge0,\quad B=\sum(t-2)_+,\qquad
                  2x_0+y+B=D .                                                \tag{3}
$$
In this proof assume (2) and $A>0$.

Remove the first columns, writing
$$
 \tau=\sigma-(1^\ell)=(G,\alpha),\qquad
 \chi=\theta-(1^r)=(P,\beta),\qquad
 G+|\alpha|=g,\qquad P+|\beta|=g+\ell+d-e-r .
$$
Let $U=\mathbb C w\oplus W$, $V=\mathbb C x\oplus Y$, where the dimensions of $W,Y$ are the lengths of $\alpha,\beta$. In place of the two first columns use two exterior letters $z,\xi$ of total degrees $\ell,r$. Consider the free supercommutative algebra on sites
$$
               z^i\xi^j\, w^h W^\mu x^k Y^\nu,\qquad i,j=0,1,\qquad
        s=i+h+|\mu|,\qquad t=j+k+|\nu|,                                       \tag{4}
$$
of the allowed types. Site parity is $i+j$ modulo two.

Taking highest types $\tau,\chi$ on $U,V$ gives an upper bound for $A$. Indeed the component alternating in $\ell$ designated positive positions, with the remaining positions of type $\tau$, includes $\sigma$ once by vertical Pieri. The same holds on the negative side. In each site symmetry allows at most one position of each designated kind. Interleaving the two lists with the exterior sign gives precisely (4) on taking simultaneous site symmetries. Equivalently apply the sign twists on the two designated alphabets and evaluate each in dimension one. This argument is list by list, so keep just lists contributing to $A$.

At most $(k_{\rm sites}-\ell)+(k_{\rm sites}-r)=O(J)$ sites miss one of the two designated letters. Among the sites other than the $n$ lows, at most $B$ have $t\ge3$. There are at most $x_0$ with $s=0$ since the $\ell$ positive positions require that many distinct sites. At most $y$ further nonlow sites have $s\ge2$, by counting the $g+\ell$ positive positions after using one at each positive site and one extra on each low. Consequently $g-O_d(J)$ or more sites are lows using both designated letters and $g-O_d(J)$ or more are of type $(1,2)$ using both. In a fixed such pattern the former sites give a symmetric power of $U$ and the latter a symmetric power of $V$, since the corresponding generators commute. By Pieri,
$$
                  |\alpha|+|\beta|=O_d(J),\qquad G,P=g+O_d(J).
$$

Keep the first-letter degrees $G,P$ and only the highest conditions on $W,Y$ of types $\alpha,\beta$. This may increase dimensions. The two commuting generators
$$
                           z\xi w,\qquad z\xi x
$$
now each occur $g+O_d(J)$ times, since every exception among the two large groups uses a tail letter. Strip off these powers, recording their exponents $l_1,l_2$. The residual products have $O_d(J)$ sites and $O_d(J)$ letters in total by (3) and the total degrees. Residual sites still have the parities of (4). It suffices to realize the resulting space of residual highest vectors, retaining the records $l_1,l_2$. We can separate it further by the four counts of $(i,j)$ on residual sites. All of these choices respect $GL(W)\times GL(Y)$.

## 3. The target at the next width

At $c+1=b+2$ the target uses exterior site symmetry, site difference $d+1$, a core $H$ of dimension $d$ with external $\operatorname{Sym}^e H$, and negative type $\chi$. The positive type after the $d$ core rows has first two column lengths $(\ell+f,\ell)$ and remaining shape $\tau$. Indeed each old deficit increases by one, the $f$ equal rows acquire deficit one, and each old excess decreases by one. Transpose just the first two positive columns to two odd letters $Z=\langle z_1,z_2\rangle$. For the target use the free supercommutative algebra on generators
$$
    [F\,m\,\omega\,n],\qquad
   m\in\operatorname{Sym}^s U,\quad n\in\operatorname{Sym}^t V,\quad
   \omega\in\bigwedge^a Z,\quad F\in\operatorname{Sym}^{d+1+t-s-a}H,            \tag{5}
$$
omitting negative powers. Here $a=0,1,2$ is a local index. The parity is $1+a$ modulo two. We call generators with $a=1$ singles. They commute. The other generators are odd.

Use $b$ sites. Require combined $H$ character $\det^{b+2}$ including the auxiliary, and highest types $(\ell+f,\ell)$ on $Z$, $\tau$ on $U$, $\chi$ on $V$. In addition require kernels of the following derivations, acting inside one bracket, with the parity product rule and ignoring the auxiliary.
$$
\begin{array}{c|l}
  \text{even} & U\to H,\quad H\partial V,\quad U\partial V\\
  \text{odd}  & Z\to H,\quad Z\partial V,\quad U\to Z
\end{array}                                                                    \tag{6}
$$
An arrow replaces one letter. The notation $L\partial V$ means contraction, differentiating once on each of $L,V$ in every choice of directions. For an odd letter use interior multiplication for removal and exterior multiplication on the left for insertion. Include the even arrows $W\to w$, $Y\to x$ in the even equations, leaving highest tests on $W,Y$ and the two first-letter degrees.

These conditions give exactly $T$. Start with the [mixed quotient and its harmonic realization](../rectangle-window/Comparison.md#2-matrix-and-polynomial-models). The determinant test selects core type $((b+2)^{d-1},b+2-e)$. The [two-block transposition rule](../odd-dual/Proof.md#3-two-transpositions) applies here to positive letters alone. Namely transpose the positive type after the core, take its first two rows as the first block and impose the raising from the later block. Transpose the later block back. On multilinear tensor positions the transpositions tensor the permutation actions by sign and leave multiplicity maps unchanged, retaining removed letters as separate outputs. This can be done in large alphabets before specializing to dimensions fitting the requested labels. In the final ordered site convention the sign change $(-1)^{\sum_j(j-1)a_j}$ for exterior degrees $a_j$ gives interchange sign $(-1)^{(1+a_i)(1+a_{i+1})}$ at neighbors, and the odd derivation rule both for removal and insertion. This gives (5) and (6).

## 4. Applying all odd operators

Let $u=\dim U$, $v=\dim V$. Form the product $\mathcal O$ of all $2d+2v+2u$ odd operators of (6) in bases, once each in a fixed order. On the even kernel the output is in the joint kernel. Here are details.

* Odd anticommutators are zero or combinations of $U\to H$ and $U\partial V$. These two families commute with all odd operators. They kill the entire odd span generated from the even kernel. Thus the odd actions anticommute there, and applying any one after the product gives zero.
* Commuting an even equation through the product gives its induced action on the top exterior power of the odd operator space. The trace is zero. Indeed $H\partial V$ sends $Z\to H$ into $Z\partial V$, the two central families act trivially, and the two block raisings act by off-diagonal replacements on the corresponding indices. The original even equation at the right kills the input.
* Under changes of bases the product on this space has character
$$
             \det_H^2\,\det_Z^{u-d-v}\,\det_U^{-2}\,\det_V^{-2} .               \tag{7}
$$
This follows by taking the determinant of the three spaces of odd operators. In particular it preserves the highest tests with these shifts.

We will first solve all even equations using the [normalization and three polynomials](Singles.md). Its substitution on a generator of (5) keeps the number of $Z$ letters and is linear over rational functions of commuting singles in the odd generators when $a=0,2$. It is the identity on a locus defined using only singles of $V$ degree at most two, with all higher singles and all odd coordinates free. Its denominators divide powers of a fixed product of three polynomials $I,L,N$ on these low singles. Their site and $(w,x)$ degrees are respectively
$$
              (4d,0,0),\quad(8d,4d,0),\quad(h,0,h),                             \tag{8}
$$
where $h>0$ is a fixed multiple of $4d$. Each is a determinant character on $H,Z$, is killed by the even equations, and has no $W,Y$ letters. The substitution preserves the individual degrees under scaling and the linear group actions of $H,Z,W,Y$. On products with $O_d(J)$ sites and letters it suffices to clear by $(ILN)^{O_d(J)}$.

Count odd generators in a monomial. Each odd operation changes that count by $1$ or $-1$. For a normalized input containing $q$ odd factors the component of count $q-2(d+u+v)$ must use every operation on a distinct original odd factor, changing it to a single. In this component no operation differentiates a commuting coefficient. Consequently we may evaluate the commuting coefficients on the normalized locus **after** this extraction and calculate as if the original generators were untouched by normalization. Indeed on each original odd factor the substitution is a linear combination of odd generators whose coefficients there are the identity matrix. This observation will allow a direct nonvanishing test.

## 5. Keeping the residual factors

We describe raw expressions first. Apply the normalization of Section 4 to the entire expression, clear denominators, then apply $\mathcal O$. All single coordinates used explicitly in this section beyond the low ones are taken at $V$ degree greater than two. Different prescribed finite sets of degrees may always be taken disjoint, leaving a final interval of all sufficiently high degrees for the residual sites. The choices in this section, including all thresholds, depend only on $d$.

### Coefficients in the two row spaces

Write
$$
     L_t(z)=[z\,w^{d+t} x^t],\qquad
     M_t(z,p)=[z\,p\,w^{d+t-1}x^t]\qquad(p\in H).
$$
These are independent linear and bilinear arrays at fresh degrees. Two $L$ arrays give the determinant $L_i(z_1)L_j(z_2)-L_i(z_2)L_j(z_1)$. Pairing $M$ with $L$ this way gives a row of $d$ scalar entries transforming as $H$ with a $Z$ determinant. Using $d-1$ such independent rows let $v_*$ be their signed vector of maximal minors in the letter basis of $H$. We use $v_*$ to fill $H$ positions. Explicitly this substitutes in a linear slot $B$ the determinant with last row $(B(p_i))_i$ in a basis $p_i$ of $H$. Thus each filled slot contributes only determinant characters on $H,Z$, and $v_*$ is nonzero at generic coordinates. Use the same convention for the external $\operatorname{Sym}^e H$.

Likewise use two fresh $L$ arrays to give two independent coefficient vectors $a_1,a_2$ for filling $Z$ positions by the two-dimensional determinant rule. They are a basis over the rational function field. These operations cost $O_d(1)$ per filled position. All coefficients commute. A separate factor $L_t(z_1)^f$ gives highest difference $f$ on $Z$.

### Residual sites and records

Map a residual generator (4) to
$$
       [v_*^{d+t-s}\, a_1^{1-j}a_2^i\, w^{h+C} W^\mu x^{k+C}Y^\nu]             \tag{9}
$$
with exterior products on $Z$. The large fixed shift $C$ puts all these variables above all the reserved degrees. The required core exponent in (5) is indeed $d+t-s$. Site parity is preserved since $1+(1-j)+i\equiv i+j\bmod 2$. Once the lower singles are given generic values, these expressions are freely independent generators of the indicated parities. For fixed remaining exponents the two single options use independent coefficient vectors. The zero and two options give distinct odd generators with nonzero coefficients. Different remaining exponents use disjoint entries. This is an injection of free supercommutative algebras, equivariant in $W,Y$.

For the records use six further determinants of pairs of fresh $L$ arrays. Raise them respectively to the powers $g-l_1+c_0 J$, $g-l_2+c_0 J$ and the four residual counts. Choose a fixed integer $c_0$ depending on $d$ large enough to make the first two nonnegative by Section 2. They are $O_d(J)$. These independent record variables are reserved exclusively for these powers. On each record all total letter and site counts are fixed. In particular the total exponent of $v_*$ in (9) is fixed by these counts and the conserved degrees.

### Odd factors for the equations

Write $\zeta=z_1z_2$ for the exterior product. Insert the following ordered product of odd generators. Each $t$ used in a different row of the construction, or for a different copy within a row, is distinct, with the indicated repetitions over a basis. Take degrees spaced by at least four and disjoint, also at their neighbors, from the other reserved sets.

1. Take $2d$ doubles $[v_*^{d-1+t}\zeta x^t]$ at $2d$ different degrees $t$.
2. For each of two degrees $t$ take $[v_*^{d+t}\zeta x^t n]$ for every basis letter $n$ of $V$, including $x$.
3. For each of two more degrees $t$ take $[v_*^{d+t} p x^t]$ for every basis letter $p$ of $U$, including $w$.
4. Take $d$ more odd factors $[v_*^{d+1+t} x^t]$ at separate degrees.

The first three groups are used by $\mathcal O$. The fourth remains in the extracted component. For each of the two products over a full basis of $V$ the odd factors give one determinant in that basis, besides the powers of $x$ outside those basis positions. The two products over $U$ work in the same way. Restrict these determinant factors to the subgroups preserving the indicated first letters and tail spaces. They give $\det_V^2\det_U^2$ on those subgroups, in addition to the separate first-letter powers. The additional even equations will be imposed by normalization. Formula (7) cancels the extra two powers for each basis letter. Thus besides scalar degrees on $w,x$ the desired tail types survive.

To check nonvanishing read the component of smallest possible odd count in Section 4. On the normalized locus kill all remaining odd entries at the degrees of the first three groups. Only the terms acting once on each of their factors survive. They give the determinant of the matrix of single outputs, with rows the odd operations and columns these factors, up to an overall sign. This follows by the odd product rule, since all the outputs commute. The determinant is nonzero, as follows.

* At the first group keep the output degrees $t$ and set the singles of degrees $t-1$ to zero. This leaves the $Z\to H$ rows. The entries at a fixed $t$ are, up to signs, evaluations on $p_i v_*^{d-1+t}$ with either $Z$ letter. The $d$ displayed symmetric products are independent. The $2d$ columns can therefore give any matrix.
* At the second group keep the outputs of degree $t$ with only $x$ as negative letter. On the rows $Z\partial V$ the result has one two-by-two block for each basis letter. Removing $n$ gives the two single entries for $v_*^{d+t}$ at the two degrees. For $n=x$ there is the additional nonzero factor $t+1$ in each respective column. Removing $x$ while retaining $n\ne x$ gives a discarded entry. The same two independent columns thus suffice for every block.
* On the third group only $U\to Z$ acts, giving a two-by-two block on the singles at its two degrees, repeated for each $p$.

These choices are independent of the coefficients defining $v_*,a_1,a_2$. The fourth product remains nonzero on its own odd variables. Thus the residual injection of (9) is multiplied by a common nonzero factor on separate variables. This argument also applies to tail highest vectors by equivariance. In a putative relation take the **least** residual odd count among the records with a nonzero input. Extract the component of that count plus $d$, since precisely $d$ extra odd factors remain after taking the product of operators at minimum count. Larger counts cannot contribute there. At this count the record determinants separate the records because their six pairs of entries are disjoint from all other variables in the restricted expressions. Distinct powers of these six algebraically independent determinants are linearly independent over the field generated by the other singles. The same reasoning then excludes any relation.

### Checking the site deficit

For (5) count sites minus the number of $Z$ letters. The residual products contribute $\sum(j-i)=r-\ell$ by (9) because $1-(1-j+i)=j-i$. The first three groups contribute $-2d-2v+2u$, and the odd operations change the count by $2d+2v-2u$. The fourth group contributes $d$. Thus the final difference is $d+r-\ell$. Since $b= d+\ell+r+f$, the desired difference $b-(2\ell+f)$ is exactly $d+r-\ell$. Every additional site used for coefficients, records and clearing is a single.

## 6. Filling the degrees

All costs so far, including the clearing, are $O_d(J)$ sites and letters since $e$ is bounded by a constant depending on $d$ in the application. For any other fixed bound on $e$ allow constants to depend on it as well. The highest difference on $Z$ is $f$, and the $H$ action including the external factor is by some determinant character. Call the current site count and first-letter degrees after applying (7) $b_0,G_0,P_0$. The remaining demands satisfy
$$
             B'=b-b_0=4g+o(g),\qquad G'=G-G_0=g+o(g),\quad
                              P'=P-P_0=g+o(g).
$$
In fact $B'$ is even by the $Z$ difference and site deficit. Also $G'\equiv P'\pmod d$. To see this, site difference in (5) gives total core degree including the auxiliary as
$$
      (d+1)b_0-\deg Z-(G_0+|\alpha|)+(P_0+|\beta|)+e .
$$
It is a multiple of $d$. At the desired counts this expression is $d(b+2)$. Each further site will be a single.

Here are the details ensuring the exact residues in (8). Use extra commuting factors at fresh degrees before applying the normalization. They are determinant characters on $H,Z$ and normalize to independent nonzero expressions on their free entries. They do not affect the preceding test. Include enough in the common clearing in advance for all these bounded choices. This is possible because the menus below are finite for fixed $d$.

1. Use pairs of $L$ entries contracted by the two-dimensional determinant to bring $B'$ to zero modulo $4d$, reserving one more such pair in the count. This requires boundedly many pairs. Each pair adds $2d$ to $G_0-P_0$.
2. A product of $4d$ singles, with $d$ fresh $M$ entries and the rest fresh $L$ entries, can have $H$ character $\det$ and $Z$ character $\det^{2d}$. Pair each $M$ with an $L$ as in Section 5, take the $d$-row determinant, and pair the remaining $L$ entries. This adds $4d^2-d$ to $G_0-P_0$. Use between zero and three copies to make $G'-P'$ divisible by $4d$.
3. The reserved pair in step 1 may have any prescribed sum of degrees $t_1+t_2$ modulo $h$ by selecting two distinct degrees greater than two. Thus we can arrange $P'\equiv0\bmod h$ as well. Step 2 was independent of this sum. Now $G'$ is divisible by $4d$.

Here the primes denote remaining demands after the indicated subtractions. All the fresh coefficients for this adjustment, including the bounded menus of possible pairs, can be reserved before fixing the shift $C$ of (9). Use $L^{G'/(4d)}N^{P'/h}$ from (8), then $I^{(B'-2G'-P')/(4d)}$. The last exponent is a nonnegative integer for large $g$ since the numerator is $g+o(g)$. These three polynomials are already even solutions and multiply the cleared input before the odd operations. At the extracted count they are untouched, and restrict to nonzero coefficients on the normalized locus. All padding choices may depend on the record. None uses the six record arrays or the high entries of (9).

The result has $b$ sites, the asserted $Z$ label by the count and highest difference, and the asserted $H$ exponent by the core degree formula. In particular all records contribute in one target space. The leading-component test of Section 5 proves independence. This proves Theorem 2 and hence (1). $\square$
