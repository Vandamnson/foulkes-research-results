# Raising exterior powers by one determinant

Research draft of 30 December 2026, developed with OpenAI Codex. Independent mathematical review and formal verification are pending.

One determinant can raise the degrees of many exterior powers at once, even when the results must be multiplied into a pre-existing symmetric or exterior power. The proof works on the projective space of possible inserted letters. The uniform bound of $s-1$ remaining markers is sharp for every $s\ge2$. For odd $s\ge3$ the obstruction even lifts to a leading piece of the ordinary source. This result alone does not compare the two ordinary Foulkes multiplicities.

## 1. Statement

Let $B$ be a complex vector space of dimension $q\ge1$, let $1\le s\le q$, and use
$$
                   U=\Lambda^{s-1}B,\qquad X=\Lambda^sB .
$$
Choose either parity for $U$ and give $X$ the opposite parity. Let $F^j$ mean the symmetric power when $U$ is even and the exterior power when $U$ is odd, and let $F_*^p$ denote the other choice. In the free supercommutative algebra on these spaces write
$$
                   R_{j,p}=F^jU\otimes F_*^p X ,
$$
with negative indices understood as zero. Call the factors in $U$ markers. For $z\in B$ let $D_z$ be the odd derivation taking a marker $w$ to $z\wedge w$ in $X$ and killing all $X$ generators. Thus for homogeneous $f$, $D_z(fg)=(D_z f)g+(-1)^{|f|}fD_zg$, where $|f|$ denotes parity. These derivations anticommute since their anticommutators are derivations vanishing on the generators.

**Basic form.** If $j+p\le q$ and $j\ge s$, then
$$
                         \bigcap_{z\in B}\ker(D_z|_{R_{j,p}})=0 .
$$
Consequently for all $j,p$ with $j+p\le q$ and $0\le r\le\max(0,j-s+1)$, the natural map
$$
 T_r:R_{j,p}\longrightarrow
      \Lambda^rB^*\otimes R_{j-r,p+r},\qquad
 T_r(f)(z_1,\ldots,z_r)=D_{z_r}\cdots D_{z_1}f
$$
is injective.

Tensoring with the determinant gives
$$
 \det B\otimes R_{j,p}\longrightarrow\Lambda^{q-r}B\otimes R_{j-r,p+r}.      \tag{1}
$$
Each of $r$ distinct markers receives one letter from an alternating tensor. The resulting factors are multiplied into the same algebra as the $p$ old factors in $X$.

**Stronger form.** Set $n=j+p$. For $1\le s\le q$ and $n\le q$ both maps are injective if
$$
    0\le r\le\max\{0,j-m\},\qquad m=\left\lfloor\frac{sn}{q+1}\right\rfloor .    \tag{2}
$$
Thus one can use every marker when $sn<q+1$. Even without $n\le q$, the joint kernel vanishes under the conditions
$$
                  p\le q-s,\qquad j(q+1)>s n .                    \tag{3}
$$

The [criterion on individual partitions](Types.md) can certify full insertion even when (2) would leave some markers.

**Cochain version.** Let $t\ge0$ be a cochain degree in the complex with differential $\sum_i y_iD_{e_i}$, where the $y_i$ are the dual basis of $B$ and commute. The cohomology at $R_{j,p}\otimes\operatorname{Sym}^t B^*$ is zero if $j\ge s+t$ and $j+p\le q$.

## 2. Projective calculation

Take $t=0$ under (3), or $j\ge s+t$ and $n\le q$ for the cochain statement. First let $s\ge2$. Work on the projective space of **lines** in $B$, with tautological line $L=\mathcal O(-1)$ and quotient $Q=B/L$. Use the bounded complex
$$
              \mathcal K^\ell=R_{j-\ell,p+\ell}\otimes\mathcal O(t+\ell),
              \qquad -p\le\ell\le j .
$$
The differential is induced by $D_z$ at the line $\langle z\rangle$, equivalently by $\sum_i y_iD_{e_i}$. It squares to zero. In both settings $p\le q-s<q$, so all terms have vanishing higher cohomology by the [projective space line bundle formula](https://stacks.math.columbia.edu/tag/01XS). By the [two spectral sequences for a bounded complex](https://stacks.math.columbia.edu/tag/015J), hypercohomology in degree zero is therefore exactly the cohomology of global sections at the stated term. For $t=0$ there are no global sections from the preceding negative twist and this is the joint kernel.

The ordinary wedge map $U\to X\otimes L^*$ on the fibers has kernel $K=L\otimes\Lambda^{s-2}Q$ and the untwisted space of surviving receptors is $C=\Lambda^s Q$. Indeed the images in $X$ are the wedges containing the distinguished line. Locally split the quotient bundles and trivialize $L$. The paired summands of $U$ and $X$ form an isomorphism of opposite parities. Their free algebra complex has only the constants in cohomology, since reverse transfer anticommutes with the differential to give the degree in the paired variables. Kernel generators give canonical cycles and changing a cokernel representative adds a boundary, so the local descriptions glue. The complex is the site degree $n$ part of the free algebra on $U\otimes\mathcal O$ and $X\otimes\mathcal O(1)$, twisted by $\mathcal O(t-p)$ and indexed by receptor count minus $p$. At index $-u$ the residual twist is $\mathcal O(t-u)$ before accounting for the $j+u$ copies of $L$ in the kernel. In particular
$$
 \mathcal H^{-u}(\mathcal K)=
 F^{j+u}(\Lambda^{s-2}Q)
       \otimes F_*^{p-u}(\Lambda^sQ)
       \otimes\mathcal O(t-j-2u),\qquad 0\le u\le p.
$$
Only $H^u$ of these bundles can contribute to total degree zero in the other hypercohomology spectral sequence.

Any Schur constituent $\mathbf S_\theta Q$ in the first two factors has degree
$$
             |\theta|=(s-2)(j+u)+s(p-u)=s(j+p)-2(j+u).
$$
Pad $\theta$ to $q-1$ parts. By the Borel–Weil–Bott rule for the quotient bundle on the space of lines, nonzero cohomology in degree $u$ requires the final entry of
$$
              \theta_1+q-1,\ \theta_2+q-2,\ \ldots,\
                     \theta_{q-1}+1,\ j+2u-t
$$
to move past exactly $u$ entries when sorted in decreasing order, with no repeated entry. For the convention, apply [the Grassmannian formula, Theorem 3.1](https://arxiv.org/pdf/2511.03519#page=10) at $k=1$ with dual-bundle weights $(t-j-2u)$ and $(-\theta_{q-1},\ldots,-\theta_1)$. Reverse and negate the shifted list there and add $q-1$ to all entries to get our list with the same inversion count. For example at $\theta=0$ it gives the ordinary cohomology of $\mathcal O(t-j-2u)$. Since $u\le p\le q-2$, the preceding entry that is not crossed must satisfy
$$
                \theta_{q-1-u}+1+u>j+2u-t ,
                \qquad \theta_{q-1-u}\ge j+u-t .
$$
Consequently
$$
                 (q+1-u)(j+u-t)+2t\le s n .                                 \tag{4}
$$
Under (3) with $t=0$ the left side is concave on $[0,p]$ and has endpoint values $j(q+1)>s n$ and $(q+1-p)n\ge(s+1)n>s n$. This is impossible.

For the cochain statement $s n\le sq$. The left side is concave for $0\le u\le q-j$. At the first endpoint it is $(q+1)(j-t)+2t>sq$. At the second it is $(j+1)(q-t)+2t$, which is at least
$$
                  (s+t+1)(q-t)+2t
                      =sq+q+t(q-s-t+1)>sq,
$$
since $q\ge j\ge s+t$. Thus the entire diagonal of the spectral sequence vanishes.

For $s=1$ the wedge map has zero kernel on markers, since each nonzero $z$ takes the scalar generator to $z$. The sheaf cohomology in degrees $-u$ is zero as $j+u>0$, and the same line bundle acyclicity applies, including projective dimension zero. This proves the assertion for all $s$.

Finally take $n\le q$ and $m$ as in (2). The identity
$$
 s n-(q+1)(n+s-q-1)=(q+1-n)(q+1-s)
$$
gives $n-m-1\le q-s$. Hence (3) holds at any marker count $\ge m+1$ with this total $n$. If every $r$-fold product of the derivations kills $f$ and $0<r\le j-m$, then every $(r-1)$-fold product on $f$ is in a joint kernel with $j-r+1\ge m+1$ markers. The sum of the site counts is unchanged. The kernel vanishes, and repeating gives $f=0$. All maps are equivariant by naturality, and anticommutation gives the stated exterior coefficient. $\square$

## 3. Relation to complementary sites

Use [the complemented site description and transposition, §§A–C](../one-over/Proof.md). In the ordinary comparison $[s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]$ take $b>a$, $\ell(\lambda)\le a$, $q=\lambda_2=a+s$, and $g=b-a\le s$. Pad to $a$ entries. The complementary labels are $\sigma=(q-\lambda_a,\ldots,q-\lambda_2)$ and $(q^g,\sigma)$. For $a$ and $b$ sites, respectively, we use the joint kernels of the simultaneous letter derivatives projected at the minimum site degrees $s-g$ and $s$. Both have site character $\operatorname{sgn}^q$. Transposition sends the labels to $\sigma'$ and $\sigma'+(g^q)$, accounting for $g$ determinants on $B$.

When the source minimum is zero, one uses the full simultaneous derivatives. Their kernel is the centered model without lower bounds, directly by subtracting the mean as in §A of the cited argument. For positive minima the length and degree conditions of §B there hold since the last complemented part is zero and the degree above the minimum is $\lambda_1-q\ge0$. At the adjacent gap the minimum degrees are $s-1$ and $s$. On the odd alphabet of dimension $q$ a symbol of degree $d$ has parity $q+d$. Hence the marker and receptor parities are opposite. In the leading source piece separated by the marker count, the old sites of degree at least $s$ satisfy the joint equations with projected contractions zero on degree $s$.

Use $T_r$ for $r=(j-s+1)_+$ on the markers and the old degree-$s$ symbols, leaving all higher symbols as spectators. The total count in those two groups is at most $a<q$. Injectivity holds separately for every old receptor count, and the output counts remain separate after the common shift by $r$. The projected contractions on old sites, extended by zero on the markers, anticommute with $D_z$ by checking generators. Thus the whole old joint kernel is preserved even when different receptor counts are coupled. The determinant shift identifies $\det B\otimes\Lambda^r B^*$ with $\Lambda^{q-r}B$.

This leaves $m=\min(j,s-1)$ separate markers. Polarize them into $m$ labelled factors of degree $s-1$. Together with the residual determinant there are $m+1$ new factors, of total degree
$$
                 q-j+m+m(s-1)=k+s(m+1),\qquad k=a-j .
$$
Their number is correct because just $j-m$ old markers have become degree-$s$ symbols. When $k$ is large, standard two-slot transfers from the residual determinant can distribute letters to the separate positions. The existence of suitable new degrees and the counting across different inputs require further arguments.

At a gap $g\le s$ start instead at threshold $s-g$. For each $d=s-g,\ldots,s-1$ promote markers of degree $d$ into those of degree $d+1$ using a different determinant. The theorem at level $d+1$ leaves at most $d$ markers of degree $d$. The maximum combined count at each application is at most $a$. Only the last promotions multiply into the old active sites, and those have the projected contraction property just used. Here a profile fixes only the counts below $s$, keeping the old degrees at and above $s$ coupled. Such a leading piece is obtained by minimizing the count at $s-g$, then the count at $s-g+1$, and so on through $s-1$. Any derivative that introduces a factor below $s$ raises this list lexicographically. Each such profile is treated separately. The procedure alone does not distinguish all initial marker counts in the final target.

## 4. Sharpness at odd $s$

Take any odd $s\ge3$ and any even $h>s$. Put
$$
                  q=sh+s-1,\qquad a=sh-1,\qquad b=a+1 .
$$
Here $q$ is even. Markers of size $s-1$ commute, and receptors of size $s$ anticommute. For a subset write $U_I$ or $X_I$ for its symbol, using the letters in increasing order. Define
$$
             f=\sum \epsilon(I,J_1,\ldots,J_h)
                          U_I X_{J_1}\cdots X_{J_h} ,
$$
where $I$ has size $s-1$ and the $J_d$ are an unordered partition of its complement in $[q]$ into $h$ sets of size $s$. The sign is the sign of the concatenation, so changing the order of two odd-sized $J$ blocks gives the same sign as interchanging the two exterior symbols. The sum is well defined. It is a nonzero determinant vector by the exterior coproduct.

For any fixed letter $z$, only subsets $I$ missing $z$ contribute to $D_z f$. A unique old receptor $J$ then contains $z$. Pair this term with the one having marker $J\setminus\{z\}$ and old receptor $I\cup\{z\}$. List the distinguished old receptor first and put $z$ first in it. The two alternating letter signs agree because $s-1$ is even, and the two output receptor factors interchange, giving opposite signs. Thus $D_z f=0$.

**Nonzero power.** Fix $I_0=[s-1]$. In the coefficient of $U_{I_0}$ in $f$, divide the remaining $sh$ letters into $h/2$ disjoint blocks of size $2s$. In each block choose $s-1$ distinct unordered complementary pairs of $s$-subsets. This is possible since $\binom{2s}{s}/2\ge s-1$. Set every other receptor variable to zero in this coefficient. A covering of a block must use precisely one chosen complementary pair. Thus the coefficient specializes, up to an overall sign, to a product over blocks of sums of the $s-1$ signed products $X_JX_{J^c}$, with complements taken inside the block. Each such product is even, squares to zero and uses two exterior generators disjoint from the generators of all the other products. Each block sum raised to power $s-1$ therefore gives a nonzero product with coefficient $\pm(s-1)!$. In particular $f^{s-1}\ne0$.

Now put
$$
              \omega=\prod_{i=s}^{h-1} X_{I_0\cup\{i\}},\qquad
              G=f^{s-1}\omega .
$$
These additional $h-s$ symbols are disjoint from the variables tested in the preceding coefficient. Hence $G\ne0$. It has $j=s-1$ markers and $p=(s-1)h+h-s=a-s+1$ receptors, so $j+p=a$. Every $D_z$ kills $G$. This disproves injectivity even of the single promotion from $s-1$ to $s-2$ remaining markers.

The product $\omega$ is highest since each adjacent raising operation either repeats a letter in one argument or duplicates an exterior generator. Its weight is $((h-s)^{s-1},1^{h-s})$. Thus the transposed and ordinary labels of $G$ are respectively
$$
 \begin{aligned}
       \sigma'&=((h-1)^{s-1},s^{h-s},(s-1)^{q-h+1}),\\
       \sigma&=(q^{s-1},h-1,(s-1)^{h-s-1}).
 \end{aligned}
$$
In particular $\ell(\sigma)=h-1$ and $|\sigma|=sa-(s-1)$. Set $\lambda_1=q+a-s+1=2sh-1$. Recover the remaining parts by padding $\sigma$ to $a-1$ entries, reversing, and subtracting from $q$. This gives $\lambda_2=q$ and $|\lambda|=a(a+1)$ because $|\sigma|=(s-1)a+\lambda_1-q$. The case $s=3,h=4$ gives $(23,14^7,11)$.

## 5. Lifting the obstruction

The failed promotion occurs on the associated graded of the genuine source kernel. In ordinary letters choose an integer $2s+2\le c<q$ and set
$$
         M=\bigoplus_{d=0}^c S^dV,\qquad
         U_{<}=\bigoplus_{d=0}^{s-2} S^dV,\qquad
         A=M/U_{<},\qquad B_0=S^{s-1}V\subset A .
$$
The site character is trivial as $q$ is even. Let $\mathcal F^l$ be the degree-$a$ part of the $l$th power of the ideal generated by $B_0$ in $\operatorname{Sym}(A)$. Projected derivatives kill $B_0$ and preserve this filtration. The relevant graded piece is
$$
        \mathcal F^{s-1}/\mathcal F^s
             =\operatorname{Sym}^{s-1}(B_0)
                      \otimes\operatorname{Sym}^{a-s+1}(A/B_0).
$$
Take the ordinary letter space in sufficiently large dimension. In the exact transposition of the multiplicity spaces in the preceding display, the vector $G$ in odd letters corresponds to a kernel vector there because every old active site is of degree exactly $s$. It suffices to kill the ordinary $H^1(\mathcal F^s)_\sigma$.

The power of the homogeneous maximal ideal of the polynomial algebra on $B_0$ has a linear resolution, extended freely to the algebra on $A$. In site degree $a$ its terms at homological index $l$ have the form
$$
                   R_l\otimes\operatorname{Sym}^{a-s-l} A ,
$$
where $R_l$ is polynomial in $B_0$ and has zero derivatives. Indeed the degree-$s$ monomials in descending lexicographic order have colon ideals generated by the variables strictly before the largest variable index in the monomial. The successive Koszul mapping cones give a linear resolution, and the minimal generators can be taken equivariantly at each step by complete reducibility. The maps use only the invariant $B_0$ factors.

Resolve the second factor by the quotient resolution for $M/U_{<}$ as in [the capped-site calculation, §2](../two-excess-all-gaps/Proof.md), at additional index $l'$. Filtering the first resulting factor by letter degree leaves the simultaneous derivative on the full capped sites. Only cochain degrees $1+l+l'\le\ell(\sigma)=h-1$ matter by vertical Pieri. The number of full capped sites is therefore at least
$$
             a-s-l-l'\ \ge\ a-s-h+2=(s-1)(h-1).
$$
Their capacity is sufficient since
$$
 (2s+2)(s-1)(h-1)\ \ge\ s(s+1)h-s=|\sigma|+q .
$$
Indeed the difference increases with $h$ and at $h=s+1$ is $s(s^2-2s-2)>0$. At the additional index $l'$ the first factor contributed by the quotient resolution is $\Lambda^{l'}U_{<}$, on which derivatives strictly lower letter degree. Every required residual type $\xi$ on the full capped sites, including cochain letters, is contained in $\sigma$ by polynomiality. Thus $|\xi|\le|\sigma|$ and $\xi_1\le q$. The full-site Laplacian estimate in [the capped-site calculation, §2](../two-excess-all-gaps/Proof.md) applies on every required residual type. Long exact sequences give the desired $H^1$ vanishing. Exact evaluation in odd letters then gives a lift of $G$ with no degrees above $c$. The inclusion of the capped source in the unbounded one respects the projected equations.

Thus retaining $s-2$ markers can fail even on an actual leading source coefficient. The obstruction concerns the particular promotion map. It gives no violation of the ordinary Foulkes comparison.

### 5.1. Failure after any prescribed number of successful steps

For $0\le d\le h-s$ take instead
$$
 G_d=f^{s-1} U_{I_0}^{\,d}\prod_{i=s}^{h-1-d}X_{I_0\cup\{i\}} .
$$
The same coefficient test gives a nonzero vector. There are now $j=s-1+d$ markers and $a-j$ receptors. Theorem (2) gives injectivity of $T_d$ since $n=a<q$. Yet $T_{d+1}G_d=0$, because only the $d$ new markers can be differentiated outside the common factor $f^{s-1}$ and every $D_z$ kills that factor. Taking $h$ large allows any $d$.

The same raising test gives the ordinary label
$$
       \sigma_d=(q^{s-1},h-1-d,(s-1)^{h-s-1}),
                  \qquad \lambda_1=2sh-1-d.
$$
Its length remains $h-1$, and its size drops by $d$. For the lift take $c=q-1$ and use $\mathcal F^{s+d}$ in place of $\mathcal F^s$. The number of full capped sites is at least $(s-1)(h-1)-d\ge (s-2)h+1\ge s+2$. Their capacity suffices because
$$
 (s+2)(q-1)-(|\sigma_d|+q)=sh+s^2+s-4+d>0.
$$
This proves the same lifting assertion at the higher marker grade.

## 6. Sharpness at even $s$ for the abstract map

Use even markers and odd receptors. For $s=2$ take $j=1$, $p=q-1$ and the nonzero monomial $U_1\prod_{i=2}^q X_{1i}$. All $D_z$ kill it, since the new receptor would either be zero or repeat an exterior generator.

For even $s\ge4$ put $d=s-1$, choose even $h>d$ and work first in dimension $q_0=dh+d-1$ with threshold $d$. Take the element $f$ from §4 with $d$ replacing $s$. We need its power $f^d$. The same block specialization works with $d$ complementary pairs in each block, since $\binom{2d}{d}/2\ge d$. It shows $f^d\ne0$, and the derivation rule still gives $D_z(f^d)=0$.

Adjoin one basis letter $e$ and send each individual marker and receptor with argument $w$ to the corresponding symbol with argument $e\wedge w$. This embeds the free algebra into the one at threshold $s$ in dimension $q=q_0+1$, using the same parities. Insertion of $e$ is zero on the image, and insertion of any old letter intertwines with the negative of its old action since $z\wedge e=-e\wedge z$. The image of $f^d$ is a nonzero element of the joint kernel with
$$
                 j=d=s-1,\qquad p=dh,\qquad j+p=q .
$$
This proves sharpness of the uniform bound for even $s$ as well. These even examples use $n=q$, outside the more restrictive site count $n\le q-s$ of §3.
