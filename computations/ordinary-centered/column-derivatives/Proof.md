# Column derivatives in the ordinary Foulkes comparison

Research draft of 26 December 2026, developed with OpenAI Codex. Work over $\mathbb C$ for characteristic-zero multiplicities. The proofs and their earlier project inputs await independent review and formal verification.

## 1. A bound independent of overlap

Take $a\ge2$, $b=a+1$ and $\lambda\vdash ab$, padding by zeros where needed. Put
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],
      \qquad g=\sum_{i<a}(b-\lambda_i)_+ .
$$
The last row is excluded from $g$.

**Theorem 1.** For even $b$,
$$
                       \boxed{\quad b\ge3g+10\quad\Longrightarrow\quad S\le T .\quad}
$$
More precisely, if some of the first $a-1$ rows are short of $b$, let $s$ be their largest shortfall, $p$ their number and $d=2\lceil s/2\rceil$. The following suffices at even $b$:
$$
                       b\ge g+2d+2\max(5,p+2)-1.                      \tag{1}
$$
For $p\le3$, the uniform bound follows since $d\le g$ for even $g$ and $d\le g+1$ for odd $g$, and even $b\ge3g+10$ implies $b\ge3g+11$ when $g$ is odd. For $p>3$, use $d+p\le g+2$.

**Corollary.** At either parity, $b\ge8g+10$ implies $S\le T$.

Indeed at odd $b$ use [the alternating comparison](../binary-rows/Comparison.md#1-the-ordinary-comparison), Corollary 2. The moved mass is $b+g-\lambda_a$ for length at most $a$. At $\lambda_a=0$ use its sharper bound, at $\lambda_a=1$ and $g\ge1$ use $K=g-1$. The cases $g=0$ and $\lambda_a\ge2$ are covered below. At even $b$ the implication follows from Theorem 1 for $g\ge1$.

The [earlier square argument](../square-increment/Proof.md#1-a-linear-allowance-below-the-rectangle) used $21g+4$ at even width. The [overlap criterion](../free-columns/Proof.md#1-a-comparison-from-the-penultimate-row) shows how to remove several columns when the source is unchanged. Here we keep the first derivative in each removed column. Their mixed coefficients recover the source even when the value alone loses dimensions. This gives the stated extension without any overlap condition. In [Section 6](#6-a-full-overlap-in-the-leading-row) the ratio $g/b$ tends to one even when the entire leading deficit lies in the overlap. The unrestricted conjecture remains open in this work.

## 2. Parameters and spaces

Assume $\ell(\lambda)\le a$, since otherwise Pieri gives $S=0$. By [four slots](../four-slot-transfer/Four.md#1-statements) take $\delta=\lambda_a\le1$. At $g=0$ use [one deficit](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row). Now let $b$ be even and $g\ge1$. Denote the positive excesses over $b$ by $\alpha$, the positive shortfalls among the first $a-1$ rows by $\gamma$, both in decreasing order. Write
$$
   \beta=(b-\delta,\gamma),\quad m=|\alpha|=|\beta|=b+g-\delta,\quad
   r=\ell(\alpha),\quad p=\ell(\gamma),\quad s=\gamma_1,\quad
   d=2\lceil s/2\rceil,\quad K=b-d,\quad N=K-r .
$$
In particular $d$ and $K$ are even. We can assume $S>0$. The [source restriction](../repeated-parts/Window.md#2-the-range-requiring-a-proof), equation (6), bounds $r\le\lfloor m/2\rfloor$ by Pieri, since each occupied site there has degree at least two.

We will use only the following size conditions:
$$
 \boxed{\quad K\ge12,\quad N\ge\max(5,p+2),\quad m<2(K-p),\quad K\ge g+2 .\quad}      \tag{2}
$$
They follow from (1), using $N\ge\lceil(b-g+\delta)/2\rceil-d$, $d\ge2$ and $g\ge1$. In particular the ceiling recovers the unit subtracted in (1), and $K\ge g+d+9$.

Use the [balanced quotient](../free-columns/Proof.md#2-when-the-number-of-sites-no-longer-matters) on $q$ sites with arrays $X$ of $r$ rows and $B=(Y,Z)$ of $p+1$ rows. The first positive row is $Y$. Form the quotient by $BX^{\mathsf T}=0$. Take equal degrees in $X_i,B_i$ at each site, simultaneous site invariants and highest types $\alpha,\beta$ in $X,B$. Write $E_q$ for this space. At $q=a$ it has dimension $S$. At $q=b$ it gives the square multiplicity. The target of dimension $T$ uses $b$ sites and the positive array $(A,B)$ with one more first row, highest type $(b,\beta)$, and positive degree one higher than the $X$ degree at each site. The equations use the entire positive array.

Restriction $R_a:E_b\to E_a$ setting the last site to zero is surjective. Its adjoint on harmonic representatives is averaged placement with one constant site, which is injective by [harmonic multiplication](../harmonic-products/Algebra.md#2-a-product-inequality). The first map to the target is
$$
                  M(F)=\operatorname{pr}_{(b,\beta)}
                                \left(\prod_{i=1}^b A_i\,F\right).      \tag{3}
$$
The projection is to the indicated highest space, orthogonal for the factorial monomial pairing. It is an isotypic projection at that weight. Thus it respects the ideal and commutes with simultaneous column substitutions. This also applies to projections on fibers of the equations.

Define $L=0$ if $\delta=1$. For $\delta=0$, using alphabets $V,W$ of lengths $r,p$, let
$$
 L=[s_\alpha(V)s_\gamma(W)]\, h_b(V)
              \operatorname{Sym}\left[\sum_{j\ge2}h_j(V)h_j(W)\right].     \tag{4}
$$
Here $\operatorname{Sym}$ is the character of the symmetric algebra. We will obtain at least $S-L$ dimensions visible in the coefficients of orders below $d$, then $L$ further dimensions invisible in all those coefficients.

## 3. Coefficients at the last columns

Separate $K$ ordinary sites from $d$ additional sites. Hold the ordinary $r$ by $K$ matrix $X$ of full rank. At the additional sites put $X_e=\varepsilon_e w_e$, with arbitrary columns $w_e$. For every positive row use the frame
$$
               \left(v-\sum_e \varepsilon_e z_e c_e,\ (z_e)_e\right),
                    \quad v\in\ker X,\quad Xc_e=w_e ,                 \tag{5}
$$
where the $c_e$ are chosen linearly in $w_e$ by a local right inverse. This parametrizes exactly the rows satisfying the enlarged equations. The same frame is used on every row, including $A$ when present. We refer to $v$ as the ordinary argument of the row and $z_e$ as its extra entries.

Read coefficients of $\prod_{e\in I}\varepsilon_e$ for subsets $I$ of the additional sites, keeping all exponents at most one. Collect the coefficients with $|I|<d$ for the target into a linear map $J_{<d}$ using all ordinary matrices and frame choices. They can equivalently be taken on a dense open set, with right inverses chosen on matrix charts. Let
$$
                            \mathcal K=\ker(J_{<d}M).
$$

For $F\in\mathcal K$ write $F_0$ for the restriction to $K$ sites. Balance means that it is independent of the extra positive entries in (5). We need two facts:
$$
 \begin{aligned}
          \dim\{F_0:F\in\mathcal K\}&\le L,\\
          F\in\mathcal K,\quad F_0=0&\quad\Longrightarrow\quad R_a F=0 .   \tag{6}
 \end{aligned}
$$
They imply $\dim R_a\mathcal K\le L$. Since $R_a$ is onto, rank-nullity gives
$$
                    \operatorname{rank}(J_{<d}M)
                              \ge S-\dim R_a\mathcal K\ge S-L .          \tag{7}
$$

**The value.** Put $U=(\ker X)^*$ and take its $K$ coordinate restrictions $\ell_i$, general up to basis for general $X$. Write $D=\prod_i\ell_i$. At order zero (3) on the fiber uses $D(A)\prod_e A_e$. The [determinant test](Tests.md) with no marked columns reduces the zero projection to the binary map for the product $D$ and second degree $K-\delta$. If $\delta=1$ it forces $F_0=0$. If $\delta=0$ it gives
$$
       F_0=\sum_{i=1}^K \ell_i(Y)^b
           \eta_i\left(Z-\frac{Z_{\cdot i}}{\ell_i(Y)}Y\right).        \tag{8}
$$
See [the value calculation](Tests.md#3-the-value-and-the-loss) for the reconstruction and extension of the coefficients. The coefficients are determined by $\eta_1$, a balanced symmetric class on $K-1$ sites of positive label $\gamma$, tensored with a free excess column of degree $b$. Since $K-1\ge g$, this has multiplicity $L$ in type $\alpha$, proving the first assertion in (6).

**The higher coefficients.** Now suppose $F_0=0$. Proceed by induction on $t=|I|$ for $1\le t<d$, writing $F_I$ for the corresponding coefficient in (5). Assume all proper subset coefficients vanish identically. We may set the other additional excess columns to zero. Each term of $F_I$ is of degree one in each $w_e$ and one in each additional positive column $B_e$ for $e\in I$, and independent of the other additional positive columns. Indeed the term either comes from a balanced site of degree one or uses its column once in the frame correction. The ordinary excess degree is $m-t$ by simultaneous scaling of $X,w$.

This leading coefficient is independent of the right inverse. A change of inverse translates each ordinary argument by a linear combination of $\varepsilon_e z_e$ times vectors in $\ker X$. Contributions to the difference would differentiate proper subset coefficients. It follows in particular that $F_I$ is regular on the ordinary full-rank bundle and equivariant for ordinary site scalings $X_i\mapsto t_i X_i$, $B_i\mapsto t_i^{-1}B_i$. It is highest of type $\beta$ on the positive rows, with all columns included. On the target, derivatives of the ordinary factors of $\prod A_i$ only multiply vanishing proper subset coefficients. Hence
$$
                 \operatorname{pr}_{(b,\beta)}
                   \left(D(A)\prod_e A_e\,F_I\right)=0 .               \tag{9}
$$

There is another vanishing condition:
$$
          F_I=0\quad\text{if any ordinary } X_j=0
                     \text{ and the other ordinary columns span}.    \tag{10}
$$
Choose $e\in I$. With $X_j=0$, exchange the roles of $j$ and $e$, treating $e$ as ordinary and $j$ as an additional zero site. The coefficient on $I\setminus\{e\}$ vanishes by induction for arbitrary $X_e$ by site symmetry. To see the frames agree, choose the right inverse on spanning columns avoiding $j,e$. At fixed $X_e=\varepsilon_e w_e$, the vector at the new ordinary sites already incorporates the correction from $e$ and has entry $z_e$ there. The new free entry at $j$ is the former ordinary entry there. Taking the coefficient of $\varepsilon_e$ gives (10).

The [marked determinant test](Tests.md#2-reading-the-marked-columns) applied to (9) forces $F_I=0$ at $\delta=1$. At $\delta=0$, the [degree argument](Tests.md#4-the-marked-coefficients) uses (10) to force the same conclusion. This completes the induction.

## 4. Recovering the source

We have shown that every squarefree coefficient with fewer than $d$ additional columns is zero for this $F$. Leave one additional site zero and consider $R_a F$ on the other $a$ sites.

Hold a general positive matrix $B$ fixed, using any $p+1$ ordinary pivot columns forming a basis. In each row of the excess matrix take the $a-p-1$ nonpivot entries free, solving for the others. All squarefree coefficients in the last $d-1$ columns still vanish in these coordinates. Indeed in (5) we may vary the ordinary matrix and the ordinary arguments with the parameters, since this changes a squarefree coefficient only by terms from proper subsets. More explicitly, solve for the excess pivot columns with $B$ fixed, choose the right inverse on a full-rank chart of the resulting ordinary $X$, and recover $v$ by adding back the corrections in (5). This gives a regular change at the origin for general ordinary data. Full rank there is possible since $K-(p+1)\ge r$. Polynomiality then gives the claimed vanishing for all free excess entries.

By permutation symmetry this holds for **any** choice of $d-1$ nonpivot columns, with the pivot set held fixed. Thus every nonzero monomial after solving for the pivots has degree at least two in at least
$$
                        (a-p-1)-(d-2)=K-p
$$
of the free columns. Otherwise one could select $d-1$ columns of degrees zero or one, detected by the squarefree coefficients with arbitrary $w_e$. This contradicts $m<2(K-p)$. General $B$ determines the quotient by density and reducedness of the [incidence model](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices), so $R_a F=0$. This proves (6).

## 5. An image seen only at the last order

At $\delta=1$ equation (7) already proves the theorem. Take $\delta=0$. Let $\mathcal H$ be the balanced symmetric quotient on $K$ sites with arrays $X,Z$, positive type $\gamma$, tensored with $\operatorname{Sym}^b V$ in a free column $u$. Take excess type $\alpha$ on this combined space. Its dimension is $L$ by the same character calculation, since $K\ge g$.

Use harmonic representatives and average the placements with $d$ additional constant sites, denoting this injection by $C$. Let $\operatorname{Pol}$ be symmetric multilinear polarization in $u$, normalized on the diagonal. Define a second map into the target by
$$
         P(H)=\operatorname{pr}_{(b,b,\gamma)}
           \left(\prod_{i=1}^b A_iY_i\,
                       \operatorname{Pol}_{X_1,\ldots,X_b}(CH)\right).
                                                                        \tag{11}
$$
The expression has the required site differences, permutation invariance and excess type. Passing to the quotient is understood. Every site has at least one excess factor before projection, so $J_{<d}P=0$.

In (5) take the coefficient using all $d$ extra sites exactly once. Each extra slot of the polarization already gives a factor $\varepsilon_e$, so the frame elsewhere can be evaluated at zero. On the ordinary fiber this yields the projection of
$$
       D(A)D(Y)\ \prod_e A_eY_e\ f(Z),\qquad
       f=\operatorname{Pol}_{X_1,\ldots,X_K,w_1,\ldots,w_d}
                                            (R_K CH)                   \tag{12}
$$
where $R_K$ restricts to $K$ sites. The polarized coefficient $f$ uses ordinary coordinates only, by balance in $CH$.

**Pairing the extra columns.** For $1\le j\le d$ put $h_j=1+\gamma'_j$, taking $\gamma'_j=0$ for $j>s$. For each $j$ choose a minor using the first $h_j-1$ rows of $Z$ on ordinary coordinates, of size zero if needed. Pair the $d$ indices arbitrarily. For a pair $e,e'$ enlarge each of its two minors by putting $A,Y$ first and using both extra columns $e,e'$ first, in the same order. Complete the product with any binary highest test of type $(K,K)$ in ordinary coordinates of $A,Y$. This gives exactly the required highest type.

In pairing with (12) there can be no extra $Z$ coordinate. Thus each enlarged minor contributes its ordinary $Z$ minor times $A_eY_{e'}-A_{e'}Y_e$. The square has coefficient $-2$ at $A_eY_e A_{e'}Y_{e'}$. The product of the contributions is $(-2)^{d/2}\ne0$. Moreover $D(A)D(Y)$ has nonzero binary projection by the even product theorem used in [the tests](Tests.md#1-binary-input), which puts $D$ outside the span of the $K$ powers. Directly, restricting any relation between $D$ and the powers to one factor hyperplane kills all coefficients of the other powers by interpolation, and varying the hyperplane finishes. Therefore if $P(H)=0$, all products of the ordinary minors pair to zero against $f$, whence $f=0$ by matrix Cauchy.

**Undoing the polarization.** Varying the ordinary $X$ shows $f=0$ on $ZX^{\mathsf T}=0$. Fix general $Z$ instead. The ordinary $X$ rows range over $\ker Z$ of dimension $K-p$, with general coordinate restrictions. The polarization is injective in degree $g$ in these variables and $b$ in $u$. Here is the short version of the [transfer argument](../occupied-square/Proof.md#4-undoing-the-polarization).

Specialize the $K$ coordinate restrictions to one or two copies of each of $K-p$ independent coordinates, possible since $K\ge2p$. Fix a multidegree list $v$ of sum $g$ in the independent vector variables. The output degrees are $v_i+c_i$ where $c_i=1,2$ count the copies, so different lists separate. Order the variables by decreasing $v_i$. Polarization transfers $c_j$ copies from $u$ to the $j$th variable successively, leaving degree $d$ to polarize in the arbitrary $w_e$. The two-variable $\mathfrak{sl}_2$ string gives injection at each step if
$$
                          v_j\le b-\sum_{i\le j}c_i .
$$
For $j\ge b/2$ we have $v_j\le1$ and the remaining degree is at least $d$. For $1\le j<b/2$, $j(b+1-2j)\ge b-1>g$ by concavity and the endpoints. This proves the condition. Polarizing the remaining degree in $d$ distinct variables is injective by diagonal specialization. Openness gives the general result.

It follows by density and reducedness that $R_K CH=0$ on the ordinary quotient. Pairing this restriction with $H$ gives $\|CH\|^2$ by harmonic placement, so $H=0$. This proves that (11) gives $L$ independent dimensions in $\ker J_{<d}$. A complement on which $J_{<d}$ is injective in the first image has dimension at least $S-L$ by (7). Together they give $T\ge S$, completing the proof. $\square$

## 6. A full overlap in the leading row

For any even $s\ge4$ put $b=(s+2)^2$, $a=b-1$. Start with $a$ rows of length $b$, empty the last and take $s$ boxes from each of the preceding $s$ rows. Distribute all $b+s^2$ boxes among any of the other $a-s-1$ rows in partition order. Then $g=s^2$, $p=s$ and $d=s$. The right side of (1) equals $s^2+4s+3=b-1$. Thus the comparison holds throughout this family, with $g/b\to1$.

In particular put all the boxes in the first row, giving
$$
             \lambda=(2b+s^2,\ b^{a-s-2},\ (b-s)^s,\ 0).
$$
Now $|\alpha\cap\beta|=b$ and we have
$$
                      T\ \ge\ S\ \ge\ P_{\ge2}(b-s)
$$
where $P_{\ge2}(n)$ counts partitions of $n$ without ones. Indeed $X$ has one row, so the balanced variables are simply the vectors $z_i=X_i B_i$ with $\sum z_i=0$. Before imposing the relations their entries freely generate the balanced ring, and the equations are balanced, hence generate exactly the centering ideal there. The determinant of the $(s+1)$ by $(s+1)$ matrix $\sum_i z_i z_i^{\mathsf T}$ transforms by the determinant squared on the positive rows. It is nonzero on a spanning centered real tuple. Raise it to power $s/2$ and multiply by an arbitrary symmetric polynomial of degree $b-s$ in the first entries of the centered vectors. These products are highest of type $(b,s^s)$ and multiplication is injective since the centered ring is a domain. On the first entries alone the symmetric ring is polynomial on the elementary functions of degrees $2,\ldots,a$ by centering. As $b-s\le a$ its degree-$b-s$ dimension is the stated partition count.
