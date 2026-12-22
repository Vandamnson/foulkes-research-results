# Complementary pairs in ordinary Foulkes multiplicities

Research draft of 22 December 2026. This argument and its earlier inputs await independent mathematical review. The unrestricted conjecture remains open.

## 1. From odd to even rectangles

In characteristic zero let $\lambda=(ab-B-p,B,\nu)\vdash ab$, $p=|\nu|$ and $h_i=\nu'_i$, padding by zeros. Write
$$
 \begin{gathered}
  S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
  M=\sqrt B,\quad H=\max\{M,a/\log a\},\\
  D_j(n)=\sum_{i\le j}(n-2-h_i),\qquad t_j=\sum_{i>j}h_i,\qquad
  R_j(n)=n-D_j(n)-t_j .
 \end{gathered}                                                               \tag{1}
$$
We assume $\ell(\lambda)\le a$ since the source vanishes otherwise. For $n\ge a$, $D_j(n)+t_j$ is the number of boxes in the symmetric difference of $\nu$ and the rectangle of height $n-2$ and width $j$.

**Theorem 1.** Fix an integer $d\ge0$ and $A>0$. There are $C,a_0$ such that for $b\ge a\ge a_0$ and any integer $c\ge0$, if
$$
                        D_c(b)+t_{c+d}\le A H,\qquad \lambda_3\le H/C,           \tag{2}
$$
then $S>T$ requires
$$
        \boxed{\qquad D_l(a)+t_l\le C H
               \quad\text{for some positive even }l\in[c,c+d].\qquad}          \tag{3}
$$
In particular a **single** column of $\nu$ with height between $2CH$ and $a-2CH$ suffices for $S\le T$ under (2). The constants are implicit and $c$ may grow.

For example, fix $d\ge2$, $A>0$, $b=a+1$, $M=\lfloor a/\log a\rfloor$ and $B=M^2$. Take two columns of height $\lfloor 2a/3\rfloor$, then any diagram of at most $AM$ boxes in $o(M)$ columns. The comparison is eventually strict. One may also start with $a-2$ followed by heights $u,v$ of order $a$ with $u+v=a-1$, $u\ge v$, then the same allowance, using $c=1$. In both examples (4) holds after increasing $A$ by one and the odd maximum at $b$ is at most two. The first example has equal intermediate heights and the second has complementary ones. These are the two cases where a parameter in the [odd rectangle argument](../odd-transition/Transition.md#12-two-intermediate-columns-on-one-side-of-the-transition) can tend to zero.

**Theorem 2.** Fix positive $A,C_0,\xi$ and an integer $d\ge0$. Suppose along a sequence that $a\to\infty$, $0<b-a=o(a)$, $p\ge\xi a$ and
$$
 \begin{gathered}
      a/(C_0\log a)\le M=o(a),\qquad D_c(b)+t_{c+d}\le AM,\qquad
                                  \lambda_3=o(M),\\
     \min_{\substack{c\le l\le c+d\\l>0,\ l\ {\rm even}}}
                  (D_l(a)+t_l)/M\longrightarrow\infty .                        \tag{4}
 \end{gathered}
$$
Use $+\infty$ for the empty minimum. Eventually $S\le T$. If no positive odd $j$ has $R_j(b)\ge M$, then $T>S$. Otherwise this $j$ is unique. Write
$$
 \begin{aligned}
      N(\theta)&=\sum_i(i-1)\theta_i,\quad
      \mu=(h_{j+1},h_{j+2},\ldots),\quad
      \beta(n)=(n-2-h_j,\ldots,n-2-h_1),\\
      H_j(n)&=j+N(\mu)+N(\beta(n))+\binom{R_j(n)}2
                          +{\bf1}_{j=1}(n-2-h_1),\\
      n_0&=a+1\ \text{if }j=1,\qquad n_0=b\ \text{otherwise}.
 \end{aligned}
$$
Then
$$
          T>S\ \Longleftrightarrow\ B\ge H_j(n_0),\qquad
                       T-S=1\quad\text{at equality}.                          \tag{5}
$$

**Inputs.** We use the earlier drafts [Two boundary diagrams](../two-boundaries/Boundaries.md), [The odd rectangle transition](../odd-transition/Transition.md) and [Pairing opposite symmetries](../paired-alphabets/Paired.md), denoted D, O and P. The step argument of O applies directly with at least three intermediate columns. We give the two-column proof here. Grouping together all four subsets of two positions makes the derivative at zero independent of the resulting diagram. At zero balance we work in the coordinates of D and prove that the needed fixed counts occur on enough of the projected mass.

**Deduction of Theorem 1.** Otherwise take failures with $a,C$ tending to infinity, violating (3). As in [D, Section 1](../two-boundaries/Boundaries.md#1-a-necessary-condition-for-a-failure), the earlier proposed bounds for [relative gaps](../relative-gap/Ratio.md#1-main-assertion-and-inputs), [quadratic second rows](../quadratic-second/Second.md#1-result-and-outline), [distributed shear](../distributed-shear/Comparison.md#1-the-result) and [two boxes per factor](../slot-complex/Slots.md#1-main-result) force $0<b-a=o(a)$, $a/(10^4\log a)\le M=o(a)$ and $p\ge a$. Here $\lambda_3=o(a)$ by the width bound. Since $H\le10^4 M$, (4) holds with enlarged constants, a contradiction. For the last assertion about one column, that position contributes more than $CH$ to every distance in (3) for large $a$.

## 2. The two positions

Take a step from $n-1$ sites of degree $f+1$ to $n$ sites of degree $f=a+b-n$ for $a<n\le b$, keeping $B,\nu$ fixed and adjusting the first row. Its gain is the new multiplicity minus the old. These steps telescope and the first rows are legal since $p\le a\lambda_3=o(a^2)$. We work along sequences of steps, taking subsequences.

Classify the $d$ columns after the first $c$ by the limits of $h_i/M$ and $(n-2-h_i)/M$ in the extended reals. Let $l$ include the first $c$ and those with bounded deficit ratio. Let $g$ count the following positions with both ratios tending to infinity. Set
$$
 \begin{aligned}
    \alpha&=(h_{l+1},\ldots,h_{l+g}),\qquad e=l\bmod 2,\\
    \beta_l&=(n-2-h_l,\ldots,n-2-h_1),\qquad
    \tau=(h_{l+g+1},h_{l+g+2},\ldots),\\
    T_0&=|\beta_l|+|\tau|=O(M).
 \end{aligned}                                                               \tag{6}
$$
The distance bound uses $n\le b$. Let $R=\max_{j\ge1,\ j\ {\rm odd}}R_j(n)$. Whenever $R/M\to+\infty$, both multiplicities vanish by the empty exterior cost in [O, Section 2](../odd-transition/Transition.md#2-choosing-the-odd-width). Indeed the old side has $R_j(n-1)\ge R_j(n)$, and the possible scalar saving is $O(a)=o(B)$.

* If $g=0$ then $l>0$ by $p\ge\xi a$, and $l$ must be odd by (4) since $D_l(a)\le D_l(n)$. Hence $R\ge n-T_0$.
* If $g=1$, use width $l+1$ for even $l$ and width $l$ for odd $l$. The respective lower bounds on $R$ are $2+\alpha_1-T_0$ and $n-\alpha_1-T_0$. Again $R/M\to+\infty$.
* If $g\ge3$, apply [O, Sections 2–10](../odd-transition/Transition.md#2-choosing-the-odd-width). Its step hypothesis O (5) holds at this $n$ by (6). The condition on the third largest distance at $a$ in O (3) was used to ensure O (5). Here (6) already gives that condition at the chosen step.

Suppose now $g=2$ with $\alpha=(u,v)$. The odd maximum is attained inside $[l,l+2]$. Outside this interval one distance is at least $n-O(M)$ and the two intermediate ones are much larger than $M$. Inside, direct substitution gives
$$
 \Delta=R+T_0=
   \begin{cases}
       2+u-v,&e=0,\\
       2+|u+v-(n-2)|,&e=1.
   \end{cases}                                                               \tag{7}
$$
For $e=0$ the width is $l+1$, and for $e=1$ one chooses between $l$ and $l+2$. Thus $R/M$ is bounded below. Assume it has a finite limit. For a limit at least $\sqrt2$ use [O, Sections 2–4](../odd-transition/Transition.md#2-choosing-the-odd-width), which only need the two singleton diagrams of O (6), at least one row of order $a$ and the positive empty margin in this range. These hold since their total size is $n-R$ and only $O(M)$ boxes are outside the two intermediate rows.

It remains to prove strict gain if the limit of $R/M$ is below $\sqrt2$. When $\Delta/M$ has positive limit we choose an odd maximizing width as in O. When $\Delta/M\to0$ we use width $l$ and keep both positions in the same alphabet as in D. The next estimate will control both calculations.

## 3. A variance bound on a union of alphabets

Write $x=1/L$, $q=e^{-x}$ and $\mathcal A=(1,q,q^2,\ldots)$. Allow ordinary and odd copies of this alphabet, with odd meaning that one transposes the diagram on that copy. We use a vertical bar to separate ordinary and odd letters. Set
$$
 G_\omega(x,s)=s_\omega[e^s\mathcal A+e^{-s}\mathcal A
                                      \mid\mathcal A+\mathcal A] .             \tag{8}
$$
Here a sum of alphabets is concatenation. In particular $G_\omega(x,s)=G_\omega(x,-s)$.

**Lemma 3.** For a bounded number of copies, either parity, scaled by $e^{b_i s}$ with $|b_i|\le1$, take a product of Schur functions on such alphabets with total size at most $C_1 M$. Uniformly for $L\asymp M$ and bounded $s$ the log second derivatives in $x,s$ are respectively $O(M^3)$ and $O(M)$. In particular this holds for any product of (8) and its versions with transposed shapes.

**Proof.** Use the positive monomial expansion, giving each letter a random count $N_i$. For a single diagram any two distinct counts have nonpositive covariance. We give the argument because a bound on the number of letters alone would be inadequate.

Truncate to finitely many letters first. In any order the tableaux are chains of partitions from the empty diagram to the specified one, with one horizontal strip per ordinary letter and one vertical strip per odd letter. The order is arbitrary by the addition rule for alphabets. Put the two selected letters first and last. Their counts are the size of the first intermediate diagram and the total size minus the size of the penultimate one. The two intermediate sizes have nonnegative covariance. Indeed the chains form a lattice under componentwise minimum and maximum. The interlacing conditions for horizontal strips and the unit bounds for vertical strips are all difference inequalities. The product of weights of two chains equals that of their minimum and maximum since the log weight is linear in all entries.

For completeness, encode each bounded entry by the bits for its successive positive levels. Give inadmissible arrays weight zero. On the resulting Boolean cube the nonnegative weight $w$ satisfies $w(r)w(t)\le w(r\wedge t)w(r\vee t)$. For increasing nonnegative $f,g$ this gives
$$
       (fw)(r)(gw)(t)\le w(r\wedge t)(fgw)(r\vee t).
$$
Any inequality $A(r)B(t)\le C(r\wedge t)D(r\vee t)$ of this form persists after summing each function over one bit. For the two cross terms $A_0 B_1,A_1 B_0$, each is at most $C_0D_1$ and their product is at most $C_0D_1 C_1D_0$ by the diagonal bounds. Hence their sum is at most $C_0D_1+C_1D_0$, as follows by multiplying their two nonnegative deficits from $C_0D_1$ if this is positive. The diagonal terms already have the required bounds. Induction proves the covariance claim on taking $f,g$ equal to the two sizes. The sign for the two counts follows by subtraction. Passing to infinite alphabets is valid by convergence of all sums for the fixed diagram.

Within one copy, branch first by copies and condition on their diagrams. The distribution inside the copy is that of an ordinary diagram $\theta$ at $\mathcal A$, transposing on an odd copy. Scaling the entire copy has no effect after this conditioning. Put
$$
           u_k=s_{\theta/(k)}[\mathcal A]/s_\theta[\mathcal A].
$$
Then $\sum q^{-k}u_k=q^{-|\theta|}=O(1)$ by adding one letter $q^{-1}$. The sequence is log concave from $u_0=1$ by [P (15)](../paired-alphabets/Paired.md#5-uniform-bounds-for-the-paired-sums), with positive terms through its support. Thus $u_k\le C_2 e^{-c_2 k}$ uniformly. Indeed some index in a fixed initial interval has $u_k\le1/2$, after which log concavity gives geometric decay. The probability of count $k$ at level $j$ is at most $q^{jk}u_k$, by treating that letter separately and restoring the omitted letter in the other alphabet for an upper bound. Consequently the unconditional second moment is $O(q^j)$.

The $x$ variance is the variance of the sum of counts weighted by their levels. Nonpositive covariances bound it by the sum of $j^2$ times the individual second moments. This is $O(M^3)$ for one diagram, but summing such a bound separately over all diagrams would lose uniformity. To see the sharper size dependence, write $m=|\theta|$. We have
$$
              \sum_{k>0} u_k\le q^{-m}-1\le C_3 m/M .
$$
Together with the same geometric ratio bound after a bounded index this makes the second moment $O(q^j m/M)$. In detail, after the first index with $u_k\le1/2$ all subsequent ratios are bounded by a fixed number below one, and each of the finitely many initial positive terms is $O(m/M)$. Sum over the conditioned copy sizes for a diagram of size $d_0$. This gives $O(d_0 M^2)$ for its $x$ variance. For the $s$ variance separate positive and negative coefficients, bound the variance of the difference by twice the sum of the variances, and use the same estimate with $j^2$ replaced by one. It gives $O(d_0)$. Log derivatives add over the product. All differentiations of geometric sums are justified by absolute convergence on a neighborhood. This proves the lemma.

## 4. The derivative for two intermediate positions

First suppose $\Delta\ge\delta_1 M$ with fixed $\delta_1>0$. Choose an odd maximizing $j$. Use the exact list expansion of [O, Sections 2–3](../odd-transition/Transition.md#2-choosing-the-odd-width). Its positive and deficit diagrams start with $g_+=l+2-j$ and $g_-=j-l$ intermediate rows respectively, followed by $\tau$ and $\beta_l$. The two blocks can have sizes $2,0$ or $1,1$ or $0,2$. The order of the empty exterior group on an unsigned list is
$$
                 k=R+\sum_{p_0\ge2}(p_0-1)n_{p_0},                             \tag{9}
$$
with $n_{p_0}$ the number of sites of degree $p_0$ in letters. A signed term of total letter degree $u_0$ raises the empty order to $k+u_0$ when its letters have been received by the two singleton diagrams. We retain O's notation $E_0,K$ for the initial cost including $\binom{k_+}2$ and the remaining scalar index after the pure shift.

Separate the two intermediate positions and project to dimensions as in [O, Section 7](../odd-transition/Transition.md#7-the-second-parameter-and-the-paired-reference). Write $Z_+,Z_-$ for the remaining alphabets. For each $r=(r_+,r_-)$ of positive total $d_r$ the space
$$
                     W_r=\bigwedge^{r_+}Z_+\otimes\bigwedge^{r_-}Z_-
$$
occurs four times indexed by $I\subseteq\{1,2\}$. A site in this copy adds $d_r+|I|-1$ to the sum in (9). Its scalar is ordinary for $d_r+|I|$ odd and transposed otherwise. The pair containing just the two intermediate positions, with $r=0$, is exterior. The two long singleton rows have already been taken out in the projection.

First form O's two pairs at each $r$ by toggling the first position. **Multiply the two pair outputs** on $W_r$ by the Littlewood–Richardson rule, recording the resulting label $\omega_r$. Denote the collection by $\Omega$, and the multiplicity of $\tau,\beta_l$ in the product of the resulting characters by $m_\Omega$. Let $\pi_r=\omega_r$ when $d_r$ is odd and $\omega_r'$ otherwise. Set
$$
 E(z)=\prod_{j'\ge0}(1+zq^{j'}),\qquad H_0(q)=\prod_{j'\ge1}(1-q^{j'})^{-1}.
$$
Then the reference for O (26) becomes
$$
 \boxed{\quad P_\Omega(x,s)=e^{Bx-s\Delta}H_0(q)^2 E(e^s)E(e^{-s})
                                  \prod_r G_{\pi_r}(x,s).\quad}               \tag{10}
$$
In fact $\sum d_r|\omega_r|=T_0$. Extract $e^{-sd_r}$ per site, leaving the weights $e^s,1,1,e^{-s}$ in subset order by size. The first and last have the same parity and the central two the other parity. This proves (10) by the addition rule, including the factor $e^{-s(R+T_0)}$. With a free empty order $h$ the paths have weight $e^{s(h-k)}$ times the original scalar reference. Their total, including branching and projection multiplicities, is $m_\Omega P_\Omega(x,s)$ by O (26). Thus
$$
                         \partial_s\log P_\Omega(x,0)=-\Delta                 \tag{11}
$$
for every output with positive multiplicity. This identity would generally fail if the two pair labels were prescribed separately.

## 5. Cost and the two parameters

Call a choice of the two original pair labels at every $r$ a refinement $\Lambda$ of $\Omega$ if each indicated Littlewood–Richardson coefficient is positive. With $c_\Lambda$ their product,
$$
                     P_\Omega=\sum_{\Lambda}c_\Lambda P_\Lambda,              \tag{12}
$$
where $P_\Lambda$ is O (25) with $g=2$. The dimensions of the $W_r$ cause no restriction here, since every input label is contained in its output. Take the minimum $I_\Omega$ of O (27) over these refinements. Call $\Omega$ regular for $I_\Omega\le(1-\delta)B$, with the same sufficiently small $\delta$ as in [O, Section 8](../odd-transition/Transition.md#8-which-paired-labels-need-an-estimate).

For every path, O (28) holds with this new minimum, since it is no larger than the one for the refinement on the path. In particular all the fractions assigned to nonregular $\Omega$ are nonnegative by O, Lemmas 3 and 7. A regular $\Omega$ with $m_\Omega>0$ exists by taking one with the regular refinement in that proof. Allocations use exactly the old proportional rule with the additional Littlewood–Richardson multiplicities. It is important to assign the entire signed contribution of a receiving list in these proportions.

**Lemma 4.** For regular $\Omega$, (10) has a unique minimum over $x,s>0$ at $L=1/x\asymp M$ and $0<c_4\le s\le C_4$ uniformly. The second log derivatives in $x,s$ are $O(M^3),O(M)$ on a fixed relative neighborhood of the minimum.

**Proof.** Write $W_\Lambda(x)$ for the product of the inverse hook denominators of O (24) in that refinement. At $x=1/M$ the logarithms of these products differ by at most $O(M)$ at fixed $\Omega$. Indeed for a shape $\theta$ of size $m'\le C_1 M$ the corresponding product is
$$
              \exp(O(m'))\, M^{m'} f^\theta/m'!,
$$
where $f^\theta$ is the standard tableau count. This is the hook formula and the comparison of $1-e^{-h/M}$ with $h/M$ for $h\le C_1M$. Transposing preserves hooks. For each output $\omega$ of size $m'$ and pair inputs $\eta,\zeta$ with $|\eta|=k'$ and $c_{\eta\zeta}^\omega>0$,
$$
            f^\eta f^\zeta\le f^\omega
                      \le\binom{m'}{k'} f^\eta f^\zeta .
$$
The first inequality follows by multiplying the Schur expansions of $p_1^{k'}$ and $p_1^{m'-k'}$. For the second, the coefficient of $p_1^{m'}$ in $s_\eta s_\zeta$ gives $\sum_\theta c_{\eta\zeta}^\theta f^\theta=\binom{m'}{k'} f^\eta f^\zeta$. These identities also bound $c_{\eta\zeta}^\omega$ by $2^{m'}$. There are at most exponentially many input pairs in $m'$ by counting compositions. Thus $\sum_\Lambda c_\Lambda\le e^{O(M)}$, since the total output size is $O(M)$. This bound concerns refinements of one fixed output.

Choose a refinement $\Lambda_0$ attaining $I_\Omega$. By (12), the hook comparison and the test point estimate in [O, Lemma 8](../odd-transition/Transition.md#9-two-minimizing-parameters),
$$
             \log P_\Omega(1/M,1)\le \log W_{\Lambda_0}(1/M)+O(M).
$$
For the lower bound retain only $\Lambda_0$. In each numerator cell of O (24) take the monomial specified by a minimizing assignment. If $v'$ second terms are chosen and $R_{\Lambda_0}$ is as in O (25), take $h=(R_{\Lambda_0}+v')_+$ at its first scalar power in the empty factor and take order zero in the intermediate pair. The net exponent of $e^s$ is nonnegative. It follows that
$$
        \log P_\Omega(x,s)\ge\delta B x+2\log H_0(q)+\log W_{\Lambda_0}(x).
$$
For $Mx\ge1$ the loss of the last term is at most $C_1 M\log(Mx)$ by the derivative of each hook. For $Mx\le1$ it only increases and $\log H_0(q)\gtrsim1/x$. Hence $L\asymp M$ on the sublevel set of the test point. Increasing $h=O(M)$ by $\lceil M\rceil$ in the lower bound now gains at least $sM-O(M)$, proving the upper bound on $s$ there.

On this range of $L$ and bounded $s$, Lemma 3 and the geometric sums in (10) bound the two second derivatives as claimed. In particular (11) and $\Delta\ge\delta_1 M$ give a negative first derivative throughout a fixed interval starting at zero. Existence and the lower bound follow. Strict convexity of the logarithm follows from log convexity of the positive sums, strict curvature in $x$ from $H_0$, and positive curvature in $s$ at fixed $x$ from the free empty factor. This proves the lemma.

**The coefficient comparison.** We specify the return to the signed lists. At the minimizing $(x_0,s_0)$ of a regular output the free empty order $h$ in (10) is independent of the path. The $s$ derivative and integral comparison give
$$
      \mathbb E k=\mathbb E h=L_0\log(1+e^{s_0})+O(1),\qquad L_0=1/x_0.
$$
The second derivative bound on a fixed neighborhood gives exponential concentration of each count at every fixed tolerance times $M$, since the log generating function for $h-k$ splits into the two independent parts. Restricting to $h=k$ still gives a fraction at least $e^{-o(M)}$ by the consecutive empty ratios in O (30). This uses the margin $s_0\ge c_4$.

Now apply [O, Section 10](../odd-transition/Transition.md#10-returning-to-the-prescribed-degree) at this **common** point of the grouped output. The only summed identity it uses is O (26), which holds by (10)–(12) with the new label. In particular the displaced $x$ tests for individual returned lists cost $O(y^2 M)$ in the log at $x_0\pm y/M$ by Lemma 4, for small fixed $y$. The comparison of the scalar products and the passage back through O (23) are on the same original labels as before. Hence a fraction at least $e^{-o(M)}$ of the reference contributes positive weights with $K\gtrsim B$ and $k/L_\ast\ge\log 2+c_5$ for some $c_5>0$ at the individual radii. On these lists the signs give O (19). The absolute estimate O (32) includes $h=k+u_0$ and has the geometrically decreasing factor from $e^{-s_0 u_0}$, so the exceptional contribution is exponentially smaller by the same proof. These estimates hold per regular output. With the nonregular fractions this proves strict gain for positive limiting $\Delta/M$.

## 6. When the derivative loses its margin

Suppose $\Delta=o(M)$. Use width $l$ and the exact expansion [D (7)–(10)](../two-boundaries/Boundaries.md#2-the-letters-in-a-step) with two fixed letters $X$ of target $\alpha=(u,v)$, deficit letters $Y$ of target $\beta_l$, and remaining letters $Z$ of target $\tau$. By (7),
$$
                   u-v=o(M)\quad(e=0),\qquad
                   n-u-v=o(M)\quad(e=1).                                     \tag{13}
$$
Both $u,v$ and their distances from $n$ are much larger than $M$. In particular all the polynomiality and alphabet length conditions of D, Section 2 hold. If $l=0$ then $u\gtrsim a$ by $p\ge\xi a$.

A boundary group uses at least one $Y$ or $Z$ letter. A fixed group uses neither. The four fixed subsets of $X$ consist of the empty subset, two singletons, and their pair. At $e=0$ the empty and pair are symmetric and the singletons exterior. All parities reverse at $e=1$. For the unsigned boundary diagrams $\rho$, let $b_\rho$ be their number of sites, $U$ their character on $X$ after projection to $\beta_l,\tau$, and $d_\rho$ its homogeneous degree. Discard zero projections. Both $b_\rho$ and $d_\rho$ are $O(M)$. With $Q_\rho,D_\rho^0$ as in D (11), the infinite scalar product and sum of its initial exponents on the boundary, set
$$
        U_\rho(x)=e^{Bx} F(x)Q_\rho(x),\qquad
                             F(x)=H_0(q)^2 E(1)^2 .                           \tag{14}
$$
Here $U$ is a character and $U_\rho$ a scalar function. Conditional on these diagrams, the fixed groups have $N_\rho=n-b_\rho$ sites and must give a character label $\lambda^0$ in $U^\vee\otimes\mathbf S_\alpha X$. These labels have entries differing from $\alpha$ by $O(M)$, and $|\lambda^0|=u+v-d_\rho$.

The use of D (6) in the fixed calculation of D, Sections 3–4 was to attain the bound D (15) for **every** conditional label. Such a lower bound need not follow here. We isolate the part of that argument that gives estimates without attainment.

**Lemma 5.** Keep the tests D (12) on bases, including the boundary test $D_\rho^0\le(1-\delta)B$ with fixed $\delta>0$. Use the same tests also with the thresholds doubled or halved, with $\epsilon$ sufficiently small. For every conditional label satisfying the boundary test the conditional step difference after setting aside the outer sign has the form
$$
                (1+o(1))\sum G
                    + O\big(e^{-\kappa M}\inf_{x>0} U_\rho(x)\big),            \tag{15}
$$
where $G$ is D (13) on retained bases, with their fixed multiplicities. The sum may be empty. This estimate allows the signed boundary factors of D (10), with the corresponding $U,\lambda^0$ and the scalar shift included in $G$. The unconditional upper estimate at any $L\asymp M$ from D, Lemma 3 also holds. For unsigned labels the sum in (15) is at least $e^{-o(M)}\inf_x U_\rho(x)$ if
$$
 \begin{cases}
           \lambda^0_1-\lambda^0_2=o(M),&e=0,\\
           N_\rho-|\lambda^0|=o(M),&e=1 .
 \end{cases}                                                                 \tag{16}
$$

**Proof.** At $x_\rho$ minimizing (14) under the boundary test, $L_\rho\asymp M$ by the estimates in [D, Section 3](../two-boundaries/Boundaries.md#3-a-conditional-estimate-on-a-fixed-alphabet). The scalar bounds there before attainment use only the individual row bounds, $O(M)$ boundary boxes and the fixed number of letters. In particular the losses D (17) hold relative to (14), regardless of whether a compatible array exists.

For (15) use [D, Section 4](../two-boundaries/Boundaries.md#4-an-exponentially-accurate-inverse) through the Gaussian estimate, keeping the exponential remainders additive. More explicitly, the retained indices for the inverse satisfy the cuts on the singleton rows and the empty group, and upper cuts on exterior counts. At a cut or beyond one the loss D (17) is exponential at $x_\rho$. In the interior the residual D (21) is exponentially small on $|\arg q|\le1/M$. Outside this arc the fixed groups still use $\sim a$ sites, so an exterior count of order $a$ loses exponentially, or a symmetric row of order $a$ supplies D (18). These estimates give the additive error at $U_\rho(x_\rho)$ before imposing the remaining scalar index test. For that test the displacement $x_\rho+s/M$ in D, Section 4 applies since either a large exterior count has the preceding loss or the long symmetric row gives mean above initial cost at least a fixed multiple of $B$. Every retained base has the same individual variance and Gaussian bounds as there. For the pure shift when $l=0$ one still has $k\le n-u+O(M)$, hence the needed gap from $a$. For $l>0$ the pure count is $O(M)$. These arguments require no lower bound on the sum. This proves (15), including the uniform relative error on its positive part.

For (16) take $w$ nearest to $L_\rho\log2$. Let $p_2$ be the number of fixed pair sites, put $\zeta=\lambda^0-(p_2,p_2)$ for the singleton label, and set $k=N_\rho-p_2-|\zeta|$. Choose
$$
 \begin{array}{c|ccc}
       &p_2&\zeta& k\\ \hline
  e=0  &\lambda^0_2-w&
         (w+\lambda^0_1-\lambda^0_2,w)& N_\rho-\lambda^0_1-w\\
  e=1  &w&(\lambda^0_1-w,\lambda^0_2-w)&w+N_\rho-|\lambda^0|.
 \end{array}                                                                 \tag{17}
$$
The pair contributes the indicated determinant power, so these are exact fixed labels. All symmetric lengths divided by $M$ tend to infinity. The exterior lengths are $L_\rho\log2+o(M)$ and positive. Thus the base attains (14) within $e^{o(M)}$ at $x_\rho$ by D (17) and the bounded rank hook comparison following it. The shifts of the scalar and pure indices cost $O(a/L_\rho)=o(M)$ in the log.

For clarity, the actual base objective is bounded above by $e^{o(M)}U_\rho$ on a fixed relative neighborhood. Since it attains this log bound within $o(M)$ at $x_\rho$, its log derivative there is $o(B)$ by convexity and the upper log second derivative $O(M^3)$ of (14), using displacements $\pm y/M$ for arbitrarily small fixed $y$. The long row contributes a fixed multiple of $B$ above initial cost. Hence the scalar index cut holds for small $\epsilon$, and the lower log variance bound of order $M^3$ puts the individual minimum within $o(1/M)$, with log loss $o(M)$. The prefactors of D (13) cost only a polynomial. This proves the lower bound.

## 7. Attaining the bound on enough labels

Project to dimensions at $X=1^2$ as in D (22). As before, at each $W_r=\bigwedge^{r_+}Y\otimes\bigwedge^{r_-}Z$ combine all four copies, retaining $\omega_r$. Use $m_\Omega$ for the projection multiplicity on $\beta_l,\tau$ in this order of the alphabets. At $s=0$ the two parities are interchangeable, by transposing all labels and exchanging the ordinary and odd alphabets in (8). Write
$$
    V_\Omega(x)=e^{Bx}F(x)\prod_r G_{\omega_r}(x,0),\qquad
                    \mathcal R_4=\sum_\Omega m_\Omega\inf_x V_\Omega(x).       \tag{18}
$$
This sum is positive by using the two singleton boundary spaces for the targets. Write $\mathcal R_2$ for D (24) before grouping the two pairs. Then $\mathcal R_2\le\mathcal R_4$. Indeed the finer labels can be branched with the transverse multiplicities through the new outputs, and for each output the sum of infima is at most the infimum of the sum. This direction will suffice.

Each $V_\Omega$ has a unique minimum at $x_\Omega$ with $1/x_\Omega\asymp M$. To see this, expand into pair products as in (12) at $s=0$. For each pair label $\eta$ the minimum numerator exponent in D (23) is at most $|\eta|^{3/2}$, and after it is removed each cell gives mean at most $O(L)$ including the denominator. Thus the total reference mean before $e^{Bx}$ is bounded above by $o(B)+O(ML+L^2)$ for $L\gtrsim1$, uniformly also after taking the weighted average over refinements. The factor $F$ gives a lower bound of order $L^2$. These give the assertion by bracketing the mean $B$. The log second derivative is between positive multiples of $M^3$ on an enlarged neighborhood by $F$ and Lemma 3.

Exactly as in D (25), the positive path identity at fixed $\Omega$ now implies
$$
    \sum_{\rho:\ D_\rho^0\le(1-4\delta)B}
                   \dim U\,\inf_x U_\rho(x)\ \ge\ e^{-o(M)}\mathcal R_4          \tag{19}
$$
for some fixed $\delta>0$. Indeed the sum of $U_\rho(x)$ on these paths before the test, with multiplicities, is $m_\Omega V_\Omega(x)$. At $x_\Omega$, paths with $|(\log U_\rho)'|>\eta B$ cost an exponential loss for every fixed $\eta>0$. Their linear gain on one of the displacements $\pm y/M$ exceeds the quadratic bound on the full sum for small enough fixed $y$. The mean from $F$ puts the other paths below the stated initial cost for small $\eta$. Take $\eta$ tending slowly to zero and use the variance lower bound from $F$ to pass to the individual infima. Summing over $\Omega$ now counts $\dim U$ at every $\rho$ by the branching rule.

**Monomials.** Track an $X$ weight $(w_1,w_2)$ in the projection before replacing both letters by one. Each basis choice of $I$ contributes its two indicator entries. The statistic of interest is
$$
              \mathcal Z=\begin{cases}
                    w_1-w_2,&e=0,\\
                    w_1+w_2-b_\rho,&e=1 .
                 \end{cases}                                                  \tag{20}
$$
For $e=0$ it distinguishes the two singleton copies at each $W_r$, for $e=1$ it distinguishes the pair and the empty subset. In either case the distinguished copies have the same parity, and the other two contribute zero. The path sum with factor $e^{s\mathcal Z}$ is therefore given by (18) with each $G_{\omega_r}(x,0)$ replaced by $G_{\pi_r}(x,s)$ for $\pi_r=\omega_r$ or $\omega_r'$ according to the distinguished parity. This follows from the same direct sum expansion as (10), now tracking weights. In the second case the subtraction of $b_\rho$ contributes one negative unit per boundary site.

At $x_\Omega$ the first log derivative in $s$ is zero and the second is $O(M)$ for $|s|\le1$. Hence every fixed $\eta>0$ gives
$$
       \sum_\rho \sum_{|\mathcal Z|\ge\eta M}
             [X^w]U\,\inf_x U_\rho(x)
                      \ \le\ e^{-c_\eta M}\mathcal R_4 .                       \tag{21}
$$
In fact assign each monomial path to its grouped label, bound the individual infimum by evaluation at that label's $x_\Omega$, and apply the exponential Markov bound with small fixed $s$ of either sign. This order avoids conditioning on a highest weight after fixing $\Omega$.

**Constituents.** For $e=1$ the statistic is the common value $d_\rho-b_\rho$ of the entire character, so (13) and (21) give $N_\rho-|\lambda^0|=o(M)$ on the mass needed in (19). For $e=0$, a constituent $\mathbf S_\theta X$ of $U$ with $\theta_1-\theta_2\ge\eta M$ contributes its highest monomial to (21), with its multiplicity. Its dimension is at most $1+d_\rho=O(M+1)$. Thus all such constituent dimensions together still cost exponentially little in (19). For every remaining constituent the two-row tensor product rule gives
$$
              \lambda^0_1-\lambda^0_2\le (u-v)+(\theta_1-\theta_2)
$$
for every $\lambda^0$ of $(\mathbf S_\theta X)^\vee\otimes\mathbf S_\alpha X$. This also follows by taking the largest coordinate difference of the weights. In both cases take $\eta$ decreasing sufficiently slowly compared with the error in (19). For instance for each fixed tolerance first make its exceptional bound less than half of the lower bound there, then use successive tolerances tending to zero.

By adjunction the sum of dimensions of the retained tensor products is $\dim\mathbf S_\alpha X$ times the retained dimension of $U$. All labels are polynomial since $v/M\to\infty$. The dimension of each resulting $\lambda^0$ is at most polynomial in $a$, so passing to actual multiplicities loses only $e^{o(M)}$. Applying (16) now gives, for the unsigned sum $\mathcal B_0$ of D (13) with full multiplicities at thresholds $2\delta,2\epsilon$,
$$
                              \mathcal B_0\ge e^{-o(M)}\mathcal R_4.            \tag{22}
$$
We used (21) after summing over all grouped labels. No identification between constituent paths and prescribed grouped labels is necessary.

## 8. Returning to the comparison

We finish the balanced case by checking the effect of the additive error in (15). Use the finer labels and the estimates of [D, Sections 5–8](../two-boundaries/Boundaries.md#5-pairing-all-boundary-groups). Their path and strip upper bounds apply unchanged, since they only use the projection, the boundary size, and the individual upper bounds in Lemma 5. Here are the details of the error bookkeeping.

* At every fixed positive tolerance the absolute contributions from large signed degree or from failure of the boundary test have an exponential loss relative to $\mathcal R_2$ by D (25)–(27). Those estimates apply to the retained positive weights as well as to the original coefficients.
* Sum the new additive errors over the other conditional labels in absolute value. The dimension bound D (22) costs a polynomial. On each extended path in D (27) use $\inf_x U_\rho(x)\le U_\rho(x_{\rm pair})$, with $x_{\rm pair}$ the minimizing point of its **finer** label. Thus D (27) bounds the errors together by $e^{-\kappa M+o(M)}\mathcal R_2$. The same estimate applies to the unsigned errors at each of the stronger and weaker cuts.
* By (22) and $\mathcal R_2\le\mathcal R_4$ these errors are $o(\mathcal B_0)$. In particular the unsigned sums at the two sets of thresholds agree up to $o(\mathcal B_0)$ by applying (15) twice and excluding the changed boundary test by the first estimate. The localization D (28)–(30) still holds outside exponentially small weight relative to $\mathcal R_2$. Those upper estimates are made on individual positive bases, before requiring any lower bound on their total.

The reverse paths of [D (31)–(35)](../two-boundaries/Boundaries.md#7-returning-to-the-exact-multiplicities) therefore have the same estimates. On typical bases the absolute ratios are summable by D (38). On the exceptional set their geometric upper bound through a sufficiently small fixed multiple of $M$ is absorbed by the exponential loss, and larger degrees are covered by the first estimate above. Hence the uniform relative errors on the positive parts of (15) also sum to $o(\mathcal B_0)$. The signed multiplier is [D (37)](../two-boundaries/Boundaries.md#8-three-positive-factors), bounded below by a fixed positive constant. This proves strict gain when $\Delta=o(M)$.

**Endpoints.** We have shown nonnegative step gain in all limiting regimes, and strict gain when $R/M$ tends to a limit below $\sqrt2$, including minus infinity by O in the case $g\ge3$. In particular when no odd $R_j(b)$ reaches $M$ the last step gives strict gain. If $R_j(b)\ge M$, two different odd indices have sum of their $R$ values at most four by counting the two or more intervening positions. Thus the index is unique and by monotonicity it stays maximizing with $R_j(n)\ge M$ throughout.

In this case at each step the cut lies in $[l,l+g]$ for large $a$. When $g=0$ use the odd $l$ itself, and when $g=1$ use the odd choice of Section 2. For $g\ge2$ an outside cut loses at least $n-O(M)$ plus an intermediate distance. Hence $j=o(M)$ and $N(\mu)+N(\beta(n))=O_d(a)+o(M)O(M)=o(B)$ uniformly. By the initial cost argument and [O, Section 4](../odd-transition/Transition.md#4-small-remaining-indices), the step gains strictly just for $B\ge H_j(n)$ and by one at equality. Indeed for limiting $R_j(n)/M$ below or above $\sqrt2$ the threshold follows from the empty binomial alone and the strict gain or vanishing already proved. At limiting equality O's small-index proof applies. The sequential assertions are uniform since otherwise one could choose offending steps and take a further subsequence.

As in [O, Section 11](../odd-transition/Transition.md#11-endpoints), for $j=1$ the threshold increases by one at each step. For $j>1$ the decrease of the empty binomial dominates the increase $\binom j2$ of $N(\beta(n))$ since $j=o(M)$ and $R_j(n)\ge M$. The minimum is unique and occurs at $n_0$, proving (5) and Theorem 2.

## 9. Finite checks

The checks below test identities and small examples. They supply no effective onset for either theorem.

* [Covariance](covariance.txt) sums chains with five letters of four parity patterns, moving each chosen pair to the end to calculate its joint moments. For shapes through size nine, 3,600 pair tests at positive integer weights give nonpositive covariance. There are also 1,326 geometric alphabet coefficients in the one-letter test.
* [Four copies](four.txt) compares 2,800 coefficients of the balance variable and total order from direct products with the projection using (8). It checks 278 positive symmetric Laurent polynomials, two rational radii and all shapes through size ten. For the row of size eight at $q=7/9$ the variance at zero is about $6.209$ and for the column it is about $2.638$. The derivative vanishes for both.
* [Weights](weights.txt) verifies the two-row dimension identity, the highest monomial bound and 13,680 assignments of the form (17).
* [Profiles](profiles.txt) computes ordinary multiplicities by the finite character recurrence at two reference widths per level. The 174 comparisons include a change of maximizing odd width. For $a=12$, $b=14$, $h=(10,7,5,2)$ and $l=1$, the cut $j=3$ gives $R=0$ at $n=13$, and at $n=14$ the cuts $j=1,3$ tie at $R=-2$. With $B=25$ the three multiplicities in order are $93\,198$, $1\,313\,539$, $6\,896\,522$.

See the [internal review](REVIEW.md) for the scope of the estimates and the [reproduction instructions](README.md#reproduction) for the records.
