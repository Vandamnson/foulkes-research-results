# The smaller diagram with a varying exponent

This proves the remaining case $D\le a^{1-\delta}$ of [Theorem 2](Proof.md#1-statements). We use the step (5) and estimates (2)–(3) there. All constants are uniform for the stated $\sigma$. In this note $\eta=\sigma/10^{10}$ is the price exponent and $\delta=10^5\eta$ is used only in the hypothesis on $D$. Thus $a^\eta\ge(\log a)^{10^{13}}$. The reduction here avoids any appeal to a small-area comparison requiring a fixed positive exception exponent.

## 1. The exact coefficient and the point

Keep the notation of [Section 2](Proof.md#2-exact-extraction), omitting $y,v$ as coordinates. At cap $d=f,f+e$, put
$$
 \begin{aligned}
       T_d&=\mathcal P_d/K_d,\qquad
       Q_d=\frac{D!}{f^\gamma}[s_\gamma]\exp B_d,\qquad Z_d=T_d Q_d,\\
       B_d&=\sum_{\substack{j,i\ge1\\ij\le D}}
           \frac{z^j}{j}H^{(j)}_{d-i}
                      \sum_{\nu\vdash i}\frac{p_{j\nu}}{\mathfrak z_\nu}
              -\sum_{v'\in\mathcal T}\sum_{l=1}^D\frac{p_l}{l(v')^l}.
 \end{aligned}
$$
Thus the coefficient is (8) of the main proof with prefactor $f^\gamma/D!$, these $T_d,Q_d$ and no extraction in $y$. For $D=0$ take $Q_d=1$. The point $p_0$ minimizes the log of $x^{-M'} z^{-n}K_f T_f$. Section 3 applies with the pure $y$ term and its target removed. In (10) omit the bounds on $y$ and put $L=z H_f$, treating all sites as unmarked. Indeed the conditioning proof, the inner third estimate without $i$ and the positive third-exponent argument are unchanged. We have $e^{\beta_i}\lesssim a^\eta$ and $L\gtrsim a/\sqrt R$. The analogue of (11) without $\exp(|y|)$ holds on real balls of radius $3a^{-\eta}$.

## 2. Normalization at the first power sum

On complex balls of radius $2a^{-\eta}$ write $L_d=z H_{d-1}$. This sum satisfies
$$
                       L_d=(1+o(1))L .
$$
At $p_0$ this follows by comparison with the infinite product as in (10). For the variation, summing the absolute first moments at the largest nearby radii costs at most $O((1+tR^3)L)$, counting the scaled axis-two cost as $O(1)$ on the finite cap. Multiply by the maximum coordinate change. Write $B_d=L_d p_1+\widetilde B_d$. Before normalizing, at degree $l\ge2$ its terms have absolute coefficient sum at most
$$
                C_1^l a + t(C_1 a^\eta)^l ,
$$
using the positive geometric sums, $|z|^j\le 2^{j-1}|z|$ and the size $O(L)$ of the positive singleton sum. At degree one the remaining crossing costs at most $C_1 t a^\eta$. Dividing every power sum $p_j$ in $\widetilde B_d$ by $L_d^j$ gives an array $G_d$ with absolute sums at most
$$
             a^{-1+3\eta}\quad(l=1),\qquad
                         a^{1-l+3l\eta}\quad(l\ge2).                           \tag{1}
$$

For clarity, consider the scalar
$$
                  Z(G)=\frac{D!}{f^\gamma}[s_\gamma]\exp(p_1+G).
$$
For any complex array satisfying (1),
$$
                           |\log Z(G)|\le D a^{-90000\eta}                    \tag{2}
$$
eventually, with log continued from zero. In fact, on each subset of the $D$ labels use the element summing over disjoint blocks as in [the cycle estimate](Cycles.md#11-a-polynomial-with-falling-factorials), now allowing one-cycles and singleton blocks. For a degree $l$ block of prescribed labels the norm is bounded by $l!$ times the coefficient sum. Induct on the size, bounding the inverse ratio for each single deletion by two. Upon adjoining a label, the unoccupied term restores the old element. Each block of size $l$ through that label leaves a ratio of norm at most $2^{l-1}$ by deleting $l-1$ labels. The resulting norm of the change from the identity after division by the old element is at most
$$
              a^{-1+3\eta}+\sum_{l\ge2}l(2D/a)^{l-1} a^{3l\eta}
                                \le a^{-95000\eta}
$$
eventually. This closes the induction from the empty set. Multiply ratios along a branching path to obtain (2). It follows that $Q_d=L_d^D Z(G_d)$, nonzero and positive on the real balls there.

### 2.1. Cap change

For the change of degree $l$ site terms in $B_d$ the absolute coefficient sum is at most
$$
               e\exp(-\alpha'f)\, C_2^l R .
$$
Indeed determine the axis-two exponent on each added diagonal. The shift by $i\le l$ costs at most $\exp(\alpha'l)$, the shift in later prices is as in (11) and $e$ is the cap increment. Interpolate both $B_d$ and $L_d$ linearly from $f$ to $f+e$ on the disk $|\zeta|\le a^{1-\eta}\exp(\alpha'f)/e$. The singleton stays relatively within $o(1)$ of its initial value by the bound with $l=1$ and $L\gtrsim a/\sqrt R$. Normalizing by the interpolated singleton still gives (1), since $R\lesssim\Lambda^2$. The log of the normalized scalar satisfies (2) throughout. The singleton log relative to the initial value is bounded by one. Cauchy's estimate therefore gives
$$
           |\log Q_{f+e}-\log Q_f|\lesssim D e a^{-1+\eta}\exp(-\alpha'f)
                                   \le e a^{-90000\eta}\exp(-\alpha'f).       \tag{3}
$$
The estimates in (1)–(3) are needed only near the real point.

### 2.2. Absolute and local bounds

On arbitrary phases with the same real parts, normalize by the positive $L_d$ at those real parts. The coefficient of $p_1$ from the sites now has modulus at most one. Take absolute values in the expansion after this normalization, using $|\chi^\gamma(\rho)|\le f^\gamma$ at each cycle type of total degree $D$. Thus the cost for degree $l$ beyond the leading exponential is bounded by $D^l$. By (1) the normalized modulus is bounded by
$$
                 \exp\left(D a^{-1+3\eta}+
                         \sum_{l\ge2}D^l a^{1-l+3l\eta}\right)
                          \le\exp(Da^{-90000\eta}).
$$
This gives a bound relative to the real value by (2). On the complex balls we have $|\log Q_d|\lesssim D\log a$ by (2) and the singleton estimate. Derivatives through order three on the smaller balls of radius $3a^{-\eta}/2$ cost at most $a^{1-90000\eta}$ in norm by Cauchy.

## 3. Finishing the comparison

Use Sections 4.2–6 of [the main argument](Proof.md#42-the-unmarked-sites-and-the-first-power-sum) with $\eta$ in place of the derivative and radius exponent $\delta$, no $y$ coordinate and dimension $t$. We give the checks.

* Equation (13) uses just the unmarked sums. In Section 4.3 use only the geometric tuples, with mark count zero. The same positive third unit retains the progressions in $T_d$, and the extra later units recover all later angles. No Poisson mass or $y$ angle is needed. The first-weight prefactor $zY\gtrsim L/X\gtrsim1$ still holds. The derivative and absolute estimates in Section 2.2 here prove (14) including $Q_d$. The same estimates account for the perturbation at $p_*$ and the order proof of Section 5.2 there.
* The two endpoints have the same $\gamma,D$ and prefactor. The real ratio bound and (18) follow by (3) here with (13) and (17) there. Use (14) on each torus separately. Only close integrals use a complex quotient of the $Q_d$.
* The complex balls in (20) and all nested rectangles are inside the region of (2). The log of $Q_d$ is symmetric at the relevant interchanges by the exact coefficient and its continuation from positive points. All scalar differences, the determinant estimate, positivity of (19) and the rounding proof are unchanged. The final common factor is $f^\gamma/D!>0$.

This gives a strict increase at the chosen step and excludes the remaining failures. $\square$
