# Ordinary Foulkes after deleting any fixed number of leading rows

Local research draft, 14 December 2026. The proof is for review. It concerns the ordinary characteristic-zero comparison. It gives no claim about a prescribed map.

Fix an integer $t\ge0$. For $1\le a<b$ write $\lambda\vdash ab$, with $\ell(\lambda)\le a$, and pad with zeros to $b$ parts. Delete its first $t$ parts, giving $\tau$ of rank $r=b-t$. For $r\ge2$ put
\[
 \xi=|\tau|/r,\qquad
 x=\frac{\sum_i(\tau_i-\xi)^2+\sum_{i<j}(\tau_i-\tau_j)}{r^2-1},
 \qquad F=\max(1,\max_i|\tau_i-\xi|/r),\qquad w_t=x/F^2.
\]
Write $S=[s_\lambda]h_a[h_b]$, $T=[s_\lambda]h_b[h_a]$, $H=\log b$.

**Theorem.** For every fixed $t$ there is a finite constant $P_t$ such that, for all sufficiently large $b$,
\[
                  w_t\ge H^{P_t}\quad\Longrightarrow\quad
                    T>0,\qquad T\ge b^{b-a} S .                    \tag{1}
\]
In particular, if $w_t\ge b^\epsilon$ for some fixed $\epsilon>0$ and fixed $t$, (1) holds eventually. No assumption on the relative sizes, separations or ties of the deleted parts is required. Neither an effective onset nor a bound uniform in $t$ is claimed.

**Necessary condition for failure.** On any sequence with $b\to\infty$ and $S>T$, for every fixed $t$ we must have $w_t<(\log b)^{P_t}$ eventually. In particular this must hold simultaneously for every member of any fixed finite list of truncations. This does not exclude all growing families of partitions.

## 1. Finding an appropriate separation

The case $t=0$ follows from [Comparison](Comparison.md), for instance with $P_0=3$. For $t=1$ use [Tail](Tail.md). Fix $t\ge2$ and assume (1) at $t-1$. Let $B\ge\max(1,P_{t-1})$, $Q=H^B$ and choose $P_t>B(A_t+3)$ where $A_t$ is given by [Several-traces](Several-traces.md). We may take $P_t$ increasing. Thus $x\ge w_t\ge Q^{A_t+3}$ for large $b$. Set $\sigma=\sqrt x$ and denote the first $t$ parts by $\alpha_1,\ldots,\alpha_t$.

If $\alpha_t-\xi< 8 b\sigma/Q$, reinsert $\alpha_t$ at the top of $\tau$. The new variance numerator is at least the old one because adding a point increases the centered sum of squares and the linear pair sum. The new width is at most $C(F+\sigma/Q)$ by the spread bound. Consequently
\[
                   w_{t-1}\ge c\min(w_t,Q^2)\ge H^{P_{t-1}}
\]
for large $b$. Induction gives the conclusion, even if the preceding rows are much larger.

Otherwise the smallest normalized leader $m_t=(\alpha_t-\xi)/(b\sigma)$ is at least $8/Q$. By Several-traces with $n=b$,
\[
                        T=(1+o(1))K_b^*/b!>0 ,                    \tag{2}
\]
where $K_j^*$ is the maximum weight multiplicity of the full label in rank $j$. It remains to prove the comparison with $S$.

## 2. When the gain in dimension suffices

Write $q=b-a$, $l=a-t$, $m=|\tau|$. We have $\xi\le a$, $\tau_1\le C r F$ and
\[
                   x\le C Fm/r,\qquad w_t\le C m/(rF)\le C a.       \tag{3}
\]
These follow by bounding the quadratic sum by $\tau_1m$ and the linear sum by $rm$. Thus $l\ge2$ eventually and $\tau$ fits at rank $l$. Let $D_j$ denote the dimension of the tail $\tau$ in rank $j$. Weyl dimension gives
\[
       \log(D_r/D_l)=
          \sum_{j=l+1}^r\sum_{i=1}^l\log(1+\tau_i/(j-i))
                         \ge c q m/(rF)\ge c' q w_t .              \tag{4}
\]
Use $\log(1+u)\ge u/(1+u)$ in the sum. Also
\[
                 S\le e^{C_t bH}D_l,\qquad T\ge e^{-C_t bH}D_r.
\]
The first bound follows from full Weyl dimension by restoring the $t$ parts. For the second use (2), maximality of the balanced weight, the bound $(1+b^2)^b$ on the number of weights and the fact that full dimension dominates $D_r$.

If $q\ge b/3$, then (4) gives logarithmic gain at least $c b w_t$, which proves (1). Otherwise $l\asymp r$. The variance parameter $x_l$ of $\tau$ at rank $l$ satisfies
\[
             (r^2-1)x-(l^2-1)x_l=q m(1+m/(lr)).
\]
If this difference exceeds $(r^2-1)x/2$, then $q m\ge c r^2 x$ since $m/(lr)\le C$. The gain in (4) is again at least $c b w_t$ and suffices.

## 3. Paying for each additional coordinate

In the remaining case $a>2b/3$, $x/2\le x_l\le (r^2-1)x/(l^2-1)$ and $B_l(\tau)\le C F$. The source rank $a$ has degree $b$. Its smallest leader, normalized at that rank, satisfies
\[
 \frac{\alpha_t-m/l}{a\sqrt{x_l}}
       =\frac{\alpha_t-\xi-q\xi/l}{a\sqrt{x_l}}\ \ge\ 2/Q .
\]
Indeed $q\xi/l=O(b)$, $\alpha_t-\xi\ge8b\sigma/Q$, $\sigma/Q\to\infty$ and $a\sqrt{x_l}\le(1+o(1))b\sigma$. The powers in Section 1 give all the other margins in (1) of Several-traces, so $S=(1+o(1))K_a^*/a!$.

For $a\le j<b$ we have $v_j(\lambda)\ge c x$, by the monotonicity of the variance numerator from the rank-$l$ tail to the full rank-$j$ partition. Moreover after removing $\lceil H\rceil$ parts the remaining mass is at least
\[
         m-\lceil H\rceil\tau_1
                    \ \ge\ m/2\ \ge\ c b F w_t \ \ge\ b H^5
\]
by (3). Thus [Minors, (2)](Minors.md) applies at every intermediate rank, including when the full variance is comparable to the squared degree. Take exponent ten there. Combining these gains with (2) proves
\[
              T/S\ge(1-o(1)) b^{10q}a!/b!\ \ge\ b^q
\]
for sufficiently large $b$. This also treats $q=1$.

## 4. Scope

To see why multiple deletions matter, fix $t\ge2$, take $b=a+1$ and $r=b-t$. For $a$ large take the last $r$ parts to be $\lfloor r/2\rfloor$ copies of $a$ followed by zeros. Distribute the remaining $ab-a\lfloor r/2\rfloor$ boxes as evenly as possible among the first $t$ parts in decreasing order. Each leading part is asymptotic to $a^2/(2t)$. Here $w_t\asymp b$, while $w_i=O_t(1)$ for every $0\le i<t$, since at least one macroscopic part remains. The new condition applies at every such fixed depth. It also applies to unequal leading parts above the same tail.

The argument does not bound the number of parts that would need to be removed for a completely arbitrary partition. For example a succession of geometrically decreasing large parts can leave bounded $w_i$ at every fixed depth. Tails near constant parts with only very few exceptions can do the same for a different reason. Other results may cover specific labels of these kinds. No implication for the full conjecture is drawn from the necessary condition alone.

