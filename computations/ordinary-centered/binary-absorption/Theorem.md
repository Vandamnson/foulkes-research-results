# Tails approaching two boxes per outer factor

Local mathematical research draft, 16 December 2026. Independent review pending. Use the notation of [Comparison](Comparison.md). In characteristic zero let
\[
    \lambda=(ab-m-p,m,\nu)\vdash ab,\qquad
      p=|\nu|,\quad s=\ell(\nu),\quad w=\nu_1,\qquad
    S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a].
\]
Write $q$ for the second letter, denoted $u$ in Comparison.

**Theorem for review.** Fix $0<\delta\le1$. For all sufficiently large $a$ along any sequence satisfying
\[
 \begin{gathered}
 b>a,\qquad m>a,\qquad p\le(2-\delta)a,\qquad w\ge2,\\
 \frac{a}{\sqrt m}\ \ge\ \frac{2000}{\delta}\log a,
 \qquad w(a+s^2+s\sqrt m)=o(a^2),                                  \tag{1}
 \end{gathered}
\]
one has $T\ge S$. In fact
\[
           |T-S-L|=o(1)L_{a+1},                                   \tag{2}
\]
with $L$ the explicit positive series of [Comparison, (3)](Comparison.md). The right hand side means a bound by a scalar tending to zero times $L_{a+1}$, allowing exact zeros.

In particular (1) applies to rectangular tails of area at most $(2-\delta)a$ with **both side lengths tending to infinity**, throughout the indicated range of $m$. More generally $sw=O(a)$ and $s,w=o(a)$ suffice for the shape condition. For instance let $b=a+1$, $m=\lfloor a^{7/4}\rfloor$, $s=\lfloor\sqrt a\rfloor$, $w=\lfloor 3\sqrt a/2\rfloor$ and $\nu=(w^s)$. The first row fills out the area. Here $p\sim3a/2$, $wm\gg a^2$ with diverging ratio, and the first $O((m+p)/(2a-p))$ rows can hold the entire tail. The earlier [profile test](../binary-asymptotics/Tail-profile.md) does not give this comparison. The diagonal and the cases $w\le1$ are equality as in Comparison.

## 1. Separating the contributions by the number of linear factors

Use $\mathcal A,\mathcal E,P_2$ from Comparison. Write $Q=P_2$, $E(Y)=\prod_i(1-Y_i)$ and $(q)_i=\prod_{h=1}^i(1-q^h)$. In this proof $P_2$ from Comparison is called $Q$ throughout to avoid confusion with the indexed products below. Use a formal variable $x$ to count a chosen class of factors. Put
\[
  H_x=1+xh_1(Y)+\sum_{k\ge2}h_k(Y),\qquad H_{+,x}=H_x-1,\qquad
  Z_x=E(xY)E(xY/q).
\]
In particular the two exterior factors contribute their exterior degrees to the $x$-degree. Define
\[
 \begin{aligned}
  U_{j,c}(x)&=[z^j]\left(\prod_{d>c}(1-zq^d)\right)\mathcal S\left[
             z\sum_{r=1}^{c}\sum_{t=0}^{c-r} q^t x^{[r=1]} h_r(Y)\right],\\
  P_{i,x}&=Z_x\,\mathcal S[q^{-i}H_{+,x}/(1-q)],\\
  C_{h,x}&=e_h[H_x(Y/q)/(1-q)],\qquad
             \alpha_{i,h}=\binom{i+1}{2}-ih+h .
 \end{aligned}
\]
The notation $H_x(Y/q)$ substitutes $Y/q$ for $Y$ without changing the marker $x$. All expressions are extracted at $q^m s_\nu$. For count $l$ and cap $c$ in either orientation use
\[
  D_{l,c}(x)= Q Z_x\sum_{j\ge0} U_{j,c}(x) F_{l-j},
 \qquad F_y=
   \begin{cases}(q)_\infty/(q)_y&y\ge0,\\0&y<0.\end{cases}            \tag{3}
\]
At $x=1$ this gives the ordinary multiplicity after extraction. In fact the pure binary levels $0,1,\ldots$ supply $1/(q)_{l-j}$ at count $l-j$. The product over $d>c$ in $U_{j,c}$ deletes the levels above the cap. The remaining scalar Weyl factor $1-q$ turns $1/(q)_\infty$ into $Q$.

As in [Partition-shift, Section 1](../binary-asymptotics/Partition-shift.md), one has
\[
 F_y=\sum_{i\ge0}\frac{(-1)^i q^{iy+\binom{i+1}{2}}}{(q)_i}.
\]
This is the expansion by the number of distinct integers chosen from $y+1,y+2,\ldots$, valid also for fixed negative $y$ because the product has a factor $1-q^0$.

Split $F_y=1+(F_y-1)$. Use the first term at $x=1$ in all degrees. In the second term keep $x$ and first restrict to the degrees
\[
                   N\le \tau a,\qquad \tau=\delta/100.              \tag{4}
\]
Only here expand $F_y-1$ in $i\ge1$. The unrestricted term with 1 and this restricted piece give respectively the terms with $i=0$ and $i\ge1$ in
\[
    Q\sum_{i,h\ge0} \frac{(-1)^{i+h}}{(q)_i}
            q^{il+hc+\alpha_{i,h}}\ P_{i,x} C_{h,x} .              \tag{5}
\]
The $i=0$ terms use $x=1$, and $i\ge1$ uses the sum through (4). To see this expand the capped product defining $U_{j,c}$ as an unrestricted multiset times the exterior series for the excluded vector and scalar generators. On type $r$ that exclusion starts at level $c+1-r$, giving $q^{c+1}H_x(Y/q)/(1-q)$ for the excluded alphabet. Types $r>c$ can be omitted in this identity and then restored, since each forces width at least $r$ by Pieri, while $w=o(a)$. Substitution of $z=q^{-i}$ now gives (5).

Here are details ensuring the interchanges in this computation. For $i=0$ the scalar excluded generators cost at least $c+1$ each and all nonscalar generators use up $Y$-degree. In (4), before cancellation by $Z_x$, at most
\[
                  J_0=(p+\tau a)/2
\]
nonscalar generators can occur in total, counted with multiplicities including in the exterior part. The same bound holds after cancellation since $Z_x$ cancels exactly the linear levels $0,-1$ for $i\ge1$. If there are $k$ nonscalar exterior generators and $h-k$ scalar ones, the scalar ones supply at least $\binom{h-k}{2}$ additional grade inside $C_{h,x}$. The shift $Y/q$ and the second crossing factor cost at most $p$ in total. Thus for $i\ge1$ an overall lower bound is
\[
        i(a-J_0)+ha-p+
       \binom{i+1}2-i(h-k)+\binom{h-k}2+h
                   \ \ge\ i(a-J_0)+ha-p .
\]
The last three binomial and mixed terms together with $h$ give $i+\binom{h-k-i+1}{2}+k\ge0$. The estimate also applies before expanding the nonscalar cap, using only the scalar excluded factors in $U_{j,c}$. Since $a-J_0\ge\delta a/3$, every rearrangement is locally finite. There is no use of an unrestricted $i$-expansion in large marker degrees.

## 2. The first two terms and the error to be estimated

Subtract the two orientations $(l,c)=(b,a)$ and $(a,b)$. The constant term $i=h=0$ cancels. For $i+h=1$ one has at $x=1$
\[
           P_{1,1}=\mathcal A\mathcal E,\qquad
           P_{0,1} C_{1,1}=\mathcal A/(1-q).
\]
In the first identity the second index denotes the value $x=1$. Thus on **restoring** the high marker degrees in the term $(i,h)=(1,0)$ the two first-order terms combine to
\[
                  \frac{q^{a+1}-q^{b+1}}{1-q}\,
                             Q\mathcal A(\mathcal E-1),
\]
giving precisely $L$. To prove (2) it suffices to estimate the following three quantities in both orientations.

1. The terms of (5) with $i+h\ge2$, with the convention on (4) specified there.
2. The part in degrees $N>\tau a$ of
   $Q Z_x\sum_j U_{j,c}(x)(F_{l-j}-1)$ from (3).
3. The restored part in degrees $N>\tau a$ of
   $Q q^{l+1} P_{1,x}/(1-q)$.

We use only Schur-positive majorants, taking absolute values after expansion when necessary. In particular
\[
             P_{1,x}=\mathcal E
                 \prod_{d\ge1}\mathcal S[xq^d h_1]
                        \prod_{r\ge2,d\ge0}\mathcal S[q^d h_r].
\]
The first quantity is treated in Section 4, and the other two in Section 5.

## 3. Comparing one grade with the leading series

Let
\[
       f_v=[q^v s_\nu]\mathcal A(\mathcal E-1),\qquad
       g(n)=[q^n]Q,\qquad \mathsf p(n)=[q^n]Q/(1-q).
\]
Thus $L_{a+1}=\sum_v f_v g(m-a-1-v)$. Coefficients at negative partition indices are read as zero. We will bound products with scalar partition weight $\mathsf p(n)$ by injections to grades $v$ contributing to $f_v$. Write
\[
                        X=m-a-1-v.
\]
Since $v\ge-p/2$ and $p\le2a$, we have $X\le m$. If $X\ge n+B$ with $B\ge10$ and $n\ge0$, then by [Comparison, Section 4](Comparison.md) and the [Hardy–Ramanujan estimate](https://dlmf.nist.gov/27.14.E8)
\[
             \mathsf p(n)\le C a^4 e^{-B/(2\sqrt m)}g(X).           \tag{6}
\]
Indeed the exponent saving is at least $\pi\sqrt{2/3}(B-2)/(2\sqrt m)$. In using a bound of the form $M\sum_v f_v$ on multiplicities in specified grades, (6) therefore gives $C M a^4 e^{-B/(2\sqrt m)}L_{a+1}$ after including $\mathsf p(n)$. This comparison is valid if there are no contributing grades at all.

One further observation will be used for $\mathcal A\mathcal E$ at fixed grade $t$. The part with a nonconstant $\mathcal E$ already counts towards $f_t$. For the remaining $\mathcal A$ part one can expose $h_2$ by [Minors, Section 3](Minors.md), then place it at level $-1$ in $\mathcal E-1$. Here we use the sharper version that **costs no additional grade**. For monomials with any higher generator $h_j$, $j\ge2$, polarize it out and place that entire $h_j$ in $\mathcal E-1$. Record its type and level as an output index. For linear monomials take the pair of partial polarizations there. In both cases grade decreases. Thus the multiplicity at grade $t\le 2a^2$ in $\mathcal A\mathcal E$ is bounded by $O(a^4)\sum_{v\le t} f_v$, also covering the case $t<0$ when $\mathcal A$ alone cannot contribute.


## 4. Higher orders with few linear generators, and the unrestricted cap term

Write $r=i+h\ge2$. We map each relevant product in (5), including its grade shift $\alpha_{i,h}$ but excluding $il+hc$, into copies of $\mathcal A\mathcal E$. The upper bound on the grade increase will be
\[
                       D_r=(r-1)(1-\delta/3)a.                    \tag{7}
\]

Suppose $i\ge1$. Use the placement in [Tail-profile, Section 2](../binary-asymptotics/Tail-profile.md). To make the charges explicit, split off the $h-k$ scalar exterior generators, giving $q^{\binom{h-k}2}/(q)_{h-k}$. Enlarge the exterior power on the remaining $k$ to its tensor power, with $k$ scalar level series $1/(1-q)$. This leaves $k$ ordered generators of sizes $1\le j\le w$ and grades $-j$ before their scalar level series. Include $\alpha_{i,h}$ in the cost using
\[
        \alpha_{i,h}+\binom{h-k}2
                 =i+\binom{h-k-i+1}2-(i-1)k.
\]
Thus the extra charge is at most $i-1$ per ordered generator.

* Ordered generator $d$, $1\le d\le k$, goes to level $d$ if linear and $d-2$ otherwise. Including the extra charge it costs at most $(r-1)+j$.
* The original higher generators of $P_{i,x}$ shift up by $i+k-1$, starting at level $k-1$ after this shift.
* The original linear levels $-i,\ldots,-2$ go in order to $k+1,\ldots,k+i-1$. The original positive levels shift up by $i+k-1$. This costs at most $r-1$ per occurrence with an extra two per occurrence on the negative levels.

The slots are disjoint and recoverable for fixed $i,h,k$ and ordered sizes. At most $J_0$ generators occur in total and at most $\tau a$ are linear. Consequently the rise is at most
\[
       (r-1)J_0+2\tau a+kw\ \le\ D_r
\]
eventually, since $k\le r-1$ and $w=o(a)$.

For $i=0$ take $h=r\ge2$ without any bound on the number of linear generators. The mean splitting in [Partition-shift, Section 1](../binary-asymptotics/Partition-shift.md) gives the coefficientwise Schur bound
\[
          P_{0,1} C_{h,1}
           \ \preceq\ \mathcal A(1-q)^{-h}
                       \left(\sum_{j\ge0}q^{-j}h_j(Y)\right)^{h-1}.
\]
Indeed $C_{h,1}$ is the alternating part of polynomials on $h$ vector sites with $h$ scalar coordinates of grade one. The vector mean is fixed by their permutations, so its polynomial algebra cancels against $E(Y/q)$. The remaining alternating part lies in all polynomials on $h-1$ vector sites and $h$ scalar coordinates. Apply the following operations to the $h-1$ extra inputs in succession.

* Given $h_j$ with $j\ge2$, shift **only** the type $j$ generators of $\mathcal A$ by one and put the input into the free slot at level zero. At most $p/j$ occupied generators shift. Including the charge $j$, this costs at most $p/2+w$.
* For $j=1$ multiply into the first $s$ copies of $V$ by the injective matrix of [Minors, Section 2](Minors.md). The cost is at most $s+1$ with $s$ output copies. Degree zero is free.

Here $s=o(a)$ by (1), and both charges are at most $(1-\delta/3)a$ eventually. This gives (7), even ignoring the saving from $\alpha_{0,h}=h$. The resulting $\mathcal A$ is included in $\mathcal A\mathcal E$.

In each case the scalar series outside $Q$ are bounded by $(1-q)^{-r}$, by recording the multiplicity at each part size in the finite denominators. Fix these $r$ nonnegative integers and let $n$ be the weight supplied by $Q$, whose coefficient is at most $\mathsf p(n)$. For each possible image grade $v$ after Section 3, (7) gives
\[
     X=m-a-1-v\ \ge n+(r-1)a-D_r-1
                        \ \ge n+(r-1)\delta a/4 .
\]
Use (6). For clarity the total polynomial loss at order $r$ is at most $C a^{20r+20}$. Indeed the count bound in Section 1 gives $r\le 3(m+p)/(\delta a)$ for $i\ge1$, and $ha\le m+p$ for $i=0$. Thus $r\le a^2$ eventually. The choices $i,h,k$ cost at most $(a^2+1)^3$, the ordered sizes including zero at most $(2a+1)^r$, and the matrix maps at most $a^r$ copies. The scalar integers and $n$ are all at most $m+p\le2a^2$ by the same lower bound. If needed the intermediate grade before Section 3 is in $[-p,2a^2]$, since it obeys the same upper inequality as $v$. Section 3 costs $O(a^4)$ copies and (6) another $O(a^4)$. These counts include both orientations up to an absolute factor. The resulting sum relative to $L_{a+1}$ is bounded by
\[
       C\sum_{r\ge2}a^{20r+20}
                   \exp\left(-\frac{(r-1)\delta a}{8\sqrt m}\right)
                           =o(1)
\]
under (1).


## 5. The two errors in high marker degrees

In quantity 2 from Section 2 keep (3) in its original form. At scalar weight $n$ the absolute coefficients of $Q(F_{l-j}-1)$ are at most $3\mathsf p(n)$. Indeed $Q F_y=(1-q)/(q)_y$ if $y\ge0$ and vanishes otherwise. Expand the scalar exclusion product in $U_{j,c}$ by choosing $h$ distinct integers above $c$. Their sum is at least $ha$. Every other generator in $U_{j,c}$ has nonnegative grade. The two exterior factors in $Z_x$ contribute $e_v e_t$ in absolute value, $0\le v,t\le s$, with a possible shift $-t$. Since $s=o(a)$, at least $\tau a-2s\ge\tau a/2$ linear generators remain. Shift all their levels up by one, at cost at most $p$, to enter $\mathcal A$. The total weight of the linear generators is at most $m+s+p=o(a^2)$.

In quantity 3, $Q/(1-q)$ directly supplies $\mathsf p(n)$. Take $h=0$ for this estimate. There are already more than $\tau a$ linear generators in $\mathcal A\mathcal E$. Their total weight is at most $m+p$, since all negative grades in $\mathcal E$ together have magnitude at most $p/2$.

Apply [Compression](Compression.md) in both cases, with $\eta=\tau/2$, giving a saving of $D=\xi_\eta a^2/w$. For the first case then absorb the exterior factors by [Minors, Section 2](Minors.md), at cost at most $s(s+1)$ and $4^s$ copies. Apply Section 3 to pass to $f_v$ in both cases. In particular, for every possible resulting grade $v$,
\[
 \begin{aligned}
         v&\le m-n-ha+s+p-D+s(s+1),\\
         X=m-a-1-v&\ge n+ha+D/2
 \end{aligned}
\]
eventually. Indeed (1) implies $a+s^2+s\sqrt m=o(D)$. All intermediate grades after compression and exterior absorption are at most $2a^2$.

For fixed $h$, the list of chosen scalar levels costs at most $(2a^2)^h$ choices because their sum is at most $m+s$. The variables $j,n,t$ and the first exterior degree are at most $2a^2$, since $n\le m+s$, $j\le p+h$, $ha\le m+s$. In each fixed choice the occupation lists can be handled together by Compression, with at most $a$ copies. The two cases use respectively the products starting at levels zero and $-1$ for the higher types. The intermediate grade has at most $4a^2$ possibilities. Including Section 3 and (6), the total cost relative to $L_{a+1}$ is at most
\[
 C a^{30}4^s e^{-D/(4\sqrt m)}
                \sum_{h\ge0}(2a^2)^h e^{-ha/(2\sqrt m)}
                           =o(1).
\]
The sum is bounded by (1), and $D/\sqrt m$ dominates both $s$ and $\log a$ by factors tending to infinity. This proves (2).

## 6. Scope

The proof needs a positive gap between $p/2$ and $a$ on the scale of $a$. The size-two generators alone may occupy $p/2$ slots without any positive grade cost. Compression addresses large numbers of linear factors only. The use of minors in Section 5 imposes the extra condition on the height in (1). Neither the unrestricted conjecture nor an effective onset follows from this argument.

