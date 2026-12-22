# Two boundary diagrams in ordinary Foulkes multiplicities

Research draft of 22 December 2026. This argument and its earlier inputs await independent mathematical review. The unrestricted conjecture remains open.

## 1. A necessary condition for a failure

Work in characteristic zero. Let $b>a$, $\lambda=(ab-B-p,B,\nu)\vdash ab$, $p=|\nu|$, and set
$$
     S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
              M=\sqrt B,\qquad H=\max\{M,a/\log a\}.
$$
We may assume $\ell(\lambda)\le a$ by Pieri. Write $h_i=\nu'_i$ with zero padding. For $n\ge a$ define
$$
 \begin{aligned}
       D_c(n)&=\sum_{i\le c}(n-2-h_i),& t_s&=\sum_{i>s} h_i,\\
       R_j(n)&=n-D_j(n)-t_j,&
             R(n)&=\max_{j\ge1,\ j\ {\rm odd}}R_j(n).
 \end{aligned}                                                               \tag{1}
$$
The maximum exists since $R_j(n)$ eventually decreases to minus infinity for $n>2$. In fact $D_j(n)+t_j$ counts the boxes in the symmetric difference of $\nu$ and the rectangle of width $j$ and height $n-2$. Thus $n-R(n)$ is the distance in boxes to the nearest such rectangle of odd width.

**Theorem 1.** Fix a nonnegative integer $d$ and $A>0$. There are $K,a_0$ depending only on $d,A$ such that for $a\ge a_0$ and every $b>a$, if for some integer $c\ge0$
$$
                              D_c(b)+t_{c+d}\le A H,                           \tag{2}
$$
then a failure $S>T$ requires
$$
       \boxed{\qquad -K M\le R(a+1)\le
                       \frac{1+\sqrt{1+8(B+a)}}2 .\qquad}                     \tag{3}
$$
In fact the lower bound holds for the maximum restricted to $1\le j\le c+d$ odd. If that set is empty there is no failure under (2) for sufficiently large $a$. On sequences of failures the upper bound is $(\sqrt2+o(1))M$.

Here $c$ can grow. The first $c$ columns may have arbitrary deficits within the allowance. The next $d$ columns have no individual height restrictions. The remaining boxes may form any diagram within the allowance. Taking $c=0$ removes all restrictions on the first $d$ heights in the corollary of [Pairing opposite symmetries](../paired-alphabets/Paired.md#1-arbitrary-extra-diagrams-in-the-interior), called P, and narrows the remaining interval to order $M$. The constants in (3) are implicit. We do not settle the comparison within that interval.

**Theorem 2.** Fix $d,A$ as above and $C,\xi>0$. Along a sequence suppose that $a\to\infty$, $\ell(\lambda)\le a$ and
$$
 \begin{gathered}
      0<b-a=o(a),\qquad a/(C\log a)\le M=o(a),\qquad p\ge \xi a,\\
       D_c(b)+t_{c+d}\le A M,\qquad
                 \max_{1\le j\le c+d,\ j\ {\rm odd}} R_j(a+1)/M\to-\infty .
 \end{gathered}                                                               \tag{4}
$$
Use $-\infty$ for the empty maximum. Eventually $T>S$. In fact there is strict gain at every step from $n-1$ sites of degree $a+b-n+1$ to $n$ sites of degree $a+b-n$, for $a<n\le b$, with the second row and $\nu$ held fixed and the first row adjusted to total size.

**Example.** Let $4\mid a$, $b=a+1$, $M=\lfloor a/\log a\rfloor$, $B=M^2$ and let $c$ be the largest even integer at most $M/2$. Start with $c$ columns of height $a-2$ below the first two rows. Remove up to $M$ boxes in any way preserving the partition. Follow these columns by four columns of height $3a/4$ and by any further diagram of at most $M$ boxes. For large $a$ everything fits. Then $D_c(b)\le c+M$. Among odd indices through $c+4$, $R_{c+1}(a+1)=-3a/2+O(M)$ and $R_{c+3}(a+1)=-a/2+O(M)$, and earlier ones are at most $-2a+O(M)$. Thus the gain is eventually strict. Here $\lambda_3$ grows and $p$ is of order $a^2/\log a$.

**Deduction of Theorem 1.** Consider any sequence of failures under (2) with $a\to\infty$. The [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs) and [quadratic second row](../quadratic-second/Second.md#1-result-and-outline) results give $b-a=o(a)$ and $M=o(a)$. Then $c\le D_c(b)=o(a)$ and $\lambda_3\le c+d+t_{c+d}=o(a)$. The [distributed shear bound](../distributed-shear/Comparison.md#1-the-result) forces $M\ge a/(10^4\log a)$ eventually. The [two-box comparison](../slot-complex/Slots.md#1-main-result) allows $p\ge a$. If the restricted lower bound were false for every $K,a_0$, choose such failures with the restricted maximum divided by $M$ tending to $-\infty$. Since $H\le10^4 M$, Theorem 2 gives a contradiction.

For the upper bound choose a maximizing odd $j$ with $R_j(a+1)>0$. We may take $j\le\lambda_3+1=o(a)$. We have $R_j(a)\ge R_j(a+1)$ and $t_j<a$. Use the two transposed alphabets of the [mixed extraction](../deficit-strips/Strips.md#2-a-step-and-its-pure-factor) at width $j$ and site count $a$. At most $D_j(a)+t_j$ sites carry letters, so at least $R_j(a)$ are empty, in exterior parity. Their scalar levels sum to at least $\binom{R_j(a)}2$. The binary crossings can save at most $t_j$ levels. The index is $B-j$, hence $S>0$ implies $\binom{R_j(a)}2\le B+a$. This proves the upper bound and its asymptotic form since $a=o(B)$.

**Idea of proof.** Use a fixed alphabet only for the columns far from both ends. Treat the missing boxes on the left and the additional boxes on the right symmetrically in the estimates. After projecting the fixed alphabet to dimensions, every group involving either diagram has a partner of opposite parity. The final signed product has three factors, including a separate one for the interaction of the two diagrams. We give a direct estimate of the fixed alphabet by an exponentially accurate finite inverse, so that all comparisons on the paired side can tolerate subexponential losses.

## 2. The letters in a step

Assume (4). The step differences telescope since the first rows adjust to the corresponding sizes. They are legal since $c\le AM$, $p=O(aM)=o(a^2)$ and the total size at each endpoint is at least $ab$. Work along any sequence of steps. Set $f=a+b-n$ and pass to subsequences throughout.

Of the $d$ columns just after $c$, separate the initial ones with $(n-2-h_i)/M$ bounded and the final ones with $h_i/M$ bounded, taking extended limits. Enlarge $c$ by the initial ones, denoting the result by $l$. Denote the number left between the two sets by $g$. For the rest of the proof let
$$
 \begin{gathered}
       \alpha=(h_{l+1},\ldots,h_{l+g}),\qquad
       \beta=(n-2-h_l,\ldots,n-2-h_1),\qquad
       \tau=(h_{l+g+1},h_{l+g+2},\ldots),\\
       |\beta|+|\tau|\le C_1 M,\qquad e=l\bmod2,\qquad m=f-l+1 .
 \end{gathered}                                                               \tag{5}
$$
Here $g,e$ are fixed, $l=O(M)$ and $C_1$ is fixed along the subsequence. Both $\alpha_i/M$ and $(n-\alpha_i)/M$ tend to infinity. When $l=0$ we have $\alpha_1\gtrsim a$ by the bound on $p$. In particular if $g=0$ we must have $l>0$. In that case $R_l(n)=n-O(M)$ for odd $l$ and $R_{l-1}(n)\ge-O(M)$ for even $l$, contradicting (4) since $R_j(n)\le R_j(a+1)$ for $j\ge1$. Thus $g>0$.

Use alphabets $X,Y,Z$ of ranks $g,l,\ell(\tau)$ with targets $\alpha,\beta,\tau$. For $I\subseteq[ g ]$ and $e+|I|$ odd we have
$$
          n-\sum_{i\in I}(n-\alpha_i)-\sum_{i\notin I}\alpha_i
                                    \ \le\ R_{l+|I|}(n)+O(M).                 \tag{6}
$$
Indeed one can maximize on the left by selecting the first $|I|$ positions. Thus the left side divided by $M$ tends to $-\infty$. This persists under any changes of $O(M)$ in $n$ and the entries of $\alpha$.

**Exact character.** As in [P, Section 2](../paired-alphabets/Paired.md#2-the-comparison-and-its-lists), a list specifies one diagram $\rho_{ijh}$ per group, with transverse character and scalar given by
$$
 \begin{gathered}
   V_{ijh}=\bigwedge^i X\otimes\bigwedge^j Y\otimes\bigwedge^h Z,\qquad
                         F_{ijh}=m-i+j-h,\\
       \mathbf S_{\rho_{ijh}} V_{ijh},\qquad
       s_{\sigma_{ijh}}[A_{F_{ijh}}],\qquad A_F=(1,q,\ldots,q^{F-1}).
 \end{gathered}                                                               \tag{7}
$$
The scalar shape $\sigma$ is $\rho$ in symmetric parity $l+i+j+h$ even, $\rho'$ in exterior parity. Each group uses $|\rho|$ sites. Use all nonzero spaces $V$, so the lengths $F_{ijh}$ are uniformly $a+o(a)$. The new multiplicity is the coefficient at the three targets, $n$ sites and scalar index $B-l$, in the sum of the list products multiplied by
$$
  \frac{1-q}{P_X}\
  \frac{\prod_{x,y}(1-xy)\prod_{x,z}(1-z/x)\prod_{y,z}(1-yz)}
       {\prod_y(1+y)(1+qy)\prod_z(1+z)(1+z/q)},\qquad
                         P_X=\prod_x(1+x)(1+x/q).                            \tag{8}
$$
Lowercase variables range over their respective alphabets. This is a finite-degree identity for each $l$. Indeed before transposition the binary, positive and deficit alphabets need total length at most $2+h_{l+1}+n-2-h_l\le n$ for $l>0$ and $2+h_1\le n$ otherwise. Use the [mixed character identity](../mixed-center/Mixed.md), then [transposition](../column-profile/Profile.md#3-transposition-and-moving-the-circles). Splitting the positive alternant gives $\prod(1-z/x)$. Empty alphabets give unit products.

For the old term decrease $n$ and each part of $\beta$ by one and increase all lengths by one. Call group $000$ empty with count $k$. Group $0l0$ is pure with count $r$, equal to $k$ when $l=0$. Its character is $(\det Y)^r$. The old pure count $r-1$ matches the new count $r$ with the same transverse multiplicity, and all old terms so arise. The ratio of old to new pure scalars is
$$
                       \frac{1-q^r}{1-q^{f+1}},                               \tag{9}
$$
zero for $r=0$. This is the consecutive complete function ratio. If $l>0$, $r\le|\beta|=O(M)$.

**The two sets of groups.** Call $j+h>0$ the boundary groups. Those with $j=h=0$ are fixed in number. Expand only the second fraction of (8). Each term has sign $(-1)^u$, shift $q^{b_1-a_1}$ and character
$$
 \begin{aligned}
    &h_{a_0}(Z)h_{a_1}(Z)h_{b_0}(Y)h_{b_1}(Y)
       s_\gamma(X^\vee)s_{\gamma'}(Z)s_\mu(X)s_{\mu'}(Y)e_w(Y\otimes Z),\\
    &v=|\gamma|,\quad z_0=|\mu|,\quad
              u=a_0+a_1+b_0+b_1+v+z_0+w,\qquad
                  \ell(\gamma),\ell(\mu)\le g .
 \end{aligned}                                                               \tag{10}
$$
Here $h_i,e_i$ on alphabets denote complete and elementary functions. This expansion uses dual Cauchy twice. We call $u=0$ unsigned. The boundary groups use at most $C_1 M$ sites since each uses a letter of $Y$ or $Z$. Also $u\le C_1 M$. These bounds are independent of the ranks of $Y,Z$.

Fix the boundary diagrams and (10), setting the sign aside. After projecting their character to $\beta,\tau$ denote the remaining $X$ character by $U$. The fixed groups with the first fraction of (8) must give some $X$ label $\lambda^0$ contributing to $\alpha$ after tensoring by $U$. It differs from $\alpha$ by $O(M)$ in each position by Pieri and dual Pieri. In particular all relevant labels are polynomial. The fixed site count differs from $n$ by $O(M)$. We use the same conditioning on the old side with the pure shift (9).

## 3. A conditional estimate on a fixed alphabet

Write $q=e^{-x}$, $L=1/x$ at a positive real radius, and $A_\infty=(1,q,q^2,\ldots)$. On the boundary diagrams alone put
$$
 \begin{aligned}
     D_\rho^0&=\sum_{j+h>0} N(\sigma_{ijh}),\qquad
                     N(\sigma)=\sum_i(i-1)\sigma_i,\qquad
     Q_\rho(x)=\prod_{j+h>0}s_{\sigma_{ijh}}[A_\infty],\\
     F(x)&=\left(\prod_{j\ge1}(1-q^j)^{-1}\prod_{j\ge0}(1+q^j)\right)^{2^{g-1}},
               \qquad U_\rho(x)=e^{Bx} F(x) Q_\rho(x).
 \end{aligned}                                                               \tag{11}
$$
A base takes all the groups in (7), with the fixed groups giving the conditional label $\lambda^0$ and the prescribed remaining site count, omitting the first fraction in (8). Write $Q(q)$ for the actual new scalar product including $q^{b_1-a_1}$, $E_0$ for its initial exponent and $\zeta=\rho_{100}$ padded to $g$ rows. For $\delta,\epsilon>0$ use the tests
$$
          D_\rho^0\le(1-\delta)B,\qquad
           k,\zeta_g\ge\epsilon M,\qquad B-l-r-E_0\ge\epsilon B .                \tag{12}
$$
For such a list let $x_\ast=1/L_\ast$ minimize $e^{(B-l-r)x}Q(e^{-x})$, let $q_\ast=e^{-x_\ast}$ and $V_\ast=(q\partial_q)^2\log Q(q_\ast)$. Define
$$
    G=\mathcal C_0 \frac{(1-q_\ast)q_\ast^{-(B-l-r)}Q(q_\ast)}
                                 {\sqrt{2\pi V_\ast}} .                       \tag{13}
$$
Use the following multiplier at $q_\ast$, where $H_i=\zeta_i+g-i$, $u_i=q^{H_i}$, $v_0=q^k$ and $T_0=q^m$.
$$
     \mathcal C_0=\prod_{i=1}^g
                  \left(\frac{d_i(1-v_0)}{(1-T_0)(1-u_i v_0)}\right)^2,
             \qquad d_i=
                \begin{cases}u_i-T_0,&e=0,\\1-T_0u_i,&e=1.\end{cases}         \tag{14}
$$

**Lemma 3.** Condition as at the end of Section 2. Set aside the external sign and the multiplicity of $\alpha$ in $U\otimes\mathbf S_{\lambda^0}X$. The absolute difference of new and old conditional coefficients is at most $\exp(o(M))U_\rho(x)$ at any $L\asymp M$. If the first test of (12) holds for fixed $\delta>0$, for every sufficiently small fixed $\epsilon>0$ the difference equals $1+o(1)$ times the sum of (13) with the fixed group multiplicities over (12). This sum is at least
$$
                           e^{-o(M)}\inf_{x>0}U_\rho(x).                       \tag{15}
$$
On retained lists $L_\ast\asymp M$, $V_\ast\asymp M^3$ and $\mathcal C_0\asymp1$. All estimates are uniform for fixed bounds along the chosen subsequence.

Here and below an exponential loss means a factor $e^{-\kappa M}$ for some fixed $\kappa>0$ that can depend on fixed tolerances. Polynomial losses are $\exp(o(M))$.

**Scalar bounds.** For a boundary list the finite product differs at real $L\asymp M$ from $Q_\rho$ by $\exp(o(M))$, by the hook-content formula
$$
         s_\sigma[A_F]=q^{N(\sigma)}
                    \prod_{b'\in\sigma}\frac{1-q^{F+\operatorname{ct}(b')}}
                                                 {1-q^{\operatorname{hook}(b')}}.
                                                                                \tag{16}
$$
Indeed every content exponent is at least $a-o(a)$, and there are $O(M)$ boxes. This works for both orientations with the same shapes. For the old pure factor use (9). The shifts $b_1-a_1$ and $l$ are $O(M)$. After the initial power the boundary log derivatives of orders $i=1,2,3$ cost $O(M^{i+1})$ on the disk of radius $x/2$ by (16). The individual factors have nonnegative coefficients before any signs.

On the fixed groups split into individual subset counts by evaluating $X=1^g$. At each symmetric subset its scalar of order $s$ is bounded by $\prod_{j=1}^s(1-q^j)^{-1}$, and at an exterior subset by this times $q^{\binom s2}$. The respective upper bounds independent of $s$ are the two factors inside the parentheses of (11). This follows by summing the exterior series and taking the infinite product in the symmetric case. Each parity has $2^{g-1}$ subsets. The same bounds apply to individual rows of the transverse diagrams via Pieri, using columns of the scalar diagram in exterior parity. There are polynomially many fixed lists and their dimensions are polynomial. Expanding $P_X^{-1}$ at zero at the required degrees costs a polynomial, including $q^{-O_g(a)}$ since $a/M=O(\log a)$. This proves the first bound of the lemma.

At each fixed $L\asymp M$ the following departures incur exponential losses from the individual upper bounds.
$$
 \begin{array}{ll}
    s\le C_2 L &\text{at a symmetric subset},\\
    |s/L-\log 2|\ge\eta &\text{at an exterior subset}.
 \end{array}                                                                  \tag{17}
$$
Here $C_2$ is any fixed constant and $\eta>0$ is fixed. For the first use the missing product tail. For the second use the successive ratios $q^s/(1-q^{s+1})$ of the infinite exterior terms. Conversely, for $s/L\to\infty$ in symmetric parity or $s/L\to\log 2$ in exterior parity, the loss is only $\exp(o(M))$. The finite lengths preserve this last assertion for $s=O(a)$ since the missing content factors cost at most $O(a e^{-(a-o(a))/L})=o(M)$ in the log for these counts.

On the first test in (12) let $x_\rho=1/L_\rho$ minimize $U_\rho$. We have $L_\rho\asymp M$. Indeed the mean of $F$ is of order $L^2$ and the mean of $Q_\rho$ is between $D_\rho^0$ and $D_\rho^0+C_1 ML$ by (16). Here mean refers to minus the log derivative in $x$. The variance, the second log derivative, is of order $M^3$ on this range by the factors of $F$ at levels $[L,2L]$ and the upper bounds from geometric sums. These facts also give uniqueness.

For a base passing (12), every fixed exterior row count is $O(M)$ by the initial cost, and one fixed symmetric row has length comparable to $a$, since only $O(M)$ sites are outside the fixed groups. We use [Fixed columns, Section 3](../fixed-columns/Fixed.md#3-scalar-estimates), called F below. The long row gives mean above the initial cost of order $L^2$ and variance of order $L^3$ at $L\asymp M$. Indeed it supplies all but boundedly many hook lengths in $[L,2L]$. All fixed groups have bounded hook multiplicities. Bracket the residual $B-l-r-E_0$ by taking small and large fixed multiples of $M$ for $L$, using the additional upper bound $C_1 ML$ for the boundary mean above its initial power. This proves the claims about $L_\ast,V_\ast$, and (14) gives the multiplier bounds. In particular on the small central arc $|\arg q|\le L_\ast^{-7/5}$ the usual Gaussian coefficient estimate applies to $(1-q)q^r Q(q)$, by the third derivative bound $O(M^4)$. On $|q|=q_\ast$ the normalized modulus of the long fixed group is at most
$$
                C_3\exp\{-c_3 M\min(1,M^2(\arg q)^2)\}                         \tag{18}
$$
by F (11). The same bounds hold on any fixed range $L\asymp M$ for such products.

**Attaining the bound.** At $x_\rho$ give each exterior subset the nearest integer to $L_\rho\log 2$. The site and coordinate constraints left for the symmetric vertices admit a real solution with every count divided by $M$ tending to infinity. To see this, the convex hull of the symmetric vertices of the unit cube is given by the coordinate bounds and the inequalities that the sum of coordinate distances to each exterior vertex be at least one. Indeed a linear functional maximized at an exterior vertex loses at least its smallest absolute coefficient by these inequalities, and a neighboring symmetric vertex attains this loss. Apply the description after setting aside a common count $M b_0'$ at every symmetric vertex for some sufficiently slowly growing $b_0'\to\infty$. The required margins follow from (5)–(6) with the allowed $O(M)$ changes.

Here is a rounding justification. Minimize the sum of squares on the feasible real arrays with these lower bounds and assigned exterior counts. Within each group the entries are weakly decreasing under moves of a letter to an earlier position. Indeed if one pair had the reverse strict inequality, some other pair for those two positions would have a strict forward inequality by the prescribed ordered degrees. Equalizing both pairs by the same small amount preserves feasibility and decreases the sum of squares. Round down the nonempty nonsingleton counts. If the leftover degrees for the singletons are out of order at adjacent positions, a positive integer level of the rounded counts has a strict drop there. Subtract one from that whole level, meaning the subsets whose counts reach it within the group. This decreases the violation without increasing any other since that level is closed under earlier moves. All initial errors are bounded, so only boundedly many corrections are needed. Assign the remaining degrees to the singletons and balance the sites at the empty group. These last groups have room by the chosen counts. The adjustments still leave every symmetric count much larger than $M$ and every exterior count within $O(1)$ of $L_\rho\log 2$.

Order the subset basis in each group by decreasing final count, breaking ties compatibly with earlier moves. Each initial segment is stable under upper triangular matrices. Thus the diagram of these counts has a highest weight vector giving exactly its assigned degrees, by taking products of the initial exterior powers for its columns. Tensoring produces $\lambda^0$. By F (12) and its transpose the scalar cost of passing from individual rows to these diagrams is $\exp(o(M))$. Only boundedly many hook and content factors remain after cancellation, and the initial powers differ by $O(a)$. Consequently at $x_\rho$ this base attains $U_\rho$ within $\exp(o(M))$, including the shifts and $q^r$.

For detail on passage to its own minimizing radius, the log of $e^{(B-l-r)x}Q(e^{-x})$ lies below $\log U_\rho(x)+o(M)$ on a fixed relative neighborhood. At $x_\rho$ it is within $o(M)$ of that bound, so by convexity its derivative is $o(B)$. Use displacements $\pm\eta/M$ and then let $\eta$ tend to zero, using the variance upper bound for $U_\rho$. The long row contributes $\gtrsim B$ to the mean above the initial power there, so $B-l-r-E_0\gtrsim B$. By the lower variance bound the minimizing radius moves by $o(1/M)$ in $x$, with log loss $o(M)$. This proves (15) for the stated positive sum.

## 4. An exponentially accurate inverse

We finish the proof of Lemma 3. An exponentially small additive error in the inversion of $P_X$ suffices even after the subexponential losses in (15). We give details. All radii in this section obey $L/M$ in a fixed compact subinterval of $(0,\infty)$ large enough for $L_\rho,L_\ast$ and the small displacements used below.

**Inverting on the fixed letters.** At fixed combined site count take the polynomial of the empty and $100$ groups multiplied by the $X$ alternant, before dividing by $P_X$. Write $H_i$ for the shifted exponents in any order. Then $k$ is the remaining site count after subtracting $\sum_i H_i-\binom g2$. The coefficient has the form $\mathcal B\Delta$ of [F (21)–(22)](../fixed-columns/Fixed.md#7-a-finite-inverse-in-either-parity), with
$$
               \Delta=\prod_{i<j}(u_j-u_i),\qquad u_i=q^{H_i}.
$$
The factor $\mathcal B$ is symmetric and consists of the empty scalar and the individual singleton scalars with bounded shifts in lengths and counts, a factor $q^{O_g(a)}$ and boundedly many geometric factors or their inverses. In particular its real upper bound is the corresponding subset bound times a polynomial, also when two shifted exponents coincide. Directly from the consecutive scalar ratios in F (26), after conjugating by $\mathcal B$ multiplication by the $i$th letter shifts $u_i\mapsto u_i/q,\ v_0\mapsto qv_0$, with coefficient
$$
  \begin{cases}
   \displaystyle\frac{q^g(1-u_i)}{u_i-T_0 q^{g-1}}\frac{1-T_0 v_0}{1-qv_0},
                                                                     &e=0,\\[5pt]
   \displaystyle\frac{1-u_i}{1-T_0 u_i q^{-g-1}}\frac{v_0-T_0}{1-qv_0},
                                                                     &e=1.
  \end{cases}                                                                  \tag{19}
$$
Form the resulting operator $\mathcal P$ for the product $P_X$. On replacing shifts and bounded powers of $q$ by one, keeping $u_i,v_0,T_0$ fixed, the operator becomes multiplication by $\mathcal C_0^{-1}$ in (14).

Retain indices $k,H_i\ge\epsilon M$ and impose an upper bound $C_4 M$ on $k$ in exterior parity of the empty group and on all $H_i$ in exterior parity of the singleton group. Choose $\epsilon$ small and $C_4$ large, also allowing bounded changes to all cuts. For the approximation to the quotient use zero elsewhere and use $\mathcal B\Delta\mathcal C$ on the retained indices, with
$$
         \Delta\mathcal C=\mathcal C_0
            \sum_{j=0}^{J-1}(-\mathcal E\mathcal C_0)^j\Delta,\qquad
         \mathcal E=\mathcal P-\mathcal C_0^{-1},\qquad J=\lfloor\eta M\rfloor .
                                                                                \tag{20}
$$
Here $\eta>0$ will be sufficiently small. These are analytic coefficients on the indicated annulus of $q$.

**Uniform operator estimates.** On the cuts and the chosen radii $|v_0|,|u_i|$ are bounded away from one on the low side, $|T_0|=o(1)$ and for $e=0$ the $|u_i|$ are bounded away from zero. Use slightly enlarged circular disks, annuli for the $u_i$ when $e=0$, still satisfying these strict margins. For $T_0$ use a fixed sufficiently small disk. All coefficients in (19) and both $\mathcal C_0,\mathcal C_0^{-1}$ are uniformly bounded there.

For $|\arg q|\le1/M$ one application of $\mathcal E\mathcal C_0$ between nested domains separated by $s$ has norm at most $C_5/(Ms)$ in supremum norm when $s\ge C_5/M$. Indeed each shift in the fixed product moves its arguments by $O(1/M)$ and its multiplier changes from the limiting one by $O(1/M)$, so use the Cauchy derivative estimate between the domains. For $j$ applications take $j$ equally spaced domains within a fixed enlargement. Thus the $j$th power applied to $\Delta$ costs at most $C_6(C_6j/M)^j$ for $j\le J$. With $\eta$ small this is exponentially small at $j=J$, and its sum for $1\le j<J$ is $O(1/M)$ by comparison with $C_6^2(j/M)2^{1-j}$. On the entire $q$ circle all shifted moduli over $J$ iterations change by factors $e^{O(\eta)}$. Merely bounding the factors in the expanded operator gives $C_7^{J+1}$ with $C_7$ independent of sufficiently small $\eta$.

The expressions before division by $\Delta$ are alternating, since the conjugating array is symmetric and the factors commute. For commutation in (19), the coefficient is a product of a function of $u_i$ and a common function of $v_0$, so either order of two different shifts gives the same factors. Division by the finitely many differences costs a bounded factor on a smaller domain. For close arguments apply the maximum principle on a small circle about one argument, for separated ones divide directly. Successive divisions preserve divisibility on the remaining diagonals by continuity. The same estimates hold for first derivatives on a further smaller domain. Hence on $|\arg q|\le1/M$
$$
     \mathcal C=\mathcal C_0+O(1/M),\qquad
     \mathcal P(\Delta\mathcal C)-\Delta
                     =-(-\mathcal E\mathcal C_0)^J\Delta=O(e^{-c_4 M}) .        \tag{21}
$$
On all angles the bounds are $\exp(O(\eta M)+O(1))$ with implied constant independent of small $\eta$.

**Cost of the residual.** Evaluate first on $L=L_\rho$. Multiply the proposed quotient back by $P_X$, and then extract the desired coefficient of the error divided by $P_X$ by expansion at zero. At the required degrees this last division costs a polynomial, including all Laurent shifts. Only bounded index changes occur in the multiplication back. When a cut intervenes or an index is outside, the corresponding real scalar estimates lose exponentially by (17), even allowing bounded shifts. Choose the lower and upper cuts to ensure this at $L_\rho$. At interior indices the error on $|\arg q|\le1/M$ has the exponential loss in (21). At other angles some fixed subset has count comparable to $a$ since the number of fixed sites is $\sim a$. An exterior count of this order loses exponentially. A symmetric one gives (18) from its long rectangle, also for the bounded shifts in $\mathcal B$. For the other fixed groups use the scalar row estimate (18) or sum over individual subset counts in the monomial expansion. The boundary factors have modulus bounded by their real values. All counts and monomial choices in the fixed part cost only a polynomial. Take $\eta$ small enough that the off-arc losses and the cut losses dominate $\exp(O(\eta M))$. This proves a total error at most $e^{-\kappa M}U_\rho(x_\rho)$ for some $\kappa>0$ on each side. In this argument the expansion at zero after multiplication back uses only the fixed alphabet and hence requires no change of letter circles.

**The scalar index cut.** We can now divide out the alternant and use ordinary Schur labels. The factor $\mathcal C$ multiplies each retained singleton and empty scalar product. All cuts can be made on the new base by the bounded-shift estimate just proved. In particular replacing $H_g$ by $\zeta_g$ is exact. We justify discarding bases with $B-l-r-E_0<\epsilon B$ at exponential cost. At $x_\rho$ any fixed exterior row above $C_4 M$ has the loss (17). Otherwise a fixed symmetric row has length comparable with $a$, hence the mean above the initial cost at $x_\rho$ is at least $c_5 B$ for a fixed $c_5>0$ independent of small $\epsilon$. The same holds at $x_\rho+s/M$ for small fixed $s>0$. The old initial power is unchanged since the pure scalar is symmetric. The exponent $B-l-E_0$ is at most $\epsilon B+O(a)$. For $\epsilon<c_5/3$ integrating the log derivative therefore gives an exponential saving on moving to $x_\rho+s/M$. The uncorrected real bound at $x_\rho$ is $\exp(o(M))U_\rho(x_\rho)$. Analyticity on the annulus allows this change of radius, with the global cost of $\mathcal C$ absorbed by taking $\eta$ smaller. For $B-l-r-E_0\ge\epsilon B$ the upper count cuts are redundant by the exterior initial costs on increasing $C_4$.

**Matching orientations.** At the minimizing radius of a remaining base, on the central arc, (9) gives new minus old equal to the new scalar times $q^r(1+o(1))$ before the correction. Indeed the other lengths cost $O(e^{-(a-o(a))/L_\ast})$ in relative change by telescoping along boundedly many fixed rows or columns and using (16) on $O(M)$ boundary boxes. This is $o(q_\ast^r)$, since $r=O(M)$ for $l>0$ and for $l=0$ we have $r=k\le n-\alpha_1+O(M)\le(1-\xi')a$ for some fixed $\xi'>0$. The latter inequality follows from the fixed label and the number of nonempty sites required by its first row.

The correction changes on this arc by $O((q_\ast^m+{\bf1}_{l=0}q_\ast^k)/M)$ by (20)–(21) and the derivative bounds. Indeed $T_0$ changes to $qT_0$, and $v_0$ changes to $v_0/q$ only if $l=0$. This too is $o(q_\ast^r)$. The correction itself equals (14) at the real point up to $o(1)$ since $aL_\ast^{-7/5}\to0$. From the central arc to $1/M$ use (18) against the bounded correction and $q_\ast^{-r}=a^{O(1)}$. Farther out use (18) against $\exp(O(\eta M))$, decreasing $\eta$ if necessary. Thus the ordinary Gaussian integral gives (13) with uniform relative error $o(1)$. The discarded exponential errors are negligible by (15). This proves Lemma 3.

## 5. Pairing all boundary groups

We now use the pairing estimates of [P, Sections 4–6](../paired-alphabets/Paired.md#4-pairing-the-extra-groups). We describe the full changes because the rank of $Y$ can grow. In particular we never majorize its contribution by a polynomial in that rank raised to the boundary degree.

**Projection.** For each $U$ in Section 2 use
$$
       \sum_{\lambda^0} [\mathbf S_\alpha X:U\otimes\mathbf S_{\lambda^0}X]
                \dim\mathbf S_{\lambda^0}X
                    =\dim\mathbf S_\alpha X\,\dim U .                           \tag{22}
$$
This is adjunction, since every constituent of $U^\vee\otimes\mathbf S_\alpha X$ is polynomial by the lower margin on $\alpha_g$. The dimensions outside $\dim U$ have polynomial bounds in $a$ because $g$ is fixed. Thus in estimates independent of $\lambda^0$ we may evaluate $X=1^g$ up to polynomial factors in both directions. The projections to $\beta,\tau$ stay exact.

For each $(j,h)$ with $j+h>0$, set $W_{jh}=\bigwedge^j Y\otimes\bigwedge^h Z$. At $X=1^g$ the space $V_{ijh}$ is a sum of copies of $W_{jh}$ indexed by $i$-subsets. Branch the Schur functor over the sum and pair subsets by toggling the first position. They have opposite parities. Use the infinite alphabets of (11) at this stage. For each pair multiply the transverse characters on $W_{jh}$ and sum over the two labels giving an output $\omega$. The scalar becomes
$$
       J_\omega(x)=\sum_{\xi,\pi} c_{\xi\pi}^\omega
                        s_\xi[A_\infty]s_{\pi'}[A_\infty]
                    =\prod_{(i,j)\in\omega}
                         \frac{q^{i-1}+q^{j-1}}{1-q^{\operatorname{hook}(i,j)}} .
                                                                                \tag{23}
$$
These are the Littlewood–Richardson coefficients. The product follows by setting $q^F=-1$ in the polynomial identity (16), so $J_\omega=J_{\omega'}$. The sum over the unsplit diagram before pairing is the product of the individual ordinary or transposed scalars by the direct sum branching rule. This is valid for all the present spaces since the lengths of fitting labels on the copies sum to at most the total dimension. The calculation uses only nonnegative multiplicities.

For $u=0$ let $\Omega$ be all the paired labels together. Denote by $m_\Omega$ the multiplicity of $\beta,\tau$ in $\prod\mathbf S_\omega W_{jh}$. Set
$$
           U_\Omega(x)=e^{Bx}F(x)\prod_{\rm pairs}J_\omega(x),\qquad
           \mathcal R=\sum_\Omega m_\Omega\inf_{x>0}U_\Omega(x).                \tag{24}
$$
It is positive by putting $\beta$ and $\tau$ on one pair each at $(1,0)$ and $(0,1)$, omitting absent diagrams. As in P, a path records both original diagrams and the labels on the copies and pairs, with multiplicity given by branching and projection. At fixed original diagrams its total multiplicity is $\dim U$. At fixed $\Omega$ the sum of $U_\rho(x)$ over its paths with multiplicity is $m_\Omega U_\Omega(x)$. This comparison uses the same $x$ throughout the paths for that $\Omega$.

**Radius and mass.** The total pair size is at most $C_1 M$. The initial exponent of a factor (23) is the sum of $\min(i-1,j-1)$ over its boxes, at most $|\omega|^{3/2}$. Thus their total is $o(B)$. By the same mean and variance bounds as for (11), $U_\Omega$ has a unique minimizer $x_\Omega=1/L_\Omega$ with $L_\Omega\asymp M$. Indeed each numerator after extracting the initial power is $1+q^{|i-j|}$ and adds $O(L)$ to the mean and $O(L^2)$ to the variance. On this scale the log second derivatives of $U_\Omega$ and $U_\rho$ lie between fixed positive multiples of $M^3$.

Use the path weights at $x_\Omega$. For each fixed $\eta_0>0$, except for an exponentially small fraction,
$$
                        |(\log U_\rho)'(x_\Omega)|\le\eta_0 B .                \tag{25}
$$
For paths exceeding the right side with positive derivative, move to $x_\Omega+s/M$ with small fixed $s>0$. They gain at least $\eta_0 s M$ in the log by convexity, whereas the total gains at most $C_8 s^2 M$. Use $-s$ for the other sign. Since the mean of $F$ is bounded below by a fixed positive multiple of $B$, for sufficiently small $\eta_0$ we get $D_\rho^0\le(1-4\delta)B$ for some fixed $\delta>0$. Taking $\eta_0\to0$ slowly on a fraction $1-o(1)$, we also have $\inf_x U_\rho(x)\ge e^{-o(M)}U_\rho(x_\Omega)$ by the variance bounds. Therefore by (15) and (22) the unsigned sum $\mathcal B_0$ of (13) with full transverse multiplicities at the stronger thresholds $2\delta,2\epsilon$ in (12) satisfies
$$
                               \mathcal B_0\ge e^{-o(M)}\mathcal R.            \tag{26}
$$
Choose $\epsilon$ sufficiently small for Lemma 3 also at these thresholds and at $\delta/2,\epsilon/2$. The path lower bound applies only to the indicated good paths, which suffices by positivity and the uniform lower bound for each contributing $\lambda^0$.

**Three marked pairs.** Mark the pairs containing the empty subset of $X$ at $(j,h)=(1,0),(0,1),(1,1)$ whenever present. They correspond to $Y,Z,Y\otimes Z$. In the absolute path calculation for (10) at $X=1^g$ the two $X$ factors contribute $\dim\mathbf S_\gamma X\,\dim\mathbf S_\mu X$, polynomial in $u+1$. Insert the remaining factors in their respective marked pairs by multiplication after pairing. The resulting final labels still have precisely the form in (24). With these extended paths there exists $r_1>1$ such that for each $\Omega$, at $x_\Omega$ and on a fixed relative neighborhood,
$$
            \sum_{\rm paths} r_1^u U_\rho(x)\ \le\
                                     C_9 m_\Omega U_\Omega(x).                 \tag{27}
$$
Here multiplicities and the two dimensions are included, and the omitted monomial shift has bounded real cost. To verify (27), bound $s_{\gamma'}$ and $s_{\mu'}$ by products of at most $g$ elementary functions each. On each of the first two marked pairs there are thus $g$ vertical and two horizontal strips, and on the last just one vertical strip. For either strip direction the sum of reverse Pieri ratios of (23), weighted by $r_2^{\text{strip size}}$, is bounded for some common $r_2>1$. This is [P (15)–(16)](../paired-alphabets/Paired.md#5-uniform-bounds-for-the-paired-sums). Briefly the coefficients are log concave from constant term one by exchanging a component in two tableau chains. The sum at one is at most $q^{-|\omega|}$ by adding to both alphabets a letter of value $q^{-1}$. Thus the tail is uniformly geometric, also on every remaining subshape. Iterate this a bounded number of times and decrease $r_2$ to $r_1$ to absorb the dimensions and polynomial number of degree choices. This argument applies also to $W_{11}$ of unbounded dimension.

For any fixed $\eta_1>0$, (27), (22) and Lemma 3 make the total absolute cost of terms with $u>\eta_1 M$ exponentially small relative to $\mathcal R$. The same conclusion holds if $D_\rho^0>(1-\delta)B$ by the negative displacement in (25), now using (27) at the displaced radius. Indeed the mean of $F$ alone exceeds $4\delta B$ on the original range of $x_\Omega$ after decreasing $\delta$. The same estimates apply to sums of retained positive leading weights since one can evaluate the infimum in (13) at any of these radii.

## 6. Concentration on the three marked groups

Use the unsigned sum at the weaker thresholds $\delta/2,\epsilon/2$. Its value is $(1+o(1))\mathcal B_0$. Indeed the change in the first threshold costs exponentially little by (25), and for the other tests use Lemma 3 twice on the same conditional differences. We localize the following quantities on this weaker set. In the table an infinite limit means a lower bound by any fixed constant. Departures by any fixed tolerance cost exponentially little relative to $\mathcal R$.
$$
 \begin{array}{c|cc}
       & k/L_\ast & \zeta_i/L_\ast\quad(1\le i\le g)\\ \hline
    e=0&+\infty&\log 2\\
    e=1&\log 2&+\infty
 \end{array}                                                                  \tag{28}
$$
For the scalar shapes $\chi_Y,\chi_Z,\chi_P$ of $010,001,011$ there is $\Delta_0>0$ such that with the same precision
$$
                \max\{\ell(\chi_Y),\ell(\chi_Z),\ell(\chi_P)\}
                           \le(\log 2-\Delta_0)L_\ast .                         \tag{29}
$$
Use empty shapes for absent groups.

For (28), assign to each path out of the original diagrams the fraction of the weight given by its multiplicity divided by $\dim U$ in (22), whenever that dimension is positive. The change of radius from $x_\Omega$ to $x_\ast$ can be restricted to $|x_\ast-x_\Omega|\le\eta_2/M$ for arbitrarily small fixed $\eta_2>0$. Indeed outside this range evaluating the objective of (13) at $x_\Omega$ loses an exponential factor on returning to its infimum, by the long row variance between the radii. The upper bound at $x_\Omega$ is valid after summing over fixed labels and bases by (22) and the scalar bounds. Consequently (17) gives (28).

For (29) each specified group has a single copy before pairing. At fixed $\Omega$ its scalar diagram $\chi$ has ordinary component weights in (23), after transposing the pair label if needed. In detail for the resulting label $\pi$ the weights are proportional to $s_\chi[A_\infty]s_{\pi'/\chi'}[A_\infty]$. The proof of [P (19)–(20)](../paired-alphabets/Paired.md#6-where-the-unsigned-mass-lies) bounds the probability of height $H_0$ by
$$
      e^{o(M)}\,\frac{e_{H_0}[A_\infty] h_{R-H_0}[A_\infty]}
                                   {J_{(1^R)}(x_\Omega)},\qquad R=\ell(\pi),
                                                                                \tag{30}
$$
for $R\gtrsim M$. This follows by separating the first column of a tableau and dropping its comparisons to the rest. The hook product (23) bounds the log loss from this separation by $O(1)+O(\sum_{i\le R}\pi_i/(R-i+1))=O(\log M)$. The consecutive ratio of the numerator in (30) is
$$
                          \frac{q^{H_0}(1-q^{R-H_0})}{1-q^{H_0+1}} .
$$
Since $R/L_\Omega$ is bounded, this ratio is bounded strictly below one for $H_0/L_\Omega$ above $\log 2-3\Delta_0$ for sufficiently small fixed $\Delta_0>0$. The tail above $\log 2-2\Delta_0$ is exponentially small, and empty if $R$ is too small. Transferring to the individual radii proves (29) for all three groups. We call weaker lists satisfying (29) and (28) to sufficiently small fixed tolerance typical.

## 7. Returning to the exact multiplicities

By (27) restrict (10) to $u\le\eta_1 M$ and the first test of (12). Choose $\eta_1$ small later. Apply Lemma 3. We first sum its leading weights $G$ with signs, and simultaneously bound their absolute sum to justify use of the relative errors. The tests and $G$ depend on the actual group diagrams and shifts, so summing over intermediate labels gives the full transverse multiplicity. From now on no dimension projection is used in the identity of multiplicities.

**Rearranging the terms.** Fix a receiving unsigned list with empty count $k$, singleton label $\zeta$ on $X$, and transverse diagrams $\theta_Y,\theta_Z,\theta_P$ on $Y,Z,Y\otimes Z$ in the three marked groups. On a reverse path to the original signed list, only these four diagrams and the empty count change. Denote the original diagrams by $\rho_X,\rho_Y,\rho_Z,\rho_P$. Put $a'=a_0+a_1$, $b'=b_0+b_1$. The reverse multiplicity factor is
$$
 \begin{aligned}
 &\left(\sum_\lambda c_{\lambda\mu}^{\zeta}\,c_{\lambda\gamma}^{\rho_X}\right)
       [s_{\theta_Z}]s_{\rho_Z}s_{\gamma'} h_{a_0}h_{a_1}
       [s_{\theta_Y}]s_{\rho_Y}s_{\mu'} h_{b_0}h_{b_1}\\
 &\hspace{35mm}\cdot{\bf1}_{\theta_P/\rho_P\ {\rm vertical\ of\ size}\ w}.
 \end{aligned}                                                               \tag{31}
$$
The two bracketed coefficient operations act only on their own products. All diagrams must fit their transverse spaces. The original empty count is
$$
                             k+a'+b'+2z_0+w .                                 \tag{32}
$$
The original pure count changes by the same amount when $l=0$, decreases by $b'+z_0$ when $l=1$ and is unchanged otherwise.

Indeed in the forward direction use the adjoint of multiplication by $s_\gamma(X)$ on the singleton group, followed by multiplication by $s_\mu(X)$. Every intermediate label is polynomial by the singleton cut and $u\le\eta_1 M$. For instance each of the $v$ dual letters can lower a row by at most one. The other products use multiplication before evaluating the Schur functors on their respective spaces, including vertical Pieri on $Y\otimes Z$. This proves (31) with the exact transverse multiplicity of the receiving list. A reverse path adds $v-z_0$ boxes at the $X$ singleton and removes $a'+v,b'+z_0,w$ at the three marked groups, giving (32). In particular the two occurrences of $z_0$ in (32) are both necessary.

Every retained term gives only receiving lists at the weaker thresholds. Conversely a receiving list at the stronger thresholds admits all reverse paths of degree $u\le\eta_1 M$ in (31). Indeed each count or row changes by at most $2u$. Each change in initial cost and in $B-l-E_0-r$ is $O(uM)$, since changed boundary shapes have size $O(M)$, and the changed fixed shapes have bounded height or exterior counts $O(M)$ by (12). This includes the scalar shifts. All such shapes fit. Choose $\eta_1$ small enough for these implications.

**Scalar ratios.** Use the receiving $q=q_\ast$ and $L=L_\ast$. Up to a constant the ratio of (13) on a reverse path to its receiving value is bounded by the ratio of $q^r Q(q)$ at this point, by the infimum and the uniform estimates in Lemma 3. For bounded $u$ the two ratios agree up to a relative $o(1)$ uniformly. Indeed a bounded number of box changes affects the first and second log derivatives by $O(a)$ and $O(a^2)$ as in [P, Section 8](../paired-alphabets/Paired.md#8-returning-to-exact-multiplicities). On the boundary shapes only $O(M)$ adjacent hook changes occur per box, contributing $O(1),O(M)$ each in the two derivatives by differentiating the hook ratios. On the fixed shapes use F (12) and its transpose. Thus the two minimizing $x$ differ by $O(a/M^3)$, with log loss $O(a^2/M^3)=o(1)$. The variance ratio tends to one by the third derivative bound, and the other prefactors have fixed margins.

On any weaker list the sum of real ratios at degree $u$ including (31) is at most $C_{10}^{u+1}$. For a scalar shape $\chi$ on a boundary group of size $s\le C_1 M$, a box removal costs at most
$$
               C_{11}\frac{s}{L}\frac{f^{\chi^-}}{f^\chi},
                                                                                \tag{33}
$$
where $f$ counts standard tableaux. This is [P (25)](../paired-alphabets/Paired.md#8-returning-to-exact-multiplicities) by the hook ratios. It is summable by branching even at large rank. Bound products by ordered powers one letter at a time, transposing when necessary. Additions and deletions at the fixed singleton and empty group cost at most a fixed factor per box by their cuts and the exterior upper bounds. At fixed rank there are boundedly many choices per box on $X$. For clarity, ordered powers here majorize each of the Schur products in (31) before evaluating on the letter spaces. Thus the number of boundary letters does not appear in the estimate.

**Ratios on typical lists.** For one addition to the transverse singleton in row $i$ the scalar ratio is
$$
       \frac{q^{p_i}(1-q^{m-1+\operatorname{ct}})}{1-q^{H_i+1}}
          \prod_{j\ne i}\frac{1-q^{|H_i+1-H_j|}}{1-q^{|H_i-H_j|}},
             \qquad p_i=
              \begin{cases}\zeta_i,&e=0,\\ i-1,&e=1.\end{cases}               \tag{34}
$$
Update row lengths each time. The content is that of the added scalar box. The product differs from the Weyl dimension ratio by a factor $\exp(O_g(1/L))$ by the log derivative of $(1-e^{-y})/y$. Use reciprocals for deletions. Given any $\eta_3>0$, on typical lists with sufficiently tight tolerances in (28) and sufficiently small $\eta_1$, the first fraction and its reciprocal are at most $1+\eta_3$ throughout these paths. Indeed at the limits in (28) the fraction tends to one, and a change of $2\eta_1 M$ in any length changes the scaled length by $O(\eta_1)$. The content exponent is at least $a-o(a)$ in exterior parity, and at least $m-g$ otherwise. Both estimates are uniform.

For the reverse order in (31) remove $\mu$ and add $\gamma$. The dimension ratios telescope on any box path to each label. The sum of the ratios with the first factor in (31) is at most
$$
                  (1+2\eta_3)^{v+z_0}s_\mu(1^g)s_\gamma(1^g).                 \tag{35}
$$
For bounded degree along the limits (28) the same sum is $(1+o(1))s_\mu(1^g)s_\gamma(1^g)$. Indeed $\sum_\lambda c_{\lambda\mu}^{\zeta}\dim\mathbf S_\lambda X=\dim\mathbf S_\zeta X\dim\mathbf S_\mu X$ by adjunction, since $|\mu|\le\zeta_g$. Then use ordinary tensor multiplication for $\gamma$. The consecutive empty ratios are $(1-q^{m+k})/(1-q^{k+1})$ for $e=0$ and $(q^k-q^m)/(1-q^{k+1})$ for $e=1$. These too tend to one at bounded degrees and are at most $1+\eta_3$ at each step of (32). The Laurent and pure shifts together cost at most $e^{3u/L}$.

## 8. Three positive factors

For any of the three scalar shapes $\chi$ define at the receiving $q_\ast$
$$
       V(\chi)=q_\ast^{|\chi|},\qquad
       H(\chi)=\prod_{i=1}^{\operatorname{diag}(\chi)}
                  \frac{2-q_\ast^{i-\chi'_i}}{2-q_\ast^{\chi_i-i+1}} .          \tag{36}
$$
Here $\operatorname{diag}(\chi)$ is the number of diagonal boxes. By [P, Lemma 3](../paired-alphabets/Paired.md#7-a-transform-for-strips-on-a-geometric-alphabet), on typical lists these are the asymptotic signed removal factors for one vertical and one horizontal strip respectively on the scalar diagram. Both lie between a fixed positive constant and one. Indeed (29) keeps the subtracted quantity in the numerator below two with a fixed margin, and the total absolute logarithm is $O(|\chi|/L_\ast)$. For a fixed number of successive removals one multiplies the factors up to $o(1)$. We use also the absolute bound of that lemma on a disk of radius $r_3>1$ for all strip variables, uniform on these shapes, including their finite scalar alphabets. The hypotheses hold since $|\chi|\le C_1 M$, $L_\ast\asymp M$ and the lengths divided by $L_\ast$ tend to infinity.

The resulting signed multiplier of an unsigned weight, up to $o(1)$ in the weighted average, is
$$
 \begin{gathered}
    \boxed{\qquad
           P_e(\chi_Y)\, P_e(\chi_Z)\, K_e(\chi_P) \qquad}\\[3pt]
 \begin{array}{c|cc}
     e & P_e(\chi)& K_e(\chi)\\ \hline
     0& V(\chi)^2 H(\chi)^g & V(\chi)\\
     1& V(\chi)^g H(\chi)^2 & H(\chi).
 \end{array}
 \end{gathered}                                                              \tag{37}
$$
The two copies of $P_e$ reflect the symmetry between the singleton groups.

**Absolute summation.** Use (35) and the identity
$$
        \sum_{\gamma\vdash v,\,\ell(\gamma)\le g}
          s_\gamma(1^g)s_{\gamma'}(Z)=[y^v]\prod_{z\in Z}(1+yz)^g              \tag{38}
$$
and its counterpart on $Y$. Thus on each of $\theta_Y,\theta_Z$ we use $g$ vertical and two horizontal strips. On $\theta_P$ there is a single vertical strip. Upon transposition of the scalar diagram interchange the two strip directions. This gives exactly the exponents of (37). Choose $\eta_3$ in (35) small enough that the absolute ratio estimates, including (32) and the scalar shifts, use a factor at most $r_3^{u/2}$ per path in addition to the dimensions and strip weights. This is possible since the empty increase is at most $2u$. Hence on typical weaker lists the sum of the absolute ratios with (31), even with an extra $r_3^{u/2}$, is bounded. This applies also to ratios of (13) by Section 7.

Having fixed the typical tolerances, let $\kappa>0$ be an exponential loss constant for the exceptional weaker lists. Choose $\eta_1$ small enough for Section 7 and for $\eta_1\log(2+C_{10})<\kappa/2$. The crude bound from (33) and (26) then make the terms returning from the exceptional lists negligible relative to $\mathcal B_0$. Terms of degree greater than $\eta_1 M$ were already excluded for any fixed positive $\eta_1$. The total absolute leading weight is therefore $O(\mathcal B_0)$, justifying summation of the uniform relative errors of Lemma 3. The typical weaker lists missing the stronger thresholds have unsigned total $o(\mathcal B_0)$ by Section 6 and can also be dropped by the same absolute bound.

**Signs.** On typical stronger lists all reverse paths up to degree $\eta_1 M$ are allowed. Truncate first at a fixed degree. Along (28) the empty ratios and monomial shifts tend to one, and the singleton ratios sum to the two dimensions in (35) up to $o(1)$. Use (38) for the two alphabets. Each box of a strip is charged one minus sign by (10), including each box of the strip on $Y\otimes Z$. Apply the bounded-degree estimates of P, Lemma 3, and then remove the degree truncation by the absolute geometric bound. This yields (37). To take the average, choose the tolerances in (28) tending sufficiently slowly to zero on a set of relative mass tending to one. On the rest of the typical lists use the absolute bound with the original fixed tolerances.

We conclude that the step difference equals the sum of (13) times (37) on typical stronger unsigned lists, with full multiplicities, up to $o(\mathcal B_0)$. All three factors are bounded away from zero. The unsigned sum on these lists is $(1+o(1))\mathcal B_0>0$, so the difference is positive. A sequence of nonpositive steps would have a subsequence giving this contradiction. This proves Theorem 2.
## 9. Checks and scope

The [two-boundary extraction](extract.txt) agrees with the unsplit character at 250 coefficient positions. In particular take $a=9$, $b=10$, $B=25$ and $h=(6,4,3,3,1)$. Keeping the first column as deficits, the next three as $X$ and the last as $Z$ gives $S=463157$ and $T=2488854$. This checks the finite identity independently of the asymptotic hypotheses.

The [inverse test](inverse.txt) compares (20) to direct alternating coefficients of the quotient in rank two. At $q=96/97$, using twelve terms gives absolute error below $2.1\cdot10^{-13}$ in each of four tests after division by the original positive coefficient. The [projection test](pairs.txt) checks the dimension calculation and (23) together at four choices of the ranks. The [path test](regroup.txt) checks (31)–(32) as character identities, including cases with all three mixed factors present.

The [internal review](REVIEW.md) gives the ranges and limitations of the checks. They do not prove the asymptotic estimates. The argument uses fixed $g$, a bound of order $M$ on both diagrams and the strict margins in (6). At the remaining distances in (3) the symmetric counts can no longer be prescribed freely on the scale $M$, so (28) and the sign calculation need further analysis.
