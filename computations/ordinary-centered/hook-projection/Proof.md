# A hook projection for consecutive symmetric powers

Research draft of 26 December 2026, developed with OpenAI Codex. Independent review and formal verification are pending, including for the earlier project inputs. All representations are over the complex numbers. This suffices for the characteristic-zero multiplicities.

## 1. The ordinary comparison

Let $a\ge2$, $b=a+1$ and $\lambda\vdash ab$. Put
$$
               S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$

**Theorem 1.** For every such $a$,
$$
              \boxed{\qquad \lambda_{a-1}\ge a\quad\Longrightarrow\quad S\le T .\qquad}
$$
This allows the last row to disappear. In particular one can start with $a-1$ rows of length $a$, add the remaining $2a$ boxes in any way giving a partition, and obtain the ordinary inequality. There is no parity condition or lower threshold on the width.

The [preceding proof](../three-groups/Proof.md) gives this conclusion at odd $b$ and at even $b\ge1318$. Here we replace the latter estimate by a projection for a hook and prove that its entire possible kernel disappears on symmetric sites. We also give [small character and projection checks](Endpoints.md) that are part of the proof. The statement concerns ordinary multiplicities. The unrestricted conjecture remains open in this work.

## 2. A projection for the deficit hook

Take $b\ge18$ even, $1\le t\le3$, and $U$ a space of dimension $N\ge b/2-1$. Write $A,Y,Z_1,\ldots,Z_t$ for arguments in $U^*$. Use the highest-weight polynomial model, taking the arguments in the indicated order. In particular a vector in $\mathbb S_{(m,1^t)}U$ is a highest polynomial $f(Y,Z)$ with degree $m$ in $Y$ and degree one in each $Z_j$. It is a linear combination of products of one determinant on $Y,Z$ and $m-1$ linear forms on $Y$.

Choose general $\ell_1,\ldots,\ell_b\in U$, let $D=\prod_i\ell_i$, and define
$$
 \begin{aligned}
 P_{D,m}:\mathbb S_{(m,1^t)}U&\longrightarrow\mathbb S_{(b,m,1^t)}U,\\
 f&\longmapsto\operatorname{pr}_{(b,m,1^t)}\bigl(D(A)f(Y,Z)\bigr).
 \end{aligned}                                                     \tag{1}
$$
The projection is to the row type of the displayed weight, which at that weight means projection to the highest space. Use the Fischer inner product with monomials orthogonal and squared norms the products of exponent factorials. This projection commutes with simultaneous linear substitutions in the column letters, by matrix Cauchy.

**Theorem 2.** With these hypotheses $P_{D,b-1}$ is injective and
$$
 \ker P_{D,b}
   =\bigoplus_{i=1}^b
       \ell_i(Y)^{b-1}\,
       \bigl(\ell_i\wedge\textstyle\bigwedge^t U\bigr)(Y,Z_1,\ldots,Z_t).
                                                                    \tag{2}
$$
In particular its dimension is $b\binom{N-1}{t}$.

The factors on the right of (2) are forced. With $\ell_i$ as a coordinate letter, each corresponding product with $D(A)$ has at least $b+1$ copies of that letter, impossible in a type of width $b$. The work is to exclude any other kernel. The [binary tests](Words.md) and [first variation](Projection.md) prove Theorem 2. The second projection there only needs the exterior factor in (2) to have positive degree.

## 3. Adding a site before projection

It remains to use this calculation on actual multiplicities. We can take $\ell(\lambda)\le a$ by Pieri and $\delta=\lambda_a\le1$ by [the four-slot comparison](../four-slot-transfer/Four.md#1-statements), padding with zeros. At odd $b$ use the [odd-width proof](../three-groups/Odd.md). At even $b$ let
$$
       t=\#\{i<a:\lambda_i=a\},\qquad
       \alpha=(\lambda_i-b)_{+},\qquad r=\ell(\alpha),
$$
omitting zeros. Use [one deficit](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row) when $t=0$. The [four-row criterion](../three-groups/Proof.md#3-recovering-the-kernel-character) and its [small extensions](Endpoints.md) leave only $b\ge18$, $1\le t\le3$. At width $b$ the deficits are
$$
                \beta=(b-\delta,1^t),\qquad |\alpha|=|\beta|=b+t-\delta .
$$
Let $\lambda^+$ be obtained by inserting one row of length $b$ and sorting. We will prove the stronger statement
$$
           S\le C=[s_{\lambda^+}]h_b[h_b]\le T                         \tag{3}
$$
in this remaining range. In fact (3) gives [109 families with a strictly positive margin](Gain.md).

Use the [mixed quotient](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices), dualizing the site representation. Write $X$ for the $r$-row excess array, and $B$ for the positive array, both with one column per site. Require site permutations to act trivially since $b$ is even. Use the quotient by $BX^{\mathsf T}=0$, and take highest vectors of type $\alpha$ in $X$.

* The source has $a$ sites, $B=(Y,Z)$ with $t+1$ rows of highest type $\beta$, and equal degrees in $B_i,X_i$ at each site.
* The target has $b$ sites, $B=(A,Y,Z)$ with $t+2$ rows of highest type $(b,\beta)$, and degree in $B_i$ one higher than in $X_i$ at each site.

The lengths fit by the shape of $\lambda$. First enlarge the source to $b$ sites with the same degrees and labels. Its dimension cannot decrease. In the [harmonic realization](../harmonic-products/Algebra.md#2-a-product-inequality), multiply in the symmetric algebra on balanced one-site monomials by the generator corresponding to the constant monomial. This adds one site. The adjoints of the relations act as derivations killing that generator, and multiplication is injective in the polynomial ring.

At width $b$ the enlarged source has dimension $C$ since the extra row has neither excess nor deficit. If $C=0$, (3) follows at once. Otherwise $r\le\lfloor(b+t-\delta)/2\rfloor\le b/2+1$. Indeed [the source restriction](../repeated-parts/Window.md#2-the-range-requiring-a-proof), formula (6), works with either number of balanced symmetric sites. It bounds the multiplicity by the contributions from profiles of $|\alpha|$ with all entries at least two. Each occupied column contributes a single symmetric power on the excess side. By Pieri at least $r$ are needed.

Map the enlarged source to the target by multiplying by $\prod_i A_i$ and applying the row projection in (1) with $m=b-\delta$. The old relations are among the new ones, the new ideal is row stable, and projection respects the prescribed site degrees and site permutations. Thus this is a well-defined map on the enlarged quotient.

## 4. Why no kernel survives

Let $f$ be in the kernel. Fix a general numerical $X$ and put $L=\ker X\subset\mathbb C^b$, $U=L^*$. Thus $N=b-r\ge b/2-1$. The arguments $A,Y,Z_j$ independently range over $L$. The restrictions $\ell_i$ of the coordinate forms are general up to a basis change, since every quotient of the coordinate space onto $U$ is obtained by choosing its kernel as the row span of $X$. The specialized map is (1). General fibers detect the source quotient. Indeed the full-rank part is a vector bundle over the full-rank $X$, and with $Y,Z$ fixed any $X$ satisfying the equations is a limit of full-rank ones since $b-t-1\ge r$. The quotient is reduced by the cited mixed calculation.

When $\delta=1$, Theorem 2 gives $f=0$. Let $\delta=0$. On general fibers there is a unique expression
$$
          f_X(Y,Z)=\sum_i\ell_i(Y)^{b-1} B_i(Y,Z),\qquad
                    B_i\in\ell_i\wedge\bigwedge^t U .                 \tag{4}
$$
The coefficients $B_i$ vary regularly wherever $X$ retains rank $r$ after deletion of any three columns. Indeed any three corresponding forms are independent there. By the [separation calculation](Projection.md#1-separating-linear-coefficients) the sum in (4) is direct throughout this open set. In local frames a nonzero maximal minor recovers the coefficients. The identities hold by density on every such chart.

For each $i$ define the alternating $t$-form
$$
  \eta_i(X;Z)= B_i(y,Z_1,\ldots,Z_t),\qquad
  y\in L,\quad y_i=1,\qquad Z_j\in L,\quad (Z_j)_i=0 .
$$
This is independent of $y$ since $B_i$ has the factor $\ell_i$. It determines $B_i$ and is regular on the stated open set, by local choice of $y$.

**Extension to a polynomial.** Work on the incidence variety
$$
        Z_{\cdot i}=0,\qquad X_{\widehat i} Z_{\widehat i}^{\mathsf T}=0,
                                                                    \tag{5}
$$
where hats delete column $i$. The $i$th column of $X$ is free. We give details since merely solving for the coefficients on general $X$ would leave possible denominators.

On $\operatorname{rank}X_{\widehat i}=r$ this is a vector bundle with $t(b-1-r)$ free $Z$ coordinates. The stratum of rank $r-s$ has codimension $s(b-1-r+s)$ in $X$, and gains $ts$ free coordinates, so its codimension in (5) is $s(N-1+s-t)\ge N-t\ge5$ for $s\ge1$. The full-rank part is dense by varying $X_{\widehat i}$ with $Z$ fixed. The $rt$ equations in the remaining variables form a reduced complete intersection, as in [the mixed calculation](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices) with $b-1$ sites. The variety is therefore irreducible, Cohen–Macaulay and smooth in codimension one, hence normal by Serre's criterion. On the full-rank part the complement of the three-deletion condition has codimension at least $b-3-r+1=N-2$, by the rank formula and the vector bundle. Thus the exceptional set in (5) has codimension at least two. Regular functions extend across it by normality, so $\eta_i$ is represented by a polynomial on (5).

**The site symmetry.** Scale column $j$ of $X$ by $s_j$ and the corresponding entries of $Y,Z$ by $s_j^{-1}$. The left side of (4) is invariant. By uniqueness each $B_i$ on transformed arguments scales by $s_i^{b-1}$. Normalizing the first argument to have $i$th entry one gives a further factor $s_i$ for $\eta_i$. Hence the $X$ degree minus the $Z$ degree at each column is zero except at $i$, where it is $b$. Also $\eta_i$ is invariant under permutations fixing $i$, by the uniqueness in (4).

Take a polynomial representative with exactly these weights, alternating and multilinear in the $t$ rows of $Z$, and invariant on the other sites. This is possible by taking weight components and averaging, since (5) respects all these symmetries. It is a linear combination of averages of terms
$$
    p(X_i)\,\det(Z_{\cdot j_1},\ldots,Z_{\cdot j_t})
                   \prod_{\nu=1}^t (X_{j_\nu})_{k_\nu},
                        \qquad \deg p=b ,
$$
with distinct $j_\nu\ne i$. Indeed a repeated $Z$ column vanishes on alternation and each used column requires exactly one matching $X$ entry. Up to a nonzero constant the site average is $p(X_i)$ times the determinant with columns
$$
                 \sum_{j\ne i} Z_{\cdot j}(X_j)_{k_\nu},
                        \qquad 1\le\nu\le t .
$$
One can sum independently over the indices because repetitions vanish. Every column here is zero by (5), and $t\ge1$. Thus $\eta_i=0$ for every $i$.

Consequently (4) vanishes on general fibers. This proves injectivity on the enlarged symmetric source and finishes Theorem 1. $\square$

For $t=0$ the determinant in the last argument would be empty. The loss there is a symmetric power, accounted for by [the separate one-deficit calculation](../one-deficit/Comparison.md#6-returning-to-centered-polynomials).
