# The coefficient near the highest weight

Work under [the theorem hypotheses](Theorem.md) with $a/2\le J\le D^2/(\log D)^2$. We adapt [the small index estimate](../growing-odd/SmallIndex.md). Its notation $P_\tau$ denotes the reciprocal hook product, $Q_j=\prod_{i=1}^j(1-t^i)$ and $\mathcal P_*=P_{(1^h)}P_{\rho'}P_{\eta'}$.

Define $A=(1-t)(\mathcal P_T-\mathcal P_S)$ for $c=1$ and $A=(1-t)\mathcal P_T$ otherwise. We have the coefficientwise bound $A\ge t^m F$, using $m$ here only for the shift. For $c=1$, put $l=e$ and take
\[
 m=l+\min(p,q),\qquad
 F=\frac{P_{\rho'}(1-t)(1-t^{|p-q|+1})}
                          {Q_m Q_{l+\max(p,q)+1}} .
\]
This is the last reciprocal step. For $c\ge3$ take $m=0$, $F=A$. In both cases $F(x)\ge (1-x)^2\mathcal P_T(x)$ on $0<x<1$.

After cancellation, $F$ is a product of $D-1$ reciprocal factors with sizes in $[1,D]$, including a one. It contains every size through $\lfloor D/6\rfloor$ with at most one exception. At $c=1$ use the second $Q$ product. At $c\ge3$ use $h_T\ge D/5$ and cancel the one against a deficit hook. Indeed $D=2h_T+q+c-1$, and $q+c-1\le qc\le3q(c-2)\le3h_T$ by $h_S\ge0$.

For any $s$ with $s\gg(\log D)/D$ and $s=o(1)$, put $x=e^{-s}$. The absolute errors from finite numerator factors and from the other terms of (1) of Theorem are bounded in total by
\[
          \big|T-S-[t^J]\,A\big|\le
                   O\left(x^{-J}\mathcal P_T(x)e^{-sa/4}\right).   \tag{1}
\]
Indeed [Section 2 of the earlier estimate](../growing-odd/SmallIndex.md) uses factors $D^{O(v)}e^{-s v(a-O(D))}$ at loss $v$, and an additional $D^{2d}e^{-sda/3}$ on the source when $c\ge3$. These sum as required since $sa/\log D\to\infty$ by $a/D\to\infty$. The larger power hypothesis from that note was used to pay for a loss in the lower bound. We give a more precise lower bound here.

Set $N=J-m$. First remove a part of size one and choose the tilt $s_1$ in Section 1 of that note, with mean $N-3\sqrt D/s_1$ for the remaining factors. We have $s_1\le (D+3\sqrt D)/N=o(1)$. For either this tilt or the mean-matching tilt below we have $s\gg(\log D)/D$. Indeed $N$ dominates the sum of $r/(e^{sr}-1)$ over $r\le\min(D/6,1/s)$ with at most two exceptions. Each such term is at least $1/((e-1)s)$, using the exponential base here. Since $N\le D^2/(\log D)^2$, we first get $1/s<D/6$ eventually and then $N\gg1/s^2$.

If $s_1\ge D^{-1/2}$ then $s_1a/\sqrt D\to\infty$ and the elementary lower bound (5) there suffices against (1).

Otherwise choose the tilt $s$ giving mean $N$ for **all** factors of $F$. It is less than $s_1$ since the restored part adds at most $1/s_1$ to the former mean. We claim that, for independent geometric multiplicities with probabilities $(1-x^r)x^{rj}$, the total size $Z$ has
\[
       \Pr(Z=N)\sim(2\pi V)^{-1/2},\qquad V=\operatorname{Var}Z.     \tag{2}
\]

## A local estimate for the part sizes

Let $B=\lfloor\min(D/6,1/s)\rfloor$. Thus $B\gg\sqrt D$ and $B\asymp1/s$. Put $V_r=r^2 e^{-sr}/(1-e^{-sr})^2$. Then
\[
                  c B/s^2\le V=\sum V_r\le D/s^2,
\]
using the available sizes through $B$. Denote the characteristic function of $Z$ by $\psi(t)$. From the series for the logarithm of each factor, the third derivative of its logarithm in absolute value on the real line is at most
\[
    r^3\sum_{j\ge1}j^2 e^{-srj}
              =V_r r\frac{1+e^{-sr}}{1-e^{-sr}} .
\]
The sum over $sr\le 12\log D$ is $O(V\log D/s)$. The rest is $O(D^4D^{-12})$ since every size is at most $D$. Thus on $|t|\le\delta s/\log D$ for a small constant $\delta$, Taylor expansion gives $|\psi(t)|\le e^{-Vt^2/4}$ and
\[
                  e^{-itN}\psi(t)\to e^{-u^2/2}
                       \quad\text{at }t=u/\sqrt V.
\]
The scaled interval tends to the whole line since $s\sqrt V/\log D\to\infty$.

On the remaining interval through $\pi$ the factors with $r\le B$ give
\[
 |\psi(t)|\le
     \exp\left(-c\sum_{r=1}^B\sin^2(rt/2)+O(1)\right)
     \le \exp\left(-c'\min(B^3t^2,B)+O(1)\right).
\]
Indeed their squared moduli are $(1+4e^{-sr}\sin^2(rt/2)/(1-e^{-sr})^2)^{-1}$ and at most one size is missing. For $|t|\le 10/B$ sum the squares over $r\le B/10$ using $\sin u\gg u$ on $[0,1/2]$. For larger $|t|\le\pi$ sum the cosine progression with modulus at most $\pi/|t|$. The remaining integral is exponentially small in $B/\log^2 D$ and hence $o(1/\sqrt V)$. Fourier inversion proves (2).

Since $V\le D/s^2=O(D^3)$, (2) implies
\[
       [t^J]\, A\ge x^{-N}F(x)\Pr(Z=N)
            \gg x^{-J}\mathcal P_T(x)e^{-sm}(1-x)^2D^{-3/2}.
\]
This dominates (1) by $m\le D$, $a/D\to\infty$ and $sa/\log D\to\infty$. Hence $T-S\sim [t^J]\,A>0$ throughout the required range.
