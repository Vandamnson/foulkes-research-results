# Positivity of the first correction

Local research draft, 15 December 2026. Use [the finite edge notation](../finite-edge/Comparison.md) with $p>0$, $q=b-a\ge1$. There is no asymptotic assumption. Put
\[
          J_{\max}=\min\{a-p-1,\ 2(R-W)+l+1\}.
\]

**Proposition.** If $R\ge W$ and $J\le J_{\max}$, then
\[
                       T\ge S,\qquad T>S\ \Longleftrightarrow\
                                                     J\ge l+1.
\]
If $R\ge 2W-2$, in addition to $R\ge W$, the entire interval through $a-p-1$ is included. Compared with [the earlier formula](../finite-edge/Gap.md) this adds $\min(W-1,R-W+1)$ degrees. The earlier formula can be incorrect there, but its value remains a lower bound on the gap.

## 1. Notation for the two denominator factors

For $m\ge0$ and $d\ge0$ put
\[
         G_{m,d}=\frac{1}{Q_{m+d}Q_{d+q}}-
                                  \frac{1}{Q_{m+d+q}Q_d},\qquad
             Q_j=\prod_{i=1}^j(1-t^i).
\]
For $d=-1$ use $G_{m,-1}=1/(Q_{m-1}Q_{q-1})$ when $m\ge1$, and $G_{0,-1}=0$. This represents a target with no source contribution. As in [the first coefficient calculation](../finite-edge/Comparison.md), $(1-t)G_{m,d}$ has nonnegative coefficients at $d\ge0$. In that case $G_{m,d}$ starts no earlier than degree $d+1$. We use $P_\tau=\prod_{x\in\tau}(1-t^{\operatorname{hook}_\tau(x)})^{-1}$, so the principal specialization in the infinite alphabet $1,t,t^2,\ldots$ of $s_\tau$ is $t^{n(\tau)}P_\tau$.

## 2. Exact terms through $J_{\max}$

In [the paired expansion](../finite-edge/Gap.md) let $v$ count the loss from the maximum number of colored sites. Every term with $v\ge2$ starts in the difference at or above
\[
          v(R-W)+\binom v2+l+1 \ \ge\ 2(R-W)+l+2.
\]
The numerator factors belonging to a positive group do not occur before $a-p$, and the two complementary exterior numerators agree through degree $a-p-1$. Their common nonconstant part begins at $R+v+1$. Its effect on the difference begins at least at $R+v+1+v(R-W)+\binom v2+l+1$, above $a-p-1=R+l-1$. These bounds apply also to a target term with absent source, since its absolute displacement is then already at least $v(R-W)+\binom v2+l+1$. Thus the $v=0$ term of the gap is exactly the previous expression through the stated range,
\[
                                (1-t) P_{\rho'}G_{p,l}.
\]

For each removable corner of $\rho$ in column $i$ let $\delta_i$ be the partition left by removing it. Each such column occurs just once. Write $\epsilon$ for partitions obtained by removing a horizontal strip of two boxes from $\rho$. Through the same range the additional contribution from $v=1$, including the binary Weyl factor, is
\[
\begin{split}
 C(t)={}&-t^R(1-t^2)P_{\rho'}G_{p,l-1}\\
    &+\sum_i t^{R-i}P_{\delta_i'}
                     \left(tG_{p,l-1}-(1-t^2)G_{p-1,l}\right)\\
    &+\sum_{\epsilon}t^{R-n(\rho')+n(\epsilon')}
                                    P_{\epsilon'}G_{p-1,l}.         \tag{1}
\end{split}
\]
To verify (1), the four ways to lose one site are as follows.

| Choice | Cross or site character besides the single positive sites | Number of sites using positive colors | Deficit units outside pure sites |
|---|---|---:|---:|
| Deficit crossing | $-U_1$ | $p$ | 1 |
| Positive crossing | $-U_1$ | $p-1$ | 0 |
| One site of type $(1,1)$ | $U_f$ | $p$ | 1 |
| One site of type $(2,0)$ | $U_{f-2}$ | $p-1$ | 0 |

The first line leaves the small partition unchanged. The next two remove a corner and the last removes a horizontal pair, by Pieri. The complementary count and pure deficit denominators give $G$ at exactly the last two entries of the table, using $d=l$ minus the last entry. Relative to the largest binary weight the respective displacements are $R$, $R-i$, $R-i+1$, $R-n(\rho')+n(\epsilon')$ by [the displacement calculation](../finite-edge/Gap.md). The crossing has normalized character $-(1+t)$ at its highest possible weight, while a single additional large binary factor has normalized series $1/(1-t)$ up to its numerator. Multiplying by $1-t$ gives (1). All binary degrees in the table that occur are nonnegative under the stated hypotheses.

The first line of (1) starts at degree at least $R+l$, so it never affects the range. The terms $i=1$ on the second line have the same lower bound. These statements include $l=0$, when $G_{p,-1}$ can have a constant term.

## 3. Pairing the remaining negative terms

For each corner $i\ge2$, after removing that corner the partition $\delta_i$ has a row of length $i-1$. Remove the last corner in this column to obtain $\epsilon_i$. The two removed boxes are in distinct columns, so this is one of the horizontal pairs in (1). The resulting $\epsilon_i$ are distinct because their removed column multisets are $\{i,i-1\}$. By the one-box Pieri rule on the transposes,
\[
                    P_{\epsilon_i'}/(1-t)\ \ge_{\rm coeff}\
                                         t^{i-2}P_{\delta_i'}.
\]
Indeed $n(\delta_i')-n(\epsilon_i')=i-2$. Since $(1-t)G_{p-1,l}$ is coefficientwise nonnegative, the term from $\epsilon_i$ is bounded below by
\[
    t^{R-(2i-3)}\,t^{i-2}(1-t) P_{\delta_i'}G_{p-1,l}
                = t^{R-i+1}(1-t)P_{\delta_i'}G_{p-1,l}.
\]
Here $n(\rho')-n(\epsilon_i')=2i-3$. Combining this with the $i$ term of (1) leaves the lower bound
\[
          t^{R-i}P_{\delta_i'}
                       \left(tG_{p,l-1}-(1-t)G_{p-1,l}\right).      \tag{2}
\]
All horizontal pairs not used have nonnegative series.

## 4. The remaining reciprocal inequality

For every $p,q\ge1$ and $l\ge0$ the bracket in (2) has nonnegative coefficients. We give the check including $l=0$. The telescoping rule of [the earlier proof](../finite-edge/Comparison.md) gives
\[
 tG_{p,l-1}=
 \sum_{j=0}^{\min(p,q)-1}
      \frac{t^{l+1+j}(1-t^{p+q-1-2j})}{Q_{l+j}Q_{l+p+q-1-j}} .
\]
At $l=0$ this follows by the same steps, starting at the formal pair $(-1,p+q-1)$ with zero reciprocal product. The first step is exactly $1/Q_{p+q-2}$. The telescoping for $G_{p-1,l}$ has indices $0\le j<\min(p-1,q)$. On such an index put $r=l+1+j$, $s=l+p+q-1-j$, $L=p+q-2-2j$. We have $r,L\ge1$ and $s\ge L+1$. Over the common denominator $Q_rQ_s$, after extracting $t^{l+1+j}$ the paired numerator is
\[
 \begin{split}
   (1-t^r)(1-t^{L+1})-(1-t)(1-t^L)
      &=(t-t^r)(1-t^{L+1})+(1-t)^2t^L .
 \end{split}
\]
The first term vanishes at $r=1$. Otherwise cancel its two factors using indices $r-1$ and $L+1$ in the respective denominator products. For the second term cancel one factor $1-t$ in each denominator. The possible unpaired term of $tG_{p,l-1}$ is nonnegative as well by cancellation in the second denominator. This proves the bracket inequality.

It follows that $[t^J]C(t)\ge0$ throughout the required interval. The $v=0$ term is strictly positive there for $J\ge l+1$ and zero below it. No term can contribute below $l+1$ by the paired displacement bound. This proves the proposition.

