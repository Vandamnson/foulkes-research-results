# Replacing a correction by marked sites

This is the boundary argument for [the interval theorem](Interval.md). Research draft pending independent review. The estimates for the unmarked factor are in [Exterior](Exterior.md), abbreviated E. The profile expansion extends [the three-row completion argument](../ternary-completion/Completion.md). Its elementary counts alone would be insufficient at ties between leading rows. We use trace to sum the possible residual weights before comparing contributions.

## 1. The comparison

Use the tight case of [Section 2.2](Interval.md#22-the-alternatives) with odd base $j$, so $j=o(N)$ and
$$
       a-\sum_{i=t+1}^a|\lambda_i-j|=\mathcal C+o(N),\qquad
         \mathcal C\asymp N,\qquad N<a .
$$
Take any step $(m-1,f+e)\to(m,f)$ from (9) there at $c=j$. Thus $f\ge a$, $f\sim a$, $e=O((j+1)a/N)$ and $(m-a)(j+1)=o(N)$. Write $P(m,f)$ for the ordinary multiplicity with the adjusted first row at these degrees. Our aim is
$$
                            P(m,f)\ge P(m-1,f+e) .                            \tag{1}
$$
All asymptotics refer to the selected sequence. We use $F=f-j$ for the common exterior cap in E and $M_i=\lambda_i-j$, $2\le i\le t$. The leading letters are $\mathcal T=(1,x_2,\ldots,x_t)$, and $x=x_2$. For $L\ge0$ use $\mathcal H_L=\{x^v:|v|\le L\}$, with the empty alphabet for $L<0$. Use the scale blocks $G$ on $3,\ldots,t$ from the main paper, and set
$$
            \mathcal G=\mathrm{GL}_1\times\prod_G\mathrm{GL}_{|G|}.
$$
The character of the defining representation of $\mathrm{GL}_1$ is $x$. Thus one monomial in the first two leading letters and a separately symmetric character in each other block give a character for $\mathcal G$. We allow rational characters. All representations may be restricted to the product of the corresponding compact unitary groups.

### 1.1. Two forms of the expansion

At $j\ge3$ take the positive excesses $\gamma$ and reverse deficits $\eta$ from $j$ in rows $t+1$ through $m$. For the old endpoint use $\eta_-$ with $\eta=(j,\eta_-)$. Use auxiliary alphabets $P_1,P_2$ for $\gamma,\eta$, respectively. Put
$$
                 D=|\gamma|+|\eta|,\qquad n_0=m-D=\mathcal C+o(N).
$$
For $j=1$ let $H=\ell(\lambda)$, $\gamma$ the positive excesses from one below row $t$ and $D=|\gamma|$. Here $H>t$ eventually, since $R_1\asymp N$. Use just $P_1$. Put
$$
                  k_0=m-H,\qquad n_0=H-D=\mathcal C+o(N).
$$
Thus $k_0\ge1$, $f-k_0\gtrsim N$ and $e=O(a/N)$ in this case. For $j=1$ compare
$$
        G_1=P(m,f)-P(m-1,f),\qquad D_1=P(m-1,f+e)-P(m-1,f).
$$

We describe the character before the leading Weyl factor $\Delta$ of E. The total site count is the outer degree. A site below has a scalar vector $v$ and an auxiliary degree $l$. A distinct type uses exterior powers of its space of letters, and a multiset type uses symmetric powers. These are actual powers over the whole indicated space, split over direct sums as needed. Use an inner increase $e'=0$ or $e$. The choices are

| Case | Type | Auxiliary character | Available leading alphabet |
| --- | --- | --- | --- |
| $j\ge3$ | distinct | $h_i[P_1]h_h[P_2]$, $l=i+h$ | $\mathcal H_{F+e'+h-i}$ |
| $j=1$ | distinct | $h_l[P_1]$ | $\mathcal H_{F+e'-l}$ |
| $j=1$ | multiset | $h_l[P_1]$ | $\mathcal H_{f+e'-l}$ |

At $l=0$ the distinct sites give the unmarked exterior product. A multiset site also uses one power of a variable $y$, whose requested degree is the number of missing rows ($k_0$ or $k_0-1$). For $G_1$ omit the unit in the multiset alphabet at $l=0$, using the larger count $k_0$ and outer degree $m$. Indeed subtracting the smaller outer count and smaller $y$ count at fixed cap cancels precisely that geometric series.

The other factors, besides $\Delta$, are
$$
 \begin{aligned}
  j\ge3:\quad&
   \prod_{p\in P_1,\,\tau\in\mathcal T}(1-p/\tau)
   \prod_{h'\in P_2,\,\tau\in\mathcal T}(1-h'\tau)
   \prod_{p\in P_1,\,h'\in P_2}(1-ph'),\\
  j=1:\quad&
   \prod_{\tau\in\mathcal T}(1+y\tau)^{-1}
   \prod_{p\in P_1}\left((1+yp)^{-1}
                             \prod_{\tau\in\mathcal T}(1-p/\tau)\right).
 \end{aligned}                                                                \tag{2}
$$
In (2) use the expansion at zero, with powers truncated at the requested degrees. These formulas follow from the [mixed character identity](../mixed-center/Mixed.md) at odd $j$ with the first $t$ letters separated. For $j=1$ take the coefficient of the deficit column by the exterior specialization $p_l[P_2]=(-1)^{l-1}y^l$, so a chosen deficit letter toggles the cycle sign and raises the cap by one. This gives the multiset and both reciprocal factors in (2). We have kept the original site degree throughout.

### 1.2. Corrections and additional sites

Expand (2) in total degrees in each of its indicated groups of factors. Let $J_R$ be the number of auxiliary letters used by the correction, $f_R$ its $y$ degree (zero if absent) and $q_R=J_R+f_R$. After its overall sign, each group is a genuine character. It is bounded in representation order by a tensor power of the auxiliary letters of the prescribed colors times tensor powers of $\mathcal T$ and $\mathcal T^*$ of combined order at most $q_R$, by the inclusions of exterior and symmetric powers. Here $\mathcal T$ denotes the direct sum of the trivial, scalar and defining block representations. There are at most $C^{q_R}$ choices at positive $q_R$. We may split this bound into at most $C^{q_R}$ terms of fixed scalar and block total degrees, each of dimension at most $C^{q_R}$ on $\mathcal G$. In particular their weights have $p$ cost at least $-(1-4\eta)q_R$ by E (3), with the notation $\eta$ there for a fixed positive margin, distinct from the deficit diagram.

At positive auxiliary degree call a site additional when it uses a new diagonal from the cap increase. Let $J_I$ be the sum of their auxiliary degrees, $s_I$ their distinct count and $f_I$ their multiset count. Put $\delta_I=J_I-s_I$. Let $l_V$ count additional unmarked exterior sites, on levels $F+1$ through $F+e$. These definitions apply to the larger cap for $D_1$ and to the old endpoint at $j\ge3$. In $D_1$ at least one site must be new.

For the common part of the marked product, the positive-degree sites at the smaller cap, fix the degree and color counts by site type, without fixing the leading weights. Let $J_0$ be their total auxiliary degree, $s$ the number of distinct-type sites, $f_0$ the number of multiset sites and $\delta=J_0-s\ge f_0$. Separate the common unmarked exterior product $V$ of E. The **principal sum** is the part with correction degree zero in $P(m,f)$ for $j\ge3$, or in $G_1$ for $j=1$. In a principal summand the count in $V$ is $n=n_0+\delta$. For $j=1$ the remaining multiset size is $k=k_0-f_0$, giving the additional factor
$$
                       H_k^+=h_k[\mathcal H_f\setminus\{1\}].
$$
A negative requested size gives zero. When $j\ge3$ this multiset is absent.

The terms to be bounded relative to the principal sum are the nonconstant corrections there, the entire old endpoint for $j\ge3$, and the difference $D_1$ for $j=1$. Put $(l_0,s_0)=(j,j-1)$ for the entire old endpoint at $j\ge3$, and $(0,0)$ otherwise. For each of these terms the count left in the common $V$ is
$$
     n'=n+\sigma-l_V,\qquad
         \sigma=q_R+\delta_I+s_0,\qquad b_*=J_R+J_I+l_0 .                       \tag{3}
$$
In fact the additional marked sites consume $J_I$ labels but only $s_I$ distinct choices. For $j=1$, the decrease of the outer count in $D_1$ is canceled by the decrease in $y$ degree. The number $b_*$ is the number of new single labels needed to reach the principal shape. In particular
$$
                b_*\le 2\sigma+s_I,\qquad J_I=\delta_I+s_I .                 \tag{4}
$$

For the nonconstant corrections to $G_1$, include $H_{k-f_R}^+$ into $x^{-f_R}H_k^+$ by adding copies of $x$. In $D_1$ split the unmarked multiset alphabet at degree $f-1$. Count all letters on levels $f,\ldots,f+e$ as high and let $l_H$ be their number. If the entire multiset size is $k-1-f_R-f_I$, the remaining $k'$ low letters give
$$
                       h_{k'}[\mathcal H_{f-1}]\ \preceq\ x^{-k} H_k^+ .      \tag{5}
$$
Multiply each letter by $x$ and add $k-k'$ copies of $x$. These inclusions are equivariant since $x$ belongs to a separate one-dimensional factor. In $D_1$ expand the difference first, retaining only choices with a genuinely new letter. They have $l_V+s_I+f_I+l_H\ge1$. We may forget the new-letter restriction in a majorant provided this last condition is kept. Define $l_H=0$ elsewhere and write $L=l_V+s_I+f_I+l_H$.

We use $\preceq$ for inclusion as a direct summand. In applying such inclusions before the signed Weyl extraction we must verify positivity of all residual coefficients. This is done below.

## 2. Support and prices of replacements

### 2.1. Reading the leading coefficient

For a $\mathcal G$ character $E_0$ outside $V$ and the leading roots, its contribution at unmarked count $n'$ is
$$
             \sum_{P'} A(n',P')\,
                [\,V_M\otimes E_0^*\,]_{P'} .                                \tag{6}
$$
Here $V_M$ is the $\mathcal G$ irreducible of highest weight $M$, brackets are tensor multiplicities, and the leading roots within each block are used for Schur extraction. To see (6), multiply $[z^{n'}]V$ by all leading roots between different blocks, treating 1 and $x$ as individual blocks. The result is a symmetric Laurent polynomial in each block, with possibly signed coefficients at dominant block weights $P'$. They are exactly $A(n',P')$ by the remaining Weyl factors. Multiply by $E_0$ and use reciprocity. This formula allows negative entries initially. A negative $n'$ gives zero.

For any constituent in (6), $P'=M-u$ with $u$ a weight of $E_0$. More generally if $V_{\mu}$ occurs in $V_{\lambda}\otimes Z$, then $\mu-\lambda$ is a weight of $Z$. In a highest vector take the component of smallest lowering height on the first factor. Raising on that factor alone must kill it, as there is no component of smaller height to cancel the result. Thus it uses the highest line in that factor. This proof covers products of general linear groups and rational weights. We can apply the assertion repeatedly through an intermediate constituent.

### 2.2. Bounds for the high letters

At each of the $L$ high sites record the total leading degree $u$, the auxiliary degree $l$ (zero if unmarked), and the total nonnegative degrees $d_G$ on the blocks after $x$. Thus $v_2=u-\sum d_G$. The unmarked possibilities have $u\ge F+1$ for exterior and $u\ge f$ for high multiset. The marked ones have $u\ge F+1-l$. Always $u\le f+e+l$. At fixed type and $l$, there are at most $e+1$ choices of $u$. Define
$$
              Z_{\rm hi}=\sum_{\text{high sites}}\sum_G d_G/Y_G,\qquad
              T_0=\sigma+L N/X+Z_{\rm hi},                                   \tag{7}
$$
where $Y_G$ is the common scale. In every error term $T_0\ge1$ eventually. Principal terms have $T_0=0$. We may bound every high power by ordered tensor factors, one per site, with leading representations $x^{v_2}\bigotimes_G \operatorname{Sym}^{d_G}(\mathbb C^{|G|})$. The auxiliary factors are bounded by tensor powers in the corresponding colors. Define $R$ as the product of the leading factors for the correction and the high sites, including the shift $x^{-f_R}$ or $x^{-k}$ from Section 1.2 when applicable. For fixed data its dimension is at most
$$
                   C^{q_R}\prod_{\text{high sites}}\prod_G(1+d_G)^t .         \tag{8}
$$
All weights $u_R$ of $R$ satisfy, uniformly on $\mathcal D$,
$$
 \begin{aligned}
   \sigma-l_V+p\cdot u_R
                 &\ge c_1(\sigma+L N/X+Z_{\rm hi}),\\
   |\sigma-l_V|+\sum_i |(u_R)_i|/Y_i
                 &\le C_1(T_0+T_0^2).                                        \tag{9}
 \end{aligned}
$$
Use zero for the shift if no multiset change is required. For estimates before (5), when the low multiset is still kept at its actual size, the same bounds hold with the shift simply omitted and that multiset counted among the common factors.

Here are the details. The correction costs at least $-(1-4\eta)q_R$ by (3) of E. In the $G_1$ correction the extra cost $-f_R p_2$ is $o(q_R)$ in absolute value. Each high site costs at least
$$
                (F-l)p_2+c_2\sum_G d_G/Y_G
$$
since $p_i-p_2\gtrsim1/Y_i$ for $i\ge3$. The low multiset shift in $D_1$ costs $-kp_2$ only once and $L\ge1$ there. In every case the remaining baseline per high site is at least a constant times $N/X$, since $F-k=f-1-k\gtrsim N$ for $D_1$ and $F\sim a$ otherwise. The losses $l_V+J_I p_2$ are absorbed by this baseline and a vanishing fraction of $\sigma$, by (4) and $N/X\to\infty$. This proves the lower bound. For the upper bound sum $O(q_R+\sigma+La/X+J_I/X+Z_{\rm hi})$ and use $a/X=O((N/X)^2)$. If a shift by $k$ occurs it is included in $O(La/X)$.

### 2.3. Uniform support

In an original term or in its upper bound use (6) at the indicated count. The character outside consists of the common factors with nonnegative leading weights, and signed or high data as just estimated. This description also applies to the principal terms with no such data. For a nonzero contribution write $P'=M-u_0-u_R$ with $u_0$ a nonnegative weight of the common factors. If the original factors have not yet been enlarged, their weights are among the same admissible choices. When working before a multiset inclusion, put its actual low letters into $u_0$.

Take $p$ minimizing (4) of the main paper. Such minimizers lie in $\mathcal D$ eventually by E (1). A nonzero $A(n',P')$ gives
$$
              n'\le p\cdot P'+\mathcal L(p)+O(1).
$$
Indeed before taking the signed sum of the boundedly many terms of $\Delta$ there must be a distinct monomial, with only bounded changes of the scalar exponents. Therefore by (3), (9) and $M\le\lambda^\circ$ coordinatewise,
$$
            \delta+p\cdot u_0+c_1 T_0\le \mathcal C-n_0+O(1)=o(N).              \tag{10}
$$
All three terms on the left are nonnegative. In particular
$$
     n'\sim\mathcal C,\quad P_i'\sim\lambda_i,\quad
                  \delta+T_0=o(N),\qquad \sum_i (u_0)_i/Y_i=o(N).             \tag{11}
$$
For the high weight in this deduction use the **lower** bound in (9) and $p\cdot u_R\le o(N)$ from the same distinct monomial. The sum of its negative coordinate costs is at most $O(q_R+a/X)=o(N)$, and $p_i\asymp1/Y_i$. Also $j=o(N)$. This proves the claimed closeness even for grades where the quadratic bound in (9) would be inadequate.

Consequently every nonzero coefficient $A$ used here is nonnegative by E Section 2. This justifies all the representation inclusions in Section 1.2 and the expansion in ordered letters, since any additional terms are nonnegative as well. The estimates work on every choice of nonzero contribution by the same sequence argument. In particular an entire principal sum has nonnegative terms.

## 3. Adding the single labels

Choose a small fixed $\tau>0$ and a $\mathcal G$ representation $U$ of leading monomials by
$$
     \tau X\le v_2\le2\tau X,\qquad
                 \sum_{i\in G}v_i\le \tau Y_G \quad\text{for every block }G.
$$
These are full symmetric powers at each block degree. They fit inside every common singleton cap since $X=o(a)$. The dimension $D_U$ is comparable to $X\prod_G Y_G^{|G|}\asymp N$, including when only degree zero fits on a bounded scale. Each weight has price between $c_3\tau$ and $C_3\tau$ throughout $\mathcal D$. Choose $\tau$ so small that $C_3\tau b_*\le c_1 T_0/2$ by (4), (7), even when $b_*=0$.

In each color separate from the common marked product the distinct sites of auxiliary degree one on $U$. If their count is $l$, the exterior Cauchy identity reads
$$
              \bigwedge^l(P_i\otimes U)=
                 \bigoplus_{\alpha\vdash l}
                            \mathbf S_\alpha(P_i)\otimes\mathbf S_{\alpha'} U. \tag{12}
$$
Here the notation denotes representations or their characters, and a prime on a partition denotes transpose. The sum of these counts is $o(N)$ for nonzero terms by (10), since each occurrence carries positive price bounded below. This is why the zero vector was excluded. Fix a partition $\alpha_i$ for each color. Decompose the other common factors in the auxiliary alphabets and write $F_0$ for a resulting multiplicity space as a $\mathcal G$ representation, including $H_k^+$ if it occurs. Write
$$
          C_{\boldsymbol\alpha}=\bigotimes_i \mathbf S_{\alpha_i'} U,\qquad
          F_{\boldsymbol\alpha}=F_0\otimes C_{\boldsymbol\alpha}.
$$

Replace the auxiliary letters from the correction and high sites by ordered individual labels. For the old endpoint at $j\ge3$ also tensor with $j$ individual labels of the second color. This dominates the original auxiliary multiplicity at the required new shapes since $\eta_-\subseteq\eta$ and there is a chain of $j$ single-box additions. Each new label can now be multiplied into the corresponding $\mathbf S_{\alpha_i}$ by Pieri. Write $b_i$ for the counts of inserted labels in the colors, $\sum b_i=b_*$. For each endpoint $\tilde\alpha_i\supseteq\alpha_i$ with size difference $b_i$, the number of paths is the standard tableau count $f^{\tilde\alpha_i/\alpha_i}$. All these transposed shapes fit on $U$ by (4), (10) and $D_U\asymp N$. Use stable symmetric functions in the auxiliary alphabets.

After this operation the auxiliary multiplicity is precisely the one for the principal summand with $\tilde\alpha_i$ in (12), apart from the product of path counts. Indeed all other common factors and their auxiliary types are unchanged. The marked distinct count rises by $b_*$, the marked multiset count is unchanged, and the auxiliary total is now $D$. Thus the principal unmarked count is $n=n_0+\delta$. The remaining leading comparison for each such summand is between
$$
 \begin{aligned}
       &\sum_{P'} A(n',P') [V_M\otimes F_{\boldsymbol\alpha}^*\otimes R^*]_{P'},\\
       &\sum_P A(n,P) [V_M\otimes F_{\tilde{\boldsymbol\alpha}}^*]_P .
 \end{aligned}                                                               \tag{13}
$$
It would lose information to compare the dimensions of just the two leading representations outside $V$, because different residual grades can give very different exterior coefficients.

## 4. The trace calculation

**Lemma 1.** For error data as above the first line of (13) is at most
$$
           (\dim R)\,\frac{\dim C_{\boldsymbol\alpha}}
                              {\dim C_{\tilde{\boldsymbol\alpha}}}
                            e^{-w_* T_0}                                      \tag{14}
$$
times the second line, where $w_*\to\infty$ uniformly over the comparisons in the selected step. If the first line is zero no comparison of dimensions is needed.

**Proof.** Work with invariant Hermitian inner products and fix one Pieri path per color. There is an orthogonal projection $Q$ from
$$
             C_{\boldsymbol\alpha}^*\otimes (U^*)^{\otimes b_*}
                            \quad\text{onto}\quad C_{\tilde{\boldsymbol\alpha}}^*
$$
where the paths after transposition select the copy on the right. Regard $U$ in different colors as separate spaces for this projection. It commutes with the product of their full unitary groups. Its partial trace over the added copies is
$$
        \operatorname{Tr}_{(U^*)^{\otimes b_*}} Q
                             =\frac{\dim C_{\tilde{\boldsymbol\alpha}}}
                                     {\dim C_{\boldsymbol\alpha}}\,\mathrm{Id}
                               \quad\text{on } C_{\boldsymbol\alpha}^*,        \tag{15}
$$
by irreducibility for this product and taking the total trace. In particular it commutes with $\mathcal G$ restricted to its compact form.

Let $Z=V_M\otimes F_{\boldsymbol\alpha}^*$, and decompose it into isotypic subspaces $Z_\mu$ for the compact group. On $Z_\mu\otimes R^*$ the trace of the operator acting by $A(n',P')/d(P')$ on each isotypic subspace $P'$ is its contribution to the first line. For the second line take on $Z\otimes(U^*)^{\otimes b_*}$ the operator acting by $A(n,P)/d(P)$ on type $P$, multiply by $Q$ on the indicated factors and take the trace. This is the second line. Decompose the trace by the orthogonal projectors onto $Z_\mu$ on the first factor. These projectors commute with the type operator, though they need not commute with $Q$. Every resulting contribution is nonnegative, since the type operator is nonnegative on the range of $Q$ and commutes with it.

Fix $\mu$ contributing positively to the first trace and any $P'$ there with $A(n',P')>0$. For every type $P$ of $Z_\mu\otimes(U^*)^{\otimes b_*}$ one has
$$
                 P'=\mu-u_R,\qquad P=\mu-u_* ,
$$
with $u_R$ a weight of $R$ and $u_*$ the sum of $b_*$ weights of $U$, by the highest weight observation after (6). Likewise $\mu=M-u_0$ for a common weight. Use (11) to get $P_i\sim\lambda_i$ and $n=\mathcal C+o(N)$, since $b_*=o(N)$. Then
$$
               n'-n+p\cdot(P-P')=
                  \sigma-l_V+p\cdot u_R-p\cdot u_*
                                   \ge c_1 T_0/2\qquad(s\in\mathcal D).
$$
The upper bound on the absolute shifts in E (13) follows from (9), (4) and the bounded scaled sizes of the new weights. By [E Lemma 2](Exterior.md#3-comparing-two-coefficients-at-the-same-cap),
$$
                 A(n',P')/d(P')\le e^{-w_* T_0} A(n,P)/d(P).
$$
Take the minimum over $P$ and maximum over $P'$ for this $\mu$, with uniform divergence of $w_*$ by the last paragraph of E. The first trace at $\mu$ is at most this maximum times $\dim Z_\mu\dim R$. The second trace at $\mu$ is at least the minimum times
$$
                   \dim Z_\mu\,\frac{\dim C_{\tilde{\boldsymbol\alpha}}}
                                          {\dim C_{\boldsymbol\alpha}}
$$
by (15). This proves the estimate at each such $\mu$ and summing proves (14). $\square$

### 4.1. Summing the paths

For each color, fix $\tilde\alpha$ of size $\tilde l=o(N)$ in a principal term and a number $b$ of inserted labels. Then
$$
 \sum_{\substack{\alpha\subseteq\tilde\alpha\\|\alpha|=\tilde l-b}}
          f^{\tilde\alpha/\alpha}
          \frac{\dim\mathbf S_{\alpha'}U}{\dim\mathbf S_{\tilde\alpha'}U}
             \le\frac{(\tilde l)_{\downarrow b}}{(D_U-\tilde l)^b}\le1         \tag{16}
$$
eventually, with value one at $b=0$. Indeed by hook-content each factor in the deleted product is at least $D_U-\tilde l$. After removing these factors use
$\sum_\alpha f^\alpha f^{\tilde\alpha/\alpha}=f^{\tilde\alpha}$ by branching. Every nonzero principal contribution has $\tilde l=o(N)$ by (10). Thus for fixed correction and high data the product of these path sums absorbs the dimension ratio in (14). The other common factors are recovered from the principal term by leaving every factor outside (12) unchanged. Their degrees, counts, multiplicity spaces and the multiset count $k$ are therefore fixed. At fixed data the old counts in (12) are recovered by subtracting $b_i$. No choice of an ordering of all common sites is needed.

## 5. Summing the error data

We record the costs to ensure that the uniform exponential in (14) suffices even when $w_*$ grows slowly. Put $R_0=N/X\to\infty$, so $a/N=O(R_0)$ and $\prod_G Y_G^{|G|}\asymp R_0$. Take a smaller $w_*$ if necessary, still diverging. By (7), (8), (14) and (16), at each fixed principal summand the correction indices and their dimensions cost at most
$$
              \sum_{q_R\ge0} C^{q_R}e^{-w_* q_R}=1+o(1)
$$
and $o(1)$ if the zero correction is excluded. The old endpoint for $j\ge3$ has the further factor $e^{-w_*(j-1)}$. We next bound all high-site sums.

For one high site of fixed type and auxiliary degree $l$ there are at most $l+1$ choices of split between the colors, and at most $e+1$ choices of leading total degree. For each list of block degrees its scalar exponent is determined. Summing the dimension costs against the price penalty gives at most
$$
       \prod_G\sum_{d\ge0}(1+d)^t e^{-w_* d/Y_G}
                      \le C\,(1+R_0)^C .
$$
Here every $Y_G$ is bounded below and $w_*\ge1$. The charge from $\delta_I$ at positive degree is at least $l-1$, so the sum over $l$ including zero is bounded by a constant. Thus the sum of the per-site bounds is at most
$$
                    C(e+1)(1+R_0)^C e^{-w_* R_0}=o(j+1) .                    \tag{17}
$$
Indeed $e+1=O((j+1)(1+R_0))$. For $j=1$ we may sum even ordered lists by a geometric series, with the nonempty part $o(1)$.

For $j\ge3$ we need a product bound when $j$ grows. Split the high alphabet first into its types, auxiliary degrees and colors, total leading degrees, and block degrees. For one such class of multiplicity $u$, bound the corresponding power by the tensor power of the class, charging the one-site cost to the power $u$. There is one term per list of occupation numbers by the direct sum formula for exterior powers. Each single class costs $o(1)$ uniformly, since without summing over the total leading degree the estimate (17) omits $e+1$. Hence multiplying the geometric series costs at most $\exp(o(j+1))$, by (17) and $-\log(1-x)\le2x$ for $0\le x\le1/2$. The individual labels already entered (16) in prescribed order. This accounts also for the case of many sites of the same color. The same direct sum convention may be used for $j=1$.

We have proved, writing $G_0$ for the principal sum of $G_1$ and $T_0^{\rm pr}$ for that of $P(m,f)$ at larger odd base,
$$
 \begin{array}{ll}
       |G_1-G_0|+|D_1|\le o(1)G_0, & j=1,\\
       |P(m,f)-T_0^{\rm pr}|+P(m-1,f+e)\le o(1)T_0^{\rm pr},& j\ge3 .
 \end{array}
$$
Indeed the principal errors require $q_R\ge1$ and no high sites. In $D_1$ we require at least one high site. At larger odd base the old endpoint has the factor $e^{-w_*(j-1)}$, absorbing (17) in the product bound. If a principal sum vanishes all the terms compared to it vanish, by (13)–(16). These inequalities give (1) in both cases and finish the proof of the interval theorem. $\square$
