# The full-height case by inserting a site

Use [Pairing](Pairing.md), now with $l=0$, $R=a-p\ge W=\max(w,2w-3)$ and $J\le R-1$. We remove the additional hypothesis $R\ge w+W-2$. The conclusion remains
\[
          T-S\ \ge\ [t^J]\,(1-t)P_{\rho'}(t)G_{p,0}(t)
                     \ \ge 0 .
\]
It is strictly positive exactly for $J\ge1$. All estimates below are finite. The key distinction in this case is that the bracket (3) of Pairing can have negative coefficients when $l=0$.

## 1. Grouping the one-unit terms

Sections 1–2 of Pairing apply as written. In a contribution with exactly one marked unit, a further site of type $(i,0)$ with $i\ge3$ cannot occur in range. Its cost in (2) of Pairing is increasing for $i\ge3$ and, together with the marked cost, is at least
\[
                       3R-4w+6\ge R .
\]
This exceeds the budget $R-2$. Thus we have only $k$ ordinary pairs of type $(2,0)$, $m$ positive singletons of type $(1,0)$ and the single marked unit. Here
\[
                 m+2k+1=p,\qquad v=k+1,\qquad r=m+k.
\]
The marked unit represents either one positive crossing or one site of type $(1,1)$. We will pay for the possible negative part using only unmarked terms with $k+1$ ordinary pairs and $m-1$ positive singletons. Such payment is only needed when $m\ge1$. These choices still have the same loss $v$ and $r$ sites using a positive letter.

Let $P$ be the small positive alphabet, let $Z=1+t+t^2+\cdots$ (one vector of each nonnegative degree), and abbreviate
\[
       B_k=\bigwedge^k(\operatorname{Sym}^2 P\otimes Z),\qquad
       A_m=\bigwedge^m(P\otimes Z),\qquad
       F_r=(1-t)G_{r,0}.
\]
These graded characters use the infinite principal specialization. The numerator cutoffs of [Gap](../finite-edge/Gap.md) justify this specialization for the coefficients being compared. More explicitly, every new numerator of a site group begins at normalized degree at least $a-p$, and the total displacement in each actual term is nonnegative. Thus the infinite characters give exact contributions through the desired degree. Exterior Cauchy gives
\[
                    A_m=\sum_{\delta\vdash m}s_\delta(P)
                                      t^{n(\delta')}P_{\delta'}(t).
\]
We use $\bigwedge^0=1$. Put $N_0=n(\rho')$ and $L_0=vR+\binom v2-N_0$.

After taking the binary Weyl difference, the combined marked terms at this $k$ are the $s_\rho$ coefficient in
\[
          t^{L_0-1} B_k A_m h_1(P)
                         \left(tG_{r+1,-1}-(1-t^2)G_{r,0}\right).    \tag{1}
\]
Indeed the crossing has displacement smaller by one and normalized factor $-(1+t)$ before the binary difference, whereas the mixed site contributes $1/(1-t)$. The reciprocal inequality in [Correction, Section 4](../edge-correction/Correction.md) gives
\[
                 tG_{r+1,-1}-(1-t^2)G_{r,0}\ \ge_{\rm coeff}\
                                       -t F_r .
\]
Hence the loss at degree $J$ is bounded by the corresponding coefficient of
\[
                           t^{L_0}B_k A_m h_1(P) F_r .             \tag{2}
\]
All multipliers in this estimate have nonnegative Schur coefficients and $F_r$ itself is nonnegative. The possible compensating unmarked contribution is
\[
                            t^{L_0}B_{k+1} A_{m-1} F_r .           \tag{3}
\]

## 2. Identifying disjoint terms of the compensation

In $B_{k+1}$ retain the summand with exactly one pair at degree zero in $Z$ and the remaining $k$ pairs at strictly positive degrees. By exterior decomposition on the two subspaces this gives the Schur-positive bound
\[
                     B_{k+1}\ \ge\ t^k B_k h_2(P).                 \tag{4}
\]
The shift by $k$ raises the index of every old pair by one. In particular the added degree-zero pair is uniquely identifiable.

Fix a summand $t^z s_\kappa(P)$ in $B_k$, counted with its multiplicity. Decompose the other factors of (2) and (4) first at a common label $\tau$ of size $m+1$ such that $c^\rho_{\kappa,\tau}>0$. These common Littlewood–Richardson factors count with the same multiplicity. In (2) Pieri removes one corner of $\tau$ in column $i$, leaving $\delta$. In $A_{m-1}h_2(P)$ one can remove a horizontal pair instead.

The contribution from this corner of (2) at degree $J$ is
\[
              [t^L]\,P_{\delta'} F_r,\qquad
                         L=J-L_0-z-n(\delta').
\]
We claim
\[
                          L\le i-2-\binom{k+1}2 .                  \tag{5}
\]
Indeed $N_0-n(\tau')\le k(2w-3)$ if $k>0$. To see this, the constituent from $B_k$ occurs in a tensor product of $k$ copies of $\operatorname{Sym}^2P$ after forgetting the degrees of $Z$. Thus $\rho$ is obtained from $\tau$ by $k$ horizontal pairs. Each pair adds at most $(w-1)+(w-2)$ to the sum of the zero-based column indices. For $k=0$ the two partitions agree. Since $n(\tau')-n(\delta')=i-1$, $J\le R-1$, $v=k+1$, $z\ge0$ and $R\ge2w-3$, substitution proves (5).

If $L<0$ the term in (2) is zero. Otherwise $i\ge2$, so $m\ge1$ and $\delta$ has a row of length $i-1$. Remove its corner in column $i-1$ to get $\epsilon$. This consumes a horizontal pair from $\tau$ in columns $i,i-1$. Different eligible corners of the same $\tau$ give different $\epsilon$. Thus (4) assigns a disjoint contribution in (3) to each of these choices. Its available coefficient is
\[
                  [t^{L+s}]\, P_{\epsilon'} F_r,\qquad
                               s=i-2-k\ \ge L ,                   \tag{6}
\]
using $n(\delta')-n(\epsilon')=i-2$ and $\binom{k+1}2\ge k$. This allocation respects multiplicity in $B_k$ and the common Littlewood–Richardson coefficients. Different $k$ use disjoint numbers of ordinary pairs. No term used in Section 2 of Pairing has been spent here, since that cancellation uses two marked units.

## 3. Comparing the shifted coefficients

There is a normalized tableau inequality
\[
                         P_{\delta'}\le_{\rm coeff}
                                      P_{\epsilon'}/(1-t).         \tag{7}
\]
Indeed in the infinite principal specialization with entries starting at zero, weight each entry by its value minus its zero-based row number. The sum of these weights is the exponent after removing $t^{n(\delta')}$. Delete the specified corner from a semistandard tableau and record its nonnegative normalized value. The remaining tableau and that integer recover the original. The specialization formula follows also by taking the limit in [Edge](../binary-holes/Edge.md). Notice that (7) uses **normalized** entries, without a shift by the row number.

We show that whenever $0\le L\le s$ as in (5)–(6),
\[
            [t^L]\,\frac{P_{\epsilon'}}{1-t}F_r
                                \le [t^{L+s}]\,P_{\epsilon'}F_r .   \tag{8}
\]
Use the telescoping expansion of the two reciprocal products,
\[
 F_r=\sum_{j=0}^{\min(r,q)-1}
      \frac{t^{j+1}(1-t)(1-t^{r+q-1-2j})}
                               {Q_{j+1}Q_{r+q-j}}.
\]
Cancel $1-t$ in the first denominator and the other numerator factor in the second. Each term becomes a monomial times partition factors with nonnegative coefficients. If $j+1>L$ there is nothing to compare. Otherwise let $b_0=L-j-1$. The second denominator still contains **every** size from $1$ to $b_0+1$. Indeed its missing size exceeds $b_0+1$ by
\[
                    r+q-1-j-L\ge r-L>0
\]
since $j\le q-1$, $r=m+k\ge i-1+k$ and (5) holds.

For any degree $0\le b'\le b_0$ assigned to this second partition factor together with the extra $1/(1-t)$ on the left of (8), a choice consists of a partition of $d\le b'$ and the forced extra exponent $b'-d$. Conjugate the partition of $d$ and adjoin a largest part $s+b'-d$. It is at least $s\ge L>b'$, so it really is the new largest part. The result has at most $d+1\le b_0+1$ parts. Conjugating back gives a partition of $s+b'$ using only available sizes. This is injective at fixed $b'$, since one can conjugate and remove the largest part. Keep every other factor, including $P_{\epsilon'}$, unchanged. Summing on their degrees proves (8).

Combining (7) and (8) shows that (6) pays for the required coefficient in (2). All other unmarked terms are nonnegative. The leading gap is untouched because (3) uses at least one pair. This proves the claimed extension to all full-height labels in the range.

