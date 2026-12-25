# Row lengths, column heights and missing boxes at the stationary point

Use the [finite site log](../middle-columns/Marks.md#1-exact-identity) and the [inverse moments](../cycle-roots/Marks.md#3-normalization-and-centers). This note gives a conditional test for the [corrected content bound](Response.md#1-statement) on its central domain. No assertion about the full integral follows from the test alone.

## 1. Three identities at a finite cap

Let $\mathcal L$ denote the site log including the unmarked terms, with all power sums still formal, omitting all crossings and the contraction. In the notation of the [real product](../cycle-roots/Proof.md#4-the-real-minimum), it is
$$
 \mathcal L=\sum_{I,k\ge1}^{\dagger}\sum_{r,s\ge0}
   \frac{\epsilon_I^{k-1}}{k}z_I^k H_{F-|I|+s-r}^{(k)}
                     h_r[q_+^{(k)}]h_s[q_-^{(k)}] ,
$$
where the dagger sums over **all** subsets $I$, including the empty set, and all positive $k$. Here
$$
   \sum_{r\ge0}h_r[q_i^{(k)}]u^r
            =\exp\left(\sum_{h\ge1}q_{i,kh}u^h/h\right).
$$
Set $D_x=x\partial_x$ for a letter, holding all others fixed. For every scalar $x_j$ other than the constant letter, and every bit $y_j$,
$$
\begin{aligned}
 D_{x_j}\mathcal L&=\sum_{k\ge1} k x_j^k\partial_{q_{+,k}}\mathcal L,\\
 D_{y_j}\mathcal L&=\sum_{k\ge1}(-1)^{k-1} k y_j^k\partial_{q_{+,k}}\mathcal L,\\
 (D_z-D_{y_j})\mathcal L&=\sum_{k\ge1}(-1)^{k-1} k y_j^{-k}
                                               \partial_{q_{-,k}}\mathcal L.  \tag{1}
\end{aligned}
$$
In particular the third identity has the **same** sign as the second, with the other color and the reciprocal letter.

For the scalar identity add the scalar through the substitution $q_{+,k}\mapsto q_{+,k}+x_j^k$ in the log without that scalar. The generating series adds $(1-x_j^k u)^{-1}$ at each outer $k$, including the appropriate drop in the cap. For the bit the analogous substitution adds $(-1)^{k-1}y_j^k$, so the series gains $1+(-1)^{k-1}y_j^k u$. It encodes the parity change and the loss of one position. To treat a missing bit include it by default, changing $z$ to $z y_j$, switching the base parity and reducing $F$ by one. The substitution in the **negative** powers now adds $(-1)^{k-1}y_j^{-k}$ and the extra letter restores one cap position. Differentiation in $1/y_j$ holding $z y_j$ fixed gives the last line. This proves (1) coefficientwise in the count variable. In the neighborhood used below with a small hit variable, all terms involving a hit converge absolutely, since the largest unmarked weight after one hit is $o(1)$. Terms independent of hits have zero derivative in (1) and need not be expanded at a large exterior weight.

## 2. Matching the linear and quadratic terms

Use the designations of the [two-color construction](../cycle-roots/Marks.md#1-exact-extraction). Scale formal powers by $\omega_i^k$ where $\omega_i=1/L_i$ on small colors and $\omega_i=p_i/(D_i u_i)$ on large colors, $p_i$ being the numerical singleton and $u_i$ the normalized gamma variable. Let $\widehat{\mathcal L}$ denote the substituted expression, with the numerical singletons in the large colors inserted **instead** of $\omega_i q_{i1}$. Its constant part is $\mathcal L_0=\log P_F+A_F$ and its linear terms are $\sum_{i\ {\rm small}} q_{i1}$. Let
$$
  G=\widehat{\mathcal L}-\mathcal L_0-\sum_{i\ {\rm small}}q_{i1}
                  -\sum_{k\ge1}(\omega_+\omega_-)^k q_{+,k}q_{-,k}/k.
$$
Use $Z,A_i,B_i^*,r_i$ from [Theorem 1](Response.md#1-statement) with **no** crossings in $Z$. Define the exponent before the scalar, count and bit targets by
$$
 \mathcal V=\mathcal L_0+\sum_{i\ {\rm small}}D_i\log L_i
       +\sum_{i\ {\rm large}}\left(D_i(\log u_i-u_i+1)-D_i\log p_i\right)
       +\log Z .                                                            \tag{2}
$$
Other factors independent of these variables are immaterial.

Suppose the large $p_i,u_i$ satisfy stationarity in (2). Then, with the scaling held fixed on the right,
$$
               \omega_i\langle\widehat{\partial_{q_{i1}}\mathcal L}\rangle
                                =1\qquad (i\ {\rm large}).                    \tag{3}
$$
Indeed write $U_i$ temporarily for the log derivative in the formal scale $\omega_i$, holding $p_i$ fixed. Stationarity in $u_i$ gives $U_i=D_i(1-u_i)$. Stationarity in $p_i$ gives $p_i\langle\widehat{\partial_{q_{i1}}\mathcal L}\rangle+U_i=D_i$, proving (3). For a small color the log derivative in its scale in the **whole** extracted site and contraction scalar is $D_i$ by homogeneity. Thus when varying a scalar or bit the small-scale derivatives cancel exactly against $\sum D_i\log L_i$. Equivalently, keep the small scales fixed during the differentiation and retain the formal linear terms. Consequently any of the three derivatives of (2) in (1) is $\langle\widehat{D\mathcal L}\rangle$. For this last identity the large scales are fixed by holding $p_i,u_i$ fixed.

Use real parameters near the original product minimum with the [site bounds](../cycle-roots/Marks.md#4-site-estimates-and-the-tails-of-the-integrals) and the [moment bounds](../strip-moments/Proof.md#3-moments-without-a-factor-for-every-coordinate). More precisely assume the degree-$l$ sums for the scaled site at $l\ge2$ obey $a^{1-l+150dl}$, $|\omega_i|\le a^{-1+d}e^{-W}$ and the sizes in Theorem 1 hold. These bounds follow there at the actual cap when the $u_i$ are $1+o(1)$ and the real log coordinates are within $O(a^{-d})$ of the original minimum. In the bounds for $G$ allow room for the higher contraction terms, which is available from the fixed log powers in the site bounds. For one of the three derivatives use the following data.
$$
\begin{array}{c|c|c|c|c}
 D & \text{moment }m & i & t & \varepsilon\\ \hline
 D_{x_j}& M'_j & + & x_j & 1\\
 D_{y_j}& h_j & + & y_j & -1\\
 D_z-D_{y_j}& n-h_j & - & 1/y_j & -1
\end{array}
$$
Suppose $D\mathcal V=m$ and put $C=t/\omega_i>0$. For $0<C\le 2H$,
$$
     m=A_i C+\varepsilon B_i^* C^2+O(Ha^{-18\sigma/10}),
       \qquad C=\varepsilon r_i(\varepsilon m)+O(Ha^{-17\sigma/10}).          \tag{4}
$$
For a row, $M_j'$ includes its staircase, as in [the real product](../cycle-roots/Proof.md#4-the-real-minimum).

To prove this apply (1) before substitution. The linear coefficient after the expectation is (3) on a large color. On a small color it is the expected derivative of the entire scaled site log. In either case it equals $A_i$ up to $O(a^{-1+500d})$ from the derivative of the contraction by (7), (12) of [the character calculation](Response.md). The quadratic coefficient uses the derivative of $q_{i2}$, giving $\varepsilon B_i^*$ up to $O(a^{-2+500d})$ by the same estimates on the contraction. For terms with $k\ge3$ use the argument of [Section 4 there](Response.md#4-the-signed-estimate-for-short-cycles) for a struck cycle of length $k$. After removing the $k-1$ powers of $H_0$ for that cycle in (13), multiply by $C^k$. The replacement of $H_0$ by $2H$ still yields a geometric sum with two extra positions, costing $O(Ha^{-19\sigma/10})$. For degrees above $J_0$ the moving-position bound applies to the unstruck cycles as in that proof. Each struck position beyond the first gains $2H/a$ in the coefficient estimate here, so even the infinite tail in the differentiated length is negligible. These bounds prove the first assertion with room. Substituting $C=m/A_i+O(Ha^{-\sigma+501d})$ into the second-degree term and expanding (1) of the character calculation gives the second assertion, since $2\sigma-1002d>17\sigma/10$.

## 3. Consequence and scope

Use any common real level $U_i\in[.9H,1.1H]$ for the **corrected** sizes in a color. If the residual width and height obey (2) of [Theorem 1](Response.md#1-statement) and each relevant retained moment with $C\le2H$ obeys
$$
                  |r_i(\varepsilon m)|\ge(1+5\tau)U_i ,
$$
then the corresponding center exceeds $(1+4\tau)U_i$ by (4). Larger centers need no test. A row and a column of the same uncorrected size can require different decisions. The negative sign only needs the missing-bit test when its other centers are large. This is a conditional criterion at an actual stationary point of (2). Constructing cuts without knowing that point, and controlling the integrated contribution at large crossing degrees, are separate steps.
