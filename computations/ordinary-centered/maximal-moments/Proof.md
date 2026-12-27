# Orders up to half the width in the adjacent determinant lift

Research draft of 27 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent review and formal verification are pending.

## 1. Results

Let $a\ge7$ be odd, $b=a+1$, $d=a-1$, $m=a-2$. Take $\lambda\vdash a(a+1)$ of length $a$ with
$$
             \lambda_a=1,\qquad \lambda_{a-1}\ge a+1 .
$$
Drop the zero at the end of $\mu=\lambda-(1^a)$. Thus $\mu=(a^d)+\sigma$ with $\sigma\vdash a$. We study the [two-operator lift](../leading-collision/Proof.md#1-a-descent-at-every-odd-order-above-one) $\mathcal L$ on $X=\bigwedge^a\operatorname{Sym}^a V$, $\dim V=d$. Write $[\mu]$ for a highest weight space. The dimensions of the domain and codomain at this weight are the ordinary source and target multiplicities $S,T$ at $\lambda$.

Regard $F\in X$ as an alternating polynomial on $a$ covectors. Write $X_{\ge r}$ for vanishing to order at least $r$ at a pair of equal arguments, including zero. Put $R$ equal to the largest odd integer at most $(a-1)/2$.

**Theorem 1.** If $\lambda_1\ge2a-1$, then
$$
                   \boxed{\ \ker\mathcal L[\mu]\subseteq X_{\ge R+2}[\mu].\ }       \tag{1}
$$
More generally let $3\le r\le R$ be odd and put
$$
                     u=\mu_1-2a+r,\qquad v=\mu_2-a .
$$
If $u<0$ or $\max(u,v)\ge r-2$, then
$$
       \ker\mathcal L[\mu]\cap X_{\ge r}[\mu]\subseteq X_{\ge r+2}[\mu].             \tag{2}
$$
In particular (1) gives $T\ge\operatorname{rank}\mathcal L[\mu]\ge S-\dim X_{\ge R+2}[\mu]$.

**Theorem 2.** Let $r\ge3$ be odd, $a\ge 2r+3$, and take
$$
           \mu=(a^d)+(a-r,\rho),\qquad \rho\vdash r .
$$
The dimension of $(X_{\ge r}/X_{\ge r+2})[\mu]$ equals
$$
       N_\rho=[s_\rho]\sum_{\eta\vdash r}\ \prod_{i\ge1} h_{m_i(\eta)}[h_i],       \tag{3}
$$
where $m_i(\eta)$ is the multiplicity of $i$ in $\eta$ and the brackets on the right denote plethysm. If $\rho_1\ge r-2$, then $X[\mu]=X_{\ge r}[\mu]$ and the rank of $\mathcal L[\mu]$ is at least $N_\rho$. In particular
$$
          \boxed{\quad \mu=(2a-r,a+r,a^{a-3})
                    \quad\Longrightarrow\quad \operatorname{rank}\mathcal L[\mu]\ge p(r).\quad}    \tag{4}
$$
Here $p(r)$ is the number of partitions of $r$. We also give a transfer criterion for individual summands of (3) with no restriction on $\rho$.

At $\mu=(2a,a^{a-2})$, Section 7 counts the orders in (1) exactly. For instance at $a=25$ we obtain rank at least $110$ on a multiplicity space of dimension $383$.

The [quadratic estimate](../quadratic-order/Proof.md) controls more general shapes through orders on the scale of $\sqrt a$. Here we separate the terms having the largest number of higher moments, and sum their coefficients exactly. This gives orders on the scale of $a$ in (1) and (4). The [ordinary multiplicity inequality](../one-deficit/Comparison.md) was already obtained for the shapes of this note. The new bounds concern a specified lift. Injectivity on the remaining orders and the unrestricted conjecture stay open in this work.

## 2. A transverse polynomial

For the map, use $V_j=\operatorname{Sym}^j V$, a receiver $y$, old slots $v_i$, swaps $s$ and $E_{xy}=x\cdot\partial_y$. Then
$$
 D=\prod_i E_{y v_i},\qquad B=D+\sum_i s_{y v_i}\prod_{l\ne i}E_{y v_l},
 \qquad \mathcal L=\pi(D+\mathrm i B),\quad \mathrm i^2=-1.
$$
Here $\pi$ quotients $V_a\otimes\bigwedge^a V_d$ by the pairings $\langle y,T(y,v_1,\ldots,v_a)\rangle$ with $T\in V\otimes\bigwedge^{a+1}V_d$. We use the [kernel equations](../alternating-recovery/Recovery.md#3-two-maps-with-a-common-obstruction) and their [leading coefficient consequence](../leading-collision/Proof.md#3-retaining-the-choice-of-tangent-direction).

Suppose $F$ is highest of type $\mu$ and exact order $r$. Thus $r$ is odd and
$$
 F(x+\epsilon z/2,x-\epsilon z/2,Y)
              =\epsilon^r f(x,z;Y)+O(\epsilon^{r+2}),\qquad Y=(y_1,\ldots,y_m).
$$
The coefficient has degrees $2a-r,r,a,\ldots,a$. It is highest and determined by $f(e_1,z;Y)$, where $e_1$ is the first coordinate covector. Indeed the row additions from the first row to later rows preserve $f$ and can reduce a general $x$ to $x_1e_1$. In particular $u\ge0$. Also $f(x,z+c x;Y)=f(x,z;Y)$. To see this, use $F(x+\epsilon z,x,Y)$ for the same leading term by translating the midpoint. Replacing $z$ by $z+cx$ now just rescales the first slot by $1+c\epsilon$ and changes the small parameter to $\epsilon/(1+c\epsilon)$. Thus the first coordinate of $z$ drops out at $x=e_1$.

Write $C$ for the square matrix of the transverse coordinates of $Y$ and $z'$ for the transverse part of $z$. On $\det C\ne0$ put $t=C^{-1}z'$. Write $X_j$ for the first coordinate of $y_j$ followed by its first $k$ transverse coordinates, where $k$ is the number of nonzero parts in $\tau=(\mu_2-a,\ldots,\mu_d-a)$. We use $X_j$ only for these columns, distinct from the representation $X$. There is a unique symmetric polynomial $H$ of degree $r$ on $m$ vector arguments such that
$$
        f(e_1,z;Y)=\det(C)^a\, H\big((t_j X_j)_{1\le j\le m}\big).                  \tag{5}
$$
Its coordinate degrees are $(u,\tau)$ and it is highest in the transverse coordinates.

In fact substitute $z'=Ct$, keeping $t$ independent. Coefficients in $t$ and the first coordinates of $Y$ are highest for the transverse group of weight $(a^m)+\tau$ on the square matrix $C$. Matrix Cauchy, or the description by initial minors, gives divisibility by $\det(C)^a$ and the indicated weight after division. Rescaling each $y_j$ and inversely rescaling $t_j$ gives degree zero after division, proving the form in (5). Permuting columns gives symmetry since both $f$ and the determinant power alternate. The indicated coordinates vary freely on a dense set and one can set all $t_j=1$, proving uniqueness. This uses $k\le r\le m$ in the range of interest.

This reduction keeps the first coordinates of the old slots. They carry the $u$ extra letters at the first row. Taking $x=e_1$ before passing to a frame allows us to work throughout with just the polynomial $H$ in (5).

## 3. The equation on moments

Use $d$ columns indexed from $0$ to $m$ and the same projection $y_i\mapsto X_i$. Take the transverse rows to have rank $m$ and all rows to sum to zero across the columns. Put $h_i=\xi+w_i$. For each $i$, with scalar variables $q_l$ for $l\ne i$, put
$$
  T_i=1-\sum_{l\ne i}q_l,\qquad M_i=w_i-\sum_{l\ne i}q_l w_l .
$$
Define $K_i$ by taking the coefficient of $\prod_{l\ne i}q_l$ in
$$
        T_i^{a-r}\ H\big(((X_j+q_j X_i)(w_jT_i-M_i))_{j\ne i}\big)                  \tag{6}
$$
and dividing by $(-1)^m a!/2$. If $\mathcal L F=0$ and $r\ge3$, then
$$
   \sum_i\big(\partial_{w_i}-\alpha(\xi+w_i)\partial_{w_i}^2\big)K_i=0,\qquad
                       \alpha=\frac{a-r+2}{2(a-r+1)}.                               \tag{7}
$$
Indeed apply the [necessary equation for the initial coefficient](../fixed-order/Proof.md#2-the-polynomial-to-be-tested) at $x=e_1$ and $z=\sum_i h_i y_i$. Deleting column $i$ gives transverse determinant $(-1)^i\Delta$ with common $\Delta$. Adding $q_j y_i$ to the retained columns multiplies this determinant by $T_i$. The coordinates of $z'$ in that perturbed basis are $w_j-M_i/T_i$. Thus (5) gives (6) after removing the common determinant factor. The sign in the equation cancels against $(-1)^{ia}$, and the shift $\xi$ remains only in the prefactor of (7). Although the full list is dependent, the equation is a polynomial identity on all frames. The $X_i$ vary subject just to $\sum X_i=0$, since generic prescribed transverse rows can be completed to a basis of the rows with zero sum.

A moment $[X^\beta w^l]$ denotes the sum of this monomial over the sites. First write $H$ on the $m$ inputs in power sums. In (6) this means starting with moments of degrees $(n,n)$ in the vector and scalar coordinates. The vector of first moments is $Z=[Xw]$. Its substitution before extraction is exactly $T_i Z$ on the full $d$ sites, by expansion and $\sum X_i=0$. We call the moments with $n\ge2$ higher moments. In the output we allow unequal degrees and also pure scalar moments.

We use these products of moments as independent coordinates in the indicated homogeneous pieces. Before any restriction, order orbit sums by the number of occupied sites. Each product of power sums has its own distinct-site term with nonzero coefficient and terms with fewer occupied sites. This gives a basis in total degree at most the number of sites. For the input we need $m\ge r$. For the output the total vector and scalar degree is at most $2r-1\le d$ in (7). Restricting to $\sum X_i=0$ deletes just the moments $[X]$ in each coordinate. Indeed the ideal is generated by those linear functions, and averaging the coefficients of a homogeneous ideal expression over site permutations proves the assertion in the invariant ring.

Group the input by its number $J$ of higher moments, their degrees $d_1,\ldots,d_J\ge2$, and the number $z_0$ of first moments. Thus
$$
                    z_0+\sum_{j=1}^J d_j=r .
$$
Equivalently each such part is a polynomial $P(Z,Y_1,\ldots,Y_J)$ of those respective degrees, symmetric among the $Y_j$ of equal degree. Replace $Y_j^\beta$ by $[X^\beta w^{d_j}]$. Symmetrizing in repeated degrees gives the unique representative. Here $Y_j$ is a formal vector for a moment, separate from the original columns. Define the transfer
$$
           \mathcal D P=(W\cdot\partial_Z)^{\mathbf1_{z_0>0}}
                         \prod_{j=1}^J(W\cdot\partial_{Y_j})P                       \tag{8}
$$
into a new vector $W$.

**Lemma 3.** For $r\ge3$ odd and $a\ge2r+1$, equation (7) is injective on any direct sum of subspaces of these parts on which (8) is separately injective.

The next two sections prove this lemma. We first explain how the sum over extra scalar letters can be done exactly.

## 4. Keeping the vector factors separate

Use $J$ maximal in a nonzero input. Count a moment if its vector degree is positive and its pair of degrees differs from $(1,1)$. We will read coefficients of products with exactly $J+1$ counted moments and no pure scalar moments. Each higher input moment contributes at most one such factor apart from a possible contribution to the common receiver. Undifferentiated first moments remain free factors. Thus in the selected coefficients all $J$ higher labels and the receiver must survive separately, none becoming a first moment. Inputs with fewer higher moments give zero there.

For each higher label one vector letter can move to the receiver via $q_j X_i$ in (6). A second move from that label would repeat $q_j$. Call the labels making a move the moving labels, of number $s$. On the vector variables the moves act by the corresponding derivatives $W\cdot\partial_{Y_j}$. Let $j=1,2$ denote derivative order in (7), and let $k$ derivatives hit first moments. They act by $(W\cdot\partial_Z)^k$. Write
$$
                g=j-k,\qquad L=s+k,\qquad h=2+s-g .
$$
The receiver has vector degree $L>0$. We work with the constant coefficient in $\xi$, so the prefactor adds $j-1$ scalar letters there and a multiplier $c_1=1$, $c_2=-\alpha$.

Count $a$ factors of $T_i$ if every higher scalar is taken from $w_lT_i$. Call each departure from that choice a loss. Write $e_l$ for the losses at higher label $l$, $e=\sum e_l$. Among these losses $g$ are differentiated, giving sign $(-1)^g$. Others are either direct terms $-w_i$ or terms $q_n w_n$ with an additional label. With $v_0$ additional labels, $q=s+v_0$ distinct variables are prescribed. The normalized squarefree coefficient is
$$
                   \frac{2(-1)^q}{(a)_e(2+q-e)!} ,                                 \tag{9}
$$
where $(a)_e$ is falling and a negative factorial in the denominator gives zero. This follows by expanding $T_i^{a-e}$ for the remaining $m-q$ variables.

The receiver, moving labels and additional labels must be distinct in this extraction. Expand that restriction by summing signed permutations and identifying labels within each cycle. Indeed for any fixed assignment the signed sum over its stabilizer is the distinctness indicator. Each nonmoving higher label is only excluded from the receiver, so in the selected coefficients it remains free. Since no pure scalar factors are allowed, each additional label must join the receiver or a moving label. No two of the vector factors may join. This is an identity in products of moments, so an unforced numerical coincidence of labels in two independent sums imposes no further identification.

Suppose $l$ undifferentiated losses end up at the receiver, apart from the $j-1$ from the prefactor. Fix how many of the other $e-g-l$ losses end at each moving label. For these data the scalar multiplier, including the loss choices but before the vector derivatives, is
$$
 \boxed{\quad
 2c_j\binom jk (-1)^{s+g+l}\,
       \frac{\binom{h-1}{l}}{h!}\,
       \frac{\prod_b\binom{d_b}{e_b}}{\binom ae} .\quad}                              \tag{10}
$$
Use this formula only for feasible counts. Here $h=L+2-j\ge1$.

To check (10), let $c$ of the $l$ losses be direct, so $v_0=e-g-c$. Choose and order the $g$ differentiated losses, choose the $c$ direct ones, then distribute the remaining $v_0$ among their cycles. Ordering the labels in each cycle gives a total factor $v_0!$ for fixed cycle sizes, with sign $(-1)^{v_0}$. Thus the count is $(e)_g\binom{e-g}c v_0!=e!/c!$. Combining signs with (9) and the direct and differentiated losses gives $(-1)^{s+g+c}$. Now
$$
       \sum_{c=0}^{l}\frac{(-1)^c}{c!(h-c)!}
                    =\frac{(-1)^l}{h!}\binom{h-1}{l}.
$$
This proves (10). In particular the receiver scalar degree $l+j-1$ is at most $L$. **Any factor with scalar degree larger than vector degree must be a moving donor.** This last conclusion uses the cancellation in (10).

## 5. Recovering a part of maximal size

Assume first $J\ge1$. For a specified list of degrees write
$$
  A_b=\sum_{\substack{0\le e_i\le d_i\\ e_1\ge b}}
                    \frac{\prod_i\binom{d_i}{e_i}}{\binom a{\sum_i e_i}}.
$$
We use the pair $(n,l)$ for a moment of vector degree $n$ and scalar degree $l$. When reading vector coefficients in a list of such pairs, we use the symmetric representative in slots of the same pair of degrees, as for $P$.

**Parts with $z_0\ge1$.** Read
$$
             (J+1,0),\qquad (d_i-1,d_i)\ (1\le i\le J),
                         \qquad (1,1)^{z_0-1}.                                     \tag{11}
$$
All $J$ factors with excess scalar degree are moving donors. The receiver must be pure, so $j=1$, $s=J$, $k=1$ and $l=0$. This forces the original list and $z_0$. Every loss at a donor must be replaced by an additional label joining that donor in the cycle calculation, with only the counts prescribed. All loss counts are allowed. Thus by (10) the coefficient is
$$
                        \frac{2(-1)^J A_0}{(J+2)!}\mathcal D P .
$$
This is nonzero for nonzero $P$ under the hypothesis of Lemma 3. Consequently all parts of maximal $J$ with $z_0\ge1$ vanish in a solution.

**Parts with $z_0=0$ and $J\ge2$.** Reorder so that $D=d_1\ge3$, possible since $r$ is odd. Read
$$
                (J,0),\qquad (D-1,D-1),\qquad (d_i-1,d_i)\ (2\le i\le J).             \tag{12}
$$
The last $J-1$ factors must be moving donors. When the pure factor is the receiver all $J$ donors move, $j=1$, and the distinguished donor of degree $D$ loses at least one scalar, with all but one of its losses replaced. The other donors have arbitrary losses, fully replaced. Up to a common factor equal to the multiplicity of $D$ among the $d_i$, this gives
$$
                      c\,\mathcal D P,\qquad c=\frac{2(-1)^{J+1}A_1}{(J+1)!}.         \tag{13}
$$

The only other possible receiver is the balanced factor $(D-1,D-1)$. Then $s=D-1$ is either $J$ or $J-1$. The pure factor is a donor of original degree $J+1=D$ in the first case or $J=D$ in the second. Thus in both cases the input list is unchanged and the same multiplicity of choices applies. This donor loses all $D$ scalars. Each of the $J-1$ donors with excess scalar degree has all its losses replaced. For derivative order $j$ the receiver takes $l=s+1-j$ losses. These counts are feasible for every selection of losses on those $J-1$ donors. By (10) the additional scalar is
$$
                         c'=\frac{2(\alpha(s+1)-1)A_D}{(s+1)!}.                     \tag{14}
$$
Indeed the two terms have $l=s,s-1$ respectively and the binomial in (10) is one for each. In particular no other input list can enter (12).

To compare the coefficients we have the exact ratio
$$
                         \frac{A_D}{A_1}=\frac1{\binom{a-r+D}{D-1}}.                \tag{15}
$$
Use $1/\binom ae=(a+1)\int_0^1 x^e(1-x)^{a-e}\,dx$. Summing the other donors gives the common density $(a+1)(1-x)^{a-r}$. The two factors for the first donor are $x^D$ and $1-(1-x)^D$. Integration gives (15). Since $a-r\ge r+1\ge D+1$, the denominator is at least $\binom{2D+1}2>D^2$. For $s=J$ the ratio of factorials in $|c'/c|$ is one, and for $s=J-1$ it is $D+1$. As $0<\alpha<1$ and $D\ge3$, $|\alpha D-1|\le D-1$. In either case $|c'/c|<1$.

For $s=J$, the extra vector expression is $\mathcal D P$ with the two distinguished output variables interchanged. A swap preserves the Fischer norm, so it cannot cancel (13). For $s=J-1$, write
$$
        Q(U,V)=\left(\prod_{i=2}^J U\cdot\partial_{Y_i}\right)P(V,Y_2,\ldots,Y_J),
$$
suppressing other variables. The pure output variable is $U$ and the balanced one is $V$. The sum is
$$
                     c(U\cdot\partial_V)Q(U,V)+c' Q(V,U).
$$
The degrees of $Q$ are $(J-1,J)$. Under the factorial monomial inner product the two opposite transfers are adjoints, and their commutator gives
$$
       \|(U\cdot\partial_V)Q\|^2=\|(V\cdot\partial_U)Q\|^2+\|Q\|^2 .
$$
Again cancellation is impossible for nonzero $\mathcal D P$. This handles all the possibilities in (12), including equal degrees. The common multiplicity in (13) and (14) comes from choosing the distinguished donor. Symmetrizing the other donors of equal degree simply gives the symmetric representative.

**The last two parts.** For $J=1$, $z_0=0$, the sole degree is $r$. Read the coefficient with pairs $(r,0),(0,1)^{r-1}$. It is the input tensor with its vector variable renamed, multiplied by
$$
                  \frac{-2r}{(a)_r}
                        \left(d-1+\frac r2-\alpha(r-1)\right).                       \tag{16}
$$
Here there can be pure scalar factors, so we detail the count using (9). All $r$ scalars are losses. With no move, one derivative and all undifferentiated losses taking additional labels, the receiver contributes $d-r$ after factoring out $-2r/(a)_r$. Indeed the empty receiver counts $d$, and identifying it with the donor or any of the $r-1$ additional labels subtracts one each. Further identifications would change the requested pairs. Leaving one direct scalar on the receiver adds $r-1$. With two derivatives the prefactor supplies the receiver scalar, giving $-\alpha(r-1)$. Finally with a move the receiver and donor must be identified to restore degree $r$. One derivative and $r-1$ additional labels give $r/2$ by the cycle sign and the factorial in (9). This gives (16), nonzero since $d\ge2r$. The part $J=0$ cannot contribute there, as it uses only first moments before differentiation and keeps at least $r-2$ of them.

For $J=0$ alone, the coefficient of $\xi$ in (7) is $-\alpha$ times the second derivative of $P(Z)$ paired with the pure second moment. This forces $P=0$ by homogeneity of degree $r\ge3$. This proves Lemma 3. $\square$

## 6. The small transfers and two distinguished slots

**Lemma 4.** On each part in Lemma 3, the transfer (8) is injective on the sum of weight spaces having at most two letters outside a fixed coordinate. It is also injective on a full part if its positive degrees, including $z_0$ once when positive, sort as $n_1\le\cdots\le n_l$ with $n_i\ge i$.

**Proof.** For the second assertion transfer in sorted order. Each step has donor degree strictly above the current receiver degree. The commutator argument after (15) applies with the last term multiplied by the positive degree difference.

For the first assertion call the fixed coordinate the first one. Set $W$ to the first coordinate direction. On monomials having at least one first letter in every participating variable, this derivative is injective, since distinct surviving monomials stay distinct. In a kernel element every monomial must therefore have a variable containing only outside letters. Variables of degree zero are ignored.

Work separately for each total number of outside letters. With just one outside letter the only possibility is $z_0=1$ and this letter at $Z$. Transferring it detects the monomial, with all other letters first. With two outside letters, if $z_0\ne1$ the two must fill a degree-two variable. Its remaining outside letter after transfer identifies that variable. The term with one outside letter in $W$ is the directional derivative of the quadratic there times the first-letter factors, so the quadratic vanishes.

Suppose $z_0=1$ and there are two outside letters. Apart from a quadratic filling one $Y_i$ of degree two, a term can have one outside letter in $Z$ and one in $Y_i$. Suppress all first-letter powers, which are determined by the degrees. Denote the latter bilinear forms by $B_i(Z',Y_i')$ and the former quadratics by $Q_i(Y_i')$, with primes denoting outside coordinates. In the output with one outside letter in $W$ and one left at $Y_i$, divide by the product of the donor degrees. For $d_i>2$ we get $(d_i-1)B_i(W',Y_i')/d_i=0$. For $d_i=2$ we get
$$
                  B_i(W',Y_i')+dQ_i(Y_i')[W']=0 .
$$
Thus the remaining $B_i$ are symmetric and all equal by symmetry in the degree-two variables. With both outside letters in $W$ the equation is $\sum_{d_i=2} B_i(W',W')/2=0$. In characteristic zero this kills each remaining $B_i$, and hence each $Q_i$. $\square$

**Proof of Theorem 1.** At exact order $r$, (5) has coordinate degrees $(u,\tau)$ with first transverse degree $v$. If $\max(u,v)\ge r-2$, each part is detected by Lemma 4. Lemma 3 contradicts (7). If $u<0$, (5) already excludes that order. This proves (2). When $\lambda_1\ge2a-1$ we have $u\ge r-2$ at every order under consideration. The [first and third order calculation](../first-and-third/Proof.md#1-result) gives vanishing through order three for $a\ge7$ since the deficit is zero. Applying (2) through $R$ proves (1). $\square$

**Realizing every transverse polynomial in Theorem 2.** Now $u=0$, so only transverse coordinates occur. The order lower bound follows from $2a-r=\mu_1$. By (5), the quotient at order $r$ injects into the degree $r$ symmetric polynomials on $m$ transverse vectors at highest weight $\rho$. Products of moments give (3), since $m\ge r$ and the generators of degree $i$ transform as $\operatorname{Sym}^i$.

We give an inverse up to a scalar. Use the signed cofactors of $a$ columns in dimension $d$ and set
$$
            p_i=(-1)^{i-1}\det(v_1,\ldots,\widehat v_i,\ldots,v_a),
                  \qquad q_i=p_i v_i .
$$
Write $\ell$ for the first coordinate and $[q,y]=\ell(q)y'-\ell(y)q'$ for the transverse vector of brackets. Put $K=(a-r)/2$ and $h=(r-1)/2$. For any such highest $H$ use
$$
 F_H=\sum_{i\ne j}\ell(q_i)^{K-h}\ell(q_j)^{K-r+h}
       [t^h]\,H\big(([q_j,q_s]+t[q_i,q_s])_{s\ne i,j}\big).                         \tag{17}
$$
Each $q_i$ has degree one at every slot and the total degree in them is $2K+r=a$. Permutation multiplies the permuted list by the common sign, so $F_H$ alternates. The brackets are unchanged by adding the first row to transverse rows and transform as the transverse vector under the transverse group. Before the determinant characters from the cofactors, the first-coordinate degree is $2K=a-r$ and the other weight is $\rho$. Thus (17) has the required highest type.

At a collision only $q_1,q_2$ have nonzero constant terms and those terms are opposite. Every bracket vanishes to order at least one. Both explicit exponents in (17) are positive precisely in the stated range $a\ge2r+3$ for odd $a,r$. Thus at order $r$ only the two choices of the colliding pair can survive. At $x=e_1$ the two leading head vectors are $\det(C)e_1,-\det(C)e_1$ and the tail vectors have first coefficients $-\det(C)t_s y_s$, where $t_s=(C^{-1}z')_s$ as in (5). This follows by expanding the minors at the two colliding columns. Each of the two heads occurs $K$ times in the selected coefficient, so the two ordered contributions agree and sum to
$$
           2(-1)^{K+r}\binom rh \det(C)^a H\big((t_s y_s')_{1\le s\le m}\big) .
$$
Thus (17) realizes every polynomial in (5). This proves the dimension formula. For $\rho_1\ge r-2$ the rank bound follows from (2). At $\rho=(r)$ there is one highest vector per partition of $r$, proving (4). More generally, in (3) we can retain every summand for which the positive degrees $m_1(\eta)$, if nonzero, and $i$ repeated $m_i(\eta)$ times for $i\ge2$, satisfy the sorted condition of Lemma 4. Lifting just that direct sum gives its full dimension as a rank lower bound by Lemma 3. $\square$

## 7. Counting many orders at a single weight

Take $\mu=(2a,a^{a-2})$. Write $p_{\le k}(n)$ for the number of partitions of $n$ into at most $k$ parts and $k_0=\lceil(a+1)/4\rceil$. Then
$$
 \begin{aligned}
        S &=\sum_{k=1}^{(a-1)/2}p_{\le k}(a-2k),\\
        \operatorname{rank}\mathcal L[\mu]&\ge
                   k_0-1+\sum_{k=k_0}^{(a-1)/2}p_{\le k}(a-2k).                  \tag{18}
 \end{aligned}
$$
Indeed set $c_i=\ell(q_i)$ as in (17). They sum to zero by the cofactor relation. Write $e_j$ for the elementary symmetric polynomial in the $c_i$. The products $e_{\eta_1}\cdots e_{\eta_k}$ for $\eta\vdash a$ with every part at least two are alternating highest vectors at $\mu$ by the same degree and sign calculation. Their number is the source dimension by the [centered one-row model](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices), since removing the sum in the symmetric polynomial ring leaves free generators of degrees $2,\ldots,a$.

At a collision evaluate as in (5). For $j\ge2$ the leading coefficient of $e_j$ is the product of the two head constants times $e_{j-2}$ on the first coefficients of the remaining $c_i$, at order $j-2$. The latter inputs vary freely after the common factor is removed, by fixing $C$ invertible, setting $C^{-1}z'$ to all ones and varying the first coordinates of the old columns. Thus products of length $k$ have order $a-2k$ and independent leading terms. Indeed the shifted positive parts form distinct partitions of $a-2k$, and the elementary generators through $a-2$ on $m$ sites are independent. This proves the basis assertion as well as the first line of (18).

For $k\ge k_0$ the order is at most $(a-1)/2$, so these products are detected by Theorem 1. For each smaller $k$ take one vector of order $a-2k$ from [the determinant calculation, Proposition 4](../leading-collision/Proof.md#5-a-growing-subspace-at-one-weight). Its leading coefficient is detected by the determinant derivative there. In any relation the least order present contradicts either (1) or that derivative test. This proves (18).

The method leaves a concrete gap. For $k<k_0$ it guarantees just one image at each remaining order on this weight. In the general vector calculation the transfer (8) can also have a kernel. For example the square of a three-column determinant on three quadratic variables is killed by moving one letter from each into $W$, since the determinant itself is at most linear under simultaneous additions of multiples of $W$. Multiplying by a separate degree-three moment gives the same obstruction in odd degree nine. This is a failure of the selected transfer test alone. It does not give a vector in the kernel of $\mathcal L$.
