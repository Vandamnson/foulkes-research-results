# Row and column factors on the same diagram

Supporting argument for [the comparison with growing leading rank](Interval.md). Characteristic zero. This draft and the project lemmas it uses await independent review.

The issue here occurs at a simultaneous cutoff. A diagram of discarded boxes may have both width and height very close to the cutoff. Its area divided by the cutoff can tend to infinity. The elementary factors at the retained rows and the reciprocal factors at the retained columns act on the **same** symmetric function. We separate their leading effects with two steps. First we keep only low Taylor degrees in a variable marking the total degree taken by the factors. Then we impose disjointness of the two sets of labels by inclusion and exclusion. This order is important for the uniform bounds.

## 1. Statement

Let $a\to\infty$, with $N\to\infty$, $\log a=N^{o(1)}$, and
$$
      N^{10^7}\le U\le a N^{-10^8}.
$$
For a partition $\nu$ write $\nu'$ for its transpose, $d_\nu=f^\nu/|\nu|!$ for the number of standard tableaux divided by the factorial, and $\operatorname{ct}(i,j)=j-i$ for content. Use two alphabets $P,Q$ and the normalization
$$
     \mathcal P_{\nu,\mu}(F)=
          \frac{[s_\nu(P)s_\mu(Q)]e^{p_1(P)+p_1(Q)}F}{d_\nu d_\mu}.
$$
In one alphabet use a single index. The norm $\|F\|_r$ sums moduli of power-sum coefficients weighted by $r$ to the combined degree. All expressions may be truncated at the required bidegree.

Suppose $D=|\nu|+|\mu|\le U N^2$. The longest row and column of either shape are at most $(1-\tau)h_*$ where
$$
             U\le h_*\le2U,\qquad N^{-2}\le\tau\le1/4.
$$
Each of four possibly empty lists $C_P,C_Q,E_P,E_Q$ has at most $2N$ entries of moduli between $(1+\tau/8)h_*$ and $a^3$. Use
$$
 \begin{aligned}
    R_C(P)&=\prod_{p\in P,c\in C}(1-p/c),&
    J_E(P)&=\prod_{p\in P,e\in E}(1+p/e)^{-1},\\
    v_\nu(C)&=\prod_{c\in C}\prod_{\square\in\nu}
                   \left(1-\frac1{c+1-\operatorname{ct}(\square)}\right)
                 =\prod_{c\in C}\prod_{i\ge1}\left(1-\frac{\nu_i}{c+i}\right).
 \end{aligned}
$$
Write $R=R_{C_P}(P)R_{C_Q}(Q)$, $J=J_{E_P}(P)J_{E_Q}(Q)$ and
$$
       V=v_\nu(C_P)v_\mu(C_Q)v_{\nu'}(E_P)v_{\mu'}(E_Q).
$$
Let $G=\sum_{l\ge2}G_l$ with $G_l$ homogeneous of combined degree $l$ and
$\|G_l\|_1\le N^{12l}a^{1-l}$.

**Lemma 1.** Uniformly including on subshapes,
$$
   \boxed{\qquad
      \mathcal P_{\nu,\mu}(R J e^G)=
                   V\,\mathcal P_{\nu,\mu}(e^G)(1+O(N^{-90000})).\qquad}       \tag{1}
$$
One can multiply inside the left side by $Z$ with $\|Z-1\|_{4D}\le N^{-10^5}$. The site scalar $\mathcal P_{\nu,\mu}(e^G)$ has an analytic log of size $O(D^2N^{24}/a)$, with corner increments $O(D N^{24}/a)$. For $V$ the corresponding bounds are $N^8$ and $N^5/U$ for all large $a$, using the log of each factor near one. A real input with positive centers gives positive scalars eventually.

In particular the denominator $c+i$ in the row product is retained. Replacing it by $c$ could give a bounded nonvanishing error even on a single column.

## 2. A uniform majorant

The estimates of this section also allow the reciprocal centers to be multiplied by a common complex parameter $z$ with $|z|\le1+N^{-6}$, and further by $1+O(N^{-6})$. Here and below reciprocal center means $1/c$ or $1/e$. The row and column gaps from the moduli remain at least $U N^{-3}$. The stated log bounds for $V$ follow by the content expression. At $z=0$ use the value one. In particular $V(z)$ has no zeros or poles on the disk.

Replace all reciprocal centers in the roots by the negatives of their moduli. The resulting series majorizes absolute Schur coefficients, by the elementary and complete generating series for one entry and positivity of Schur multiplication. For one factor $\prod(1-p/b)^{-1}$, $b>0$, its normalized coefficient is at most $\prod_i(1-\nu_i/b)^{-1}$ by [Dual (2)](../short-suffix/Dual.md#2-a-single-inverse-factor). For $\prod(1+p/b)$ use the same estimate on the transpose. These are bounded by $\exp(N^5)$ uniformly on subshapes by summing the row lengths divided by the gap. For Schur-positive series $F_1,F_2$,
$$
             \mathcal P_\nu(F_1 F_2)
          \le \max_{\xi\subseteq\nu}\mathcal P_\xi(F_1)\,\mathcal P_\nu(F_2).
$$
Indeed expand $e^{p_1}F_1$ first, pairing $F_2$ against each skew character $s_{\nu/\xi}$. Thus the normalized coefficient of the full majorant of $R J$ is bounded by $\exp(N^8)$. The same holds with coefficients of $p_1$ in the normalizing exponential of modulus at most one, taking an absolute upper bound. Additional arbitrary series can be included at cost their norm at $D$ by [skew extraction (1)](../short-suffix/Extraction.md#1-relative-and-absolute-estimates) applied separately in each alphabet.

## 3. Low degrees of one list

We recall the group algebra convention of [the two-alphabet calculation](../power-interval/Small.md#2-the-two-alphabet-estimate). For a set of labels $B$, the map $\mathcal L_B$ in one color takes degree $|B|$, multiplies by $|B|!$ and sends power sums to uniform permutation class averages. Embed in the larger group algebra by fixing the complement. In two colors take the product of these maps at the two prescribed sizes. The product rule is convolution over decompositions of $B$ into disjoint subsets. In a representation of the full group of shape $\nu$, the scalar of $\mathcal L_A(e^{p_1}F)$ for $|A|=|\nu|$ is $\mathcal P_\nu(F)$.

Take one list $C$ on $\nu$, with $d$ centers, on the label set $A$. Multiply its reciprocal centers by $z$ and put
$$
  W_I(z)=\mathcal L_I(R_{C/z}),\qquad
  A_H(z)=\sum_{I\supseteq H} W_I(z)
       =\sum_{L\subseteq H}(-1)^{|L|}\mathcal L_{A\setminus L}(e^{p_1}R_{C/z}).
$$
The last equality uses the product rule. Define $L_0=\lfloor N^{500}\rfloor$ and $u(z)=v_\nu(C/z)$.

**Lemma 2.** For $h=|H|\le2L_0$ there are holomorphic matrix polynomials $A_H^*(z)$ agreeing with $A_H(z)$ through degree $L_0$ at zero and satisfying, on $|z|\le1+N^{-6}$ in the unitary representation of shape $\nu$,
$$
  \begin{aligned}
     \|A_\varnothing^*(z)/u(z)-1\|&\le N^{-200000},\\
     \|A_H^*(z)/u(z)\|&\le (N^{14000}/U)^h\qquad(h\ge1).
  \end{aligned}                                                               \tag{2}
$$
For $J_E$ use the same statement with $\nu'$ in $u$. Indeed the involution $p_l\mapsto(-1)^{l-1}p_l$ carries $R_E$ to $J_E$ and tensors the representation by sign. The two-color assertion follows by taking tensor products of the single-color approximants, with a factor at most two for a nonempty $H$ and twice the error up to lower order for $H$ empty.

### 3.1. Truncating the transform

We detail the change to [Content Sections 1–3](../mixed-deletions/Content.md) and [the transform calculation](../mixed-deletions/Transform.md). Write $\Delta$ for the Vandermonde in $d$ coordinates and $V_B(t)$ for the Jucys–Murphy product there, acting on each restricted type $\xi$ by $v_\xi(t)$. It is independent of the ordering on $B$. In each variable $\Delta(t)V_B(t)$ is rational with simple poles at negative integers through $-\ell(\nu)$ and polynomial degree at most $d-1$. For distinct centers the exact identity is
$$
    \mathcal L_B(e^{p_1}R_{C/z})
           =\Phi_{C/z}(\Delta(t)V_B(t))/\Delta(C/z),                         \tag{3}
$$
where $\Phi_c$ in one variable maps the falling power $(t)_{\downarrow j}$ to $c^j$ including negative $j$, with $(t)_{\downarrow -j}=1/\prod_{i=1}^j(t+i)$ for $j>0$. The proof of [Content (2)](../mixed-deletions/Content.md#1-content-products-and-the-exact-transform) is a finite identity and uses no size restriction.

Define $\Phi^J$ by retaining all nonnegative indices and setting the terms of indices below $-J$ to zero, with $J=\lceil N^{10000}\rceil$. Use (3) with $\Phi^J$ in place of $\Phi$ in the alternating sum to define $A_H^*$. This is a polynomial in $z$ agreeing through degree $L_0$. In fact $\Delta(t)$ has degree $d(d-1)/2$ and $V_B$ is a series in the inverses at infinity, so no total index can exceed that degree. Conversion from Laurent monomials to falling powers is triangular at infinity, lowering indices. A dropped term has total index at most $-J+(d-1)^2$, hence cannot affect the stated small degrees. The Vandermonde denominator contributes the common degree shift. The empty list has the immediate constant interpretation. At collisions all singularities are removable since the numerator is alternating in the centers. The truncation is identical in each variable.

Here is the needed analytic estimate for the truncated transform, now with no small-height assumption. Fix $|z|=1+N^{-6}$ and let $c$ denote a scaled center $C_i/z$. Use the circle $|t|=(1-N^{-1000})|c|$ and the local disc $|t-c|\le N^{-4000}|c|$. All poles are strictly inside the circle and outside the disc by the gap. With $L,B$ denoting bounds on the product of local discs and the product of circles respectively, we have for functions of the class in (3)
$$
                  \|\Phi^J F-F(C/z)\|
                    \le N^{-500000}L+\exp(-N^{2000})B.                      \tag{4}
$$
In particular the first term uses the local norm. A global norm in its place would not suffice.

Indeed follow [Transform Section 2](../mixed-deletions/Transform.md#2-one-variable) starting with its integral for the coefficient of falling index $-j$, for $1\le j\le J$. There is **no estimate of a tail beyond $J$ in the falling basis**. This is where a row count comparable to $U$ would otherwise cause a problem. The integral has multiplier $\prod_{i=1}^{j-1}(t+i)$, and gives zero when $j$ exceeds the last negative index. Keeping elementary symmetric orders at most $K=\lceil N^{3000}\rceil$ costs at most $O(J(J^2/((1-N^{-1000})U))^K)$ relative to the circle norm. The resulting Laurent sum extends to all negative Laurent indices at cost
$$
          O((K+1)N^{1000}\exp(-(J-K)N^{-1000}/2))
$$
relative to that norm, by $2K\log(n+K)=o(nN^{-1000})$ for $n>J-K$. These estimates give the derivative formula $\mathcal T_c$ of Transform (2) with error at most $\exp(-N^{2500})$ times the circle norm. The polynomial part is exact since $K>d$. The single-variable global norm costs a fixed power of $a$ by summing the first $J$ integrals with $J^2/U=o(1)$ and the polynomial coefficients through degree $d$. In the local derivative sum each order $1\le l\le K$ costs at most
$$
           U^{-l}(Cl)^{4l}(2l)!(2N^{4000})^{2l}\le N^{-10^6 l}
$$
relative to the disc norm, as in [Transform Section 3](../mixed-deletions/Transform.md#3-combining-the-variables). Telescoping the global errors over $d\le2N$ coordinates and summing nonzero local orders proves (4).

### 3.2. Interpolation and collisions

Initially assume the scaled centers $c_i$ satisfy
$$
            |c_i-c_j|\ge N^{-2000}\max(|c_i|,|c_j|)/(3(d+1)).
$$
On the local discs $\Delta(t)/\Delta(c)=1+o(1)$ by the gap and $d\le2N$. Also $v_\nu(t)/v_\nu(c)=1+o(1)$ by summing the log changes of the content factors over at most $d D$ terms, each costing $O(N^{-4000}N^6/U)$. On the global circles each $v_\xi(t)$ for $\xi\subseteq\nu$ has modulus at most $\exp(N^8)$ by the same distance from the contents as in Section 2. The Vandermonde ratio costs at most $\exp(N^5)$, by separation. Thus for $H=\varnothing$, applying (4) after division by $\Delta(c)v_\nu(c)$ gives the first estimate of (2), with room to spare. The value at the center is exactly one because $V_A(c)$ acts by $v_\nu(c)$.

For $1\le h\le 2L_0$ use the ordered interpolation of [Content Section 2](../mixed-deletions/Content.md#2-a-local-matrix-estimate). For clarity, in $V_A(t)$ change the factor belonging to label $i$ to
$$
 \prod_{j=1}^d\left(1-w_i
              \left(t_j+1-\sum_{k<i}w_k(k\,i)\right)^{-1}\right).
$$
Keep the factors ordered by $i$. Use $w_i=1$ outside $H$ and $|w_i-1|\le R_0=UN^{-10000}/h$ on $H$. Setting some weights to zero and the rest to one gives precisely the product on the surviving subset. The spectral bound on contents in both directions gives unperturbed resolvent norms at most $N^4/U$. The ratio for one deletion and its inverse differ from one by at most $N^6/U$ by placing that label last. Therefore a transposition across the end of a prefix costs at most two in norm under conjugation by the unperturbed prefix product, comparing the two prefixes through the deletion. The unperturbed resolvent commutes with this prefix product. After conjugation the resolvent perturbation in the denominator costs at most $2hR_0$, so the perturbed inverse has norm at most $2N^4/U$.

The relative change of the factor at $i$ after the same conjugation is bounded by
$$
       N^{12}\left(\frac{|w_i-1|}{U}
                         +\frac{\sum_{k<i}|w_k-1|}{U^2}\right).
$$
This follows by the resolvent identity and multiplying at most $2N$ near-identity factors. Summing over $i$ costs $o(1)$ since $D/U\le N^2$. The ordered product divided on the right by the original product has norm at most two. The mixed deletion difference keeps only positive Taylor powers on all of $H$. Its norm on the local discs is therefore at most $2|v_\nu(t)|(R_0-1)^{-h}$ by Cauchy's bound.

Apply (4) to the alternating sum of the $\Delta(t)V_{A\setminus L}(t)$ divided by $\Delta(c)v_\nu(c)$. On the circles the norm is at most $2^h\exp(N^{10})$, using the restricted types for each subset, so the global error is $o(R_0^{-h})$ even at $h=2L_0$, since $\log U\le\log a=N^{o(1)}$. This gives (2) for separated centers by $h\le 2N^{500}$.

For arbitrary centers use the product of the unions of discs in [Content Section 3](../mixed-deletions/Content.md#3-returning-from-the-transform) with radii $jN^{-2000}|c_i|/(d+1)$ for the $j$-th variable. The separation above holds on the product of boundaries by comparing the minimum relative distances to the original centers. The modulus and content margins persist throughout. Apply the maximum principle to matrix entries between unit vectors after division by $v_\nu(c)$, subtracting the identity when $h=0$. Finally continue in $z$ from the circle to its disk. This proves Lemma 2. $\square$

## 4. Disjoint supports and the mixed site series

Use the two colors on a common label set $A$, of size $D$, holding their colors fixed. Write $R(z),J(z)$ for the two lists with scaled reciprocal centers. Put
$$
       W_I=\mathcal L_I(R(z)),\qquad Y_I=\mathcal L_I(J(z)),\qquad
       S_B=\mathcal L_B(e^{p_1(P)+p_1(Q)+G}).
$$
Thus $A_H=\sum_{I\supseteq H} W_I$ now includes both colors. Put $B_H=\sum_{I\supseteq H}Y_I$. For the site operators put
$$
       K_H=\sum_{D'\subseteq H}(-1)^{|H|-|D'|}S_{A\setminus D'}S_A^{-1}.
$$
The insertion argument of [Small, Lemma 1](../power-interval/Small.md#2-the-two-alphabet-estimate) applies unchanged to these site operators. At $T=N^{250000}$ the norm of the one-label ratio minus one with multipliers of modulus at most $1+T$ is $O((1+T)^2N^{24}D/a)=o(1)$. At the original multipliers it is $O(N^{24}D/a)$. This proves the site log assertions by following one-box branches, and by multiaffine interpolation of deletions it gives
$$
      \|K_H\|\le(2/T)^{|H|},\qquad
      \|S_{A\setminus I}S_A^{-1}\|\le(1+O(N^{24}D/a))^{|I|}.
                                                                            \tag{5}
$$
In particular the site scalar is nonzero.

On the full product representation the operator
$$
       F(z)=\frac1{V(z)}
            \sum_{I\cap I'=\varnothing} W_I Y_{I'} S_{A\setminus(I\cup I')}S_A^{-1}
                                                                            \tag{6}
$$
is scalar. By the product rule this is the ratio of the left side of (1) to its two main factors, at the scaled centers. We prove $F(1)=1+O(N^{-90000})$.

**A bound on the disk.** Take normalized trace in (6). On the restriction to the disjoint subsets $I,I'$ the operators $W_I,Y_{I'}$ are simultaneously scalar on each pair of types. Their absolute eigenvalues are dominated by the eigenvalues for the Schur-positive majorants of Section 2, by the class-average formula. Bound the remaining operator in norm by (5), absorbing its cost by multiplying all absolute reciprocal centers by $1+O(N^{24}D/a)$. Summing the normalized traces of the majorants over disjoint supports gives exactly their normalized coefficient, by the product rule with the linear exponential on the complement. It follows from Section 2 that
$$
                      |F(z)|\le\exp(N^{10}) \qquad (|z|\le1+N^{-6}).           \tag{7}
$$
This bound is on the full scalar before any inclusion and exclusion.

**An expansion for low degrees.** Boolean inversion writes the numerator in (6) as
$$
       \sum_{H\subseteq A}\ \sum_{H_1\sqcup H_2=H}\
            \sum_{E\subseteq A}(-1)^{|E|}
                          A_{H_1\cup E} B_{H_2\cup E} K_H .                  \tag{8}
$$
Indeed the sum in $E$ removes all overlaps of the two supports. With disjoint supports the split of each $H$ inside their union is unique. The sum of $K_H$ over its subsets gives the last two factors in (6). All products in (8) stay in the indicated order even before the overlaps cancel.

Omit $|H|>L_0$ and $|E|>L_0$ in (8), replace $A,B$ there by the approximants of Lemma 2, and divide by $V(z)$. Call the resulting analytic matrix $F_*(z)$. Its Taylor coefficients through $L_0$ agree with $F(z)$ because the minimal degree of each exact product is at least $|H|$ and at least $2|E|$. In particular we need Lemma 2 only up to $2L_0$ labels.

The term with $H=E=\varnothing$ is the identity up to $O(N^{-200000})$ on the full disk. Write $h=|H|$, $j=|E\setminus H|$. The total number of required labels in the two approximants, counting repetitions, is $h+2j+|E\cap H|$. With $Q_0=N^{14000}/U<1$, the relative bound for their product after division by $V(z)$ is at most $4Q_0^{h+2j}$. There are at most $4^h$ choices for the split of $H$ and $E\cap H$. By (5) the remaining terms cost at most
$$
    4\!\!\sum_{\substack{h,j\ge0\\h+j>0}}
        \frac{(8D Q_0/T)^h}{h!}\frac{(D Q_0^2)^j}{j!}
                                  =o(N^{-10^5}).
$$
Here $D Q_0/T\le N^{14002-250000}$ and $D Q_0^2\le N^{28002}/U$. This proves the desired small bound on $F_*(z)-1$. By (7) and Cauchy's inequality, at $z=1$ the difference from the exact scalar costs at most
$$
             4N^6\exp(N^{10})(1+N^{-6})^{-L_0}=o(N^{-10^5}).
$$
This proves (1). On removing $j$ boxes in total the modulus of the ratio of normalized coefficients is at most $2\cdot2^j$ eventually by the uniform result on subshapes and the corner estimates. Thus the perturbation by $Z$ costs at most $2\|Z-1\|_{2D}$ relatively by the skew extraction estimate. The case $D=0$ is immediate. This completes the proof. $\square$
