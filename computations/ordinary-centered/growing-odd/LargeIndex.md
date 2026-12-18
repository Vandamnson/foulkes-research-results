# Large index and the ordinary multiplicity gap

Throughout, use [Comparison](Comparison.md) with $J/D^2\to\infty$, $D\to\infty$, $D^{3/2}=o(a)$. At $c=1$ assume $p>0$. At $c\ge3$ take $S>0$. Use the half-weight convention of [Fourier](Fourier.md) and write $L_*(w)$ for (2) of Comparison at $z=e^{w/2}$. Set
\[
 K=k/2,\qquad
 \Delta=\begin{cases}
   1-\displaystyle\prod_{j=1}^q\frac{l+j}{l+p+j},&c=1,\\
   1,&c\ge3 .
 \end{cases}
\]
The factor $\Delta$ can tend to zero. At $c=1$ we will use
\[
             1-\Delta\le e^{-pq/D},\qquad
             \Delta\gg\min(1,pq/D)\ge p/D .                         \tag{1}
\]

Let $s\ge0$ solve $(\log L_T)'(s)=K$ and put
\[
          V_s=(\log L_T)''(s),\qquad L=a/(1+as),\quad H=\sqrt D\,L.
\]
Such $s$ exists uniquely. The mean increases from zero to $M_T/2$ with strictly positive variance. The product formula (1) of Fourier gives, for $s>0$,
\[
    \frac{M_T}2-(\log L_T)'(s)
         =\sum_{b}\left(\frac{H_b}{e^{sH_b}-1}
                      -\frac{n_b}{e^{sn_b}-1}\right)\le D/s,
\]
where $n_b$ are the $D$ numerator lengths. Hence $s\le D/J$, $D/L\to0$ and $V_s\asymp H^2$.

We prove the following relative formulas along the indicated sequences.
\[
 \begin{array}{ll}
 sH\to\infty:\quad&
 T-S\ \sim\ \displaystyle
   \Delta\,\frac{e^{-sK}L_T(s)(1-e^{-s})}{\sqrt{2\pi V_s}},\\[2mm]
 sH=O(1):\quad&
 T-S\ \sim\ \displaystyle
   \Delta\,L_T(0)\frac{2K+1}{2\sqrt{2\pi}\,V_0^{3/2}}
                                      e^{-K^2/(2V_0)} .
 \end{array}                                                       \tag{2}
\]
Either formula implies strict comparison. These alternatives suffice by subsequences.

## 1. The main term at common length one

Here the powers other than $\mathbf S_{\rho'}$ in (2) of Comparison have a common numerator in the two characters. For the source the hole factors range from $a-p-l+1$ to $b$, and the symmetric deficit factors from $b+1$ to $b+l$. The target splits this same interval at $a$. Consequently
\[
 \frac{L_S(w)}{L_T(w)}
   =\prod_{j=1}^q\frac{Z_{l+j}(w)}{Z_{p+l+j}(w)}
            \prod_{b_0\in\rho'}\frac{Z_{a+q-1+r_{b_0}}(w)}
                                      {Z_{a-1+r_{b_0}}(w)}.        \tag{3}
\]
Here and below use the central interval $w=s+it$, $|t|\le\delta/L$ of Fourier. Its estimates are valid also if we replace $s$ throughout by zero and use $L=a$.

By (3) of Fourier the right side of (3) above is
\[
                  (1-\Delta)\exp\left(O(pqD/L^2+pq/L)\right)
                        =(1-\Delta)+o(\Delta) .                    \tag{4}
\]
For clarity, the exponent can be complex and is bounded in magnitude by $o(pq/D)$ uniformly. This gives the last equality by (1) when $pq/D$ is bounded, and exponential decay when $pq/D\to\infty$. In particular both real main terms are $O(L_T(s))$. This argument compares the ratio before integration. An estimate replacing each leading character separately by its identity permutation term could lose the small difference.

## 2. A bound for each lower group

For lengths $m=a+O(D)$ and $\omega\subseteq\tau$ with $|\tau|=r\le D$ and $|\omega|=r-j$, the real specializations satisfy
\[
 \frac{X_\omega(m;s)}{X_\tau(m;s)}
      \le \frac{f^\omega}{f^\tau}\frac{r!}{(r-j)!}
                              \left(\frac{C}{Z_a(s)}\right)^j .     \tag{5}
\]
For one removed corner, the product of the ordinary hook lengths changes by the indicated factorial and tableau ratio. Replacing each hook length $h$ by $Z_h(s)$ introduces a bounded factor. Indeed only hooks in one row and one column change by one, at most $2D$ hooks each costing $O(D/L^2)$ in the logarithm by (3) of Fourier, and $Z_1=1$. The numerator removed has size comparable to $Z_a(s)$ by the same estimate for large lengths. Iterate over a corner deletion path. This proves (5) without a loss exponential in the number of untouched boxes.

For $c\ge3$ the source labels embed into the target labels with $d$ fewer boxes. The source lengths are larger by $q$. Apply (5) first at target lengths, using $f^\omega\le f^\tau$, then raise the lengths by $q$, which costs $\exp(O(qD/L))$. As $d\ge4q$ we get
\[
                       L_S(s)\le L_T(s)(C D/a)^d .                 \tag{6}
\]

At loss $v\ge1$ let the sum of the real values of all groups with their prefactor signs removed on either given side be $E_{*,v}(s)$. Apply (5) to the three surviving large Schur factors with losses $v,x,y$ from Section 3 of Comparison. Sum the factors $f^\delta/f^\rho$ with the weights $f^{\rho/\delta}$ from (5) there. The sum is one by cutting a standard tableau at size $p-x$. The identical argument applies to $\eta,\epsilon$. The other $B$ large tensor factors cost at most $(C Z_a(s))^B$ by the large-length estimate, and the defining factors cost at most $C^v$. For each choice of counts the remaining bound relative to $L_*(s)$ is thus
\[
                     C^v h^v p^x u^y Z_a(s)^{-2v},                \tag{7}
\]
using $v+x+y-B=2v$ and $0^0=1$.

For $c\ge3$ use $h,p,u\le D$ and $x+y\le2v$. For $c=1$ every contributing site has deficit degree $j\le1$ since a symmetric power of degree two or more cannot occur in a column. A site of size at least two then has $i\ge1$ and
\[
                       p^i u^j\le(pD)^{i+j-1}.
\]
Indeed for $j=1$ this uses $u\le D$, and for $j=0$ it uses $i\ge2$ and $p\le D$. Each prefactor unit costs at most $(pD)$ to its contribution to $v$. Thus $p^x u^y\le(pD)^v$. Absorbing the number of choices into $C^v$ gives
\[
     E_{*,v}(s)\le L_*(s)\,\xi^v,\qquad
     \xi=\begin{cases}
          C pD^2/a^2,&c=1,\\
          C D^3/a^2,&c\ge3 .
         \end{cases}
     \qquad \xi=o(\Delta).                                         \tag{8}
\]
In the first case (1) makes the relative error $O(D^3/a^2)$, even for the smallest gap. This is where the power in the hypothesis is used.

## 3. Integrated error with the Weyl factor still available

Write $W(w)=\mathcal B_T(e^{w/2})-\mathcal B_S(e^{w/2})$, where the arguments of $\mathcal B_*$ are the binary letters as in (1) of Comparison. For $j=0,1,2$ we claim
\[
        \int_{-\pi}^\pi |t|^j |W(s+it)-\Delta L_T(s+it)|\,dt
                         =o(\Delta L_T(s)H^{-1-j}).                \tag{9}
\]
We also use this claim at zero tilt.

For $c=1$ the leading terms satisfy (9) by (4) on the central interval and by the outside estimate (4) of Fourier for each side separately, using $\Delta\gg1/D$. For $c\ge3$ use (6) on the source. If $D_S\ge D/2$ we can apply (7) of Fourier, and otherwise $(CD/a)^d$ absorbs $H^3$ since $d>D/2$.

For the remaining terms, if $D_*\ge D/2$ and $v\le D/12$, the three surviving large Schur factors have total size $D_*-v-x-y\ge D/4$. Thus (7) of Fourier applies to these exact factors while all other genuine characters are bounded by their real values. The sum is negligible by (8). For $v>D/12$ one can dispense with decay in the integral, since
\[
             H^3\sum_{v>D/12}\xi^v=o(D^{-1}).
\]
Indeed $H\le a\sqrt D$, $\xi\le C(D^{3/2}/a)^2$, and $a/D^{3/2}\to\infty$. When $D_S<D/2$ the entire source sum is negligible by (6) and (8), for the same reason as the leading term. This proves (9).

## 4. Inversion away from the center

Assume $sH\to\infty$. The binary Weyl difference takes weights $K$ and $K+1$ in the half-weight convention. Fourier inversion gives
\[
           T-S=\frac{e^{-sK}}{2\pi}\int_{-\pi}^{\pi}
                    e^{-itK}(1-e^{-s-it})W(s+it)\,dt .
\]
In absolute value the Weyl multiplier is at most $1-e^{-s}+|t|$. The replacement by $\Delta L_T$ therefore costs $o(e^{-sK}\Delta L_T(s)s/H)$ by (9), since $s=o(1)$. On the main term the replacement of the multiplier by $1-e^{-s}$ costs $O(e^{-sK}\Delta L_T(s)/H^2)$ by (7) of Fourier. Now apply (8) of Fourier with $\mu=K$. This gives the first formula in (2).

## 5. Inversion including exact ties

Suppose $sH$ is bounded. Then $as=O(1/\sqrt D)$ by definition of $H$, so $K=O(a\sqrt D)$ by integrating the variance bound between zero and $s$. In this section evaluate everything at zero tilt, writing $H_0=a\sqrt D\asymp\sqrt{V_0}$. If $P(j)$ is the weight coefficient of $W$ at half-weight $j$, symmetry gives the exact identity
\[
 T-S=P(K)-P(K+1)
   =-\frac12\sum_{j=-K}^{K}\big(P(j+1)-2P(j)+P(j-1)\big),          \tag{10}
\]
where the sum proceeds in unit steps. The multiplier for the negative second difference is $2-2\cos t\le t^2$. Thus (9) with $j=2$ bounds the error **per summand** before the factor of one half by $o(\Delta L_T(0)H_0^{-3})$.

Let $\phi(u)=e^{-u^2/2}/\sqrt{2\pi}$. In the main term the negative second difference of $L_T$ at half-weight $j$ is
\[
                 \frac{L_T(0)}{V_0^{3/2}}
                  \left(-\phi''(j/\sqrt{V_0})+o(1)\right).
\]
This follows from (8) of Fourier and $V_0(2-2\cos(u/\sqrt{V_0}))\to u^2$, with uniform absolute error in the parentheses since the extra Fourier phase has modulus one. The average of $-\phi''$ on the $2K+1$ scaled points is $\phi(K/\sqrt{V_0})+o(1)$. Indeed the uniform integral average on $[-x,x]$ is $-\phi'(x)/x=\phi(x)$ for $x=K/\sqrt{V_0}>0$, and the same holds by continuity at zero. The discrete average differs by $O(1/\sqrt{V_0})$ by coupling with equal subintervals, including when the number of points stays bounded. This average is bounded away from zero for bounded $K/\sqrt{V_0}$. Substitution into (10) proves the second formula in (2).
