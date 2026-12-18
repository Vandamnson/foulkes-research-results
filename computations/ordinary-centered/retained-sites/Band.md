# Comparing finite binary products in the intermediate range

Work under [Theorem](Theorem.md) with $D\to\infty$, $D=o(a)$, $a\le D^2$ and
\[
              \max(a/2,D^2/(\log D)^2)\le J\le C_1D^2               \tag{1}
\]
for fixed $C_1$. Keep the same groups, signs, and assignments of multiplicity copies as in [Groups, Sections 1–2](Groups.md), retaining $v<J/(100a)$. We prove their estimates in this additional range. The leading gap in an individual group can be very small relative to its target.

Use half-weights as in [Fourier](../growing-odd/Fourier.md), with $z=e^{w/2}$, $w=s+it$. We write $Z_n(w)=\sinh(nw/2)/\sinh(w/2)$. All constants below may depend on $C_1$. Let $X$ denote the unmarked target product for any retained assignment, including the leading one. Denote its highest ordinary weight by $M_X$. By box counting as in [Groups, Section 4](Groups.md),
\[
                J_X=M_X/2-K=J-v_0(a+O(D))\asymp J .
\]

## 1. The parameter and the available hook sizes

Each product of binary Schur characters under consideration, excluding the prefactors, is
\[
                     \prod_i Z_{N_i}(w)/Z_{h_i}(w),               \tag{2}
\]
with at most $D$ factors, $N_i=a+O(D)$ and $1\le h_i\le D$. These are the numerator lengths and hooks of the principal specialization. On the retained target the number of factors is $D-2v$, and the hook list contains all integers from $1$ to $\lfloor D/20\rfloor$. Indeed $v=o(D)$ by (1) and $D=o(a)$. At $c\ge3$ use $h_T-v\ge D/5-v$ as in [Partition](Partition.md). At $c=1$ the hole count is $p+e-v$ and the pure deficit count is at least $e+q-v$. Their maximum is at least $D/3-v$ since $D=2(p+e)+q$. The hole and deficit labels in this case are a column and a row. A paired source also has the required interval at $c=1$ by its hole count. At $c\ge3$ this holds for the source whenever $d<D/10$, since the hole count decreases by at most $d$.

Choose $s$ by $(\log X)'(s)=K$, where the derivative is in the half-weight variable. As in [Large index](../growing-odd/LargeIndex.md), this exists uniquely. We have
\[
       J_X=\sum_i\left(\frac{h_i}{e^{s h_i}-1}
                              -\frac{N_i}{e^{s N_i}-1}\right),
       \qquad c_2\le sD\le C(\log D)^2,\qquad as\to\infty .        \tag{3}
\]
Indeed $s\le D/J_X$ gives the upper bound. If $sD\to0$, then on any subsequence with $as$ bounded each summand is comparable with $a$, by scaling as in [Truncation, Section 2](Truncation.md). For $as\to\infty$ each is asymptotic to $1/s$. Both alternatives contradict $J_X=O(D^2)$. This proves the lower bound and the last assertion. In particular $s\to0$.

Set $B=\lfloor\min(D/20,1/s)\rfloor$, using $B$ here solely for the number of consecutive small hook sizes used. Then $B\asymp 1/s$ and $B\gg D/(\log D)^2$. For these $B$ sizes the summands in (3) are at least $c_3/s$, since the numerator contribution is $O(a e^{-as/2})$. All other summands are nonnegative. Thus
\[
                         J_X\gg 1/s^2 .                            \tag{4}
\]

## 2. Concentration of the actual finite characters

Consider any product $Y$ of the form (2) with the indicated hook interval. The parameter is still the one chosen for $X$. For $|t|\le\pi$,
\[
 \frac{|Y(s+it)|}{Y(s)}\le
          \exp\left(-c_4 B\min(t^2/s^2,1)\right).                 \tag{5}
\]
Indeed in the logarithm of this ratio, each numerator contributes
\[
           \tfrac12\log(1+\sin^2(N_i t/2)/\sinh^2(N_i s/2)).
\]
Their sum is at most $C D e^{-as/2}\min(a^2t^2,1)$. Each denominator gives the negative of the same expression with a hook size. The first $B$ consecutive sizes thus provide a negative term of magnitude at least $c\min(B^3t^2,B)$ by the sine estimate in [Partition](Partition.md). This dominates the numerator sum uniformly since
\[
                    (D/B)e^{-as/2}(1+as)^2=o(1)
\]
by $D/B=O(Ds)=O(as)$. This proves (5). It still holds with genuine extra prefactors by the triangle inequality on those factors.

For $V=(\log X)''(s)$, we have
\[
       c B/s^2\le V\le C D/s^2,\qquad
       |(\log X)'''(s+it)|\le C D/s^3 .
\]
The lower variance bound follows from (5) at zero frequency. For the upper bounds expand the logarithms of $1-e^{-nw}$ in (2). The magnitudes of the derivatives of order $j=2,3$ are bounded by $n^j\sum_{r\ge1} r^{j-1} e^{-nsr}=O(s^{-j})$ uniformly in $n$.

On the interval $|t|\le t_0=sD^{-2/5}$,
\[
          e^{-itK}X(s+it)/X(s)
                     =\exp(-Vt^2/2+O(D^{-1/5})).                 \tag{6}
\]
We have $t_0\sqrt V\to\infty$. By (5) the complementary interval costs a relative factor at most $\exp(-c D^{1/5}/(\log D)^2)$ before integration. In particular
\[
       \int_{-\pi}^{\pi}|1-e^{-s-it}|\ |Y(s+it)|\,dt
                                  \le C Y(s)s^2/\sqrt B           \tag{7}
\]
by integration of (5) using $|1-e^{-s-it}|\le s+|t|$. The outside interval will be negligible even against factors $\exp(-C(\log D)^2)$.

## 3. The small gap when $c=1$

For a paired group let $r,j$ be as in [Groups, Section 1](Groups.md), so $j\ge0$ and we may assume $r\ge1$ after omitting identically zero differences. Omit any identical binary prefactor space from the quotient. Denote the ratio of source to target by $R(w)$. Set
\[
    A_h(w)=\int_h^{h+1}\frac{w}{e^{xw}-1}\,dx
           =\log(1-e^{-(h+1)w})-\log(1-e^{-hw}),
\]
with logarithms given by their convergent series for $\Re w>0$. Then $R(w)=e^{-\Lambda(w)}$, where
\[
       \Lambda(w)=\sum_{i=1}^q\sum_{b=1}^r
                              (A_{j+i+b-1}(w)-A_{N_b+i-1}(w)).    \tag{8}
\]
In fact the ratio for the holes and deficit powers is $\prod_{i=1}^q Z_{j+i}/Z_{j+r+i}$. Each of the $r$ other numerator lengths $N_b=a+O(D)$ increases by $q$ on the source and the hooks stay fixed. The two exponential shifts cancel, giving (8).

Let $\Delta_*=1-\prod_{i=1}^q(j+i)/(r+j+i)$ as before and write $\Gamma_*=1-R(s)$. Then
\[
 \tfrac12 e^{-sD}\Delta_*\le\Gamma_*\le \Delta_*,\qquad
        1-R(s+it)=(1+o(1))\,\Gamma_*\quad (|t|\le t_0).            \tag{9}
\]
To check this, the small integral arguments satisfy $1\le x\le j+r+q\le D$. At real $s$ the integrand lies between $e^{-sD}/x$ and $1/x$. At large arguments $x=a+O(D)$ the integrand, in absolute value also for $|t|\le t_0$, is at most $C s e^{-as/2}$. This is $o(e^{-sD}/D)$ since $D=o(a)$ and $as\to\infty$. Consequently $\Lambda(s)$ is between $\frac12 e^{-sD}$ and one times the sum of the small integrals at zero, which is $-\log(1-\Delta_*)$. Concavity of $1-e^{-x}$ proves the first inequality.

On the central interval the ratio of the small integrand to its value at $s$ is $1+O((1+sD)D^{-2/5})$. This follows by writing the ratio as $(1+it/s)(e^{xs}-1)/(e^{x(s+it)}-1)$ and bounding $|e^{ixt}-1|\le x|t|$. Thus $\Lambda(s+it)=(1+o(1))\Lambda(s)$ uniformly. Exponentiating gives the second assertion in (9), by separating bounded and diverging $\Lambda(s)$. For a missing source use $\Gamma_*=\Delta_*=1$.

In particular the unmarked $\Gamma_0$ is at least $\exp(-C(\log D)^2)$, since $\Delta_0\gg1/D$. The comparison (6) of [Groups](Groups.md), which uses only the small loss restriction, gives for any assigned marked product
\[
                       \Gamma_{\rm marked}\le C e^{sD}\Gamma_0 .   \tag{10}
\]

## 4. Size estimates at the new tilt

For $m=a+O(D)$, $\omega\subseteq\tau$, $|\tau|=r\le D$ and $|\omega|=r-j$, real principal specializations satisfy
\[
 \frac{X_\omega(m;s)}{X_\tau(m;s)}
   \le \frac{f^\omega}{f^\tau}\frac{r!}{(r-j)!}
               \left(\frac{C e^{C sD}}{Z_a(s)}\right)^j,
                  \qquad X_\tau(m;s)=\mathbf S_\tau U_{m-1}(e^{s/2}). \tag{11}
\]
Indeed $\partial_h\log(Z_h(s)/h)$ lies in $[0,s/2]$ by the bounds $1/x\le\coth x\le1+1/x$ for $x>0$. Each removed corner changes at most $2D$ hooks by one. The numerator factor removed is comparable to $Z_a(s)$ within a factor $C e^{C sD}$ since $\partial_h\log Z_h(s)\le s/2+1/h$ for the large lengths. The ordinary hook products give the tableau ratio as in (5) of [Large index](../growing-odd/LargeIndex.md). The same bounds directly give
\[
            X_\tau(m;s)\le\frac{f^\tau}{r!}
                                      (C e^{C sD} Z_a(s))^r .
\]
These inequalities have a larger cost per box than in the earlier range. This cost is affordable because
\[
                     Z_a(s)\ge c a e^{as/3},\qquad sD=o(as),      \tag{12}
\]
by the geometric progression and $as\to\infty$.

For $c\ge3$ use $\Gamma_*=\Delta_*=1$ for all groups. Each paired source value at this tilt is at most
\[
                    (C D/a)^d e^{-c_5 d as}                       \tag{13}
\]
times the target value, with $c_5>0$. Apply (11) and (12) for the $d$ deleted hole and deficit boxes. Raising the large lengths by $q$ costs at most $e^{C qDs}$ since $as\to\infty$. This is absorbed by (12) because $q\le d/4$. For $d<D/10$ the source also has (7). For $d\ge D/10$ the real bound (13) alone beats every power of $D$.

## 5. Comparison within one assignment

The multiplicity difference for an unmarked copy is asymptotic to
\[
                   e^{-sK} X(s)\frac{s\,\Gamma_0}{\sqrt{2\pi V}} . \tag{14}
\]
Indeed in Fourier inversion the multiplier $1-e^{-s-it}$ is $(1+o(1))s$ for $|t|\le t_0$. Use (6) and, when $c=1$, (9). On the complement the bound following (6) applies to each side separately for $c=1$, and dominates the cost of dividing by $\Gamma_0$. For $c\ge3$ the entire source integral is negligible by (7) and (13), since
\[
              s\sqrt{V/B}\le C\sqrt{D/B}\le C'\sqrt{Ds}
\]
and $as\to\infty$. These estimates hold uniformly for all retained unmarked copies with nonzero gap parameter.

Keep this same $s$ for every term allocated to the copy. If $Y_T$ is the marked target as in Section 3 of [Groups](Groups.md), the absolute size of its paired multiplicity difference is at most
\[
                      C e^{-sK}Y_T(s)\Gamma_*\,s^2/\sqrt B .       \tag{15}
\]
Use (7), (9) on the central interval and (5) for the rest at $c=1$, omitting exact zero differences. For $c\ge3$ use (7) for the target and the same source estimates as for (14).

At a total of $m$ prefactor letters, (11) applied to the $2m$ deleted boxes as in (5) of [Groups](Groups.md) gives
\[
             \sum_{m\ \mathrm{fixed}} Y_T(s)/X(s)
                          \le \left(C(D/a)^2 e^{-c_6 as}\right)^m . \tag{16}
\]
Here the sum is over all assigned copies at this $m$, including all degree triples and lower shapes. The tableau ratios sum by (4) of Groups. No change of tilt occurs in that summation. By (10) the sum of (15) divided by (14) is therefore bounded by
\[
             C\sqrt{Ds}\,e^{sD}
                   \sum_{m\ge1}\left(C(D/a)^2 e^{-c_6 as}\right)^m=o(1)
\]
using (12). This proves the required domination for every retained assignment.

## 6. Discarded losses

Finally take the parameter $s$ belonging to the **leading** target $L_T$ at $v_0=0$. The factorial argument of [Truncation, Section 1](Truncation.md), now with (11)–(12) for the lost boxes and the grouped site powers, gives
\[
                 E_{*,v}(s)\le L_*(s)
                       \left(\frac{C D^3 e^{-c_7 as}}{v a^2}\right)^v .
\]
In detail there are $v+x+y$ deleted boxes and $B_{\rm sites}$ restored boxes, with difference $2v$ and sum at most $4v$. All the $e^{C sD}$ factors per box are absorbed into $Z_a(s)^{-2v}$ by (12). The factorial for each site type is unchanged.

For $v\ge J/(100a)$, (4) gives $D/v\le C Das^2\le C(as)^2$. The quantity in parentheses is at most $\exp(-c_8 as)$ for large parameters. Moreover $vas\ge Js/100\gg1/s\gg D/(\log D)^2$. On the real axis $L_S(s)\le L_T(s)$ by (8)–(9) or (13). Thus the total discarded contribution at the two weights is at most
\[
                  e^{-sK}L_T(s)\exp\left(-c_9 D/(\log D)^2\right).
\]
This is negligible compared with (14) for the leading group, by (3), the variance upper bound and $\Gamma_0\ge e^{-C(\log D)^2}$. Summing the retained comparisons proves strict positivity throughout (1).
