# A fixed relative gap for ordinary Foulkes multiplicities

Research draft of 21 December 2026. The argument and its earlier inputs await independent mathematical review. The asymptotic comparison gives no numerical onset. There is no formal verification.

We propose that every fixed positive relative gap suffices once the smaller degree is sufficiently large. Equivalently, any sequence of failures with $a\to\infty$ would have $b/a\to1$. For a tail close to a column we compare the two characters on the same circle, retaining the cancellation even when their ratio tends to one. For other tails we use the first cohomology estimate twice. To control the obstruction, we evaluate part of an alternating form on arguments already present. The second use keeps linear terms out of the relations created by a degree cap. The paper ends with a finite formula for the exact difference when the tail has one box outside its first column.

## 1. Main assertion and inputs

Work in characteristic zero. For $1\le a<b$ and $\lambda\vdash ab$ set
$$
 \begin{gathered}
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
 \lambda=(ab-m-p,m,\nu),\qquad h=\ell(\nu),\qquad
 p=|\nu|,\qquad e=p-h,\qquad w=ab-2m-p .
 \end{gathered}
$$
Use zeros for missing parts. We call $S>T$ a failure.

**Theorem 1.** Fix $\delta_0>0$. For all sufficiently large $a$ depending on $\delta_0$,
$$
                    \boxed{\quad b\ge (1+\delta_0)a\quad\Longrightarrow\quad S\le T .\quad}       \tag{1}
$$
All heights and all second rows are allowed. The result would leave open gaps $b-a=o(a)$, including consecutive degrees, and gives no threshold even for $\delta_0=1/2$. This concerns the ordinary multiplicity conjecture. We draw no conclusion about the kernel of the canonical map. The full conjecture remains open here.

We use three earlier research drafts.

* [L, A linear degree bound](../linear-degree/Linear.md), Theorem 1, restricts a sequence of failures in (1) with $a\to\infty$ to
$$
             m\gtrsim a^2,\qquad b-a<p=O(a),\qquad b=O(a).                    \tag{2}
$$
* [B, A binary lift](../binary-lift/Lift.md) supplies the binary estimates and the two-alphabet identity. Its Lemmas 3 and 5 have no hypothesis $b\ge2a$.
* [G, Capped growth](../capped-growth/Growth.md) is used for the scalar coefficient argument. Sections 8 to 11 below detail the changes to its proof. We use its result at $b\ge2a$ only to simplify the range of parameters.

In a failure Pieri requires $h\le a-2$. We may thus take $0<\delta_0\le1/2$ and $(1+\delta_0)a\le b\le2a$. All implicit constants may depend on $\delta_0$. Pass to limits of $m/a^2,h/a,e/a,b/a$ and to further subsequences freely. We give the two parts of the argument as separate assertions.

**Theorem 2.** Suppose $a\to\infty$, $(1+\delta_0)a\le b\le 2a$, $h\le a-2$, $p>b-a$ and $e=o(a)$. Eventually $T\ge S$ at every legal second row. For $e>0$ the strictness criterion is (3) below. For $e=0$ there is equality.

**Theorem 3.** Under (2) with $(1+\delta_0)a\le b\le2a$, $h\le a-2$ and $e\gtrsim a$, there is no sequence of failures with $a\to\infty$.

Together these imply Theorem 1. The proof of Theorem 2 uses B alone. A quantitative interval in that proof and the identity in Section 12 are independent of the asymptotic results.

## 2. Removing a column

For Theorem 2 write $\nu=(1^h)+\tau$ row by row and put
$$
 \begin{gathered}
 H=h+2,\qquad L=a-H,\qquad R=H-e,\qquad Y=b-a,\\
 J=m-1-\binom R2-\sum_i\binom{\tau_i}2 .
 \end{gathered}
$$
The strictness criterion for $e>0$ is
$$
                            T>S\quad\Longleftrightarrow\quad J\ge L+1 .        \tag{3}
$$
In the limiting arguments put $h/a\to x$, $b/a\to c$. We have $\delta_0\le c-1\le x\le1$. In particular $R\asymp a$.

Use $U_i=\operatorname{Sym}^i\mathbb C^2$ with weights $z^i,z^{i-2},\ldots,z^{-i}$, and $G(u,v)=\operatorname{Sym}^v U_u$. Here is [B, (21)](../binary-lift/Lift.md#9-a-tail-close-to-a-full-column) in the notation needed below. For $(n,f)=(a,b)$ or $(b,a)$ use $X=(z,z^{-1})$ and a further alphabet $P$. Take the $u^n y^{n-H}s_\tau(P)$ coefficient of
$$
 \frac{\prod_{X_i,P_j}(1-P_j/X_i)}
      {\prod_{X_i}(1+X_i y)\prod_{P_j}(1+P_j y)}
 \ \bigwedge\left[u\sum_{k\ge0}U_{f-1-k}h_k(P)\right]
 \operatorname{Sym}\left[uy\sum_{k\ge0}U_{f-k}h_k(P)\right] .                 \tag{4}
$$
The $U_w$ coefficient gives $S$ or $T$. The two algebras include all powers. Orders below zero give zero. The verification by the determinant twist and rational Cauchy formula in B applies since $\ell(\tau)\le h$.

Call the positive-index groups occupied. Decompose each by exterior or ordinary Cauchy. A list specifies their counts and shapes. Write $j,v$ for their exterior and symmetric site counts, $d=j+v$. In the prefactor choose $s$ letters of $P$, of which $s_1$ come from the reciprocal product, and $l_0$ letters from the binary reciprocal product. Set
$$
    l=l_0+s_1,\qquad k=e-j+l,\qquad g=H+l-j=R+k,\qquad D=L-l-v .
$$
Use exterior Cauchy also on the numerator. Apart from the signs, multiplicities and occupied and prefactor characters, the remaining factors are
$$
                         \bigwedge^g U_{f-1}\ G(f,n-d-g).                      \tag{5}
$$
The binary reciprocal at index $l_0$ contributes $(-1)^{l_0} U_{l_0}$. The target exists for $D+d=a-g\ge0$ and the source for $D\ge0$, in the ranges here where $Y\ge e$. All occupied alphabets fit. For $e=0$ (5) is the same in the two orientations by the Gaussian factorial identity. This proves equality. Henceforth $e>0$.

At $k=0$ the unique term has $j=e$, $v=l=0$, all occupied sites of index one, giving $\mathbf S_{\tau'}U_{f-2}$ in addition to (5). Write $A_T,A_S$ for these leading characters. Their common maximum $W$ satisfies $W-w=2J$. For a contributing list the maximum is the same on the two sides whenever both occur. Indeed a change of $f$ in the occupied characters contributes $d$ times that change, canceling the dependence from $g(f-g)+f(n-d-g)$. Parity is fixed by homogeneity. By [B, (26)](../binary-lift/Lift.md#10-a-finite-estimate-near-the-first-weight) the drop from $W$ in steps of two is at least
$$
                             k(R-2e-2).                                       \tag{6}
$$
The count proving this bound is independent of $b\ge2a$. Deleting the index-one exterior group from the $P$ degree leaves at most $2(e-j)$ boxes. Thus the change of maximum caused by the smaller groups or the prefactor is $O(ak)$, and the drop is also at most $Cak$ for an absolute constant $C$.

Set $q=z^{-2}$, $Q_i=\prod_{r=1}^i(1-q^r)$. Remove each character's top monomial. In this normalization the Gaussian part (5) becomes
$$
 \begin{aligned}
  T:\quad &\frac{Q_{b+D}}{Q_g Q_{D+d}Q_{Y+D}},\\
  S:\quad &\frac{Q_{b+D}}{Q_g Q_D Q_{Y+D+d}} .
 \end{aligned}                                                               \tag{7}
$$
For the occupied factors the hook denominators agree. Their numerator lengths are $a+\delta_i$ on the target and $b+\delta_i$ on the source, $1\le i\le d$, with $|\delta_i|\le2e$ by hook-content. This pairing, including the case $D<0$ with only a target, will be important.

## 3. A finite interval for the difference

**Proposition 4.** Suppose $a<b\le2a$, $h\le a-2$ and put $A_0=\min(a,3h,3(b-a))$. Assume $A_0\ge1024$ and $1\le e\le A_0/100$. Then $T\ge S$ with (3) whenever
$$
      J<L+1+A_0/8\qquad\text{or}\qquad
      J\ge1,\quad 8192\lceil\sqrt J\rceil\log_2 a\le A_0 .                       \tag{8}
$$
For $J<0$ both multiplicities vanish.

**Proof.** Put $P_\alpha=\prod_{\square\in\alpha}(1-q^{\operatorname{hook}(\square)})^{-1}$. Approximate $T-S$ by the coefficient at $J$ of the first expression below.
$$
      \frac{(1-q)P_{\tau'}}{Q_R}
                 \left(\frac1{Q_{L+e}}-\frac1{Q_L}\right),\qquad
                 F=\frac{(1-q)P_{\tau'}}{Q_R Q_{L+e}} .                       \tag{9}
$$
It vanishes through $L$ and dominates $q^{L+1}F$ coefficientwise. Retain the partitions using at least one extra part $L+1$ and cancel $1-q$ against $Q_R$. The coefficients $F_i$ are positive and nondecreasing for $i\ge0$, using the unit in $Q_{L+e}$. Set them to zero at negative indices.

We claim the absolute error at $J\ge0$ is at most
$$
                \sum_{r\ge1} a^{100r} F_{J-L-1-\lceil A_0r/8\rceil}.             \tag{10}
$$
The offset by $L+1$ here is essential. Use $Q_{D+d}$ for both smaller denominators in (7), inserting $\prod_{i=D+1}^{D+d}(1-q^i)$ in the source when $D\ge0$. Cancel the other large denominator against $Q_{b+D}$. All remaining numerators of (7) and the occupied factors have lengths at least $A_0/4$ and at least $L+1-k+A_0/4$. Indeed those from (7) start at $Y+D+1$ or higher, $D\ge L-k$ and $D\ge-d$ in a nonzero target. The others have lengths at least $a-2e$.

Choosing $r'$ of these long factors to contribute their nonconstant term costs at most $2(3a)^{r'}$ choices counting both orientations. For $r'>0$ the shift, including (6), is at least $L+1+(k+r')A_0/8$. Cancel the inserted factors in the source against the denominator. When $r'=0$ and both sides occur, use
$$
       \frac{1-\prod_{i=D+1}^{D+d}(1-q^i)}{Q_{D+d}}
       =\sum_{i=D+1}^{D+d}q^i\frac{\prod_{j=D+1}^{i-1}(1-q^j)}{Q_{D+d}} .
$$
This costs at most $d$ terms each delayed by at least $L+1-k$. For an unpaired target $D<0$ we have $L+1-k\le0$ already. Together with (6), which gives at least $A_0 k/4$, this suffices for the shift in (10). The case $k=r'=0$ gives exactly (9).

Here are bounds for the remaining coefficients. The $k$ additional inverse factors of $Q_g$ over $Q_R$ cost at most $(J+1)^k$ in convolution. The other inverse denominator is bounded by $1/Q_{L+e}$. For the occupied index-one exterior shape $\zeta$ on $P$, put $s'=e-|\zeta|\le2k$. The other occupied hook denominators cost at most $(J+1)^{s'}$. The binary prefactor dimension is at most $2^{s'}(l+1)$ by expanding the numerator on its two binary letters. The $P$ multiplicity for fixed choices is at most $e^{s'}$, by paths adding boxes to $\zeta$, and there are at most $e^{s'}$ choices of that subshape. The remaining data cost at most $(a+1)^5 2^{3s'+2}$ by compositions of the remaining indices, two kinds of sites, partitions of the counts and the prefactor degrees, as in B, Section 10.

Finally the hook comparison of B, Section 10 gives
$$
           \frac{P_{\zeta'}}{Q_R Q_{L+e}}
                  \ \le_{\rm coeff}\ (e+1)^{2s'} F/(1-q)^3 .
$$
With two auxiliary unit denominators changing a hook from $i$ to $i+1$ costs at most $(i+1)/i$ coefficientwise. This follows from monotonicity in real $u>0$ of $u\sum_{j\ge0}(n+1-ju)_+$ for each integer $n\ge0$. The affected hooks in a row and column telescope separately at every added corner. The three units cost at most $(J+1)^3$ by monotonicity. Bound the first difference by a factor two. Since $J\le a^2$, these costs summed over $k+r'=r$ fit within $a^{100r}$. This proves (10).

There is no error in the first interval of (8). For the second let $u=\lceil\sqrt J\rceil$. At least the first $u$ lengths of $Q_R$ remain after canceling $1-q$ against $Q_{L+e}$. As in B, Section 10 the logarithmic derivative gives $F_i\ge2F_{i-4u}$ through $J$. In fact at $i\ge4u$ the first $u$ lengths give $iF_i\ge 3u^2F_{i-4u}$. Thus each summand of (10) is at most $2a^{-156r} F_{J-L-1}$. This proves the proposition.

**A finite example with a shrinking relative gap.** For every $a\ge1080$ let $b=a+360$ and $\nu=(3,2,1^{358})$. Then $A_0=1080$, $L=a-362$ and $J=m-64263$. The first interval of (8) gives
$$
 \begin{aligned}
          T=S  &\quad (3\le m\le a+63901),\\
          T>S  &\quad (a+63902\le m\le a+64036).
 \end{aligned}
$$
The first strict difference is one by (9). These rows are legal already at $a=1080$. This example also falls within the [earlier finite interval](../finite-edge/Gap.md). At $a=36000$ the relative gap is one percent. A [paired cycle calculation](percent.py) gives $T-S=19509505579797798$ at $m=100036$. No threshold from Theorem 1 is used.

## 4. Pairing at a positive radius

For the rest of Theorem 2 take $J\gtrsim a^2/\log^2 a$. Write $z=\exp(t/(2a))$, $q=\exp(-t/a)$. For a centered character $P_\ast$ write $\Phi(P_\ast,t)=z^{-w}P_\ast(z)$. At $t=0$ take continuous values.

Call a term with no prefactor a base term. First consider it without its $P$ multiplicity. Use subscripts $T,S$ for its binary characters. All such terms have $1\le d\le e$, $g=H-j$, $D=L-v$. By (7) the ratio of their values is
$$
 \mathcal R(q)=\frac{P_S}{P_T}
       =\prod_{i=1}^d\frac{1-q^{D+i}}{1-q^{Y+D+i}}
         \prod_{i=1}^d\frac{1-q^{b+\delta_i}}{1-q^{a+\delta_i}} .              \tag{11}
$$
Put $\mathcal R=0$ if $D<0$. The formula holds with the adjusted $D$ when prefactor letters are present, since their factors are the same. Write $\Delta=1-\mathcal R$ at real $q$ for a base term.

For $t$ in any fixed compact interval of $[0,\infty)$, each pair of factors in (11) is at most $1-\epsilon$ for some fixed $\epsilon>0$. Indeed $D+i\le (1-x+o(1))a$ and $a+\delta_i=a+o(a)$. The function $(1-q^u)/(1-q^{u+Y})$ increases strictly in $u$, also in the limiting ratios after rescaling by $a$, including $t=0$. Thus $\Delta\ge\epsilon$. On a circle $q'=q\exp(\mathrm i\xi)$ with $a|\xi|=o(1)$ we have
$$
                      1-\mathcal R(q')=\Delta+O(a|\xi|).                        \tag{12}
$$
Each logarithmic derivative in $\xi$ is $O(a)$ per pair after canceling the removable singularity at $t=0$, and a slightly weaker strict bound holds on this arc. Use $d(1-\epsilon/2)^d=O(1)$.

As $t\to\infty$, uniformly up to $O(\log^2 a)$, put $B_0=\sum_{i=1}^d q^{D+i}$ when $D\ge0$. Then
$$
       \Delta\asymp \min(1,B_0),\qquad
       1-\mathcal R(q')=\Delta(1+O(a|\xi|))\quad(a|\xi|=o(1)).                  \tag{13}
$$
Each factor pair differs from one by $-q'^{D+i}+O(q^{D+i}\exp(-\delta_0 t/2))$, with the same bound for the error after differentiating and dividing by $a$. On the arc its modulus is at most $1-c_1q^{D+i}$ for a fixed $c_1>0$, by the small phase of $q'^{D+i}$. Its derivative has size $O(aq^{D+i})$. Summation and the product rule prove (13). In either case $\Delta\gtrsim \exp(-2t)$, including $D<0$. At all the real radii used below each source value is at most the corresponding target value.

## 5. A difference of binary coefficients

For a base term write $W_\ast$ for its maximum and $J_\ast=(W_\ast-w)/2$. First assume $J_\ast\ge J/2$. Use the tilt $t\ge0$ making $w$ the mean weight for the target base character. Equivalently it minimizes $\Phi(P_T,t)$. It exists by strict convexity, symmetry and $J_\ast>0$. The hook bound in [B, Section 5](../binary-lift/Lift.md#5-a-binary-coefficient-estimate) gives
$$
                      J_\ast\le C a^2/t,\qquad t=O(\log^2 a)                     \tag{14}
$$
for $t>0$. All constants may depend on the lower constant for $J\log^2(a)/a^2$. In every nonzero term in (4), including those with prefactor, (5) supplies a Gaussian rectangle with both sides comparable to $a$. On the source use $g$ and $b-g$. On the target use $a$ and $Y+D\ge Y-e$.

We record the Fourier estimates explicitly because a relative error in each of two coefficients could exceed the whole difference. Use $u$ for the standard deviation of the number of steps below the maximum at the tilt in question. For any of the individual nonzero products,
$$
           c_2(a/(1+t))^3\le u^2\le C_2 a^3 .                                \tag{15}
$$
On the central arc $|\xi|\le a^{-3/2}\log^{10}a$ the centered step characteristic function is
$$
             \exp\{-u^2\xi^2/2+O(a^4|\xi|^3)\}.
$$
The complementary integral in absolute value is at most $\exp(-c_3\log^{12}a)$ on $[-\pi,\pi]$. To recall the estimates, the products use $O(a)$ boxes in alphabets of order $O(a)$, treating the prefactor character separately by binary Cauchy and $U_{l_0}$. At bounded tilt use B, (11) and (12). At growing tilt use [B, Section 11](../binary-lift/Lift.md#11-beyond-the-finite-interval). The Gaussian gives the lower variance from denominator lengths between $a/(2t)$ and $a/t$. The third derivative of the full logarithm in the angle is $O(a^4)$ by the hook products. Conditioning independent Bernoulli variables on the subset size in the rectangle gives a bound
$$
               C\sqrt a\exp\{-c_4 A\min(A^2\xi^2,1)\},
                 \qquad A=a/(1+t),
$$
by the interval of $\asymp A$ consecutive indices with probabilities bounded away from zero and one. These arguments use only the displayed size bounds and the rectangle. In particular they apply even if the number of occupied groups grows. They prove the asserted integral estimate. At bounded tilt $u\asymp a^{3/2}$ and at a minimizing tilt $w\asymp a^2t$ by integration of the variance.

Pass to subsequences as necessary. If $w/a^{3/2}\to\infty$, define
$$
                  K=\frac{1-q}{\sqrt{2\pi}\,u_T}\,\Phi(P_T,t),
$$
where $u_T$ belongs to the base term. Then $(1-q)u_T\to\infty$ by (15) and the bounded tilt relation. By Fourier inversion,
$$
                     [U_w](P_T-P_S)=(1+o(1))\Delta K .                        \tag{16}
$$
Indeed in the step variable use the multiplier $1-q\exp(\mathrm i\xi)$ for the first difference and the phase for the desired step, which is the target mean. On the central arc multiply this integrand by $1-\mathcal R(q')$ before integration. Equations (12) and (13) give a uniform relative error $o(1)$ there. The integral of the extra $O(|\xi|)$ in the multiplier is $O(u_T^{-2})$. Integrating the Gaussian gives (16). Off the arc use both characters separately, since $\Phi(P_S,t)\le\Phi(P_T,t)$ and the tail bound beats $\exp(-2t)$ times any fixed inverse power of $a$.

For $w=O(a^{3/2})$ use $t=0$ instead throughout the comparison of this base term and its associated terms. Write $\sigma=2u_T$ at zero. Now put
$$
     K=\frac{2P_T(1)}{\sqrt{2\pi}\sigma}
        \left(\exp(-w^2/(2\sigma^2))-\exp(-(w+2)^2/(2\sigma^2))\right).
$$
Here $P_T(1)$ denotes evaluation at $z=1$. Equation (16) holds again with this $K$ and $\Delta$ at zero. By symmetry on the weight circle the multiplier is
$$
                        2\sin((w+1)\xi/2)\sin(\xi/2).
$$
Its absolute value is bounded by $(w+1)\xi^2/2$. Gaussian integration with this multiplier gives the stated expression, comparable to $(w+1)a^{-9/2}P_T(1)$. Thus the absolute integral bound has the right order even at $w=0$. This verifies the relative error assertion in this case too.

## 6. The prefactor and the sum over lists

First attach only the terms $(-1)^l U_l$ of the binary reciprocal in (4) to a base term with $J_\ast\ge J/2$. Next we will bound terms with $P$ letters from the prefactor. These estimates use the tilt of the base term, without shifting the tilt for the other terms.

**At bounded tilt.** The binary reciprocal can have initially increasing terms. We establish its asymptotic for either orientation, also after fixing $s$ and $s_1$ in the other parts of the prefactor. Put $N=n-d$, $g=H+s_1-j$ before using this reciprocal and set
$$
    B_i=\bigwedge^i U_{f-1}\ G(f,N-i),\qquad
    C_g=\sum_{l\ge0}(-1)^l[l+1]B_{g+l},\qquad
    [i]=\frac{z^i-z^{-i}}{z-z^{-1}} .
$$
Use zero outside $0\le i\le\min(N,f)$ for $B_i$ and use continuity at $z=1$. Ignore an absent orientation where $B_g=0$. For $t\to t_0<\infty$ the real ratios
$$
           r_i=\frac{B_{i+1}}{B_i}
                   =\frac{[f-i][N-i]}{[i+1][f+N-i]}                          \tag{17}
$$
decrease, and $r_g$ has limit
$$
        \rho=\frac{\sinh((1-x)t_0/2)\sinh((c-x)t_0/2)}
                      {\sinh(xt_0/2)\sinh((c+1-x)t_0/2)}
$$
with the continuous value at zero. The limit is the same in both orientations. On the central arc, using $z'=z\exp(-\mathrm i\xi/2)$, we claim
$$
                        C_g(z')/B_g(z')=(1+\rho)^{-2}+o(1).                   \tag{18}
$$
Off this arc $|C_g(z')|/B_g(z)\le\exp(-c_{16}\log^{12}a)$ for some $c_{16}>0$.

For $r_g\le1$ use the displayed forward sum. For $r_g>1$ use the exact identity
$$
          C_g=(-1)^{g+1}[fN+g-1]+\sum_{l\ge0}(-1)^l[l+1]B_{g-2-l}.
$$
Indeed $\sum_i(-z)^i B_i=z^{-fN}$ by taking the coefficient of degree $N$ in the symmetric algebra on $U_f$ multiplied by the alternating exterior series on $zU_{f-1}$. The latter cancels all but one letter. The formula at $1/z$ and subtraction give the identity. In this direction $B_g(z)\ge B_0(z)$ by (17). Also $B_0(z)\ge z^{fN}\exp(c_{17}a)$ at bounded tilt by the product of the Gaussian ratios $(1-q^{f+j})/(1-q^j)$ for $1\le j\le N$. Thus the isolated character is negligible relative to the real $B_g$ even after polynomial losses.

In the chosen direction all real $B_i$ used are at most $B_g$. Each $B_i$ has a rectangle with both sides comparable to $a$ because $|N-f|\gtrsim a$. If $N>f$ use the symmetric rectangle. If $N<f$, take that rectangle for $i<N/2$ and the exterior rectangle for $i\ge N/2$. Hence Section 5 gives the asserted bound outside the arc after summation. On the arc $|B_g(z')|/B_g(z)\ge\exp(-C\log^{20}a)$ by the central expansion, so the isolated character remains negligible.

If $\rho<1$ the forward sum on the arc is dominated by a geometric series times $l+1$. Indeed each nonzero complex ratio differs from its real counterpart by a factor $1+O(a|\xi|)$, by (17). The same argument for the backward sum when $\rho>1$ gives limit $\rho^{-2}(1+\rho^{-1})^{-2}$. This proves (18) away from $\rho=1$.

**At the change of direction.** Suppose $\rho=1$, so $g$ is a linear distance from both endpoints. In the chosen direction let $b_l$ be $B_{g+l}(z')/B_g(z')$ or $B_{g-2-l}(z')/B_g(z')$ respectively. Let $r\le1$ be the initial real consecutive ratio in that direction, $s_\ast=1-r=o(1)$ and $E=a^{-1/2}\log^{10}a$. For $0\le l\le c_{18}a$ with small fixed $c_{18}>0$,
$$
 \begin{gathered}
     |b_l|\le C\exp(-s_\ast l-c_{19}l^2/a),\qquad
     R_l=b_{l+1}/b_l=1+O(s_\ast+l/a+E),\\
     \nabla R_l=O(1/a),\qquad \nabla^2 R_l=O(1/a^2),
                      \qquad \nabla u_l=u_{l+1}-u_l .
 \end{gathered}
$$
The smooth bounds follow by differentiating (17) in $i/a$ on an interior interval. The real ratios decrease with logarithmic derivative at most $-c_{20}/a$ in the chosen direction, directly from (17), pairing $[f-i]$ with $[f+N-i]$. The modulus of each complex ratio changes by a factor $\exp(O(E^2))$ since the first variation in the imaginary direction is imaginary. In the product, $O(E^2 l)$ is absorbed by half the quadratic decay and $O(aE^4)=o(1)$. Beyond this interval monotonicity on the real axis gives exponential decay, which survives the central arc denominator bound.

Write $c_l=[l+1]_{z'} b_l$. Its third differences obey $\sum_{l\ge0}|\nabla^3 c_l|=o(1)$. In detail, on the interior interval put $V=s_\ast+l/a+E$. Successive differences of $b_l$ through order three are $O(|b_l| V^j)$ in order $j$, by the ratio bounds and $1/a\le V^2$. The factor $[l+1]_{z'}$ is $O(l+1)$ with differences $O(a^{1-j})$ for $1\le j\le3$ by its geometric formula. Thus the sum is bounded up to constants by
$$
       \sum_{l\ge0}\exp(-s_\ast l-c_{19}l^2/a)
                         \big((l+1)V^3+V^2\big)+o(1)
             =O(s_\ast+a^{-1/2}\log^{30}a)+o(1).
$$
For the last bound sum moments using scale $\min(\sqrt a,1/s_\ast)$ with the infinite convention at zero. Three applications of the alternating sum identity give $c_0/2-\nabla c_0/4+\nabla^2c_0/8+o(1)$. Since $c_0,c_1,c_2\to1,2,3$, this tends to $1/4$, proving (18).

For a base term without any $P$ prefactor, (18) on both sides and the tail bound show that (16) with the binary reciprocal included acquires the common factor $(1+\rho)^{-2}+o(1)$. Here $\Delta$ stays bounded below. This factor is uniformly positive for the fixed relative gap.

**Restoring letters.** Suppose now that $s$ letters came from the $P$ prefactor. Restore them as additional occupied exterior sites of index one and remove the entire prefactor. If $\zeta$ was the old shape on $P$ for this group, let $\psi$ run over shapes obtained from $\zeta$ by adding $s$ boxes. All other occupied groups stay fixed. The result is a collection of base terms. For a nonzero input all the corresponding binary target factors fit. With $g,D,d$ now denoting the parameters of such a base term, the old ones were
$$
                         g+s+l,\qquad D-l,\qquad d-s .
$$
The old $P$ multiplicity is at most $\sum_\psi f^{\psi/\zeta} M_\psi$, with $M_\psi$ the restored multiplicity and $f^{\psi/\zeta}$ the number of corner paths. Indeed the prefactor representation embeds in $P^{\otimes s}$ after choosing its shape, and one applies Pieri.

We bound all contributions charged this way to a given base term. Write $f^\alpha$ for the number of standard tableaux. At bounded tilt the old index-one exterior character relative to the restored one is at most
$$
                  (C e/a)^s f^\zeta/f^\psi .                                 \tag{19}
$$
For one corner deletion the removed numerator in the centered hook formula is at least $c_5a$. The hook ratios telescope by the ordinary hook formula up to a bounded factor, because $[i]/i$ has logarithmic derivative $O(1/a)$ through the affected lengths and there are $O(e)$ changes by one. Iterate. Increasing $g$ alone by $s$ in (5) costs $C^s$ by the exterior ratios. Increasing $g$ and decreasing the symmetric count together by the remaining $s_1\le s$ costs at most $C^s$ by (17), since $g\gtrsim a$. Sum over $l_0$ first by (18) for each orientation. The prefactor choices and remaining binary dimensions cost at most $C^s$ for $s>0$ by exterior Cauchy.

The sum over old shapes incurs no extra factor since
$$
                         \sum_\zeta f^{\psi/\zeta} f^\zeta=f^\psi
$$
at fixed $s$. The old exterior and symmetric counts are determined by the restored list and $s$. For the Fourier upper bound on the central arc use (18) before taking absolute values, retaining the Gaussian decay of $B_g$ there. Off that arc use the tail estimate for $C_g$. At $t=0$ this grouped character is symmetric, so the sine product in Section 5 still applies. This gives the same order of first difference as for the base term. Summing the resulting geometric bounds over $s>0$ gives $o(\Delta K)$, since $\Delta$ is bounded below. This completes the bounded tilt estimate.


**At growing tilt.** Use the restoration also with $s=0$, now for all $r=s+l\ge1$. On the target, with signs omitted and without $P$ multiplicities, the old value divided by the restored one is at most
$$
       \exp\{-(x-o(1))tr+O(r)\}(1+t)^s f^\zeta/f^\psi .                       \tag{20}
$$
The bound includes the binary prefactor dimensions. Indeed the change of maximum in (5) is $r(a-2g-r)-al$. Removing the $s$ singletons subtracts $(a-2)s$ up to $O(es)$ from their shape, while the prefactor adds at most $s+l$. This accounts for the exponential decay in (20). In the top-normalized polynomials the change of exterior order costs at most $C^r$ by the ratio $(1-q^{a-g})/(1-q^{g+1})$ at each step. Decreasing the symmetric count only decreases the Gaussian. The removed Schur numerators have lengths at least $a/2$. The normalized hook ratio is bounded by
$$
                      (1-q)^s e^s f^\zeta/f^\psi ,
$$
using decrease of $(1-q^i)/i$ on retained hooks and $1-q^i\le i(1-q)$ on removed ones. Here $e^s$ is a power of the excess. This proves (20).

On the central arc the factor $1-\mathcal R_{\rm old}$ has size at most $C\Delta\exp(tl/a)$ by (13). Indeed decreasing $D$ by $l$ increases the sum $B_0$ by at most this exponential factor, since the count decreases. If the old source is missing but the restored one exists, $l>D$ and $\exp(tl/a)q^{D+1}\ge1$. When the old count is zero and both terms exist the difference vanishes.

Use the Fourier absolute bound with this factor on the central arc. On the remainder use (15) and the tail estimate for each side separately. Relative to $\Delta K$ the cost beyond (20) is at most $C(1+t)^2\exp(tl/a)$, by the ratio of the two standard deviations in (15), the first difference estimate and $\Delta\gtrsim\exp(-2t)$. More explicitly the absolute central integral before the ratio factor is bounded by $C((1-q)/u_{\rm old}+u_{\rm old}^{-2})$ times the old tilted mass. The second term is smaller than the first for large $a$. The prefactor shape counts and choices of $s_1$ cost at most $C^r$. Summing by the same path identity as in (19), the sum for $r\ge1$ is $o(\Delta K)$ since $x\ge\delta_0$ and $t\to\infty$.

These estimates are uniform over the base terms with $J_\ast\ge J/2$. Otherwise take a violating sequence, then subsequences with convergent limiting proportions and with $t$ bounded and converging or tending to infinity, and similarly with $w/a^{3/2}$ bounded or tending to infinity. Equations (16) to (20) then contradict the violation. For the binary reciprocal alone group the terms with their unique base term before taking the lower bound. For the other terms use the path upper bound on absolute contributions. The maximum of every restored term depends on $\psi$, a point taken into account next.

## 7. Terms far from the leading maximum

The preceding comparison only needs the estimates at large $J_\ast$. We show that nothing is lost at smaller $J_\ast$. Use $k_\ast=e-j$ for a base term. Restoring a prefactor changes $k$ to $k_\ast=k-s-l$, independently of the new shape. Use Sections 5 and 6 on entire groups with $k_\ast\le\varepsilon J/a$, where $\varepsilon>0$ is fixed sufficiently small. The bound $W-W_\ast\le 2Cak_\ast$ in Section 2 ensures $J_\ast\ge J/2$ for every such term, with no dependence on the choice of restoration.

Every remaining term of (4) has $k_\ast>\varepsilon J/a$, hence $k>\varepsilon J/a$. If $J\gtrsim a^2$ there are no remaining groups since $k_\ast\le e=o(a)$. Otherwise pass to $J=o(a^2)$ and use the minimizing tilt $t$ of the leading target $A_T$. It tends to infinity by the interior Gaussian and satisfies (14). Moreover
$$
                         J\gtrsim a^2/t^2 .                                   \tag{21}
$$
Indeed the Gaussian with sides $a,Y+L$ contributes at least this much to the mean step from the top. Use the denominator lengths in $[a/(2t),a/t]$ with their matching numerator lengths of order $a$. The other factors have nonnegative mean step.

We give an absolute bound at this one radius. For fixed $k>0$ the sum of the target values including multiplicities and ignoring signs, relative to $A_T$, is at most
$$
       \exp\{-(x-o(1))tk+O(k)\}
                    \max(1,e/k)^k (1+t)^{2k}.                                \tag{22}
$$
Here are the details of the count, extending [B, (30)](../binary-lift/Lift.md#12-comparing-the-leading-terms-at-these-tilts). Apply (6) and compare the normalized versions of (5) as in (20). Let $s'=e-|\zeta|\le2k$ as in Section 3. The exterior singleton factor costs at most $C^{s'}(1-q)^{s'} e^{s'} f^\zeta/f^\tau$ after top normalization. Write $c_i$ for the counts of remaining occupied groups, $\theta_i$ for their shapes, $c'=\sum c_i\le k$. Their hook denominators cost at most
$$
             \exp(O(k e t/a))(1-q)^{-c'}\prod_i f^{\theta_i}/c_i!
$$
by $1-q^j\ge j(1-q)q^{j-1}$. Omit their numerators. Given the other choices, summing the $P$ multiplicities times $f^\zeta\prod_i f^{\theta_i}$ over $\zeta$ gives at most $f^\tau$ by embedding the ordered groups into the tensor power of $e$ letters. All remaining choices and prefactor dimensions cost $\exp(O(k))$ by compositions, including $l\le k$. The factorials satisfy $\prod_i c_i!\ge k^{c'}\exp(-O(k))$ by the entropy bound of B, Section 6, since the weighted sum of counts is at most $2k$ with two groups at each index. This leaves $(e/k)^{c'}(et/a)^{s'-c'}$ and proves (22) even when $k>2e$.

The source costs no more at this radius by (11). For $k>\varepsilon J/a$, (21) gives $e/k=O(t^2)$. Thus (22) is at most $\exp(-\delta_0 tk/2)$ eventually. Its sum for these $k$ is negligible even compared with $\exp(-2t)$ times any fixed inverse power of $a$, since $J/a\gtrsim a/\log^2a$. The absolute coefficient bound by the tilted mass now suffices by (16) for the leading term. This proves strict positivity throughout the remaining range and completes Theorem 2.

## 8. A linear number of boxes outside the column

We turn to Theorem 3 and suppose there are failures. Pass to $m/a^2\to M>0$, $b/a\to c\in[1+\delta_0,2]$. We first justify
$$
                                  M<1/2 .                                     \tag{23}
$$
Assume $M\ge1/2$. Apply the largest summand argument in [B, Sections 6 to 8](../binary-lift/Lift.md#7-comparing-the-hook-lengths-in-the-two-orientations) and the boundary argument of [B, Section 13](../binary-lift/Lift.md#13-the-boundary-at-one-half). We give the parameter checks here. In B the source summand has $d\le a$ occupied sites, with labels $\theta_k$ on vector degrees $k\ge1$, $H$ the largest column of those labels. The rectangular comparison B, (17) and (18) uses only a fixed positive relative gap. Indeed the logarithmic derivative in the scaled index of $[b-j]/[a-j]$ is bounded below by a positive constant on bounded tilt intervals, by $c\ge1+\delta_0$. The estimates for short columns use $a-j\gtrsim a$, and the harmonic sum for a tall column is unchanged. Thus $d-H\gtrsim a$ gives exponential gain, while the comparison of a retained list in general loses at most $\exp(o(a))$. Passing to bounded vector degrees by ordering the $O(\sqrt a)$ large sites has the same subexponential cost.

If $H/a$ is bounded below one, the column cost before additions is at most $aH/2$. All additions use at most $O_k(\alpha a)+o(a)$ positions for a fixed small $\alpha$, with $k$ fixed when a long column of degree $k$ is used. Thus a positive quadratic margin in the maximum weight remains. In the case $d=o(a)$ choose $\alpha<\delta_0/2$, so $p>b-a\ge \delta_0 a$ still allows redistribution into $\lfloor\alpha a\rfloor$ positive parts. For one dominant column at degree one use $p-c_1\ge e-o(a)$, where $c_1$ is the number of linear sites, just as in B. For a dominant column of higher degree split the removed sites into linear ones. The binomial gain B, (19) is unchanged.

If $H/a\to1$, delete $\lfloor\alpha a\rfloor$ bottom boxes as in B, Section 13, even at degree one. In that case $e\gtrsim a$ allows the replacement by twice as many nearly equal degrees at least two after including the other groups. The proof there gives a quadratic margin depending on $\alpha$ and a gain uniform up to the resulting tilt bound. In all cases choose the added fraction below $\delta_0/2$. The target has a positive fraction of pure sites after the $O(\sqrt a)$ reserve, and changing a pure count in this range has bounded cost per site on compact intervals. This checks the uses of the ratio in that proof. B, Lemmas 3 and 5 give the contradiction, proving (23).

**Notation for the scalar proof.** From here through Section 11 we use the notation of G afresh. In particular $L$ is a number of sites, $H$ a column height of a site label, $Y$ an alphabet, $J=\lceil a^{19/20}\rceil$. Let $X=(x,Y)$, $\mu=(m,\nu)$, $V_k=\operatorname{Sym}^kY$ and
$$
 \begin{aligned}
  W_L(s)&=[s_\nu(Y)q^s]\,h_L\left[(1+q+\cdots+q^b)
                           \sum_{k\ge0}h_k(Y)-h_1(Y)\right],\\
  s_0&=m-a-1,\qquad Z=W_a(s_0),\\
  F(j,f)&=[s_{(jf-m-p,\mu)}]h_j[h_f],\qquad K_j=F(j,b)-F(j-1,b).
 \end{aligned}
$$
In $W_L$ a site is specified by scalar and vector degrees $(i,k)$. The pair $(0,1)$ is absent. Empty sites are allowed. In the translation kernels a cap applies to the total site degree.

We explain how to run [G, Sections 2 to 12](../capped-growth/Growth.md#2-a-scalar-count-with-one-generator-omitted) at the new ratio. First $2(m+p)<a^2$ eventually by (23), so the branching and cap estimates G, (4) to (7) apply without change. In particular $Z>0$ and
$$
                  \sum_{j=a+1}^n K_j<2b W_{n-2}(s_0)
                         \quad(a<n\le b),\qquad T'<9Z .                        \tag{24}
$$
Here $T'$ uses $b-8$ sites of degree $a$ and second row $m-D$, with $D=8\lfloor a/2\rfloor$.

Use the products G, (6) for $W_L$ with $a\le L\le (1+\xi)a$ and $\xi>0$ sufficiently small. Their initial grade is $\beta=c_1+\sum_i\binom{H_i}2$ with column lengths $H_i$, and $d$ is the number of positive vector degrees. G, Lemma 3 continues to hold. Indeed its comparison of a sequence $L/a\to1$ uses the rectangular estimate just checked, and $H/a$ is bounded below one by (23) on any contributing sequence. The cases of $o(a)$ occupied sites and of a long column use exactly the choices just made, deleting a sufficiently small fraction compared also with $M$ and the limiting column height when needed. The estimates for changing the scalar endpoint require only that $H$ stay below $a$ by a linear margin. Compactness thus gives the same exponential savings. In particular outside a contribution at most $\exp(-c_6a)Z$ through $m+O(a\log^3 a)$ we can require
$$
 \begin{gathered}
       d-H\ge\gamma a,\qquad m-\beta<\epsilon a^2,\\
       d\ge\sqrt{2m}+20\sigma a,\qquad H\le a-20\sigma a .                    \tag{25}
 \end{gathered}
$$
Here $\gamma,\sigma>0$ are fixed first, $\epsilon$ may be arbitrarily small with $\xi$ decreased accordingly. The second line follows from $2\beta\le dH+2d$. We take $\sigma<\min(\gamma,\delta_0)/100$ and $\xi<\sigma/100$. G, (10) and (11) apply since the numerator lengths are bounded below by a positive multiple of $a$ and the centers are above the grades in question.

## 9. Short derivatives and the first cohomology estimate

**Short derivatives.** With $s_-=m-\lceil C_2a\rceil$ for large fixed $C_2$, we need [G, (12)](../capped-growth/Growth.md#5-a-lower-scalar-grade), namely
$$
 \begin{aligned}
          W_L(s_-)&\le C_3 Z,\\
          W_L(s)_{\text{some }k\ge J}&\le\exp(-a^{1/4})Z
                    \qquad (s_-\le s\le m+a\log^3 a).
 \end{aligned}                                                               \tag{26}
$$
The large vector degree and shortened alphabet arguments there use (25), $m\asymp a^2$, $p=O(a)$ and the positive gap of $M$ below $1/2$. They apply as stated. In particular large degrees first cost at most $\exp(-2a^{1/4})W_L(s_-)$, and the shortened products use endpoint $D_1=a-\lfloor\delta a\rfloor$ and $L'=L+\lfloor 2\delta a\rfloor$ positions. Here $0<\delta<\delta_0/8$ is sufficiently small. The step that needs to be changed is the number of auxiliary positions in the target.

After the scalar increase by one and the polarization solving vector translations in G, there are $L''=L'+\lceil p/J\rceil$ positions, of total degrees at most $D_1+J+1$. The grade is $s_-+L'$. Fix $0<\eta<\min(M/4,\delta_0/8)$ and apply the common scalar derivative to order $q_0=\lfloor\eta a^2\rfloor$. Its image in vector type $\nu$ has dimension at most
$$
                \sum_{i=0}^{L''} W_{L''}(s_-+L'-q_0+i)
                       \le\exp(-c_7a)Z .                                     \tag{27}
$$
Indeed in the ambient image raise every vector-linear exponent by one, recording the linear count $i$. These exponents fit under $b$ and the shift is reversible. The second inequality follows from G, Lemma 3 with $m-\beta\ge\eta a^2/2$. First take the site margin supplied by that lemma at this fixed depth. Choose $\delta$ and then $\xi$ small enough that $L''$ lies within it. Only the smaller original margin for $L$ has to accommodate subsequent decreases of $\epsilon$ in (25). We handle large degrees at the shortened endpoint directly below.

Restrict to the kernel of this derivative power at cost (27). Filter by the last nonzero derivative as in G. Each resulting grade $i'$ after parity adjustment now satisfies $N=m-D-i'\le\eta a^2+O(a)$. Also $N\ge p$ and $r=\lceil N/(2\lfloor a/2\rfloor)\rceil\ge10/\delta$ by the choice of $C_2$. Consequently
$$
                L''+3+2r\le (1+\xi+2\delta+2\eta+o(1))a < b-8 .
$$
The shear substitution and recovery by even exponents in G therefore apply. Taking a parity loses only a factor two. This bounds the small-vector-degree part of the shortened count by $O(T')+\exp(-c_7a)Z$.

For precision, take the full shortened count on $L'$ positions at $s_-$, scalar endpoint $D_1$, with the same omission of $(0,1)$. The redistribution of G, Section 5 applies internally to this count. It resets only to levels below $m/(20a)<D_1$, and its outputs can be summed through $s_-$ by monotonicity since $L'D_1/2>m$. Thus the discarded large degrees are a vanishing fraction of this very count. The shortening inequality for products satisfying (25) bounds their original sum by the full shortened count, since empty and pure positions change by the same prescribed number and the occupied lists are retained. This proves the first line of (26) by (24), and hence the second.

**The lifting loss.** Use $R_v=\operatorname{Sym}^v(\bigoplus_{i=2}^b\operatorname{Sym}^i X)$ with derivatives dropping anything below degree two. Write $H^0(R_v)$ for their joint kernel. We need the estimate
$$
           K_j\ge\sum_{v\in\mathcal V}[s_\mu]h_{j-v}(X)\operatorname{ch}H^0(R_v)
                               -\exp(-c_8 a)Z                                \tag{28}
$$
for $a<j\le(1+\xi)a$ and any subset $\mathcal V$ of $0,\ldots,j$. The filtration, resolution and Laplacian of [G, Section 6](../capped-growth/Growth.md#6-the-first-lifting-obstruction) are unchanged, since $2m+p\le(j-1)b$. In resolution degree $r=0$ the site count $u$ is at most $(2M/c+o(1))a$. The insertion there into $W_a$ gives
$$
                  \beta/a^2\le 2M^2/c^2+o(1)<M,
$$
so these terms are negligible by G, Lemma 3.

For $r\ge1$, $u/a\le M/c+o(1)$ by G, (15). As there, after exchanging the leading letters, the scalar grade of these $u$ positions is $O(a)$ and the additional vector shape is $(2^n,1^{D_2})$ with $D_2\le2u+4$, $n+D_2\le v+1$. There can also be one horizontal factor. The number of reflected profiles is $\exp(o(a))$. The following observation limits the number of additional positions needed.

**Evaluation on existing arguments.** For one reflected profile retain its symmetric groups on the $u$ arguments, including pure positions. Add $n$ positions of vector degree two at a fresh low scalar level. The determinant of the symmetric matrix gives type $(2^n)$ there. By vertical Pieri, the required extra shape embeds into the product of this factor and $\bigwedge^{D_2}Y$. Keep the horizontal factor separate. For now we have $d_0=u+n$ existing vector arguments, and a polynomial alternating and multilinear in $D_2$ further arguments. The existing arguments are symmetric within each group.

Set $t_0=\max(0,d_0+D_2-j-4)$. We have
$$
       2n+D_2\le2r+1,\qquad
       d_0+D_2\le v+(D_2+1)/2 .
$$
The first inequality comes from the two exterior degrees $r+1,l$ with $l\le r$, before removing scalar letters. In particular $d_0\le v\le j$ gives $t_0\le D_2$. Also $D_2\le2u+4$ gives $t_0\le u\le d_0$.

Evaluate $t_0$ of the alternating arguments on distinct existing arguments in all ways. These maps are jointly injective. For $t_0>0$ fix generic existing arguments in $Y^\vee$. Their span has dimension $\min(d_0,h)$. Its codimension is at most $D_2-t_0$ since $d_0+D_2-t_0=j+4\ge h$. Every wedge of $D_2$ basis vectors in a basis adapted to the span thus uses at least $t_0$ vectors from that span. The evaluations determine the alternating form at the fixed arguments, even though its coefficients depend on them. Polynomiality proves injectivity. This argument also covers pure existing positions by adjoining unused variables. For $t_0=0$ use the identity.

It suffices to specify the number selected in each symmetric group. All choices with the same counts are carried into one another by permutation and a possible sign. There are $\exp(o(a))$ such specifications. For instance the number of distinct nonzero pairs is $O(a^{2/3})$ by the grade and vector degree sums $O(a)$, splitting at total degree $a^{1/3}$. Each count costs at most $O(\log a)$ in the logarithm. The unselected positions retain their old symmetry. The selected ones gain one vector letter each and may be ordered, as may the $D_2-t_0$ unused linear positions.

**Placing the factors.** The original scalar sum is $O(a)$, so there are only $O(\sqrt a)$ distinct old levels. Choose the new double level of order $O(\sqrt a)$, costing $o(a^2)$ altogether. Place the $D_2$ ordered positions just obtained at distinct low positive levels avoiding all these levels. The scalar cost including the retained positions is at most
$$
         D_2^2/2+o(a^2)\ \le\ (2M^2/c^2+o(1))a^2<M a^2 .
$$
The last inequality has a fixed quadratic margin by (23). All assigned levels stop by $(2M/c+o(1))a$. Take $\omega>0$ small enough that $2M/c<1-4\omega$. Before assigning the ordered positions, separate those of vector degree above $\omega a$ and old positions with scalar or vector degree above $\omega a$. There are only boundedly many. Polarize their vector factors and the horizontal factor into boundedly many parts of size at most $\omega a$ and use fresh levels below $(1-2\omega)a$. These changes cost only $O(a)$ and every total degree fits under $a$. Discard pure factors if desired.

The occupied count is at most $d_0+D_2-t_0+O(1)\le j+O(1)$. Even after the reserve in B, Lemma 3 for $T'$, the free count is a positive fraction of $a$, since $\xi<\delta_0/2$. For each specification the described products have the required symmetries at distinct pairs. Joint injectivity bounds the original multiplicity by the sum of theirs.

There is a positive quadratic margin of unused grade. We only need a lower bound on the tilted value at nonnegative tilt. In the free rectangle take a grade $\lfloor c_9 a^2\rfloor$ smaller than half both the unused grade and the area, for sufficiently small fixed $c_9>0$. It gives an exponential number of weights by the smaller-square argument of G. The combined weight is above the requested weight by a quadratic margin even after the reserve of $O(\sqrt a)$ positions. It thus lower bounds the tilted mass after division by the requested monomial, at every $t\ge0$. Decomposing by Cauchy and applying B, Lemmas 3 and 5 as in G gives exponential saving by (24). This proves (28).

## 10. One and two large scalar exponents

We prove the conclusion of [G, Proposition 4](../capped-growth/Growth.md#8-the-lower-bound-over-an-interval). For integers $10\le t\le\sigma a/100$, $a\le L$ and $n=L+t+2J\le(1+\xi)a$, write
$$
     b_0=n-t+1,\qquad g_v=m-b_0+v,\qquad s_1=s_0+\lfloor\sigma a\rfloor .
$$
Then there is a fixed $c_{10}>0$ such that
$$
                         W_n(s_0)\ge c_{10}(t/a)^3W_L(s_1).                    \tag{29}
$$
The passage from (28) to G, (16) uses the first cap inequality G, (5), the scalar derivative on the vector translation kernel, Pieri and (26). All extra factors there have vector degree at least $2J$ and can still be placed at a separate level through $b$. For scalar lists through $b-J$ one may use the uncapped vector calculation at cost $o(Z)$ by (26). The injection on lists by raising the largest exponent is unchanged. We give the two cap error estimates explicitly.

We will use the following consequence of (25) and G, (10) as in G, Section 7. Starting with pure count $l$ and adding $t$ pure positions, the resulting product at $s_0$ dominates $c_{11}t^i$ times the original coefficient at $s_0-i(l+t)$ for $i=1,2$. Indeed a pure increment to count $j$ multiplies by $(1-q^{b+j})/(1-q^j)$, giving at least the old coefficient plus half the old coefficient $j$ earlier. The subtraction is absorbed by doubling over a distance smaller than $b$. Iterate and choose $i$ of the increments. This also works with the same uniform constants if there are more available positions. Exceptional products at the starting grade cost exponentially little by G, Lemma 3.

**One large exponent.** We bound the vector translation kernels on $v\le L+1$ positions of degrees at least two at grade $g_v-t$, where a largest scalar exponent $u$ exceeds $b-J-t$. The total is at most
$$
                           O(a/t)W_n(s_0)+o(Z).                               \tag{30}
$$
First forget the upper vector cap, which enlarges the kernel. At fixed scalar multiset, distinguish one occurrence of $u$ and retain the symmetry in each remaining level. Ignoring the symmetry between the distinguished occurrence and the others can only enlarge the multiplicity. Use the dual quotient by the vector coordinate sums. Since $u>2$, the distinguished vector is free and may be eliminated. Indeed the other minima on vector degree are independent of it. Changing that vector variable to the sum makes the ordered module free over the sum with basis the allowed monomials on the other positions. Taking invariants under the remaining stabilizer gives exactly the stated multiplicities on them.

On those $v-1$ positions let $d$ count the positive vector degrees and lower every pure exponent by one. Each such exponent was at least two. Thus all positions remain nonempty, there is no $(0,1)$, and after padding to $L+1$ we recover $v$ from the number of nonempty positions. The resulting scalar grade is
$$
                 g_v-t-u-(v-1-d)=m-n+d-u
                                \le s_0-(L+1-d+t),                             \tag{31}
$$
since $u\ge a+2-2J$. At fixed $u$ this reconstruction also recovers the old list, restoring the pure exponents before reinserting the distinguished position. Hence there is no factor for the sum over $v$. Use one pure increment gain as above with starting count $L+1-d$ and at least $t$ available increments. Sum over the $O(a)$ possible $u$ to get (30).

**Two large exponents.** At grade $s_1$ on $L$ positions consider profiles with two exponents greater than $b-16\sigma a$. Their contribution is at most
$$
                            O((a/t)^2)W_n(s_0)+o(Z).
$$
Choose two distinct unused positive levels through $\sqrt{2m}+2\sigma a$. There are $\gtrsim a^2$ choices by the grade sum. They lie below both selected levels since $\sqrt{2m}\le a$ and $\sigma<\delta_0/100$. At the output there are $O(a^2)$ choices of distinguished positions and $O(a)$ ways to split the known old sum. There are $O(a)$ new grades. The drop is at least
$$
                  2b-2\sqrt{2m}-36\sigma a
                            \ \ge\ s_1-s_0+2(L-d+t)                           \tag{32}
$$
when $d$ satisfies (25). Indeed subtracting the right side gives a lower bound $2b-2L+3\sigma a-2t$. Thus two pure increments pay the claimed factor. Products failing (25) at the reduced grade cost exponentially little. The count $d$ is unchanged by each replacement. As in G the old symmetric group embeds into the tensor on the untouched positions and the two ordered factors, which now occur at fresh pairs.

**Finding the new position near a prescribed level.** The new cutoff for the maximum requires a change to G, Section 8. Start with its reduction to first gap at most $\sigma a$ by lowering a uniquely largest level, which uses only (25) and doubling. Discard also the two-large-exponent error just estimated. After removing empties and raising each remaining pure exponent by one, write $x_1\ge x_2$ for the largest levels. We have
$$
       x_1\le b-14\sigma a,\qquad x_1-x_2\le\sigma a+2,\qquad
       d-2\sigma a\le K=d+a+2-b_0-\lfloor\sigma a\rfloor\le d .
$$
Here $K$ is the grade to be spent, and $v-1$ is the new number of positions. When $x_1<K-3\sigma a$ use the first case of G, Section 8 without change. Both new levels are at most $d+t+1<b-J$.

Otherwise $x_2\ge d-7\sigma a$. Choose the new pure position at an unused scalar level $I$ in
$$
                           [d-14\sigma a,d-10\sigma a].
$$
There are $\gtrsim a$ choices. Indeed we may use profiles admitting a tableau realization from (25), by nonnegativity of the expansions with distinct scalar variables as in G, Section 9. In each column the minimum entries start at zero or one and stop by $H\le d-\gamma a$. Pure minima are zero. The total excess above minima even after the pure shift is at most $\epsilon a^2+O(a)$. Each entry in the indicated interval spends at least $\gamma a/2$ of this excess. Choose $\epsilon$ sufficiently small compared with $\sigma\gamma$.

Replace the two largest levels by two with sum $x_1+x_2+K-I$ and difference in $[1,t-1]$. There are at least $t/3$ choices by parity. Since $8\sigma a\le K-I\le14\sigma a$, both exceed $x_1$ and are below $b-J$. They are the unique two largest and $I$ is separate. As in G, eliminating the new free vector in the uncapped quotient retains the remaining profiles at each fixed output multiset and $I$. The choice of $I$ costs $O(a)$ records and the old gap costs $O(a)$ more, since the remaining data determine $d,K$ and the old sum. Dividing by the $\gtrsim at$ choices pays at most $O(a/t)$. Thus the small gap count in G, (16), with (30) and the two-exponent error, gives (29).

## 11. The final pair in degree at least two

We show as in G, (20) that for a sufficiently small fixed $\tau>0$, $L=\lfloor(1+\tau)a\rfloor$ satisfies
$$
                     W_L(s_0)\le\exp((\log a)^{10})Z.                          \tag{33}
$$
If this fails, [G, Sections 9 and 10](../capped-growth/Growth.md#9-a-preliminary-bound-near-the-end-of-the-intervals) apply using (25), (26), (29) and the scalar growth estimates. We recall precisely what we use. In the successive limits there, first $a\to\infty$ then $\tau\downarrow0$, put $s=s_0+\lfloor4\tau a\rfloor$. For each fixed $\tau$ and each fixed $\alpha>0$, $A>0$ we have
$$
                       W_L(s-\lceil\alpha a\rceil)\le a^{-A} W_L(s).          \tag{34}
$$
The deep terms are bounded by G, (11) and (26), and the others double over distances $O(a/\log^3 a)$ by G, (10). The pure count reduction in G uses (29) with $t=10$. The limiting column argument there uses the room $L-h\ge\tau a-O(1)$, the bounded changes paid by (26) and (34), and only levels below $a+o(a)$ for the new positions. Consequently along the sequence selected there a fraction $1-o(1)$ of the dimension at $s$ has pure count $l\le\tau a/8$, all vector degrees below $J$ and maximum total degree at most $(1/2-c_{12})a$ with fixed $c_{12}>0$. As in G we may demand all estimates at a fixed $\tau$ before decreasing it.

We now use (28) a second time, at $j=L+2$ with $\mathcal V=\{j\}$. It suffices to give a lower bound on $[s_\mu]\operatorname{ch}H^0(R_{L+2})$. This permits a change in the space used for [G, Section 11](../capped-growth/Growth.md#11-a-pair-at-the-largest-degree-with-a-finite-cap).

Raise every pure exponent by **two**. The remaining sites already have total degree at least two because $(0,1)$ was omitted. Put $B=m-s-2l$. If $B$ is odd increase a largest scalar exponent by one and decrease $B$ by one. This move is reversible with polynomial records, and $B/a\to1$ in the successive limits. For some fixed choice of $B$ at each input size, let $\mathcal U$ be the symmetric product of $L$ sites of total degree $m+p-B$, all individual degrees in $[2,B/2-1]$. We have
$$
                  [x^{m-B}s_\nu(Y)]\operatorname{ch}\mathcal U
                                       \ge a^{-C_{13}}W_L(s).
$$
Indeed the upper cutoff holds by $c_{12}>0$ for sufficiently small $\tau$. Distinct pairs remain separate under the pure increase. Record $l$ and the data of the parity adjustment, losing only a polynomial.

On branching and applying Pieri as in G the multiplicity of $\mu$ in $h_B(X)\operatorname{ch}\mathcal U$ loses only the types with first part $m-B+u$, $u>B$. Branch at the full first part and append a factor $V_u$ at a fresh level. Since $u>J$, (26) gives total loss $o(Z)$. Polarize $h_B$ equally onto two positions, then average. Dual to $H^0(R_{L+2})$ the relations are the coordinate sums times polynomials with **every individual degree at least two**, and truncation above $b$. This follows directly from the factorial pairing, since the derivative on the quotient drops the linear outputs. In particular the input space and the multipliers of the relations have the same lower cutoff.

Substitute $X_1=(z,0)$, $X_2=(-z-\sum x_i,-\sum Y_i)$ with sums on the remaining positions, take $[z^B]$ and truncate those positions at $b$. As in G, only the distinguished pair reaches this power on the proposed representatives. The pure scalar coefficient on the distinguished $h_B$ factor detects highest vectors by invariance under $Y_i\mapsto Y_i+x_i v$. The coordinate sums vanish on substitution. Any relation from a degree above $b$ on the remaining positions dies by truncation, and an excess on the first position cannot contribute.

An excess on the second position has scalar and vector degrees $u,k$ with $u\ge B$, $u+k>b$. The recovered factors include $(\sum x_i)^{u-B}$ and a degree $k$ polynomial on $\sum Y_i$. When $k\ge J$ append the vector factor at a separate position before multiplying, as in G, and use (26) at cost $o(Z)$ over all choices. When $k<J$ take out the common power $(\sum x_i)^{b+1-B-J}$. The remaining sites still have individual degree at least two, since substitution and multiplication only increase those degrees. In particular the input to this common multiplication already omits $(0,1)$. Thus its rank in vector type $\nu$ is at most
$$
               W_L(m-b-1+J)\le W_L(s-\lceil \delta_0 a/2\rceil) .                     \tag{35}
$$
The scalar cap is automatic after truncation. No increase by $L$ is needed in (35). Equation (34) makes this negligible after any fixed polynomial cost.

Hence (28) gives $K_{L+2}\ge \tfrac12 a^{-C_{13}}W_L(s)$ eventually on this sequence. This contradicts (24) and (34) at shift $\lfloor4\tau a\rfloor$. This proves (33).

To finish, use [G, Section 12](../capped-growth/Growth.md#12-finishing-the-comparison) with (26), (29) and (33). For $N=\lceil(\log a)^{11}\rceil$ take $L_0=a$ and $L_i=L_{i-1}+\lfloor\tau a/(10i^2)\rfloor+2J$. These fit below $(1+\tau)a$. A first failure to double $W_{L_i}(s_0)$ at bounded $i$ forces concentration at $s_0-\beta=o(a^2)$ by the pure increment gain and G, (11). Then G, (10) makes the gain to $s_1$ arbitrarily large, contradicting (29). For $i\to\infty$ the terms with $s_0-\beta\ge a^2/\sqrt i$ are $O(\sqrt i\exp(C_{14}\sqrt i))Z$ by (26) and G, (11). The rest gain at least $\exp(c_{15}i^{1/4})$ to $s_1$ by G, (10), beating the polynomial cost of (29). Thus the count grows by at least $2^N$ over $Z$, contradicting (33). This proves Theorem 3 and completes the proposed proof of (1).

## 12. An exact difference for one extra box

Here $h$ is again the height of $\nu$ and $H=h+2$. Use $[i]=(z^i-z^{-i})/(z-z^{-1})$ and $[i]!=\prod_{j=1}^i[j]$. The following identity does not require (1) or a lower bound on the ratio. Mingchang Liu's preprint [Maps and rank defects in the Foulkes problem](https://hexagonmath.org/pdf/2612.05491v1#page=1) states injectivity of the canonical map for $\lambda_3\le2$, $\lambda_4\le1$. Our calculation here gives the value of the ordinary difference in the case $\lambda_3=2$, $\lambda_4\le1$.

**Proposition 5.** Let $1\le h\le a-2$, $b>a$ and $\nu=(2,1^{h-1})$. Then
$$
        T-S=[U_w]\,
        \frac{[b-a]\,[a+b-h-1]!}
         {[a][b]\,[h-1]!\,[a-h-1]!\,[b-h-1]!} .                              \tag{36}
$$
The quotient is a Laurent polynomial. The notation $[U_w]$ means the coefficient of $z^w$ minus that of $z^{w+2}$. The product alone does not assert unimodality.

**Proof.** In (4) the one $P$ letter can come from the prefactor or one occupied site. In the former case the two orientations cancel by (7) with $d=0$. In the latter set $i=H+l$ before subtracting the occupied exterior count in (5). Put
$$
             F_i=\frac{[a+b-i]!}{[i-1]!\,[a-i+1]!\,[b-i+1]!}
                    \quad(H\le i\le a+1),\qquad F_{a+2}=0 .
$$
Before multiplying by $(-1)^l[l+1]$, the exterior and symmetric differences are respectively
$$
                   [b-a][i-2]F_i,\qquad [b-a][i]F_{i+1}.
$$
For $i\le a$ divide by the product with no occupied factors at the same $i$, equal to $[a+b-i]!/([i]![a-i]![b-i]!)$. The two ratios are
$$
 \begin{aligned}
       &[i]\left(\frac{[a-1]}{[a-i+1]}-\frac{[b-1]}{[b-i+1]}\right),\\
       &\frac{[b-i][a]-[a-i][b]}{[a+b-i]} .
 \end{aligned}
$$
Substitution proves the formulas. At $i=a+1$ only the exterior target survives and gives the same expression directly. Larger indices vanish. Combining adjacent terms uses
$$
               [l+1][i-2]-[l][i-1]=[H-2].
$$
This leaves $[b-a][H-2]\sum_{i=H}^{a+1}(-1)^{i-H}F_i$. Finally set
$$
             E_i=F_i\frac{[i-1][a+b-i+1]}{[a][b]},\qquad E_{a+2}=0 .
$$
We have $F_i=E_i+E_{i+1}$ by
$$
                [i-1][a+b-i+1]+[a-i+1][b-i+1]=[a][b] .
$$
The sum is $E_H$, proving (36).

At $(a,b,h)=(100,101,98)$, for example, [the integer computation](one.py) gives difference one at $m=5000$ and the first strict comparison at $m=4853$. The identity covers every legal $m$ at those parameters. The general ratio in Theorem 1 still comes with an unspecified starting degree.
