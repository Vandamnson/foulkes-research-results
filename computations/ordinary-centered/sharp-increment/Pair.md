# A horizontal pair in growing transverse degree

Use [the stable positive-site argument](../logarithmic-barrier/Stable.md). Put
$$
 \sigma=\pi/\sqrt6,\qquad h=\sqrt K/\sigma,\quad
 p=|\nu|,\quad q=\nu_1\ge2,\quad E=a-1-q.
$$
All logarithms are natural. Fix $B_0>0$. We work uniformly as $K\to\infty$ and $2\le p\le B_0 h$.

**Proposition.** There is a constant $C_0=C_0(B_0)$ such that
$$
 E\ge h(3\log h-\log p+C_0)
       \quad\Longrightarrow\quad T_{a+1}-T_a\ge I_{a-1}(K,\nu).
                                                                    \tag{1}
$$
In particular, for every fixed $C$ the conclusion holds at $E\ge h(3\log h-C)$ if $p\to\infty$. We assume $\ell(\nu)\le a-2$ as usual. For the proof we may suppose $E\ge 2h\log h$ by choosing $C_0\ge\log B_0$. The algebraic constructions in Sections 1 and 4 of the stable argument still apply, since $a/h\to\infty$ and $p=O(h)$.

The improvement comes from removing the entries in the first two cells of the **first** row before standardizing again. The remaining skew tableaux count all possible Pieri contributions from a marked transverse pair at once.

## 1. An elementary estimate with the limiting exponential rate

Put
$$
 \rho=1-h^{-1/4},\qquad x=\exp(-\rho/h),\quad
 Q=\prod_{j\ge2}(1-z^j)^{-1},\qquad q_0(t)=[z^t]Q .
$$
For all sufficiently large $K$ we have
$$
 q_0(s)\le \exp(3)x^{t-s}q_0(t)
             \quad(0\le s\le t\le K+p,\quad t-s\ge2).             \tag{2}
$$
To see this set $H(v)=\max(1,\exp(\rho v/h-2))$. First assume $s\ge2$. We show $q_0(s+u)\ge H(u)q_0(s)$ by induction for integral $u\ge0$ with $s+u\le K+p$. For $0\le u\le2h/\rho$ use monotonicity by increasing a largest part. For larger $u$ use the recurrence
$$
   t q_0(t)=\sum_{j=1}^t a_j q_0(t-j),\qquad
                         a_j=\sum_{d\mid j,\ d\ge2}d .
$$
It suffices to prove $\sum_{j=1}^u a_j H(u-j)\ge (K+p)H(u)$.

Take $m_0=\lfloor\sqrt h\rfloor$. For $1\le m\le m_0$,
$$
 \sum_{d=2}^{\lfloor u/m\rfloor}d H(u-md)
        \ge m^{-2}\int_0^{u-2m_0}v H(u-2m_0-v)\,dv .
$$
Indeed use the interval $m(d-2)\le v\le m(d-1)$ for each $d$. Then $v\le md$, $md\le v+2m_0$, and the intervals cover the indicated range.

Write $b=\rho(u-2m_0)/h$. The integral is $(h/\rho)^2$ times
$$
 \begin{cases}
 b^2/2,& b\le2,\\
 e^{b-2}+b-1,& b\ge2 .
 \end{cases}
$$
Both are at least $e^{b-2}$ since $b\ge2-o(1)$. Summing over $m$ therefore gives a lower bound
$$
   (h/\rho)^2\bigl(\sigma^2-O(h^{-1/2})\bigr)
                         e^{-2\rho m_0/h}H(u)
 \ge (K+p)H(u).
$$
The last inequality uses $K=\sigma^2h^2$, $p\le B_0h$ and $1-\rho=h^{-1/4}$. Finally $q_0(1)=0$ and $q_0(0)=q_0(2)$ give (2) for the remaining values of $s$.

## 2. Using every horizontal pair

Recall the raw mixed series $M$ and the stable surplus $QS$ from [Stable](../logarithmic-barrier/Stable.md). We claim that for integral $b\ge3p+2$,
$$
 [s_\nu z^{K-b}]QM
      \ \le\ O_{B_0}(h^2/p)\ x^{b-3p}\,[s_\nu z^K]QS .             \tag{3}
$$
For inputs with a nonlinear generator, use exactly the argument of Stable, Section 3, applying (2) in place of that section's growth estimate. Its cost is $O(h)x^{b-2p}$, which fits (3) since $p\le B_0 h$.

For inputs with only linear generators, write $P_r(z)=\prod_{j=1}^r(1-z^j)^{-1}$ with $P_0=1$. Their contribution to $[s_\nu]M$ is
$$
        z^{-p}s_\nu(1,z,z^2,\ldots)
        =z^{-p}P_p(z)\sum_{T\in\mathrm{SYT}(\nu)}
                                         z^{\operatorname{maj}(T)}. \tag{4}
$$

In $[s_\nu]S$ keep exactly one nonlinear factor of type $S^2Z$ at scalar index $-1$, and linear factors only at positive indices. These give
$$
 z^{p-3}s_{\nu/(2)}(1,z,z^2,\ldots)
       =z^{p-3}P_{p-2}(z)
           \sum_{T'\in\mathrm{SYT}(\nu/(2))}
                                      z^{\operatorname{maj}(T')}. \tag{5}
$$
Indeed Pieri takes all $\eta$ with $\nu/\eta$ a horizontal strip of size two, each once. The sum of these Schur functions is the skew Schur function $s_{\nu/(2)}$.

For either straight or skew shape, weight the entries $v$ of semistandard tableaux with alphabet $0,\dots,m$ by $z^{m-v}$. Symmetry makes this the same polynomial as weighting by $z^v$. Upon standardizing, with ties from lower rows to higher and left to right within each row, the complemented entries form a nonincreasing word with strict drops at descents. A descent is an index $i$ for which $i+1$ is in a strictly lower row. These conditions are sufficient as well, since between entries one above the other there must be a descent. Removing the forced drops costs the sum of the descents, denoted by $\operatorname{maj}$. As $m$ tends to infinity the residual count is $P_r$ for $r$ boxes, proving the identities, including the empty skew shape.

Given $T$ delete the entries $1,j$ in boxes $(1,1),(1,2)$ and renumber the remaining labels in order. This gives $T'$ in (5). The original filling is recovered from $T'$ and $j\in\{2,\ldots,p\}$. Every consecutive pair of the remaining labels already consecutive before deletion has the same descent status and a weakly smaller index. The only possible new adjacency connects old $j-1$ to old $j+1$. Consequently
$$
       \operatorname{maj}(T')\le\operatorname{maj}(T)+p .
$$

Now expand $P_p=P_{p-2}/((1-z^{p-1})(1-z^p))$. Fix the part of $P_{p-2}$ of weight $i$ and take multiplicities $v,w$ of the two remaining sizes. For the contribution from (4) the index in $Q$ is $K-b+p-\operatorname{maj}(T)-i-(p-1)v-pw$. For (5) it is $K+3-p-\operatorname{maj}(T')-i$, at most $K+p$. The latter index exceeds the former by at least $b-3p+(p-1)v+pw$. Applying (2) and summing over $j,v,w$ gives a ratio at most
$$
     e^3 x^{b-3p}\frac{p-1}{(1-x^{p-1})(1-x^p)}
                         =O_{B_0}(h^2/p)x^{b-3p} .
$$
Here $(1-e^{-t})^{-1}\le1+1/t$ for $t>0$. This proves (3).

## 3. Restoring the finite bounds

In Stable, Section 4, both losses use shifts $b\ge b_0=a-1-p$. Here $b_0\ge 3p+2$ and $hx^{b_0}=o(1)$ because $E\ge2h\log h$ and $p\le B_0h$. Applying (3) in place of the earlier bound, both the sum over nonempty subsets of rectangle factors and the sum over excess mixed degree give total loss at most
$$
       O_{B_0}\left(\frac{h^3}{p}x^{b_0-3p}\right)
                         [s_\nu z^K]QS .
$$
Since $b_0-3p=E+q-4p\ge E-4B_0h$, the ratio is
$$
 O_{B_0}\left(\frac{h^3}{p}e^{-\rho E/h}\right)
           \le O_{B_0}(1)e^{-\rho C_0}
                        \exp\big((1-\rho)(3\log h-\log p)\big).
$$
The last factor tends to one. Thus the limiting rate in (1) costs no extra power of $h$ or logarithm. Taking $C_0$ sufficiently large gives (1). $\square$

For a fixed $\nu$ the same deletion of $1,j$ gives
$$
       f^\nu\le(p-1)f^{\nu/(2)},\qquad
       \frac{A_\nu}{C_\nu}
           =p(p-1)\frac{f^{\nu/(2)}}{f^\nu}\ge p,
$$
in [the fixed-tail notation](../logarithmic-barrier/Proof.md). Thus among all fixed shapes with $q\ge2$, $\nu=(2)$ has the unique largest transition constant, $-\log 2$.

## 4. Alternative with an exact exponential rate

If the [circle estimate for fixed lower rows](../logarithmic-barrier/Proof.md#5-passing-to-the-coefficient) is used, one may replace $\rho$ in (2) by exactly one, at the price of a fixed constant in place of $e^3$. Indeed
$$
 q_0(n)\asymp (n+1)^{-3/2}\exp(2\sigma\sqrt n)\qquad(n\ne1).
$$
To verify this, put $h_n=\sqrt n/\sigma$, $R_n=\exp(-1/h_n)$. The normalized multiplier $h_n(1-z)$ in that circle estimate tends to one locally and is bounded by $1+h_n|\theta|$ on the circle. Thus
$q_0(n)\asymp h_n^{-5/2}R_n^{-n}P(R_n)$.
The mean estimate of [Section 6](../logarithmic-barrier/Proof.md#6-locating-the-change-to-within-bounded-error) gives
$$
 \frac{d}{dt}\log P(e^{-1/t})=\sigma^2-\frac1{2t}+O(t^{-2})
$$
for real $t\to\infty$ by the same trapezoid estimate. Integrating yields the claimed two-sided bound.

For $2\le t\le K+p$ and $0\le s\le t$, the identity
$$
 2\sigma(\sqrt t-\sqrt s)-\frac{t-s}h
   =\frac{\sigma(\sqrt t-\sqrt s)^2}{\sqrt t}
                +\left(\frac{\sigma}{\sqrt t}-\frac1h\right)(t-s)
$$
has second term bounded below by $-O_{B_0}(1)$ because $p\le B_0h$. The polynomial factor $((t+1)/(s+1))^{3/2}$ is bounded if $s\ge t/4$, and otherwise absorbed by the exponential of the first term. Thus $q_0(s)\le O_{B_0}(1)e^{-(t-s)/h}q_0(t)$ in the range of (2), as claimed.
