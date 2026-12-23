# Growing deviations from a hook below the second row

Research draft of 23 December 2026. Independent mathematical review of the argument and its earlier project inputs is pending. Work in characteristic zero.

## 1. Result and reduction

Take $b>a$, $\lambda=(A,B,q,\ldots)\vdash ab$, and set
$$
 \begin{gathered}
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad L=\ell(\lambda),\\
                   m=\sum_{i\ge4}(\lambda_i-1)_+ .
 \end{gathered}
$$
Thus $m$ counts boxes below the third row and to the right of the first column. There is no charge for a missing row or a row of ones.

**Theorem 1.** For some absolute $\epsilon>0$ and all sufficiently large $a$,
$$
       \boxed{\quad
          m\le\epsilon\max\left\{\sqrt L,\frac{\sqrt a}{(\log a)^{1/3}}\right\}
                 \quad\Longrightarrow\quad S\le T .
                         \quad}                                              \tag{1}
$$
The gap, the first three row lengths and the height are unrestricted. In particular the result applies for a fixed fourth row bound and a growing number of rows longer than one within this budget. It gives no numerical onset or value of $\epsilon$. The unrestricted conjecture remains open.

This extends [the comparison for hooks](../ternary-hooks/Hook.md), denoted H. That argument conditions on the number of missing rows. Each new exceptional box can be assigned to either the distinct choices or the multiset in H. It is important to sum over both assignments before the comparison. The leading factor is a Schur polynomial times a binomial power. We control its change with the cap separately from the error in its value.

**Reduction.** Suppose (1) fails for all choices of constants and take a sequence of failures with $a\to\infty$ and $m=o(\max\{\sqrt L,\sqrt a/(\log a)^{1/3}\})$. By Pieri $L\le a$. We may suppose $m\ge1$ by H. Write $\gamma=(\lambda_i-1)_{4\le i\le L}$ with zero parts removed, and put
$$
        N=L-m,\quad M=B-1,\quad Q=q-1,\quad W=(MQ)^{1/3}.
$$
We verify that $N$ is eventually positive. Repeat [H, Section 1.2](../ternary-hooks/Hook.md#12-deduction-of-theorem-1). The box count past the first column below row two is $q-1+m$ and the whole area below row two is $q+L-3+m$. Since $m=o(\sqrt a)$, the same previous estimates give
$$
       b/a\to1,\quad a^2/(\log a)^2\lesssim B=o(a^2),\qquad
        (2-o(1))a\le q\le a^{9/5}(\log a)^5 .
$$
After row three the area is $L-3+m$. The [leading row bound](../arbitrary-leading-rows/Scale.md#1-statement) gives
$$
          L-3+m\gtrsim\min(a,W)\gtrsim a/(\log a)^{2/3}.
$$
Consequently $N\sim L$ and $m=o(\sqrt N)$.

As in H use $X=M/N$, $Y=Q/N$ and $\rho=N/(XY)$. The distinct pair and cap tests in [the exterior calculation](../ternary-exterior/Exterior.md#2-the-discrete-minimum) use exactly this $N$, since the total deviation at base one through row $a$ is $a-L+m$. In particular (5) there gives $Y\to\infty$ after $X=o(N)$ as in H, and its Theorem 3 applies to the legal diagonal tail. Thus, after passing to a subsequence, we have all the assumptions [H (2) and (3)](../ternary-hooks/Hook.md#11-a-strict-comparison-on-sequences), including $a=O(N)$ at $\rho_0=0$ and the cost margin $a-o(N)$ at $\rho_0=9/2$. In the latter case
$$
                     X\asymp N/Y,\qquad Y=O((\log N)^2),                     \tag{2}
$$
since $Y=N^2/(\rho M)$ and $\log a\asymp\log N$. The proof of the step comparison below uses these scale and cost assumptions, (2) at the boundary, and $m=o(\sqrt N)$.

Use the same steps as [H, Section 2](../ternary-hooks/Hook.md#2-separating-an-outer-increment-from-a-change-of-cap), grouping $b-a$ into $\min(b-a,\lfloor N/3\rfloor)$ positive parts as evenly as possible. For one step the endpoints are $(n,c+d)$ and $(n+1,c)$. Put $k=n+1-L$ so $1\le k\le a-2N/3$, $c\ge a$, $n,c\sim a$ and $d=O(1+a/N)$. Write $P(n,c)$ for the multiplicity with the fixed tail and adjusted first row. It suffices to prove, for an arbitrary sequence of selected steps,
$$
      G=P(n+1,c)-P(n,c)>0,\qquad |D|=o(G),\qquad D=P(n,c+d)-P(n,c).            \tag{3}
$$

## 2. Exact marked character

Use $\mathcal H_c,\mathcal H_c^+,V_c,W_c,W_c^+,\Delta,C,J$ of [H (5)–(7)](../ternary-hooks/Hook.md#21-the-coefficient-identities). Thus $\mathcal H_c$ consists of $x^v u^i$ with $v+i\le c$, $\mathcal H_c^+$ omits the unit letter, $V_c$ counts distinct choices on $\mathcal H_{c-1}$ with variable $z$, and $W_c,W_c^+$ count multisets on the two alphabets with variable $y$. Use empty alphabets at negative caps. The crossing and diagonal factors are
$$
       C=\prod_{\tau=1,x,u}(1+y\tau/z)^{-1},\qquad
                    J=V_{c+d}W_{c+d}/(V_cW_c).
$$
Use an auxiliary alphabet $P$ distinct from the multiplicity notation $P(n,c)$. Set
$$
 \begin{aligned}
 \mathcal B_c(P)={}&
    \prod_{p\in P}
       \frac{\prod_{\tau=1,x,u}(1-p/(z\tau))}{1+yp/z^2}\\
 &\cdot\prod_{j\ge1}\prod_{l\in h_j[P]}
 \frac{\displaystyle\prod_{t\in\mathcal H_{c-1-j}}(1+z^{1-j}lt)}
      {\displaystyle\prod_{t\in\mathcal H_{c-j}}(1-yz^{-j}lt)},\\
            B_c={}&[s_\gamma(P)]\,\mathcal B_c(P).
 \end{aligned}                                                              \tag{4}
$$
Here $l$ runs over monomials in the complete symmetric polynomial. All operations need degrees only through $m$ in $P$. The coefficient formulas are
$$
 \begin{aligned}
       G&=[z^N y^k x^M u^Q]\,\Delta C V_c W_c^+ B_c,\\
       D&=[z^N y^{k-1} x^M u^Q]\,\Delta C V_c W_c (J B_{c+d}-B_c).
 \end{aligned}                                                              \tag{5}
$$

Indeed use the [mixed character identity](../mixed-center/Mixed.md) at base one. The negative partition is the column $(1^{n-L})$. As in H transpose only the negative alphabet and use the single letter $y/z$. With $j$ positive exceptional letters, choices without a deficit are exterior with cap $c-1-j$, and choices with one deficit are symmetric with cap $c-j$. Normalizing every positive exceptional letter by $1/z$ changes $[z^L]$ to $[z^{L-m}]$ and gives (4), including the $z^{-2}$ in the contraction. The root factors involving positive exceptional letters have numerator $1-p/(z\tau)$. All normalizations are the same for both outer degrees. This proves (5).

**Residues.** The three crossings $z=-y\tau$ still have zero total residue after the other extractions. At such a point the factor $1+yp/z^2$ in (4) cancels $1-p/(z\tau)$. For every $j$ and $l$ the numerator choices cancel the denominator choices on $\tau\mathcal H_{c-1-j}$. If $\tau=x$ or $u$, the remaining letters omit that variable. To check exponents, undo the normalization $P\mapsto P/z$ in (4) and use $z^{-L}$ in the integral. The remaining roots for each $p$ then also omit $\tau$. The residual $z^{-L}$ gives exponent $-L$ in $\tau$, and the remaining Laurent monomial from $\Delta C$ has bounded powers. This cannot supply $M,Q$. For $\tau=1$ the surviving letters at degree $j$ have total degree $c-j$, including $j=0$. After the extraction in $y$, at least $n-1$ letters are used, with total decrease at most $m$ in their degrees. Remaining roots cost at most another $m+O(1)$ in negative exponents. The resulting degree exceeds $M+Q=o(a^2)$. As in H, include the unit cancellation for the gain, and apply the residue argument at the two caps separately for the loss. This proves the claimed freedom of the circles in (5).

## 3. Incorporating the Schur factor into the real minimum

Use the regular radii of H when $\rho_0<9/2$. For $\rho_0=9/2$ use its boundary box with the upper face changed to $w=\sqrt N$. Thus $x=e^{-\alpha}$, $u=e^{-\beta}$ and
$$
 \begin{array}{c|ccc|c}
      &z&\alpha&\beta&K\\ \hline
 \text{regular}&\rho e^w&s/X&t/Y&N\\
 \text{boundary}&e^w&sw/X&tw/Y&Y/\alpha\asymp N/w .
 \end{array}
$$
The regular boxes are fixed compact boxes in $s,t>0$ and real $w$, and at the boundary $1/5\le s,t\le1/2$, $1\le w\le\sqrt N$. Here $\alpha\to0$ by (2), even on the upper face. Define
$$
 H=\sum_{t'\in\mathcal H_{c-2}} t'\asymp \alpha^{-1}(1+\beta^{-1}),
 \qquad R_\pi=s_{\pi'}[\mathcal H_{c-2}],\qquad R=R_\gamma.                  \tag{6}
$$
The symbol $H$ in formulas denotes this sum. In prose H refers to the hook draft. We have $zH\gtrsim N$, since at the boundary $H\gtrsim N/w^2$. Also $m=o(K)$ in both boxes.

We add $\log R$ to the objective [H (8)](../ternary-hooks/Hook.md#3-radii-and-the-multiset-distribution). We give the real estimates here including the ratio bounds for subdiagrams that will be needed in the coefficient calculation. Let $f^\pi$ be the dimension of the symmetric group module and $F_\pi=f^\pi/|\pi|!$. The coordinates for log derivatives are the real counterparts of the angle coordinates in [H, Section 6](../ternary-hooks/Hook.md#6-three-angles-from-the-distinct-letters). In particular at the boundary they change $\log x,\log u$ by $\alpha p_3,\ p_2/Y+\beta p_3$.

### 3.1. The two estimates

Throughout the regular box, and at the boundary when $w\le w_0=10^6Y\log N$, one has $m/H=o(1)$ since $H\gtrsim N/(1+w_0)^2$ at the boundary. Uniformly for $\pi\subseteq\gamma$,
$$
 R_\pi=F_\pi H^{|\pi|}\exp E_\pi,\qquad
    |E_\pi|\lesssim|\pi|^2/H,\qquad
    |E_\pi-E_\theta|\lesssim m/H
                     \quad(\theta\subset\pi,\ |\pi|-|\theta|=1).              \tag{7}
$$
At real arguments the first two derivatives of $\log R$ in the given coordinates are $O(m)$.

For (7) use the one-color version of [the labelled expansion](../ternary-deviations/Deviation.md#3-a-logarithm-for-the-exceptional-rows) for
$\prod_{p\in P,t'\in\mathcal H_{c-2}}(1+pt')$.
Here are the estimates in this specialization. The singleton is exactly one after dividing by $H$. A block of $j\ge2$ prescribed labels is the uniform $j$-cycle multiplied by $(-1)^{j-1}(j-1)!\sum(t')^j/H^j$. Its group algebra norm on a fixed small complex neighborhood is at most $j! C_1^j H^{1-j}$, using the real $H$ on the right. Indeed the moduli of the powered sums are at most $C_1 H$, and the complex singleton sum has modulus comparable with $H$ by the two geometric series, since $c\alpha\to\infty$. For the central sums over set partitions, the ratio upon adding a label differs from the identity in norm by at most $C_2 m/H$. Expand on the block of that label and induct on the smaller sets, using norm at most two for each inverse ratio. The nonsingleton terms sum to at most
$$
        \sum_{j\ge2}\binom{m-1}{j-1}j! C_1^j H^{1-j}2^{j-1}=O(m/H).
$$
Branching and logarithms give (7), with $|\pi|$ in place of $m$ when stopping at $\pi$. Cauchy's estimate on a smaller neighborhood gives the derivative bounds, also using the explicit geometric sums for the singleton.

At the boundary when $w\ge w_0$ use
$$
 R_\pi=(1+O(e^{-w/(100Y)}))\,P_\pi(x),\qquad
 P_\pi(x)=x^{\sum_i\binom{\pi_i}2}
                            \prod_{\square\in\pi}(1-x^{h(\square)})^{-1},    \tag{8}
$$
where $h(\square)$ is the hook length. The first two derivatives of the relative error are $O(e^{-w/(200Y)})$. To check this specialize the proof of [the one-row approximation](../ternary-edge/Edge.md#42-large-values-of-the-count-parameter) to the single group $\prod(1+pt')$ above. The reference alphabet is $1,x,x^2,\ldots$, giving $P_\pi$ by principal specialization. The degree $j$ part of the log quotient is a multiple of $p_j(P)$ with absolute coefficient at most $CH(e^{-j\beta}+e^{-j\alpha(c-2)})$, by the geometric sums. Exponentiation by compositions gives degree $j$ norm at most $(N^5 e^{-w/(10Y)})^j$ in power sums. For one corner deletion the ratio of specializations is at most $(1-x)^{-2}e^{\alpha m}$ by telescoping the affected row and column hooks. There are at most $m^j$ corner paths of length $j$ and a prescribed sequence of rim hook removals can be refined deterministically into such paths. Since $\alpha m=o(w/Y)$ by (2), summing the geometric bound proves (8). On a complex disk of radius $N^{-10}$ in the log letters the same proof allows exponent $-w/(50Y)$ in the error. Indeed the decay coefficient $1/10$ can be lowered to $1/12$, and the absolute reference majorants change by $1+o(1)$ by the hook product, whose log derivative in $\log x$ is $O(m^2+m/\alpha)$. Cauchy's estimate absorbs the polynomial losses for two derivatives. In particular on the real box,
$$
                  R_\theta/R_\pi\le N^4 e^{\alpha m}
                          \quad\text{for one corner deletion in (8)}.        \tag{9}
$$

### 3.2. Stationarity

We have $|\log R|=o(N)$ in the regular box and $|\log R|=o(Nw)$ at the boundary. Indeed (7) costs $O(m\log N+m^2/H)$ and (8) costs $O(m\log N+\alpha m^2)$. These estimates preserve the compact box arguments of [H, Section 4](../ternary-hooks/Hook.md#4-existence-of-the-stationary-point) including the trial with $w$ growing sufficiently slowly at the boundary. There $w\to\infty$ and $s,t\to1/3$ at a minimum. At $w=\sqrt N$ we have (8), and the derivative of $\log R$ along $w$ costs
$$
                     O(m^2/X+m/w)=o(N/X),
$$
since each nonmonomial hook contributes at most $1/w$. In H the error $O(N/w^2)$ on this face is now $O(1)=o(N/X)$. The positive derivative supplied by (3) of H and $k\le a-2N/3$ still excludes that face. Thus the modified objective is stationary in the three log radii.

In both regimes $R$ has nonnegative coefficients. At the chosen radii give its monomials probability proportional to their values, including coefficients. The trace of their covariance matrix in the scaled angle coordinates is $O(m)=o(K)$. This follows from (7) or from (8), since the monomial there has no second log derivative and each hook contributes at most one to the second derivative in $p_3$. The estimates of [H, Lemma 4](../ternary-hooks/Hook.md#6-three-angles-from-the-distinct-letters) hold here unchanged. They use $U=1/\alpha\to\infty$, $Y\to\infty$, $X=o(c)$ and $K$ at least a positive power of $N$.

## 4. A uniform estimate that retains the two assignments

Use the minimizing radii and let $z',x',u'$ denote arbitrary phases on those circles. Keep $y$ as an indeterminate. Write $\|f\|_r=\sum_j |[y^j]f| r^j$ for $r\ge0$. In each homogeneous degree in $P$ take the sum of this norm over the coefficients in the power sum basis before any finite specialization. Use
$$
 r_0=\min(1,\rho),\quad 0\le r\le C_0 r_0,\quad
 A_r=1+r/z,\quad
              \eta=d(z+r_0)(1+\beta^{-1})x^c
$$
for any fixed $C_0$. As in [H (14)–(15)](../ternary-hooks/Hook.md#5-the-gain-compared-with-the-added-diagonals), $\eta x^{-k}=o(1)$ and $\|J'-1\|_r\lesssim\eta$. Let $R'=R(x',u')$ and use a prime for evaluation of (4) in these same three phased variables.

**Lemma 2.** Uniformly on these circles,
$$
 \begin{aligned}
       \|B'_c-(1+y/z')^m R'\|_r&=o(A_r^m R),\\
       \|B'_{c+d}-B'_c\|_r&\lesssim \eta A_r^m R .                           \tag{10}
 \end{aligned}
$$
The second estimate is needed even if $\eta$ is much smaller than the relative error in the first.

**Proof.** Set $v_*=1+y/z'$ in the range (7), and $v_*=1$ in the range (8), using (7) at the common endpoint. Compare $\mathcal B'_c$ with
$$
     \mathcal R(P)=\prod_{p\in P,t'\in\mathcal H_{c-2}(x',u')}
                                    (1+v_*pt').
$$
By exterior Cauchy its Schur coefficient at $\theta$ is $v_*^{|\theta|}R'_\theta$. In (8) replacing $1+y/z'$ by one in this reference costs at most $(A_r^m-1)R=o(R)$ at the desired coefficient, since $m r/z=o(1)$. Put
$$
    E=\log(\mathcal B'_c/\mathcal R),\qquad
    D_1=\log(\mathcal B'_{c+d}/\mathcal B'_c).
$$
These formal series have zero constant term in $P$. For a series $F$ use the truncated norm
$$
            \|F\|_{r,b}=\sum_{j=0}^m b^j\|F_{[j]}\|_r ,
$$
where $[j]$ denotes homogeneous degree in $P$. It is submultiplicative in the degree truncation. We use the weights
$$
      b_*=
         \begin{cases}
          2m/H,&\text{in (7)},\\
          N^6 e^{\alpha m},&\text{in (8)}.
         \end{cases}
$$
These weights are unrelated to the larger plethysm parameter $b$.

For either choice,
$$
           \|[s_\gamma(P)]\,\mathcal R(P) F\|_r
                        \le A_r^m R\,\|F\|_{r,b_*}.                           \tag{11}
$$
Indeed a power sum product of type $\mu\vdash j$ contributes via skew characters at $\gamma/\theta$. Its absolute coefficient is bounded by $f^{\gamma/\theta}$, the number of standard tableaux of the skew shape. This also follows by refining each rim hook deletion into a deterministic sequence of corner deletions. In (7),
$$
          R_\theta/R_\gamma\le(2m/H)^j f^\theta/f^\gamma
$$
by iterating the estimate on one box. Sum using $\sum_\theta f^\theta f^{\gamma/\theta}=f^\gamma$, counting standard tableaux by their initial subshape. This cancellation of the dimension ratio avoids a further factor $m^j$. In (8), (9) and at most $m^j$ corner paths suffice. Finally $|R'_\theta|\le R_\theta$ and $A_r\ge1$.

We show
$$
                    \|E\|_{r,b_*}=o(1),\qquad
                    \|D_1\|_{r,b_*}=O(\eta).                                 \tag{12}
$$
By (11), applied to $\exp(E)-1$ and $\exp(E)(\exp(D_1)-1)$ respectively, these imply (10).

### 4.1. Bounds before weighting

The following estimates follow by expanding the logarithm in (4). In the site products let $p$ now denote the positive degree of a site and $l$ the cycle length in the logarithm. The total degree is $j=pl$. Complete functions at $l$th powers have power sum norm one, by their expansion into cycle types. A sum over pairs at powered letters is bounded by $C H$. Here and below $C$ in estimates denotes a fixed constant.

* For $p=1$ in (7) the distinct term of $E$ cancels at $y=0$. At $j\ge2$ the remaining terms have norm at most $C^j H r/z$, since $r/z$ is bounded and the difference of $(1+y/z')^j$ from one has that bound without $H$. At $j=1$ the only site contribution is $(y/z')$ times the difference of the two alphabets at caps $c-1,c-2$, times $p_1(P)$. It has norm at most $C(r/z)(1+\beta^{-1})x^{c-1}$. In (8) the entire distinct term cancels and only the multiset term of norm at most $C^j H (r/z)^j$ remains.
* For $p\ge2$ the bound per term is $C^j H z^{l-j}$. This includes the multiset contribution since $(r/z)^l$ is bounded by $C^j$.
* The first line of (4) contributes at most $(C e^\beta/z)^j$ from its logarithm. This includes $r/z^2\le C/z$.

In $D_1$ the first line of (4) cancels exactly. At any $p\ge1$ its site contribution at cycle length $l$ is bounded by
$$
        C^j z^{l-j}d(1+\beta^{-1}) x^{l(c-1-p)}.                              \tag{13}
$$
Indeed only the new diagonals occur. Sum the geometric series with ratio $(u/x)^l$ in modulus. We can absorb the number of divisors of $j$ in $C^j$.

### 4.2. Applying the weights

First use (7). Here $\alpha m=o(1)$ by (2) at the boundary, and by $H\asymp XY$ and $Y=o(X)$ with $XY\gtrsim N$ in the regular case. Thus $x^{-1-m}=O(1)$. Both $b_*=o(1)$ and $b_*/z=o(1)$ hold. The total weighted contributions to $E$ in the order above are bounded by a constant times
$$
 b_* (r/z)(1+\beta^{-1})x^{c-1}
          + H b_*^2 r/z
          + H b_*^2/z
          + b_* e^\beta/z .
$$
For the third term, factor $b_*^j z^{l-j}$ as
$(b_*^2/z)b_*^{l-1}(b_*/z)^{j-l-1}$ for $p\ge2$. The resulting geometric sums converge. All displayed terms are $o(1)$ since $zH\gtrsim N$, $m=o(\sqrt N)$ and $e^\beta/(zH)\lesssim1/N$. For the last bound in the boundary box use $\beta\le w/(2Y)$ and $H\gtrsim N/w^2$. In the first term one may use $(1+\beta^{-1})/H\lesssim\alpha$. In (13) retain $x^{c}$ at a bounded cost, then sum using $b_*^j z^{l-j}=b_*^l(b_*/z)^{j-l}$. This gives $O(b_*d(1+\beta^{-1})x^c)=O(\eta)$, since $b_*/z=o(1)$.

Now use (8). We have $\log b_*=o(w)$, $\beta=o(w)$, $H\le N^2$ eventually, $r=O(1)$ and $z=e^w$. The choice $v_*=1$ in this range ensures a saving of $O(e^{-w})^j$ for the degree $j$ term of the first bullet. A saving of only $O(e^{-w})$ there could be lost to the weight $b_*^j$. The $p\ge2$ terms have $z^{l-j}\le e^{-wj/2}$. This proves the first assertion of (12) for this reference, with the first line of (4) bounded as before. For (13) use $\alpha(c-1-p)\ge w$ eventually, since $c/X\to\infty$ and $p\le m=o(c)$. Consequently
$$
             z^{l-j}x^{l(c-1-p)}
                 \le x^c e^{\alpha(1+m)} e^{-w(j-1)} .
$$
The summed weighted bound is $d(1+\beta^{-1})x^c \exp(o(w))=O(\eta)$. This proves the second assertion of (12). Returning to (10) costs only $A_r^m-1=o(1)$, since $m r/z=o(1)$. This completes the proof. $\square$

## 5. Changing the size of a multiset

Let $H_j^+=h_j[\mathcal H_c^+]$ and $H_j=h_j[\mathcal H_c]$ as in H. Set
$$
                       r=H_{k-1}^+/H_k^+,\qquad A_r=1+r/z .
$$
We have $r=O(r_0)$ and $r/z\lesssim k/N$. The former is [H, Section 5](../ternary-hooks/Hook.md#5-the-gain-compared-with-the-added-diagonals). The latter follows from $r\le k/H_1^+$ and $z H_1^+\gtrsim N$. At the boundary also $r/z=O(e^{-w})$.

### 5.1. Two elementary facts

For any finite nonempty positive alphabet $\mathcal A$ abbreviate $h_j=h_j[\mathcal A]$, $r_j=h_{j-1}/h_j$ for $j\ge1$. The sequence $r_j$ is increasing in the weak sense by log concavity. Also $r_j/j$ is nonincreasing. Indeed $j!h_j$ is the $j$th moment of $\sum_{a'\in\mathcal A}a' E_{a'}$ with independent exponential random variables of mean one, by the multinomial formula. Such moments are log convex by Cauchy–Schwarz. Thus for $0\le i\le k$,
$$
           \frac{(k)_i}{k^i}\le\frac{h_{k-i}}{h_k r_k^i}\le1,                 \tag{14}
$$
where $(k)_i$ is a falling factorial.

Multisets weighted by products of their letters at lengths $j-1$ and $j$ can be coupled so the longer contains the shorter. To prove this induct on the alphabet size, the singleton case being immediate. For any split into two nonempty groups the distributions of the number in the first group at successive total sizes are stochastically ordered. Indeed the mass at $t$ is proportional to $h_t^{(1)} h_{j-t}^{(2)}$ with superscripts denoting the two alphabets. On the common range the ratio for the larger total to that for the smaller is nondecreasing in $t$ by log concavity in the second group. The added endpoint is the largest one. This proves the ordering by a single crossing of probabilities. The same holds for the complementary count. Taking the first group to be a singleton, the two counts of that letter can therefore be coupled by the same uniform quantile to differ by zero or one, increasing with the total. Conditional on the counts, use the identical law or the inductive coupling on the rest.

In any such coupling the extra letter equals $a'$ with probability
$$
         \sum_{l=1}^j (a')^l
                    \left(\frac{h_{j-l}}{h_j}
                          -\frac{h_{j-1-l}}{h_{j-1}}\right),                 \tag{15}
$$
by subtracting the expected occupancies using the tail identity in H. All coefficients are nonnegative by log concavity, with a negative index giving zero. Thus its law is a mixture of the laws proportional to $(a')^l$, $l\ge1$.

For $\mathcal A=\mathcal H_c^+$, assign cost $\alpha v+\beta i$ to $a'=x^v u^i$. The expected cost in every law of (15) is bounded by the expectation at $l=1$, because the further weighting is decreasing in cost. That expectation is $O(1)$ by the geometric sums in (6) and the bound $t e^{-t}\lesssim e^{-t/2}$. Therefore changing the length by one changes the normalized characteristic function in [H, Section 8](../ternary-hooks/Hook.md#8-a-positive-average-of-gaussian-values) before centering by at most $C|p|$, with $p$ the vector of scaled angles there. Indeed the phase of the extra letter in modulus before reduction modulo $2\pi$ is bounded by $C|p|(\alpha v+\beta i)$ in either set of coordinates.

### 5.2. The binomial sum

On the scale $|p|\le C_1/\sqrt K$ for fixed $C_1$,
$$
 [y^k]\,(1+y/z')^m (W_c^+)'(y)
                       = A_r^m\big(H_k^+(x',u')+o(H_k^+)\big).               \tag{16}
$$
To prove this divide the left side by $A_r^m H_k^+$. It becomes an average over a binomial variable $J_*$ with parameters $m$ and $p_*=r/(z+r)$. At $J_*=j$ the summand for $j\le k$ is the characteristic function for length $k-j$, times $e^{-\mathrm i j\psi}$ with $\psi=\arg z'$, times $H^+_{k-j}/(H_k^+ r^j)$. For $j>k$ set it to zero. By (14) the cost of replacing the last ratio by one, including the missing terms, is at most
$$
              \frac{\mathbb E[J_*(J_*-1)]}{2k}
                   \le \frac{m^2p_*^2}{2k}=O(m^2/N)=o(1).
$$
Here $1-(k)_j/k^j\le j(j-1)/(2k)$ by the product bound, and the right side is at least one for $j>k$. We used $p_*\lesssim\min(1,k/N)$. By (15) and telescoping, the phase and characteristic function changes cost $O(m p_* |p|)$ in the regular case. At the boundary $\psi=p_1-wp_3$ modulo $2\pi$, so the bound becomes $O((1+w)m p_* |p|)$. Both are $o(1)$, using $K\asymp N/w$ and $p_*\lesssim e^{-w}$ at the boundary. This proves (16). On the whole torus the left side in modulus is at most $A_r^m H_k^+$ by log concavity alone.

## 6. Crossings and completion of the comparison

Use the two $y$ integrals in [H, Section 7](../ternary-hooks/Hook.md#7-taking-the-multiset-coefficient-in-the-presence-of-crossings), inserting $B'_c$ for the gain and replacing $J'-1$ by $J'B'_{c+d}-B'_c$ for the loss. Denote these integrals by $\mathcal G(p)$ and $\mathcal D(p)$. The claim on $|p|\le K^{-2/5}$ is
$$
 \begin{aligned}
  |\mathcal D(p)|&\lesssim \eta R A_r^m H_{k-1},\\
  |\mathcal G(p)|&\lesssim R A_r^m H_k^+ .
 \end{aligned}                                                              \tag{17}
$$
Globally we permit polynomial factors in $N$. On every fixed ball $|\sqrt K\,p|\le C_1$ we claim, for some positive $c_*\asymp1$ independent of angles,
$$
           \mathcal G(p)= c_* R' A_r^m H_k^+(x',u')+o(R A_r^m H_k^+).          \tag{18}
$$
As in H we can pass to subsequences.

For a polynomial in $y$, taking its product with the phased $W_c^+$ and extracting degree $k$ costs at most its norm at $r$ times $H_k^+$. This follows directly from (14). For $W_c$ at degree $k-1$ use the same $r$ since
$$
                   H_{k-2}=\sum_{j=1}^{k-1}H^+_{j-1}\le r H_{k-1},
$$
and the other ratios are smaller. This reasoning also works with convergent series in the norm. In particular (10) and the bound on $J'-1$ give
$$
             \|J'B'_{c+d}-B'_c\|_r\lesssim\eta R A_r^m .                      \tag{19}
$$
If $r/z\to0$, take the initial coefficient circles near zero and expand the crossings as in H, Section 7.1. The norm at $r$ is applied only to the other factors multiplying the multiset series. In particular the nonconstant part of the crossing factor $C$ has norm $o(1)$. Equations (10), (16) and (19) prove all assertions with $c_*=1$. This includes the boundary case.

### 6.1. Regular case with comparable radii

It remains to treat the regular case with $r/z$ bounded below, so $k\gtrsim N$. We explain how to use the norms at $r$ even in the presence of poles. For the gain put $\mathcal A=\mathcal H_c^+$ and $j=k$, and for the loss put $\mathcal A=\mathcal H_c$ and $j=k-1$. Set $r_j=h_{j-1}[\mathcal A]/h_j[\mathcal A]\le r$ and $y_0=r_j e^{-1/j}$. Then $y_0\asymp r_0\asymp z$. Indeed
$$
              \frac{h_j[\mathcal A]}{h_{j-1}[\mathcal A]}
                               \le 1+h_1[\mathcal A]/j .
$$
To see this, multiply each multiset of size $j-1$ by the sum of the available letters weighted by one plus their current occupancies. Each multiset of size $j$ gets the factor $j$, while the weighted sum is at most $h_1+j-1$. Now $j\gtrsim N$ and $h_1\asymp XY$.

Perturb $\log y_0$ downward by at most $N^{-8}$ to avoid all three crossing log moduli by at least $N^{-10}$. With this radius the geometric count probabilities $P_l$ from H (20) have $P_j$ within a fixed factor of the maximum. Indeed at radius $r_j$ the weights $r_j^l h_l$ peak at $j$ by log concavity, and multiplying by $e^{-l(1/j+O(N^{-8}))}$ changes the weight at $j$ by a bounded factor while only decreasing the others. Let $\sigma$ be the standard deviation at the chosen radius. Chebyshev's inequality gives $P_j\gtrsim1/(1+\sigma)$ since an interval with $O(1+\sigma)$ integers has mass at least $3/4$. Also $\sigma$ is polynomial in $N$ as $y_0\max\mathcal A\le e^{-1/j}$ and the alphabet has polynomial size. Thus both bounds of H (20) apply, the second by the same Hölder argument.

All added factors have the required uniform bounds on this circle because $y_0\le r$ and (10), (19) apply. The proof of H, Section 7.2 now gives the global bounds. On the central $p$ ball the arcs with $|\arg y'|>N^{-1/4}$ have exponential loss $e^{-c_2\sqrt N}$ from the multiset factors with $X\le v\le2X$, $Y\le i\le2Y$. On the rest replace only $C$ by its value at the positive radii. The error after integration is $O(N^{-1/4}\log N)$ times the respective bounds in (17) by H (20). Extend the resulting integral to the whole circle. With $C$ frozen take the $y$ coefficient using the norm estimates just before (19), losing no logarithm. Equations (10), (16) and (19) give (17) and (18), with $c_*$ the real crossing value for the gain. This completes the crossing argument.

### 6.2. Gaussian average

Use $\mathcal A_0$ for the positive normalization of H, Section 8, multiplied by $R A_r^m$. The global and central estimates (17) and the distinct-letter decay in H (16) imply
$$
                   |D|\lesssim \mathcal A_0\,\eta H_{k-1}/H_k^+
                                            =o(\mathcal A_0)
$$
by H (14). For the gain use (18) on bounded sets in the scaled variables $\sqrt K\,p$, and (17) for the integrable Gaussian majorant outside them. After the factor $c_* A_r^m$ is removed, the new characteristic function in H, Section 8 has one extra independent term, the monomial distribution of $R$ described in Section 3.2. Its mean is included in the stationarity equations and its covariance trace is $o(K)$. Thus the scaled centered sum of this term and the multiset still has bounded second moment. The same Gaussian integration as in H (22) gives
$$
                          G\asymp\mathcal A_0>0
$$
eventually. This proves (3), contradicting failure as in H. Theorem 1 follows. $\square$

## 7. A square of exceptional boxes with an increasing gap

Take $a\to\infty$, let $l=\lfloor\log a\rfloor$ and set
$$
 \begin{aligned}
  N&=\lfloor a/l^{1/3}\rfloor,\qquad b=a+\lfloor a/l^{1/6}\rfloor,\qquad
                 M=\lfloor a^2/l\rfloor,\quad Q=3a,\\
  s&=\lfloor N^{1/4}/\sqrt{\log N}\rfloor,\qquad m=s^2,\qquad L=N+m,\\
  \lambda&=(A,M+1,Q+1,(s+1)^s,1^{L-3-s}),\qquad |\lambda|=ab .
 \end{aligned}
$$
These are partitions for all sufficiently large $a$, with $m\sim\sqrt N/\log N$ and $L=o(a)$. Both the fourth row and the number of rows longer than one after the third tend to infinity. The gap divided by $L$ tends to infinity as well. The first-column allowance past row two is exceeded by $Q+m\ge3a$, and the deviation from a positive constant below row three, counting zero padding, is at least $b-L\sim a$.

Here $\rho\to1/3$, $X\sim a/l^{2/3}$ and $Y\sim3l^{1/3}$. The regular assumptions used above hold directly, so (3) gives $T>S$ eventually. Neither this family nor (1) decides what happens for all larger values of $m$.
