# Exact occupation means for two-sided mixed complements

Research draft of 31 December 2026, developed with OpenAI Codex. Proposed comparison in characteristic zero. Independent mathematical review and formal verification are pending. We use the two-sided [notation](../two-sided-complement/Extraction.md) (E), its [highest vector bounds](../two-sided-complement/Harmonics.md) (H) and the [mixed character estimates](../mixed-complements/Proof.md) (M).

## 1. A lower bound with two auxiliary diagrams

Let $a<b$, $\lambda\vdash ab$ of length at most $a$, $g=b-a$, and
$$
    S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
$$
Fix a width $q=a+s$ with $1\le g\le s\le b/100$ and pad $\lambda$ to length $b$. Set $\rho_i=q-\lambda_{b+1-i}$, let $\theta$ be the positive part and let $\kappa$ consist of the positive entries $\lambda_i-q$. Cut $\theta$ after $n\ge g$ rows and $k\ge0$ columns. Write
$$
 \begin{gathered}
 \tau=(\theta_1,\ldots,\theta_n),\qquad
 \nu=((\theta'_j-n)_+)_{1\le j\le k},\qquad
 \zeta=((\theta_{n+i}-k)_+)_{i\ge1},\\
 B=|\zeta|,\qquad N=|\kappa|,\qquad D=B+N,\qquad
 m=n+k,\qquad C=m^2\log(2b).
 \end{gathered}
$$
The counts on the two sides are related by $|\tau|+|\nu|=bs-B+N$. Put
$$
 \mu_i=\tau_i/b+(B-N)/(nb),\quad
 \pi_j=\nu_j/b,\quad
 \eta=\min(1,\mu_n,\pi_k),\qquad d=1-\pi_1,
$$
omitting $\pi_k$ in the minimum and taking $d=1$ when $k=0$. Assume $m\ge2$ and $\eta,d>0$. In products pad $\pi$ by zeros. Define
$$
 A_\gamma=\prod_{j=1}^s\max\{\gamma,\pi_j\},\qquad
 \mathcal A=\min\{32A_{.40},512A_{.26}\}.
$$
All logarithms are natural.

**Theorem (proposed).** Suppose
$$
         b\eta d\ge10^{18}m^2C(C+D)^2,\qquad b \mathcal A\le1/128.            \tag{1}
$$
Then, with $\mathcal L=\min\{g,\log(1/(1.01b\mathcal A))\}$,
$$
                     T>0,\qquad T\ge e^{.8 a\mathcal L} S .         \tag{2}
$$
There is also an alternative to the product test. Let $p_0$ be the largest atom of the degree-$s$ monomial law in M §3 at means $\mu,\pi$. The same conclusions hold if the second inequality of (1) is replaced by $bp_0\le1/(256s)$ and $\mathcal L=\min\{g,\log(1/(2bp_0))\}$.

The width $q$ can be an interior row, with arbitrary shapes on both sides of the cut subject to (1). In particular $\theta$ can have height comparable to $a$. For $N=0$ the scale inequality follows from the first one in M, since using $\mu_n$ here can only increase $\eta$. The product test there uses $b^2$ in place of the present $b$ and a larger floor inside each factor. The two bounds on the gain are different. We work with the exact generating functions for repeated and nonrepeated monomials and keep a power angle in the extraction integral.

## 2. Occupations and the four costs

We prove a general lower estimate for $D_\epsilon(b,s;\rho)$ in E (1), with $\epsilon=1$ or $-1$ independently. It requires only a decreasing signed list of sum $bs$ and length $b$, $n\ge1$, $m\ge2$, $1\le s\le b/100$, the scale and one of the two smallness tests, and $1/2\le\mu_1\le1.02$. These latter bounds hold for the target since $\tau_1=q=b+s-g$ and $\lvert B-N\rvert\le D$. Useful consequences are
$$
 b\ge10^{18}m^8,\qquad
 D\le10^{-9}\sqrt{b\eta d}/m,\qquad
 \tau_n>k+B+2N,\qquad \nu_k>B\ \ (k>0),\qquad s\le2m.               \tag{3}
$$
Use $C\ge m^2$, $\tau_n\ge b\eta-D$ and $s=\sum\mu_i+\sum\pi_j$.

Use the mixed spaces $U,V,Z,R$ and the representations $W=P_s(U|V),A$ of E §1. Write $F=F_\epsilon$ with the parity rule. Let $J$ range over the five ordinary representations
$$
       \mathbf1,\quad U^*\otimes Z,\quad V^*\otimes Z,\quad
                  U\otimes R,\quad V\otimes R ,
$$
omitting terms of dimension zero. Set
$$
 Y_{pJ}=\operatorname{Hom}_{GL(Z)\times GL(R)}
            (\mathbf S_\zeta Z\otimes\mathbf S_\kappa R,F^p A\otimes J).
$$
Let $R_{pJ}$ be the character of $F^{b-p}W\otimes Y_{pJ}$. Write $R_{pJ}^+$ for the same calculation keeping the typical part of $F^{b-p}W\otimes F^p A$ **before** tensoring with $J$ and taking the auxiliary multiplicity. By H (C3) and E §1,
$$
 D_\epsilon(b,s;\rho)\ge
       \sum_{p=0}^D [s_\tau s_\nu]\,
        \frac{R^+_{p\mathbf1}-\sum_{J\ne\mathbf1}R^+_{pJ}}{P},
 \qquad P(x,y)=\prod_{i,j}(1+y_j/x_i).                             \tag{4}
$$
All quotients by $P$ here are regular Laurent characters. We denote the four subtracted terms as costs.

Choose the parameters $x,y,z$ of [the occupation lemma](Tilt.md) at interpolation parameter one, or use [its alternative](Distortion.md) under the actual atom test. Here $z$ is a positive number. Put $H=H_s(x,y)=\operatorname{tr} W(x,y)$. In the monomial basis of $W$ let
$$
 A_*=\operatorname{diag}(u_\omega),\qquad
 u_\omega=z x^\alpha y^\beta,\qquad
 \Sigma=\operatorname{diag}(\epsilon_\omega),\quad
 \epsilon_\omega=\epsilon(-1)^{|\beta|},\qquad
 c_\omega=\frac{u_\omega}{1-\epsilon_\omega u_\omega}.
$$
Thus $\sum c_\omega(1,\alpha,\beta)=b(1,\mu,\pi)$, and
$$
 \delta=\max_\omega u_\omega<.01,\quad .99b\le zH\le1.01b,\quad
 \Xi=\prod_\omega(1-\epsilon_\omega u_\omega)^{-\epsilon_\omega}.
$$
For the remaining parameters we use $x_1=1$ and (T2)–(T3) of that lemma. Define
$$
 d_{pJ}=Y_{pJ}(x,y),\qquad w_{pJ}=\Xi z^{-b+p}d_{pJ}
$$
using the character to evaluate $Y_{pJ}$. We will prove a uniform comparison with one common integral $I_0\ge e^{-16C}$,
$$
 \tfrac12 I_0 w_{pJ}
 \ \le\ \frac{x^\tau y^\nu}{d_*}
       [s_\tau s_\nu]\,R^+_{pJ}/P
 \ \le\ 2 I_0 w_{pJ},
 \qquad d_*=\dim\mathbf S_\tau U\,\dim\mathbf S_\nu V .             \tag{5}
$$

## 3. Exact generating function and its phase

For a unitary $V_0$ on $W$ preserving parity, define
$$
 \Psi(V_0)=\exp\sum_{j\ge1}\frac1j
   \operatorname{tr}\Sigma^{j-1}
              \big((A_*V_0)^j-A_*^j\big),\qquad
 E_0=\operatorname{tr} A_*(I-\operatorname{Re} V_0),
$$
where $\operatorname{Re}$ is the Hermitian part. The series converges absolutely. It is the generating function for $F^u$ divided by $\Xi$, since in each parity block the generating function is the reciprocal determinant or the determinant prescribed by the sign. We claim
$$
 \begin{aligned}
   |\log|\Psi|+E_0|&\le .05E_0,\\
   \left|\arg\Psi(e^{iG})-\operatorname{tr}(\operatorname{diag}(c_\omega)G)\right|
        &\le \|G\| E_0 \quad (G=G^*,\ \|G\|\le .1).
 \end{aligned}                                                    \tag{6}
$$
Use operator norm and the continuous argument given by the series.

For the real part, use $F(t)=A_*^{1/2}(I+t(V_0-I))A_*^{1/2}$ for $0\le t\le1$. Its norm is at most $\delta$ and $\|F'\|_{\rm HS}^2\le2\delta E_0$ by unitarity, where HS denotes Hilbert–Schmidt norm. The first derivative of $\operatorname{tr}\Sigma^{j-1}F(t)^j$ at zero has real part bounded in absolute value by $j\delta^{j-1}E_0$, using the nonnegative diagonal entries of $I-\operatorname{Re}V_0$. The second derivative has modulus at most $2j(j-1)\delta^{j-1}E_0$ throughout by using the two Hilbert–Schmidt factors. Thus the total beyond $j=1$ costs at most $E_0\sum_{j\ge2}j\delta^{j-1}<.05E_0$. The first term has real part $-E_0$.

For the imaginary part take $F(t)=A_*^{1/2}e^{itG}A_*^{1/2}$ instead. Put $V_2=\operatorname{tr}A_* G^2\le3E_0$ by the cosine inequality. The linear part of the series is $i\operatorname{tr}(\operatorname{diag}(c_\omega)G)$ by summation, and the quadratic term is real since $F(-t)=F(t)^*$. The third derivative of the $j$th trace has modulus at most
$$
                  j^3 \delta^{j-1}\|G\| V_2 .
$$
Indeed a single thrice differentiated factor has trace norm at most $\|G\| V_2$ by placing $G A_*^{1/2}$ and its adjoint on the outside. For two or three differentiated factors use the Hilbert–Schmidt bound $\sqrt{\delta V_2}\|G\|^{l-1}$ for two of derivative orders $l\ge1$, and the operator bound $\delta\|G\|^l$ for every other factor. The Taylor remainder thus costs at most $\|G\|V_2\sum_{j\ge1} j^2\delta^{j-1}/6\le\|G\| E_0$. This proves (6).

## 4. Removing the exceptional labels and bounding the tails

Let $D_x,D_y$ be the positive diagonal matrices at $x,y$. Use Haar probability on the pair of unitary matrices $L,M_1$ of sizes $n,k$ and uniform probability on the power angle $\phi\bmod 2\pi$. Set
$$
 V_0=e^{i\phi}W(L,M_1),\quad
 f=\operatorname{tr} W(D_x L,D_y M_1)/H .
$$
Omit the second block when $k=0$. At these tilted matrices the full character $R_{pJ}$ is
$$
 \Xi z^{-b+p}\int e^{-i(b-p)\phi}\Psi(V_0)\,Y_{pJ}(D_x L,D_y M_1)
                      \frac{d\phi}{2\pi}.                          \tag{7}
$$
The atypical terms in that character satisfy
$$
 |R_{pJ}-R^+_{pJ}|(D_x L,D_y M_1)
           \le w_{pJ}\exp(4C-b\eta/32).                              \tag{8}
$$
Here the notation means absolute value of the evaluated difference. For $k=0$ there are no such terms. Otherwise argue as in M (12), first at the positive diagonal. Fix the pair of auxiliary types in $F^p A$ before multiplying by $J$. In an atypical summand all ordinary row labels $\alpha$ have $\alpha_n<k$. Their dimensions are at most $(bs+N+1)^{n^2}\le e^{2C}$, by counting interlacing arrays. Since $x$ is ordered, the trace on each row label is bounded by the dimension times its leading monomial. Bounding the corresponding part of the full positive trace thus costs at most $e^{2C}2^k$ times the trace at $x_n/2$. The auxiliary trace before inserting $J$ can only decrease.

Replacing $x_n$ by $x_n/2$ decreases the sum of the activities by at least
$$
                zH x_n(H_{s-1}/H)/2\ge b\eta/13
$$
by (T3). Each logarithmic factor $-\epsilon_\omega\log(1-\epsilon_\omega u)$ in $\log\Xi$ has derivative at least $1/1.01$ throughout the interval. Thus the new generating function at $z$ is at most $\Xi e^{-b\eta/14}$, and bounds its degree $b-p$ coefficient after division by $z^{b-p}$. Restore the ordinary correction $J$ and take the required auxiliary types. This proves (8) on the positive diagonal, and hence on its unitary translates by positivity of the removed character.

Let $D_{\rm ang}$ be the maximum chord distance among all eigenvalues of $L,M_1$ together. We have
$$
 E_0=zH\big(1-\operatorname{Re}(e^{i\phi} f)\big)
       \ge .99 b(1-|f|)\ge b\eta d\,D_{\rm ang}^2/2048 .              \tag{9}
$$
Indeed the eigenbasis pairing from M (13) applies with the same monomial law $P_\omega=u_\omega/(zH)$ as in (T2). Each even addition increases the corresponding diagonal entry by a factor at least $x_n\ge\eta/2$ and each permitted odd addition by at least $\min y_j\ge.97\eta$. For a mixed pair the restriction to monomials of degree $s-1$ missing the specified odd letter leaves total weight relative to $H$ at least
$$
       (H_{s-1}/H)(1-\mathbb E_P\beta_1)\ge .328\,(99/101)d
$$
by interlacing and deletion of the largest odd parameter as there. Thus the sum of the smaller weights in either kind of pair is at least $\eta d/7$. Using a pair at distance at least $D_{\rm ang}/2$ and counting each monomial at most twice gives (9).

Put $R_0=1/(2\cdot10^5m(C+D))$. When $D_{\rm ang}>R_0$, (1) and (9) give $E_0\ge10^4 C$. By (6)–(8) this makes $R^+_{pJ}$ exponentially small. To divide by $P$ we spell out uniformity on replacing $D_y M_1$ by $vD_y M_1$, $|v-1|\le2/b^2$. In (7) this inserts $v^{|\beta|}$ in each diagonal entry of $A_*$ in the numerator, leaving $\Xi$ unchanged.
The operator norm remains below $.02$ and the trace norm of the change is at most $(4s/b^2)zH$. Telescoping each power of the matrix in the logarithm of the numerator costs a total of at most $(4s/b^2)zH/(1-.02)<1$. The bound for $Y_{pJ}$ and (8) each increase by at most a factor $\exp(4(bs+N+1)/b^2)$ by their degrees, including the possible dual factor. The circle around $1$ from M §4 now gives the uniform bound
$$
 \left|R^+_{pJ}(D_x L,D_y M_1)/P(D_x L,D_y M_1)\right|
                 \le w_{pJ}e^{-1000C}\qquad (D_{\rm ang}>R_0).        \tag{10}
$$
Indeed on that circle the reciprocal of $P$ costs at most $e^{6C}$, and the maximum principle applies to the canceled quotient. For $k=0$ no division is needed.

## 5. The common integral

Use the highest matrix coefficient $c(L,M_1)$ of M (9), with the present $\tau,\nu$. By that equation the middle expression of (5) is the integral of $R^+_{pJ}/P$ at the tilted matrices against $\overline c$. By (10) we need only the region $D_{\rm ang}\le R_0$. Rotate the two matrices by the same scalar to write them as $e^{iX},e^{iY}$ with $X,Y$ Hermitian of norm at most $2R_0$. Translate the power angle to keep $V_0$ unchanged. The joint integrand after (7) is unchanged because the scalar weight of $Y_{pJ}$ is $sp-B+N$ and that of the label is $sb-B+N$. For example one can rotate by the inverse of an eigenvalue of $L$ selected by increasing principal argument.

In these coordinates take $|\phi|\le\pi$. If $|\phi|>8mR_0$, every eigenangle of $V_0$ has distance at least $4mR_0$ from zero on the circle, since $2sR_0\le4mR_0$. Thus $E_0\ge .99 b(2/\pi^2)(4mR_0)^2>10^4 C$ by (1), so the integrand in (7) has modulus at most $e^{-1000C}w_{pJ}$. Let $\mathcal B$ be the remaining region $D_{\rm ang}\le R_0,\ |\phi|\le8mR_0$. Put
$$
    A_1=|\Psi(V_0)c(L,M_1)|,\qquad
    I_0=P(x,y)^{-1}\int_{\mathcal B} A_1 .
$$
Throughout $D_{\rm ang}\le R_0$ we have
$$
 P(x,y)\le e^{3C},\qquad
 \left|\log\frac{P(D_x L,D_y M_1)}{P(x,y)}\right|\le8nk R_0 .
$$
The first bound uses $1+8/(\eta d)\le(2b)^3$. The second uses the determinant and norm series of M §5 at the rotated matrices. Thus the integrated atypical error (8) is also negligible after division on this region.

On $\mathcal B$ write $V_0=e^{iG}$ with $G=\phi I+dW(X,Y)$, using the differential at the identity. Then $\|G\|\le12mR_0$. The linear phase in (6) is
$$
       b\phi+\sum_i b\mu_i X_{ii}+\sum_j b\pi_jY_{jj},
$$
since the diagonal of the differential on each monomial is given by its exponents. On $A_1\ge e^{-100C}$ we have $E_0\le100C/.95$. As in M §5, each leading principal minor of the unitary matrices is an average of unit phases of angles bounded by $2mR_0$, with mean angle the trace of the indicated block. The argument differs from that mean by at most $8mR_0$ times minus the logarithm of the modulus. Thus, using the same choice of continuous phases there and in (6),
$$
 |\arg(e^{-i(b-p)\phi}\Psi(V_0)\overline c)|
   \le 8mD R_0+2DR_0+(12/.95+8)100mR_0 C
   < .012 .
$$
Here the residual diagonal term is $(B-N)\operatorname{tr} X/n$. For nonzero $d_{pJ}$,
$$
 \left|Y_{pJ}(D_x L,D_y M_1)/d_{pJ}-1\right|
       \le 2(sp+N+1)R_0 .
$$
Indeed its containing tensor space uses at most $sp+N+1$ ordinary or dual letters acted on by these matrices. Its positive diagonal trace normalizes the unitary trace to an average. This holds also with an auxiliary multiplicity space since the operators commute with the auxiliary groups.

It follows that the real part of the integrand from (7) against $\overline c/P$ on this good region is between $.9$ and $1.1$ times $A_1w_{pJ}/P(x,y)$. The part with $A_1<e^{-100C}$ has absolute value at most $2e^{-100C}w_{pJ}$. Zero-dimensional terms vanish.

Finally take $L,M_1$ within operator distance $b^{-2}$ of the identity and the original power angle of absolute value at most $b^{-2}$. The Haar covering bound of M §5 and the angle probability $1/(\pi b^2)$ give total probability at least $e^{-9C}$. This set is in $\mathcal B$ after rotation, and $A_1\ge1/2$. Indeed in the original coordinates the operator angles in $V_0$ are at most $(2s+1)b^{-2}$, so (6) controls $|\Psi|$ by $E_0\le 1.01 b(2s+1)^2 b^{-4}/2$. The minors in $c$ have angles at most $2m b^{-2}$ in their exterior power averages and there are at most $\tau_1+\nu_1\le3b$ factors. This proves $I_0\ge e^{-16C}$. Combining the bounds and (8), (10) proves (5).

## 6. Insertion in either auxiliary alphabet

For any one of the four costs and $p<D$, we have
$$
                     w_{pJ}\le .01 w_{p+1,\mathbf1}.                  \tag{11}
$$
If the corresponding auxiliary degree is zero then the cost is zero. Otherwise use the summand $P_{s-1}(U|V)\otimes Z$ for a $Z$ cost and $P_{s+1}(U|V)\otimes R$ for an $R$ cost. A monomial in the first factor labels a copy of the auxiliary space. The total weight of labels is at least $.328 H$ by (T3) for the former and at least $H$ by multiplication by the first even letter for the latter. Each individual label has weight at most $4\delta/(zd)$. Indeed for degree $s-1$ multiply by the first even letter, and for degree $s+1$ remove one letter and use $\max(1,y_1)\le4/d$, with the odd parameter omitted when $k=0$.

At most $D$ of the labels are occupied in any summand of $F^p A$ decomposed by occupancies. The remaining weight is thus at least $H/4$ by (1), (3) and $zH\ge.99b$. Each indicated ordinary or dual correction letter costs in total positive trace at most $4m/(\eta d)$, using (T3). As in M §6, insert the auxiliary copy at any empty label. Occupancy one allows either sign. A resulting occupancy can be marked in at most $D$ ways to recover the old summand, and this reasoning preserves both auxiliary types. Thus
$$
 d_{pJ}\le\frac{16mD}{\eta d H}d_{p+1,\mathbf1},\qquad
 w_{pJ}\le\frac{16mD}{\eta d zH}w_{p+1,\mathbf1},
$$
which proves (11). At $p=D$ every cost vanishes by auxiliary degree.

Moreover $d_{D,\mathbf1}>0$. Choose $B$ distinct labels of degree $s-1$ and $N$ distinct labels of degree $s+1$, using the same available-weight estimate at each choice. Each occupancy-one summand contains the auxiliary tensor product $Z^{\otimes B}\otimes R^{\otimes N}$ and thus the required two Schur types. Together (4), (5), (11) prove the promised general bound
$$
 D_\epsilon(b,s;\rho)
        \ge\frac{e^{-17C}}{x^\tau y^\nu}
             \Xi\sum_{p=0}^D z^{-b+p}d_{p,\mathbf1}>0 .              \tag{12}
$$
Indeed the factor remaining in (5) is at least $1/2-2\cdot4\cdot.01>.4$, and $d_*\ge1$.

## 7. The gain

Return to the two ordinary multiplicities. Use $\epsilon=(-1)^q$ in (12). The first $g$ even parameters all equal one by the equality of their means. Omit these parameters to get $x'$, and let $H'=H_{s-g}(x',y)$ be the character of $W^-$ at this diagonal. Use the unsigned bound of H §3 and embed the old factors as in E §5. This gives
$$
 S\le \frac1{x^\tau y^\nu}
  \sum_{p=0}^D \operatorname{tr}F^{a-p}W^-(x',y)\ d_{p,\mathbf1}.
$$

For clarity, the source bound works also when $n=g$ or $s=g$. In the ordinary Cauchy kernel of H §3 use $a$ slots of weight $s-g\ge0$ and take the positive letters in the order given by the remaining $n-g$ even letters, then $V$, then $Z$. Its top positive label is read from the positive part of $\rho^-$. If $n=g$ the first block is absent. The geometric series on each slot is still the sum of the terms of local degrees $s-g+h-l$, including degree zero and omitting negative degrees. Multiplication by one copy of each fresh even letter therefore preserves the weight and parity needed for the bound. This argument for the upper bound has no raising or contraction costs.

If $H'=0$ the source vanishes since $a>D$. Otherwise set $r=H'/H$ and let $w$ be the largest monomial of $W^-$ divided by $H$. Completing with the first $g$ letters gives $w\le\delta/(zH)\le .01/(.99b)$. Use $N_j=\binom{g+j-1}j$. For $s>g$ the paired monomial estimate M (18) gives
$$
 1\ge N_g r+\sqrt{2N_{g-1}N_{g+1}r(r-w)},\qquad
 r\le w+\frac1{N_g+\sqrt{2N_{g-1}N_{g+1}}}.
$$
Since $2N_{g-1}N_{g+1}/N_g^2=4g^2/((2g-1)(g+1))\ge16/9$ and $N_g\ge3^{g-1}$ by consecutive ratios, the reciprocal is at most $(9/7)3^{-g}$. At $g=1$ it is $\sqrt2-1$. The paired estimate also holds for a purely odd old alphabet, since the splitting argument only counts pairs of monomials. At $s=g$ we can skip that estimate since $r=w$.

Put $L_0=\min(g,\log(1/\delta))\ge\mathcal L$. We obtain
$$
                   r+a w\le e^{-.84 L_0}.                           \tag{13}
$$
Indeed $(a+1)w\le\delta/.99$. For the first three gaps the bounds just obtained give (13) directly. For $g\ge4$ the left side multiplied by $e^{.84 L_0}$ is at most
$$
             \frac97 (e^{.84}/3)^4+.01^{.16}/.99 <.95.
$$

For $v=a-p$ the cycle estimate at the end of M §7 gives
$$
          \operatorname{tr} F^v W^-\le H^v(r+aw)^v/v! .
$$
Hence the comparison factor for this term against (12) is at most
$$
            e^{17C}z^g\frac{(zH)^v}{v!\,\Xi}\,e^{-.84v L_0}.
$$
We have $z\le\delta$ by the pure first-letter monomial, and $(zH)^v/v!\le e^{zH}$. From $\log(1+u)\ge u-u^2/2$ and $-\log(1-u)\ge u$ we have $\log\Xi\ge zH-\delta zH/2$. Thus the logarithmic cost is bounded above by
$$
        17C+.01 b-.84(a-D)L_0\le-.8 a\mathcal L
$$
using $17C\le.001b$, $a\ge.99b$, $D\le.001b$ and $L_0\ge\mathcal L\ge1$. Summing proves (2). $\square$

## 8. A test with a quarter in the product

A further sufficient condition for the alternative atom test in §1 is
$$
                 b\,s^{3/2} A_{1/4}\le 1/40000 .                    \tag{14}
$$
This uses the specific target means of §1. Put $M_0=\max(1,\mu_1)$ so $s(M_0-1)\le s(s+D)/b<.01$ by (3). In the degree-$s$ law at interpolation zero, the notation of [the occupation lemma](Tilt.md) gives $\widehat\mu=\mu$, $\widehat\pi=\pi$ and $\xi\ge1/3$. The exceptional alphabet with one forced even letter from its §2 is excluded by (14), since it would have $A_{1/4}\ge .98/4$.

Use the second estimate for $C_0$ there with $\kappa_0=\log(1+M_0)/M_0$ in place of $.685$ and $K=1+M_0$. This works by monotonicity of $\log(1+v)/v$. In (T6) there is no odds loss, the prefactor is bounded by $16\sqrt s$ using $T\le s$ in that notation, and the insertion recurrence in its §4 gives $\xi^r\le 9(M_0/(1+M_0))^r$. Finally
$$
  \frac{d}{dv}\log\!\left(\frac{v}{1+v}
                 e^{-\log(1+v)/v}\right)
         =\frac{\log(1+v)}{v^2}\le\log2\quad(v\ge1).
$$
Since the quantity inside the logarithm equals $1/4$ at one, we get
$$
                 p_0\le144\sqrt s\, 2^{.01} A_{1/4}
                                 \le146\sqrt s\, A_{1/4}.
$$
Thus $bp_0\le1/(256s)$ as claimed. In this application one may replace $2bp_0$ by $292 b\sqrt s\, A_{1/4}$ inside the logarithm in §1.

## 9. Families of linear complement height

Let $u$ tend to infinity, $t=2u$, $1\le g\le u$, $s=t+g$. Choose $a$ to be either $2^{\lfloor3u/2\rfloor}$ or that number plus one, so either sign at $q=a+s$ is available. Put $b=a+g$ and write $a-s=2v+e$ with $e=0,1$. Take the old signed list to start from
$$
                  (q^u,t^v,u^e)
$$
padded to length $a$. This has sum $at$. Choose any two partitions $\zeta,\kappa$ of respective sizes $B,N\le\lfloor a^{1/3}\rfloor$, including the empty choices. Modify the list as follows.

* Add the parts of $\zeta$ to the first rows of the $t^v$ block.
* If $B\ge N$ shorten the last $B-N$ rows of the same block by one each. If $B<N$ place $N-B$ extra ones after the positive block.
* At the end put the negatives of the parts of $\kappa$ in reverse order, leaving zeros between the two blocks.

These instructions give a decreasing signed list $\rho^-$ for large $u$, since the modified stretches are disjoint and the positive and negative lengths together are at most $u+v+1+2\lfloor a^{1/3}\rfloor<a$. The sum is unchanged. Recover $\lambda_i=q-\rho^-_{a+1-i}$ and prepend $g$ copies of $q$ to $\rho^-$ for the target list $\rho$. Take $n=g+u$ and $k=t$. The two auxiliary diagrams at the cut are exactly $\zeta,\kappa$. All $t$ column counts $\nu_j$ equal $v+O(1+a^{1/3})$. The height of the positive diagram is asymptotic to $a/2$ and its area below row $s$ is asymptotic to $au$.

Here $\eta,d$ are bounded away from zero, $C=O(u^3)$ and $D=O(a^{1/3})$. Thus the first test of (1) holds eventually. Also
$$
             A_{.40}\le .51^{2u}\,.40^g,\qquad
             1.01b\cdot32 A_{.40}\le e^{-g}
$$
eventually, and the product with $b$ tends uniformly to zero. Indeed $1.5\log2+2\log(.51)+1+\log(.40)<0$. We therefore have $\mathcal L=g$. Applying (12) to $\rho^-$ itself at order $a$, degree $t$, row count $u$ and column count $t$ gives strict source positivity. The same scale test holds, its first prescribed mean tends to one, and the product bound uses just $.51^{2u}$. Consequently
$$
                  T\ge e^{.8ag} S,\qquad S>0
$$
in these families. The former concentration test in M at this cut would already fail with $N=0$, since $b^2\cdot .51^{s}\ge b^2\cdot .51^{3u}\to\infty$.

The proof gives an explicit comparison for these cuts and does not construct an injective map. For context on overlap with asymptotic positivity see [the discussion of Liu's preprints](../growing-excess/Proof.md) §7. We make no priority claim. The unrestricted conjecture remains open.
