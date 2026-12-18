# Small common rows and a multiplicity ratio

Local research draft, 15 December 2026. Fix $q\ge1$, $r\ge2$, $l\ge0$, put $b=a+q$, and use
\[
       \lambda=(c+\alpha_1,\ldots,c+\alpha_r,\ c^{a-r-l},
                                  \ c-\beta_l,\ldots,c-\beta_1)
                                                  \ \vdash\ ab .
\]
Use $0\le c=o(a)$, weakly decreasing nonnegative $\alpha,\beta$, and $\beta_1\le c$ when present. There is no restriction on ratios of successive upper differences. Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$, $d=a-c$, $\gamma=(c^q,\beta)$ and
\[
                         B=\prod_{i=2}^r(1+\alpha_i/a).
\]

**Comparison.** If $B/a\to\infty$, both coefficients are eventually positive and $T/S\to\infty$. More generally along every subsequence on which the data below converge to an interior solution, one has
\[
       \frac{T}{S}
          =\left(\frac H a\right)^q e^{-qJ}
                  (a A)^{qc}\,\frac{D(\gamma)}{D(\beta)}
                                             \exp(o(1+c)).         \tag{1}
\]
Here $D(\eta)=f^\eta/|\eta|!$ with $D(\varnothing)=1$. This gives a relative asymptotic when $c$ is fixed, and accuracy $o(c)$ in logarithm when $c$ grows.

## 1. Data in the formula

Take a fixed parity $\epsilon=(-1)^c$ and pass to limits as in [Factor](Factor.md). Let $k$ count the positive limits $x_i$ of $\alpha_i/(ad)$. These sum to one since $|\alpha|=a(d+q)+|\beta|$. For $i>k$ use $U_i=1+\alpha_i/a$ and $h_i=\lim 1/U_i$. Put
\[
            H=\binom{d+k-1}{k-1}\prod_{i>k:\ h_i<1} U_i,\qquad
                      s_a=a/H\to s\in[0,\infty).
\]
Thus $H\asymp B$. The limiting pressure $\Psi$ and face pressure are defined in [Shift](Shift.md), using a continuous simplex and the discrete or continuous measures for $h_i<1$. At an interior solution to
\[
                  \nabla\Psi=(x,(1-h_i)_{i>k:\ h_i<1})
\]
write
\[
   A=\int\!\int_{\Delta_k} e^{v\cdot u+w\cdot t}\,du\,d\mu(t),
       \qquad J=v_1+(k-1)\Psi_{\rm face}(v,w).
\]
In particular at $s=0$ such a solution always exists. Choose each negative secondary tilt for the indicated positive mean, using $-1/w$ or $h/(e^{-hw}-1)$. Tilt the simplex to $x$ by minimizing its log Laplace integral minus the required linear form on the sum-zero hyperplane, as in [Parameters](../harmonic-products/Parameters.md). The case $k=1$ has only the normalization. A common additive shift of $v$ then gives total mass one, so $A=1$. At $s>0$ the formula here is conditional on interior existence.

## 2. Proof and consequences

By [Mixed](../mixed-center/Mixed.md), the source calculation uses $n=a,f=d+q,\eta=\beta$ and the target uses $n=b,f=d,\eta=\gamma$. Both have the same $\alpha$. The sign is the same on both sides. Apply [Factor, (2)](Factor.md) and cancel $K_a$. This gives (1) since the two sizes of the deficit labels differ by $qc$. Passing to further convergent subsequences for relative scales in that proof does not change the constants in (1).

At fixed $c$ one can pass to constant $\beta$. The contribution of the deficit factors is a fixed positive constant times $a^{qc}$, including the case $c=0$ with factor one. If $c\to\infty$, the hook formula at fixed length gives
\[
         \log D(\gamma)-\log D(\beta)=-q\log(c!)+O(\log(c+1)).
\]
Indeed the log hook product differs from the sum of the log row factorials by at most $O(\log(c+1))$. Thus
\[
             \log(T/S)=q\log(H/a)+qc\big(1+\log(a A/c)\big)+o(c).
\]
As $a/c\to\infty$, this proves divergence in the growth regime at every finite $s$ with interior solution. At fixed positive $c$ the same conclusion follows from (1). At $c=0$ we require $H/a\to\infty$ for this deduction. In particular $B/a\to\infty$ forces $s=0$ on every further convergent subsequence and proves the comparison stated above.

**Uniform consequence.** At fixed $r,l,q$ there are $K,a_0$ such that for $a\ge a_0$, **all** $0\le c\le b$ with $B\ge Ka$ satisfy $T\ge S$. Otherwise take a sequence of failures with $a,B/a\to\infty$. Pass to $c/a$ convergent. For positive limit use [the constant-block result](../unequal-rows/README.md), and for zero limit use the comparison just proved. There is no numerical estimate on $K$ here.

## 3. Two explicit constants

At $r=2$, $q=1$, $l=0$, $c=2$ and $\alpha=(a(a-1)/2,a(a-1)/2)$, the limiting tilt has $s=1$, $v=(-\log2,-\log2)$ and no secondary main coordinates. The derivatives sum to one and are equal. Thus $A=1/2$, $J=0$, $D((2))=1/2$, and
\[
                                     T/S\sim a^2/8 .
\]
For [binary.py](binary.py), let $U_d=\operatorname{Sym}^d\mathbb C^2$ and $G_n=\operatorname{Sym}^n U_{a-2}$. The source is the binary scalar multiplicity in $\operatorname{Sym}^a U_{a-1}$. The target is the scalar multiplicity in the virtual character
\[
            G_{a-1}\otimes\operatorname{Sym}^2 U_{a-1}
                             -G_a\otimes U_{a-2}+G_{a+1}.
\]
Indeed the one-site degree-two term $G_a\otimes U_a$ cancels against part of $G_a\otimes U_1\otimes U_{a-1}$ from the contraction factor. The two-site term uses the even steps $2(a-1),2(a-1)-4,\ldots$ of the symmetric square. The script computes the required differences of Gaussian polynomial coefficients. [Record](binary.txt).

At $r=3$, $q=c=1$, $l=0$, and $a$ a multiple of three, take $\alpha=(L,L,L)$ with $L=a^2/3$. Here $s=0$, $\epsilon=-1$, $v=0$, $A=1$, $J=2$, so
\[
                                   T/S\sim e^{-2}\binom{a+1}2 .
\]
In [exterior.py](exterior.py) the source is the rectangle multiplicity in $\bigwedge^a\operatorname{Sym}^a$. The target is the same label in
\[
          (\bigwedge^a\operatorname{Sym}^{a-1})\otimes\operatorname{Sym}^a
              -(\bigwedge^{a+1}\operatorname{Sym}^{a-1})\otimes\operatorname{Sym}^1 .
\]
Pieri leaves just one partition $(L,L,L-j)$ before a horizontal strip of size $j$. The packed computation uses descending exterior degree and fields large enough for the total number of subsets. [Record](exterior.txt). The ratios are finite diagnostics, especially at the small sizes available for the three-row calculation.
