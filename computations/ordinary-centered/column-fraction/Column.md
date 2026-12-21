# A first column criterion for ordinary Foulkes multiplicities

Research draft of 21 December 2026. This argument and the earlier drafts it uses await independent mathematical review. The asymptotic constants are unspecified. There is no formal verification.

For two consecutive degrees $a,a+1$ we propose the ordinary comparison at height $a$ whenever at most three boxes below the first two rows lie outside the first column. This statement holds for every $a$ in our argument. We also give a procedure for finding all exceptions to a strictness rule when the gap, the number of missing rows and the shape added to the column are fixed. For growing shapes a separate asymptotic argument allows a small fixed fraction of extra boxes at every positive degree gap. Its key estimate keeps the two orientations together in an alternating character sum.

## 1. Statement

Over characteristic zero let $2\le a<b$ and $\lambda\vdash ab$. Write
$$
 \begin{gathered}
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\\
 \lambda=(ab-m-p,m,\nu),\qquad p=|\nu|,\qquad h=\ell(\nu),\qquad e=p-h,\\
 w=ab-2m-p,\qquad Y=b-a,\qquad H=h+2,\qquad L=a-H .
 \end{gathered}
$$
Use zeros for missing parts. Delete the first column of $\nu$ to get $\tau$, a partition of $e$. Define
$$
 R=H-e,\qquad J=m-1-\binom R2-\sum_i\binom{\tau_i}2,\qquad N=L+e+Y .
$$

**Theorem 1.** There exist absolute constants $\epsilon>0$ and $a_0$ such that
$$
        \boxed{\qquad a\ge a_0,\quad b>a,\quad e\le\epsilon h
                         \quad\Longrightarrow\quad S\le T .\qquad}              \tag{1}
$$
For the same constants, if $a<b\le3a$, $h\le a-2$ and $1\le e\le\epsilon h$, then
$$
                  T>S\qquad\Longleftrightarrow\qquad J\ge L+1                  \tag{2}
$$
with one exception. There is equality also when
$$
         Y=1,\quad L=0,\quad e=1,\quad a\equiv1\pmod4,\quad w=0 .                \tag{3}
$$
The difference at $J=L+1$, when legal, is one. For $e=0$ and $h\le a-2$ there is exact equality.

For example, take $\nu=(3,2,1^{h-2})$. The prediction at $b=a+1$ is strict inequality starting at $m=a-h+1+\binom{h-1}2$, for all sufficiently large $h$ and every $a\ge h+2$. For this shape at $h=80$, Corollary 3 proves the prediction through $m=a+3108$ for every $a\ge100$ and every $b>a$. A separate exact computation at $(100,101)$ goes through $m=5008$.

The constants in (1) are independent of the height, of the second row and of the relative gap. The theorem leaves open tails with more boxes outside the column, and gives no general numerical onset. It concerns only ordinary multiplicities. The unrestricted Foulkes conjecture remains open here.

**Reading guide.** For finite intervals use Sections 2 and 3. For an effective calculation at fixed data go from Section 2 to Sections 11 and 12. The all-degree certificate in Theorem 5 uses the polynomiality argument of Section 11 and the elementary three-factor case in Section 4. It is independent of the limiting estimates.

**Inputs and strategy.** Pieri gives $S=0$ for $h>a-2$. Take $\epsilon\le1/5$. For $b>3a$ and $h\le a-2$ we have $p\le(1+\epsilon)h<b-a$, so [Peng, Lemma 2.1](https://hexagonmath.org/pdf/2612.01518v1#page=3) gives comparison. The range $a<b\le3a$ below does not use that reduction. We use these earlier research drafts.

* [Binary lift](../binary-lift/Lift.md#9-a-tail-close-to-a-full-column) and [A fixed relative gap](../relative-gap/Ratio.md#2-removing-a-column) give the character formula and the two expansions of the binary reciprocal. We will need estimates for the difference even when its relative size tends to zero.
* [Odd rows](../growing-odd/Comparison.md#1-statement) and [bounded changes](../binary-holes/Comparison.md#4-applying-the-binary-estimates) supply the case $N<\sqrt a$. The exceptional equality is treated explicitly below.
* [The logarithmic comparison](../binary-asymptotics/Connected.md) and [the partition estimate](../binary-asymptotics/Partition-shift.md) will only be used when $h=o(a)$.

It suffices to work along sequences with $a\to\infty$, $1\le e=o(h)$ and $h\le a-2$. Indeed if no two absolute constants work one can take violations with $a\ge j$ and $1\le e\le h/j$ for successive $j$. Pass to subsequences freely. In particular $h\to\infty$. We first prove the finite statement, which does not require this sequence convention.

## 2. A paired product

Write $U_i=\operatorname{Sym}^i\mathbb C^2$ with weights $z^i,z^{i-2},\ldots,z^{-i}$ and $G(u,v)=\operatorname{Sym}^v U_u$. Negative orders give zero. With $X=(z,z^{-1})$ and a further alphabet $P$, take the $u^n y^{n-H}s_\tau(P)$ coefficient of
$$
 \frac{\prod_{x\in X,j}(1-P_j/x)}
      {\prod_{x\in X}(1+xy)\prod_j(1+P_j y)}
 \ \bigwedge\left[u\sum_{i\ge0}U_{f-1-i}h_i(P)\right]
 \operatorname{Sym}\left[uy\sum_{i\ge0}U_{f-i}h_i(P)\right] .                 \tag{4}
$$
The $U_w$ multiplicity gives $T$ at $(n,f)=(b,a)$ and $S$ at $(a,b)$. Both algebras here include all powers. This is [Binary lift, (21)](../binary-lift/Lift.md#9-a-tail-close-to-a-full-column), by the determinant twist and column extraction. Its proof needs only $\ell(\tau)\le h$ and $H\le n$ in the present setting.

Use ordinary and exterior Cauchy on the positive-index groups, called occupied. A list specifies counts and shapes for these groups. Let $j,v$ be the numbers of exterior and symmetric occupied sites and $d=j+v$. Take $s$ letters of $P$ from the prefactor, $s_1$ of them from the reciprocal there. The binary reciprocal supplies $(-1)^{l_0} U_{l_0}$. Write
$$
       l=l_0+s_1,\quad k=e-j+l,\quad g=H+l-j=R+k,\quad D=L-l-v=a-g-d .
$$
The unoccupied groups give
$$
                       \bigwedge^g U_{f-1}\ G(f,n-d-g) .                       \tag{5}
$$
In the following bounds assume $1\le e\le h/5$. All occupied alphabets fit by their sizes. The target requires both $D+d\ge0$ and $Y+D\ge0$. The source requires $D\ge0$, which implies both target conditions. Drop a list absent on both sides. Signs and $P$ multiplicities agree in a pair. The same observations for $e=0$ give equality by (6) below since then $d=0$.

For $q=z^{-2}$ put $Q_i=\prod_{r=1}^i(1-q^r)$. On removing its highest monomial, (5) becomes
$$
       T:\quad\frac{Q_{b+D}}{Q_g Q_{D+d} Q_{Y+D}},\qquad
       S:\quad\frac{Q_{b+D}}{Q_g Q_D Q_{Y+D+d}} .                              \tag{6}
$$
Occupied hook denominators agree in each pair. Their numerator lengths are $a+\delta_i$ and $b+\delta_i$ respectively for $1\le i\le d$, with $|\delta_i|\le2e$ by hook-content. The highest weights agree. Indeed the occupied groups contribute $d$ times the change of $f$, canceling that in $g(f-g)+f(n-d-g)$. All weights have parity $w$ by homogeneity.

The unique $k=0$ list uses $e$ separate exterior sites of index one, with occupied factor $\mathbf S_{\tau'} U_{f-2}$. Its common maximum $W$ satisfies $W-w=2J$. Use $A_T,A_S$ for these leading characters. The displacement of a list from $W$ in downward steps of two is at least
$$
                            k(R-2e-2)=k(h-3e).                               \tag{7}
$$
Indeed if $\zeta$ is the $P$ shape on the exterior group of index one then $\zeta\subseteq\tau$ and $s'=e-|\zeta|\le2k$. The lost hook correction in the maximum is at most $2s'(e-1)$ and the prefactor adds at most $s'+l$ in weight. The exterior change is $k(f-2R-k)$ and the number of remaining sites drops by $k$. Keeping the saving of two per exterior singleton gives (7), as in [Binary lift, (26)](../binary-lift/Lift.md#10-a-finite-estimate-near-the-first-weight).

Call a list with no prefactor a base list, so $s=l=0$. For a base list the displacement is also at most $C h k$ for an absolute $C$. In fact the $fk$ terms just noted cancel, $k\le e$, and the other groups use at most $2k$ letters. The changes of all index and hook corrections are $O((1+e)k)$. The factor $h$ in this upper bound will matter for short columns.

## 3. A finite certificate

**Proposition 2.** Assume $a<b$, $h\le a-2$ and $1\le e\le h/5$. Put
$$
 \begin{gathered}
 M=L+\min(e,Y),\qquad n_0=L+\max(e,Y),\qquad c=h-4e,\qquad X_0=J-M,\\
 P_\alpha=\prod_{\square\in\alpha}(1-q^{\operatorname{hook}(\square)})^{-1},\\
 A=(1-q)P_{\tau'}\left(\frac1{Q_{L+e}Q_{L+Y}}-\frac1{Q_LQ_{L+e+Y}}\right),\\
 F=\frac{(1-q)(1-q^{n_0-M+1})P_{\tau'}}{Q_M Q_{n_0+1}},\\
 E=\frac{4(e+1) F}{(1-q)^4}
       \left(\frac{1}{(1-(a+b)q^c)(1-7e^2 q^c/(1-q))}-1\right).
 \end{gathered}                                                                \tag{8}
$$
Use subscripts for coefficients, zero at negative indices. Then
$$
                   |T-S-A_J|\le E_{X_0}.                                      \tag{9}
$$
In particular (2) holds whenever $X_0<c$ or $E_{X_0}<F_{X_0}$. The first difference at $J=L+1$ is one. The test uses only coefficients of reciprocal products through degree $X_0$.

**Proof.** Increasing the smaller denominator index in a pair $(u,v)$ to $u+1$ and decreasing the larger to $v-1$ for $v\ge u+2$ changes the reciprocal product by
$$
                     \frac{q^{u+1}(1-q^{v-u-1})}{Q_{u+1}Q_v}.
$$
Telescope from $(L,L+e+Y)$ to $(M,n_0)$. Cancel $1-q$ against a unit hook and the other numerator in $Q_v$. All coefficients are nonnegative, with an uncanceled unit in $Q_{u+1}$. The first step gives exactly one at $L+1$ and positive coefficients thereafter. The last gives $q^M F$. In particular the $F_i$ are positive and nondecreasing for $i\ge0$. Also, coefficientwise,
$$
 \frac{P_{\tau'}}{Q_{L+e}Q_{L+Y}}
    =\frac{(1-q^{n_0+1})F}{(1-q)(1-q^{n_0-M+1})}
    \ \le_{\rm coeff}\ \frac F{(1-q)^2}.                                    \tag{10}
$$

Expand the common numerator $Q_{b+D}/Q_g$ in (6) and the occupied numerators. There are at most $a+b$ factors in total on each side. Let $r$ be the number of nonconstant choices. The term $k=r=0$ gives exactly $A$ after the binary first difference. For the rest we claim a delay of at least $M+c(k+r)$.

If an occupied numerator is chosen, it costs at least $a-2e\ge M+c$. All others cost at least $c$, since the common numerator starts at $g+1\ge h+3-e$. Use (7). If only common factors were chosen, keep the difference of the short denominator products intact. For $D\ge0$ this difference is nonnegative by the same telescoping and is bounded by
$$
 \frac{1-\prod_{i=D+1}^{D+d}(1-q^i)}{Q_{D+d}Q_{Y+D}}
 \ \le_{\rm coeff}\ \frac{\sum_{i=D+1}^{D+d}q^i}{Q_{D+d}Q_{Y+D}} .
$$
For the first bound replace $1/Q_{Y+D+d}$ in the subtracted term by $1/Q_{Y+D}$. The second follows by telescoping the numerator and canceling the resulting factors. This gives delay $D+1\ge L+1-k$. If $D<0$ the target alone suffices since $L+1-k\le0$. Thus the delay is at least
$$
                k(h-3e)+L+1-k+r(h+3-e)\ \ge\ M+c(k+r)
$$
for $k+r\ge1$. For the terms with an occupied numerator chosen, the two short inverse products are each bounded by the target product, again by telescoping.

We detail the constants in the coefficient bound. Write $f^\alpha$ for the number of standard tableaux of shape $\alpha$.

* The two short inverse products on the target are bounded by $1/(Q_{L+e}Q_{L+Y})$. The occupied groups apart from the exterior singletons have at most $k$ sites, hence their inverse hooks cost at most $(1-q)^{-k}$.
* For the singleton shape $\zeta$ and $s'=e-|\zeta|\le2k$ we have
$$
        P_{\zeta'}\ \le_{\rm coeff}\
       \frac{P_{\tau'}}{(1-q)^2}\frac{e! f^\zeta}{(e-s')! f^\tau}.             \tag{11}
$$
Indeed with two extra unit denominators changing an inverse hook of size $i$ to one of size $i+1$ costs at most $(i+1)/i$. At degree $n$ this follows from monotonicity of $u\sum_{j\ge0}(n+1-ju)_+$ on $u>0$, by differentiating between breakpoints. Add the two units just once and carry them through the successive comparisons. New inverse hooks increase coefficients. The product of the hook ratios is given by the hook-length formula.
* Fix the group counts and expand the numerator of the prefactor on its two binary letters, specifying the two exterior degrees. For all Cauchy shapes together the sum of the $P$ multiplicities times $f^\zeta$ is at most $f^\tau$. In fact one may also include the tableau numbers of the other occupied shapes. Restore ordered tensor factors in each repeated group by Schur-Weyl duality, then include all symmetric and exterior powers in the ordered tensor on $e$ letters. This bounds the sum by the multiplicity there. Thus the factorial in (11) costs at most $e^{2k}$, a power of the excess.
* For each unit of cost $i\ge1$ in $k$ there are two site types, exterior of index $i+1$ and symmetric of index $i$. There are two more types of cost one for the numerator of the prefactor, one of cost two for the $P$ reciprocal, and two of cost one for the binary reciprocal, counting its dimension $l_0+1$ by splitting $l_0$ in two. The number of choices with these weights is at most $7^k$, by ordered compositions with at most six colors per part. The exterior singleton count is then determined.
* Choosing $r$ numerator factors costs at most $(a+b)^r$ on each side. Allow $4(e+1)$ for the two orientations, the binary first difference and the at most $d\le e$ shifted terms in the denominator estimate. All shifts beyond the proved delay can be dropped after passing to the nondecreasing majorant in (10) and (11).

Together these give the coefficient at $X_0$ of
$$
       \frac{4(e+1)F}{(1-q)^4}
        \sum_{k+r\ge1}((a+b)q^c)^r\left(\frac{7e^2 q^c}{1-q}\right)^k .
$$
This proves (9). Both multiplicities vanish at $J<0$ by (7).

**Example.** At $(a,b,h,\tau)=(100,101,80,(2,1))$ one has $M=19$, $c=68$, $J=m-3083$. The [integer test](certificate.py) gives $F_i>E_i$ for $0\le i\le104$, with $F_{104}-E_{104}=975614546031$. Thus there is equality for $3\le m\le3101$ and strict inequality for $3102\le m\le3206$. The [earlier exact formula](../finite-edge/Gap.md) ends at $3178$. The [separate multiplicity calculation](rows.txt) gives strict inequality through the last legal $m=5008$, including $T-S=22134821771984471310832714790589180156780$ there. Failure of the sufficient test by itself gives no information on the sign.

**Corollary 3.** The following finite ranges work for every $b>a$ with no upper bound on $b$. Assume $h\le a-2$. In each case the comparison holds with strict inequality precisely for $J\ge L+1$ throughout the indicated range. At $J=L+1$ the difference is one.
$$
 \begin{array}{llll}
   h\ge80,& L\ge18,&1\le e\le3,& J\le a+18,\\
   h\ge80,& L\ge18,&\tau=(2,1),& J\le a+25,\\
   h\ge10000,& L\ge\sqrt h,&1\le e\le h/20,& J\le a-1+h/5 .
 \end{array}                                                                  \tag{11a}
$$
For instance, for every $a\ge100$, every $b>a$ and $\nu=(3,2,1^{78})$, there is equality for $3\le m\le a+3001$ and strict inequality for $a+3002\le m\le a+3108$. These rows are legal already at $a=100$ and $b=a+1$, and remain so as the degrees increase.

**Proof.** In the proof of (9) we can improve the count $a+b$ of numerator choices using the specified coefficient. For $X_0<c$ the formula is exact. For $X_0=c+i$ with $0\le i\le B<c$ only $k+r=1$ can enter the error. At $k=0,r=1$ there are $e$ occupied numerator lengths. A common numerator length must be at least $R+1$ and at most $J-L-1\le X_0+e-1$ because the denominator difference still costs $L+1$. So at most $i$ common lengths can contribute, by $c=h-4e$ and $R=h+2-e$. It therefore suffices to check
$$
       F_{c+i}>4(e+1)[q^i] F
             \left(\frac{e+B}{(1-q)^4}+\frac{7e^2}{(1-q)^5}\right).            \tag{11b}
$$

For the first two rows of (11a) take $B=31,38$ respectively, using $X_0\le J-L-1$. It suffices to verify (11b) for $c=80-4e$ and for each of the products
$$
          F^{(r)}=\frac{1-q^r}{Q_{19} Q_{19+e}},\qquad 1\le r\le19+e ,
$$
including the additional multiplier $1/((1-q)(1-q^3))$ in the second row only. Indeed $M\ge19$ and $n_0+1\ge19+e$. In $Q_{n_0+1}$ just one length is canceled. Use this missing length as $r$ if present in the shorter run, and discard any one length otherwise. The additional multiplier is precisely the uncanceled hook product at $\tau=(2,1)$. Thus $F$ is one of these products times further inverse factors. Increasing $c$ preserves the inequalities by monotonicity. Multiplying by any series with nonnegative coefficients and constant term one preserves them by convolution, using all smaller $i$.

For reproducibility, form the list of denominator lengths including repetitions. Start with $f_0=1$, $f_j=0$ for $1\le j\le c+B$. For each length $d$, replace $f_j$ by $f_j+f_{j-d}$ in increasing order from $d$ to $c+B$. For each $0\le i\le B$ compare $f_{c+i}$ to
$$
      4(e+1)\sum_{j=0}^i f_j
             \left((e+B)\binom{i-j+3}{3}+7e^2\binom{i-j+4}{4}\right).
$$
The minimum left minus right in the first row is $3597644184,1759666094,837437613$ for $e=1,2,3$ respectively. In the second row it is $10088373169$. The [integer verification](uniform.py) checks all 2874 inequalities and recomputes the recurrence identities by logarithmic differentiation.

For the last row of (11a) one has $c\ge4h/5$, $X_0\le6h/5$. Take $B=\lfloor2h/5\rfloor$. By monotonicity the right side of (11b) is bounded above by
$$
              4(e+1)(e+B+7e^2)(i+1)^5 F_i\le h^8 F_i .
$$
Put $s=\lfloor 3\sqrt h/5\rfloor$. Reserve the unit part in $Q_M$ and select $2s$ distinct factors in the inverse product $F$. Take lengths $2$ through $s+1$ in $Q_M$ and any $s$ of the first $s+1$ lengths in $Q_{n_0+1}$ that survive cancellation. Their sum is at most $s(s+3)\le2h/5$. Regard repeated lengths as separate coordinates. In a tuple counted by $F_i$, double each selected count and add a freely chosen bit to it. The total weight is at most $2i+2h/5\le c+i$. Fill the slack with the reserved unit. The bits and the old selected counts are recovered by parity and division, and the old reserved count by the prescribed weight $i$. This gives
$$
                  F_{c+i}\ge 2^{2s} F_i>h^8 F_i .
$$
Indeed $6\sqrt h/5-2>8\log_2 h$ at $10000$ and the difference is increasing thereafter. This proves the last row with no computation required.

## 4. Reductions for the asymptotic assertion

From now on assume $a<b\le3a$, $h\le a-2$ and $1\le e=o(h)$. By Proposition 2 it remains to prove strict inequality for $J\ge M+c$, allowing (3). Pass to limits $h/a\to x$, $b/a\to y$.

**Few remaining factors.** If $N<\sqrt a$, the parameter called $D$ in [Odd rows](../growing-odd/Comparison.md#1-statement) at common length one is $D_0=2(L+e)+Y\le2N$. Its strictness result applies for $N\to\infty$ since $D_0^{3/2}=o(a)$. Otherwise fix $L,Y,\tau$ along a subsequence. For $D_0\ge4$ use [bounded changes, Section 4](../binary-holes/Comparison.md#4-applying-the-binary-estimates). Indeed $W/a\to D_0$ and $J\ge M+c$ puts $w/a$ strictly below $D_0$ in the limit. The leading target constant is larger by the factor $\prod_{i=1}^Y(e+L+i)/(L+i)>1$.

For $D_0=3$ we have $L=0$, $e=Y=1$. In this case there is a finite check of (2) and (3) for every $a\ge10$. By [the three-factor identity](../binary-holes/Edge.md#3-the-three-factor-case), the character difference equals
$$
       U_{a-1}\sum_{\substack{i\ge0\\2a-4-4i>0}} U_{2a-4-4i}
                  -U_{a-3}-{\bf1}_{2\nmid a}U_{a-1} .                           \tag{12}
$$
In fact from $U_{a-2}U_a$ subtract $\bigwedge^2 U_a$ by the binary tensor rule. Its indices are $2a-2,2a-6,\ldots$, including zero exactly for odd $a$. The largest index in (12) is $3a-5$, corresponding to $J=1$. The tensor intervals run from $|r-a+1|$ to $r+a-1$ in steps of two for $r=2a-4,2a-8,\ldots>0$. They overlap in the allowed parity, and the nearest $r$ to $a-1$ has distance at most two. That distance is one for even $a$, zero for $a\equiv3\pmod4$ and two for $a\equiv1\pmod4$. The first two intervals both cover the subtracted indices. This proves the stated exception.

**A numerical consequence of the certificate.** Let $X_0\ge c$, $a\ge10$ and set
$$
   u=\min(\lceil\sqrt{X_0}\rceil,n_0+1),\qquad
   v_0=\lceil4X_0/u\rceil+2u .
$$
For $u\ge2$ a sufficient condition for strictness is
$$
                         32 v_0\log_2 a\le c .                                \tag{13}
$$
Indeed at least $u-1$ of the first $u$ lengths occur in $F$. Its logarithmic derivative gives, for $v_0\le i\le X_0$,
$$
          i F_i\ge\sum_{\text{these lengths }j} j\lfloor v_0/j\rfloor F_{i-v_0}
                 \ge 2X_0 F_{i-v_0}.
$$
The monotonicity of $F_i$ gives $F_{X_0-cr}\le 2 a^{-32r} F_{X_0}$ for $r\ge1$. On the other hand (8) bounds $E_{X_0}$ by
$$
       4(e+1)(X_0+1)^4\sum_{r\ge1}
                   (4a+7e^2(X_0+1))^r F_{X_0-cr}.
$$
Here each extra unit denominator costs at most $X_0+1$. Since $X_0\le 2a^2$, the outside factor is at most $a^{12}$ and the base inside the sum at most $a^6$. This proves (13).

Henceforth $N\ge\sqrt a$. For $x>0$ the failure of (13) forces
$$
       J\gtrsim\min(a^2/\log^2 a,\ a N/\log a).
                                                                                \tag{14}
$$
Indeed $n_0+1\ge N/2$ and $v_0=O(\sqrt{X_0}+X_0/N)$. The implicit constants in sequence estimates may depend on fixed limiting bounds.

**Short columns.** Suppose $x=0$, so $p\sim h=o(a)$. For $m\le(a/(200\log a))^2$ apply [the partition estimate, end of Section 3](../binary-asymptotics/Partition-shift.md#3-absorbing-all-remaining-terms). There $p$ is called $m$ and the second row is $B$. The difference is, to relative error $o(1)$ with exact zeros, the coefficient at $m$ of a nonnegative series independent of $m$, divisible as a nonnegative product by $\prod_{j\ge2}(1-q^j)^{-1}$. At
$$
                m_0=1+\binom R2+\sum_i\binom{\tau_i}2+L+1
$$
the coefficient must be positive by Proposition 2. Indeed if the range in question occurs then $\nu_1\le m_0<m$, and $m_0$ is also within the cutoff. Since $m-m_0\ge2$ eventually, the factor with all lengths at least two gives strictness at $m$.

Above that cutoff, if $m/h^2\to\infty$ apply [the logarithmic comparison](../binary-asymptotics/Connected.md), since $p=o(\min(a,\sqrt m))$, $m>3a/2$ and $\nu_1\ge2$. It gives strictness. Thus after passage to a subsequence we need only
$$
        h\gtrsim a/\log a,\qquad J=O(h^2),\qquad
                  J\gtrsim h^2/\log^2 a \qquad (x=0).                          \tag{15}
$$
For the last estimate use failure of (13) and $N\asymp a$. We shall use (14) or (15) throughout the remaining proof.

## 5. The gain from keeping a pair together

Put $z=\exp(t/(2a))$, $q=\exp(-t/a)$ with $t\ge0$. Values at zero tilt are taken by continuity. Write $\omega=th/a$. We will use tilts for which $t=O(\log^4 a)$ and either $x>0$ or $\omega$ is bounded away from zero.

For each pair of positive characters $P_T,P_S$ before applying signs and multiplicities, let $\mathcal R=P_S/P_T$, setting it to zero for $D<0$. By (6), if $D\ge0$,
$$
 \begin{aligned}
 \mathcal R(q)
    &=\prod_{i=1}^d
       \frac{(1-q^{D+i})(1-q^{b+\delta_i})}
            {(1-q^{D+i+Y})(1-q^{a+\delta_i})}
       =\prod_{i=1}^d(1-B_i(q)),\\
 B_i(q)&=q^{D+i}\,
       \frac{1-q^Y}{1-q^{D+i+Y}}\,
       \frac{1-q^{a+\delta_i-D-i}}{1-q^{a+\delta_i}} .
 \end{aligned}                                                                \tag{16}
$$
This identity also applies after removing a common prefactor. Each $B_i$ lies in $(0,1)$ because $a+\delta_i-D-i\ge g-2e\ge h-3e$. The final fraction is bounded above and below by positive constants under the tilt conditions. For $x=0$ use $th/a$ bounded below. Put $\Delta=1-\mathcal R(q)$. Thus $\Phi(P_S,t)\le\Phi(P_T,t)$ for $\Phi(P,t)=z^{-w}P(z)$, and when $d>0$,
$$
           \Delta\gtrsim a^{-1}\exp(-2t),\qquad
           \Delta\asymp\min(1,\sum_i B_i)\quad(D\ge0).                         \tag{17}
$$
The first bound holds also for a missing source. For the second factor of $B_i$ use $Y/(D+i+Y)$ as a lower bound. A pair with $d=0$ cancels identically.

On $q'=q\exp(\mathrm i\xi)$ with $a|\xi|=o(1)$,
$$
                 1-\mathcal R(q')=\Delta(1+O(a|\xi|)).                        \tag{18}
$$
Indeed each $B_i$ changes by a relative $O(a|\xi|)$. Divide each $1-\exp(-r u)$ by $ru$ to see the removable singularity at $u=t/a-\mathrm i\xi=0$. For $r=O(a)$ the logarithmic derivative of this regularized function is $O(a)$ throughout this arc, by the power series at zero and the exponential formula away from zero. For the product, each perturbed factor has modulus at most $1-B_i/2$ eventually. Telescoping the product error now gives $O(a|\xi|\min(1,\sum_i B_i))$. This is a relative estimate even at $Y=d=1$.

We will compare lists where the older parameters are $g+s+l,D-l,d-s$ relative to a base list $g,D,d$. The occupied shifts can change. If the older list exists then so does the base target. Its gain $\Delta$ controls the old one by
$$
                  \Delta_{\rm old}\le C(l+1)\exp(tl/a)\Delta .                 \tag{19}
$$
Indeed for $D\ge l$ the first factor in (16) grows by $\exp(tl/a)$, the second by at most $l+1$ and the last by a bounded factor. Sum only to $d-s$. If $0\le D<l$, the $i=1$ term of the base gives a lower bound of order $q^{D+1}/(D+2)$. If $D<0$ already, use $\Delta=1$.

## 6. The coefficient scale

Write $k_\ast=e-j$ for a base list. Call it near if $k_\ast\le\eta J/h$ with a sufficiently small fixed $\eta>0$. By Section 2 its maximum $W_\ast$ satisfies $J_\ast=(W_\ast-w)/2\ge J/2$. Also $J\le aN$ by the formula for $W$ in (5) with the occupied factor included. When $x>0$ choose $\eta$ small enough that every near list has $k_\ast\le N/16$. For $x=0$ this holds already since $k_\ast\le e=o(h)$ and $N\asymp a$.

Tilt the target character of a near base list to mean weight $w$. This minimizes $\Phi(P_T,t)$, with a unique solution by symmetry and strict convexity of the logarithm. The mean number of steps from the maximum is $J_\ast$. Each rectangle or Schur factor of the base uses $O(N)$ hook lengths in total, taking exterior complements when advantageous. For $t>0$ each inverse hook contributes at most $a/t$ to the mean step and numerator contributions are nonpositive. Hence by (14) and (15),
$$
                    t\le C aN/J=O(\log^4 a).                                  \tag{20}
$$

For later use we detail the estimates for both orientations, also for old lists with $k\le N/8$. There is a Gaussian rectangle with sides $U\asymp a$, $V\asymp N$. For $x>0$ the two possible short sides on the target are $a-g=L+e-k$ and $Y+D=L+Y-l-v$. Their sum is at least $N-2k$. The source sides $b-g,D$ have the same sum. All are $O(N)$ and the respective long sides $g,f$ are comparable to $a$. For $x=0$ take the symmetric rectangle, since $D=L-l-v\ge L-k$ and $N\le3a$. Its two sides are comparable to $a$.

For the integer step variable at the indicated real tilt, write $\sigma_P$ for the standard deviation. Uniformly for these products,
$$
 \frac{c_1 Na^2}{(1+t)^3}\le \sigma_P^2\le C_1 Na^2,\qquad
       \text{mean step}\ \ge\ \frac{c_1 aN}{(1+t)^2}.                         \tag{21}
$$
Here and below the binary parts of the prefactor can be decomposed into genuine characters by exterior Cauchy and the factor $U_{l_0}$. They use $O(N)$ boxes in alphabets of order $O(a)$. For the upper bound and the first three derivatives use the regularized hook products as in (18). Each logarithmic derivative of order $j$ in the angle costs $O(a^j)$ for $1\le j\le3$. For the lower bounds write the Gaussian product with denominator lengths $i=1,\ldots,V$ and numerator lengths $U+i$. The mean and variance contributions are the values at $i$ minus those at $U+i$ of
$$
         \frac{r}{\exp(rt/a)-1},\qquad
         \frac{r^2}{4\sinh^2(rt/(2a))},
$$
respectively. For bounded $t$ the differences are uniformly of orders $a,a^2$ by rescaling and continuity, including at zero. At growing $t$ use $i\le\min(V,a/t)$. Each such difference is at least a constant times $a/t$ or $(a/t)^2$, respectively. Other factors are independent with nonnegative means and variances. This proves (21). In particular $x=0$ implies $t\to\infty$ and $\omega\gtrsim1$ by $J_\ast\le J=O(h^2)$.

We will need a sharper variance ratio for $x=0$. Put $A_0=a/(1+t)$. For a base product at this tilt its variance is at most $C A_0^2(A_0+e)$, since the sum of the displayed variance function over all positive lengths is $O(A_0^3)$ at growing $t$ and each occupied inverse hook costs $O(A_0^2)$. Thus for any old product as above, for all $x$,
$$
               \sigma_{P_T}/\sigma_{\rm old}\le C(1+\omega)^2 .               \tag{22}
$$
For $x>0$ this follows from (21), and for $x=0$ use $e\le h$ and the full symmetric rectangle. Constants in these estimates can depend on the fixed bounds in (14) or (15).

**Fourier decay.** Use the central arc
$$
                       |\xi|\le \frac{\log^{16}a}{a\sqrt N}.
$$
The centered step characteristic function there is
$$
                   \exp(-\sigma_P^2\xi^2/2+O(Na^3|\xi|^3)).
                                                                                \tag{23}
$$
The error in the exponent tends uniformly to zero by $N\ge\sqrt a$. Off this arc on $[-\pi,\pi]$ the modulus is at most $\exp(-c_2\log^{18}a)$ for large $a$.

To see the last assertion, use the rectangle as a weighted $V$-subset of $U+V$ consecutive indices starting at zero. Its step differs from the sum of the indices by a constant. Take independent Bernoulli indicators of odds $r\exp(-ti/a)$ at index $i$, choosing $r$ so that the mean count is $V$. Condition on this count. There is a run of $\gtrsim A_0$ consecutive indices with individual variances $\gtrsim N/a$. If $r\le2$, then $r\ge V/(U+V)$ and an initial run works. Otherwise, if the odds cross one, use a run adjacent to the crossing on the longer side. The odds change by a bounded factor over such a run. If the last odds are still above one they are bounded above because the expected number of omissions is $U\asymp a$ and the last omission probability is maximal. Use a final run in this case.

Conditioning costs at most $C\sqrt a$. Indeed the total count variance $V_0$ is $\gtrsim N/(1+t)\to\infty$. The probability of its integer mean is asymptotic to $(2\pi V_0)^{-1/2}$ by Fourier inversion. The centered logarithm at count angle $\theta$ near zero is $-V_0\theta^2/2+O(V_0|\theta|^3)$ by the Bernoulli formula, and the modulus on $[-\pi,\pi]$ is at most $\exp(-c_3 V_0\theta^2)$. For the joint transform use the angles $\theta+i\xi$. On a run of $r_0$ indices,
$$
  \sum_i(1-\cos(\theta+i\xi))
       \ge r_0-\left|\frac{\sin(r_0\xi/2)}{\sin(\xi/2)}\right|
       \gtrsim r_0\min(r_0^2\xi^2,1).
$$
The last estimate follows by Taylor expansion near zero, the strict sinc bound on compact intervals of nonzero scaled angle and the geometric sum bound beyond. Thus the conditioned modulus is at most
$$
       C\sqrt a\,\exp\{-c_4 N(1+t)^{-1}\min(A_0^2\xi^2,1)\}.
$$
Other independent genuine factors have modulus at most one after normalization. This gives the claimed off-arc bound using (20).

## 7. Extracting a difference

For a near base list suppress the common $P$ multiplicity for now. Then $d\ge1$. At its tilt write $\sigma=\sigma_{P_T}$. After passage to a subsequence there are two cases.

* If $w/(a\sqrt N)\to\infty$, set
$$
                     K=\frac{(1-q)\Phi(P_T,t)}{\sqrt{2\pi}\sigma}.
$$
Here $(1-q)\sigma\to\infty$. For bounded tilt integrate the weight variance, using $dw_{\rm mean}/dt=2\sigma^2/a$, to get $w\asymp aNt$ at the minimizing tilt. For growing tilt use (20) and (21).
* If $w=O(a\sqrt N)$ use $t=0$ everywhere for this list and for all terms compared with it. The minimizing tilt is $O(1/\sqrt N)$ by the same integration, so $x>0$. Evaluate $\Delta,\sigma$ at zero tilt and put
$$
     K=\frac{P_T(1)}{\sqrt{2\pi}\sigma}
          \left(\exp(-w^2/(8\sigma^2))-\exp(-(w+2)^2/(8\sigma^2))\right).
$$
This is comparable to $(w+1)P_T(1)/\sigma^3$ for the given bound on $w/(a\sqrt N)$.

In both cases
$$
                       [U_w](P_T-P_S)=(1+o(1))\Delta K .                       \tag{24}
$$
Indeed multiply by $1-q'$ in the step coefficient integral for the first case. The requested step is the target mean. The central arc gives the first expression for $K$ by (23), since the integral cost of $O(|\xi|)$ in the multiplier is $O(\sigma^{-2})$ before the tilted mass. Include (18) inside this integral. In the second case symmetry replaces the two phases in the first difference by
$$
                          2\sin((w+1)\xi/2)\sin(\xi/2) .
$$
The bound $(w+1)\xi^2/2$ gives the right order even for $w=0$ and the Gaussian integral gives the second expression for $K$. The ratio in (18) is even at zero tilt by symmetry. Off the arc integrate the two products separately. The bound of Section 6 beats any polynomial loss times $\exp(2t)$, as required by (17).

We will also use the corresponding absolute upper bound for old pairs evaluated at the base tilt. On the central arc these bounds need no centering at the old mean. For $k\le N/8$, relative to $\Delta K$ the cost is at most
$$
 C(1+\omega)^2(l+1)\exp(tl/a)
                  \frac{\Phi(P_{T,\rm old},t)}{\Phi(P_T,t)} .                  \tag{25}
$$
Use (18), (19) and (22). In the first case the absolute multiplier integral costs at most $C((1-q)/\sigma_{\rm old}+\sigma_{\rm old}^{-2})$, whose second term is absorbed by the first by (21). In the second case the variances are comparable and the sine product still applies. The separate off-arc bounds are smaller. For arbitrary $k$ we can always use the crude cost $a^{C}\exp(2t)$ times the same tilted mass ratio, by positive weight coefficients before subtraction.

## 8. Summing the binary reciprocal in a pair

This section assumes $x<1$ and $\omega$ bounded. Here $N\asymp a$. Fix a list before taking the binary reciprocal, with $s$ allowed, $l=s_1$, $d>0$. Then $g\sim h$, $D\asymp a$, $k\le2e=o(h)$. Suppress any common prefactor. In either orientation set $n'=n-d$ and write
$$
 \begin{gathered}
   [i]=\frac{z^i-z^{-i}}{z-z^{-1}},\qquad
   B^{\,\circ}_i=\bigwedge^i U_{f-1}\ G(f,n'-i),\qquad
   C_g=\sum_{l_0\ge0}(-1)^{l_0}[l_0+1] B^{\,\circ}_{g+l_0},\\
   r_i=\frac{B^{\,\circ}_{i+1}}{B^{\,\circ}_i}
        =\frac{[f-i][n'-i]}{[i+1][f+n'-i]} .                                  \tag{26}
 \end{gathered}
$$
Use zero for $B^{\,\circ}_i$ outside $0\le i\le\min(f,n')$. Denote by $P_{T,i},P_{S,i}$ the corresponding products with the fixed occupied factors. Let $\widetilde P_T,\widetilde P_S$ use $C_g$ instead. At $i=g$ let $\Delta$ be (17).

The limit $\rho$ of the initial real target ratio $r_g$ is positive and finite after taking subsequences. For $0<x<1$ pass to $t\to t_0<\infty$. For $x=0$ pass to $\omega\to\omega_0>0$. The limits are respectively
$$
    \frac{\sinh((1-x)t_0/2)\sinh((y-x)t_0/2)}
         {\sinh(xt_0/2)\sinh((y+1-x)t_0/2)},\qquad
              \frac{\exp(-\omega_0)}{1-\exp(-\omega_0)} ,                      \tag{27}
$$
with continuous value at zero tilt. These follow from (26). For the second, write each bracket using $q$, leaving the monomial $q^{g+1/2}$ in the ratio.

**Paired sum.** On the central arc with $z'=z\exp(-\mathrm i\xi/2)$ we claim
$$
     \frac{\widetilde P_T(z')-\widetilde P_S(z')}{P_{T,g}(z')}
                         =\Delta\big((1+\rho)^{-2}+o(1)\big).                  \tag{28}
$$
Off the arc the absolute numerator is at most $P_{T,g}(z)\exp(-c_5\log^{18}a)$ for some $c_5>0$. Evaluating the two sums to separate relative errors would lose (28) at small $\Delta$.

Use the same direction in both sums, chosen by the target. For $r_g\le1$ use (26). For $r_g>1$ use
$$
       C_g=(-1)^{g+1}[fn'+g-1]
                +\sum_{l_0\ge0}(-1)^{l_0}[l_0+1] B^{\,\circ}_{g-2-l_0}.
                                                                                \tag{29}
$$
Indeed $\sum_i(-z)^i B^{\,\circ}_i=z^{-fn'}$ by cancellation of all but one symmetric letter against the exterior series. Use also $z^{-1}$ and subtract as in [A fixed relative gap, Section 6](../relative-gap/Ratio.md#6-the-prefactor-and-the-sum-over-lists). This is an exact character identity including the isolated term.

Here are the estimates justifying truncation. The real $r_i$ decrease with logarithmic derivative at most $-1/(i+1)$, pairing $[f-i]$ with $[f+n'-i]$. Thus in the chosen direction the target $B^{\,\circ}_i(z)$ are at most $B^{\,\circ}_g(z)$, and for $|i-g|>\gamma h$ they are smaller by a factor $\exp(-c_\gamma h)$ for any sufficiently small fixed $\gamma>0$. The first $\gamma h$ ratios give this bound. Wherever the source exists, so does the target, and for any such $i$ the real ratio of complete products is bounded by $C^d$ using the first line of (16) with $D=a-i-d$. The short-length factors are at most one even when $i$ is small. Since $d=o(h)$, we can discard these distant terms, including all bracket sizes of order $O(a)$ in the sum, which cost at most $O(a)\exp(O(t))$.

In the backward case $B^{\,\circ}_0(z)\le B^{\,\circ}_g(z)\exp(-c_6 h)$ on the target by the ratio bound. The isolated character has value at most $O(a^2)\exp(O(t)) B^{\,\circ}_0(z)$ in either orientation, since the maximum of $B^{\,\circ}_0$ is $fn'$. Include occupied characters and compare at $i=0$ as above. All these bounds hold in absolute value on the circle relative to real masses. They remain negligible after division on the central arc by $P_{T,g}(z')$, whose modulus is at least $P_{T,g}(z)\exp(-C\log^{32}a)$ by (23), and by $\Delta$ using (17). Here $h\gtrsim a/\log a$. For $|i-g|\le\gamma h$ both Gaussian products still have a rectangle with sides comparable to $a$, by the symmetric count $n'-i\gtrsim a$. Section 6 now gives the asserted off-arc estimate after summation.

**Variation of the difference.** For the remaining indices set
$$
       H_i=\frac{1-\mathcal R_i(q')}{\Delta},\qquad
                     \mathcal R_i=P_{S,i}/P_{T,i} .
$$
Then $H_i=O(1)$, $H_{g+j}\to1$ for every fixed integer $j$, and differences of orders $1,2,3$ are $O(h^{-1}),O(h^{-2}),O(h^{-3})$, respectively. To see this, vary $i$ as a complex variable in $|i-g|\le 2\gamma h$ in (16), always using the specified exponential for powers. Each $B$ factor changes from its real value at $g$ by a relative $O(\gamma+a|\xi|)$. For $x>0$ regularize as in (18), noting that the varying lengths in the second and third fractions are comparable to $a$. For $x=0$ the long lengths have real scaled size tending to infinity. The shorter numerator of the last fraction has length comparable to $h$ and scaled size bounded below, while $th/a$ is bounded above. Thus its logarithmic derivative in $i$ is $O(1/h)$, as is that of the monomial. These bounds hold on the complex disk for small fixed $\gamma$. The product estimate of (18) gives a uniform bound after division by $\Delta$. Cauchy's derivative estimates on the smaller disk give the difference bounds. Equation (18) gives the stated limit.

**Transition.** Write $i=g+l_0$ or $g-2-l_0$ in the chosen direction, and abbreviate $l_0$ to $j$. Set $b_j=B^{\,\circ}_i(z')/B^{\,\circ}_g(z')$ on the target. The normalized alternating summands apart from signs are
$$
                          c_j=[j+1]_{z'} b_j H_i .
$$
For $\rho<1$ use geometric domination in the forward direction from the ratio formula. For $\rho>1$ use it in the backward direction. Indeed on the retained interval each complex ratio differs from the real one by $1+O(a|\xi|)$ and $[j+1]_{z'}=O(j+1)$ since $th/a$ is bounded. The two limits of the sums are $(1+\rho)^{-2}$ and $\rho^{-2}(1+\rho^{-1})^{-2}$.

Suppose $\rho=1$. Let $s_0=1-r_g$ in the forward case and $s_0=1-1/r_{g-1}$ in the backward case. Put $E_0=\log^{16}a/\sqrt N$ and $V_j=s_0+j/h+E_0$. For the retained indices, with $\nabla$ denoting the forward difference,
$$
 \begin{gathered}
 |b_j|\le C\exp(-s_0 j-c_7j^2/h),\qquad
 R_j=b_{j+1}/b_j=1+O(V_j),\\
              \nabla R_j=O(1/h),\qquad \nabla^2 R_j=O(1/h^2).
 \end{gathered}
$$
In (26) derivatives in $i/h$ are bounded on this interior interval, also for $x=0$ by the $q$ form used in (27). The modulus of a ratio changes by $\exp(O(E_0^2))$ because its first variation is imaginary. In the product absorb $O(jE_0^2)$ by half the quadratic decay and $O(hE_0^4)=o(1)$.

In order $r\le3$ the differences of $b_j$ are $O(|b_j|V_j^r)$ by the ratio estimates and $h^{-1}\lesssim E_0^2$. Those of the bracket for $1\le r\le3$ are $O(h^{1-r})$ by the geometric formula. Combining with the bounds on $H_i$ gives
$$
 \sum_j|\nabla^3 c_j|\ \lesssim\
   \sum_{j\ge0}\exp(-s_0j-c_7j^2/h)\big((j+1)V_j^3+V_j^2\big)+o(1)=o(1).
$$
Extend by zero at the truncation, where boundary terms are exponentially small. For the last estimate sum moments on scale $\min(\sqrt h,1/s_0)$, giving $O(s_0+h^{-1/2}\log^{48}a)$. Three applications of the alternating sum identity leave $c_0/2-\nabla c_0/4+\nabla^2 c_0/8+o(1)$. Since $c_0,c_1,c_2\to1,2,3$, this tends to $1/4$. This proves (28).

## 9. Restoring the prefactor letters

For a list with $s$ letters of $P$ in the prefactor, restore these as additional occupied exterior sites of index one and remove the full prefactor. Keep all other occupied groups fixed. If $\zeta$ was the old singleton shape, use all shapes $\psi$ obtained by adding $s$ boxes. Relative to any resulting base list the old parameters were
$$
               g+s+l,\quad D-l,\quad d-s,\quad k=k_\ast+s+l .                  \tag{30}
$$
In particular the restored target fits, and whether the base list is near depends only on the counts. We bound terms associated to near lists first.

Let $M_\psi$ be the restored $P$ multiplicity. For each choice of prefactor shapes the old multiplicity is at most $\sum_\psi f^{\psi/\zeta}M_\psi$ by embedding the prefactor on $P$ in $P^{\otimes s}$ and using Pieri. Here $f^{\psi/\zeta}$ is a corner path count. In the following estimates a factor $f^\zeta/f^\psi$ in the old value pays for all paths since
$$
                  \sum_{\zeta:\,|\zeta|=|\psi|-s} f^\zeta f^{\psi/\zeta}=f^\psi.
                                                                                \tag{31}
$$
One may therefore charge an absolute upper bound to each restored list at its own tilt, even if the tilt depends on $\psi$.

**Real masses.** Put $r=s+l$. At the base tilt the old target mass, including the binary prefactors, relative to the restored target is at most
$$
        C^r \exp\{-(1-o(1))\omega r\}
         \min(1,(1+t)(L+e)/a)^r
         \left(\frac{e(1+t)}a\right)^s \frac{f^\zeta}{f^\psi}.                 \tag{32}
$$
The bound may include a further $C^r$ for the choices of $s_1$ and prefactor shapes when $r>0$. In fact increasing the exterior count by $r$ and decreasing the symmetric count by $l$ in (5) changes the maximum by $r(a-2g-r)-al$. Removing $s$ singletons subtracts $(a-2)s+O(es)$, and the prefactor adds at most $s+l$. Using $g\ge h+2-e$ gives the exponential in (32).

In top normalization each increase of the exterior count costs at most
$$
        \frac{1-q^{a-g}}{1-q^{g+1}}\le C\min(1,(1+t)(L+e)/a)
$$
by $a-g\le L+e$, with continuity at zero. When $x=0$ use $\omega\gtrsim1$ and $L\sim a$. The symmetric polynomial only decreases. In the Schur product of the singletons the removed numerators have lengths at least $a/2$. By decrease of $(1-q^u)/u$ the normalized hook cost is at most
$$
                  (1-q)^s e^s f^\zeta/f^\psi .
$$
Here $e^s$ is a power of the excess. Combine the numerator and hook bounds using $(1-q)/(1-q^{\lceil a/2\rceil})=O((1+t)/a)$, or the same bound with the floor. The binary dimensions, including $l_0+1$, cost at most $C^r$ for $r>0$. This proves (32).

**When $x<1$ and $\omega$ stays bounded.** For $s=0$ attach the entire binary reciprocal to its unique base list before extraction. Apply (28) inside the integral of Section 7. The result with $P$ multiplicity suppressed is
$$
              \big((1+\rho)^{-2}+o(1)\big)\Delta K .                            \tag{33}
$$
The limiting factor is strictly positive. For $s>0$ first sum the same reciprocal at fixed $s_1$. If $d-s=0$ the contribution cancels. Otherwise (28) and its off-arc bound apply to this old pair, starting with $l=s_1$. Multiplying back any common prefactor character preserves the bounds by its real mass. For zero tilt the sum is symmetric and one still uses the sine product. Thus (25) holds up to a constant for the grouped sum, with the mass of the initial old term. Since $s_1\le s$, (32) and (31) bound all these contributions relative to $\Delta K$ times the restored multiplicity by
$$
                  \sum_{s\ge1}\left(C e(1+t)/a\right)^s=o(1).
$$
This uses $e(1+t)/a=(e/h)(h/a+\omega)=o(1)$. The grouping in (28) is needed in this case. Absolute summation before grouping can cost exponentially more.

**When $x=1$ or $\omega\to\infty$.** Now attach only the term $r=0$ initially, using (24). For all $r\ge1$ use (32) directly. For $r\le N/16$ we have $k\le N/8$, so use (25). With (31) and the count of prefactor choices, the relative cost is at most the sum over $r\ge1$ of
$$
 C(1+\omega)^2(r+1)
   \left(C(1+\omega)\exp\{-(1-o(1))\omega+t/a\}
                      \min(1,(1+t)(L+e)/a)\right)^r .                        \tag{34}
$$
For growing $\omega$ this tends to zero after summation. For bounded $\omega$ in this case $x=1$, $t$ is bounded and $L+e=o(a)$. Thus the sum tends to zero here as well. For $r>N/16$ the same geometric mass estimate beats the crude loss $a^C\exp(2t)$ of Section 7 since $N\ge\sqrt a$.

These arguments are uniform over near base lists in the following sense. Along any sequence, pass first to the limits of the global parameters used in Sections 4 and 7. If the positive coefficients relative to $\Delta K$ had no uniform lower bound, or the absolute relative charges for $s>0$ did not tend uniformly to zero, take a violating sequence of lists. Pass to a further subsequence with $\omega$ bounded and converging or tending to infinity, and with the limits used in (27) when needed. Equations (24), (33) and (34) give a contradiction. Thus the total contribution of the near groups is positive and bounded below by a fixed positive multiple of $\Delta K$ for the leading list alone. In making this assertion, group the $s=0$ binary reciprocal with its base list before applying any absolute bounds in the first case.

## 10. Lists far from the leading maximum

A remaining list has $k_\ast>\eta J/h$, hence $k>\eta J/h$ by (30). Evaluate all such lists at the tilt of $A_T$, the leading target. We use an upper bound summed over the larger set of all $k>\eta J/h$ after taking absolute values.

First suppose $\omega$ is bounded at that tilt. Then the minimizing tilt is bounded for $x>0$ and $J\gtrsim aN$ by (21), also in the center case where we replaced the tilt by zero. For $x=0$ we have $J\gtrsim h^2$ by (21) and bounded $\omega$. Since $k_\ast\le e=o(h)$ there are no remaining lists unless $x=1$ and $N=o(a)$, after passing to subsequences. In this last case $k\gtrsim N$.

For growing $\omega$, (21) gives
$$
       J/h\gtrsim
       \begin{cases}
          N/(1+\omega)^2 & (x>0),\\
          h/(1+\omega)^2 & (x=0).
       \end{cases}                                                            \tag{35}
$$
In either case $k$ exceeds a constant times $\sqrt a/(1+\omega)^2$ and $e/k=O((1+\omega)^2)$. These bounds hold also in the remaining bounded case since $e\le N$.

For fixed $k>0$ the sum of absolute target values, including multiplicities, relative to $A_T$ is bounded by
$$
 \left(C \exp\{-(1-o(1))\omega\}
     \min(1,(1+t)(L+e)/a)
       \max(1,e/k)(1+\omega)^2\right)^k .                                     \tag{36}
$$
To verify this, use (7) for the exponential. The exterior count increases by $k$ and the symmetric count only decreases, as in (32). For $s'=e-|\zeta|\le2k$ the singleton correction costs at most $(Ce(1+t)/a)^{s'} f^\zeta/f^\tau$. For the remaining occupied groups write $c_i$ for their sizes, $\theta_i$ for their binary shapes and $c'=\sum_i c_i\le k$. Their top-normalized values are bounded by
$$
             \exp(O(k e t/a))
                  \left(\frac{Ca}{1+t}\right)^{c'}
                          \prod_i\frac{f^{\theta_i}}{c_i!}.
$$
Indeed bound each numerator by $C\min(t,1)$ and use $1-q^j\ge j(1-q)q^{j-1}$ for the hooks, with the limiting estimate at zero. Since $et/a=o(\omega)$ the extra exponential is absorbed. Sum the multiplicities with the tableau numbers before counting shapes as in Section 3. All other choices cost $C^k$.

Finally $\prod_i c_i!\ge k^{c'}\exp(-Ck)$. To see this, weight each of the two types of cost $u$ by $2^{-u}$, $u\ge1$. Their total weight is two and the total cost is at most $k$. The multinomial expansion gives $c'!/\prod_i c_i!\le2^{c'+k}$. Use $c'!\ge(c'/\exp(1))^{c'}$ and $c'\log(k/c')=O(k)$ with the zero convention. This leaves
$$
                 (e/k)^{c'}\left(e(1+t)/a\right)^{s'-c'}
$$
up to $C^k$, proving (36).

The base of (36) tends to zero by (35) for growing $\omega$. In the bounded case left over, $(L+e)/a\le N/a\to0$. The sum of (36) over the indicated indices therefore beats $a^C\exp(2t)$ by (20) and the lower bound on $k$. Source values are bounded by target values by (16). Even the crude coefficient bound of Section 7 now makes these contributions negligible relative to the positive lower bound from Section 9. This completes the proof of Theorem 1.

The use of the first column occurs both in (7) and in the small factor $e(1+t)/a$ in Section 9. For tails with $e$ comparable to $h$ neither estimate gives the required uniform control by this argument. The finite test in Proposition 2 has its own explicit hypotheses and needs none of the limiting comparisons.

## 11. Effective thresholds for fixed data

There is a separate way to remove the unknown onset when the gap, the number of missing rows and the added shape are fixed. Here $a$ is the variable. The argument uses no saddle point estimates.

**Theorem 4.** Fix integers $L\ge0$, $Y\ge1$ and a nonempty partition $\tau$ of $e$. For each $a\ge L+2+\ell(\tau)$ set
$$
           b=a+Y,\qquad h=a-L-2,\qquad \nu=(1^h)+\tau,\qquad
           D_0=2(L+e)+Y .
$$
For $D_0\ge4$ there is a terminating procedure returning the complete finite list of legal $(a,m)$ for which $T-S$ is nonzero at $J\le L$ or nonpositive at $J>L$, together with the actual signed differences. In particular one can decide the ordinary comparison on this entire family. The remaining $D_0=3$ case has (12) for $a\ge10$ and a finite initial check. In that case (3) really does occur infinitely often.

A [reference implementation](fixed.py) is included. At $R<0$ in a small initial degree, interpret $\binom R2$ as $R(R-1)/2$. The procedure gives no useful uniform complexity bound as the fixed data grow. Section 12 uses a shorter integer certificate in a family where no subdivisions are necessary.

**Step 1. The possible shifts.** Put
$$
     N=L+e+Y,\qquad K_0=4N^2,\qquad
     \mu=(L+e)^2+2e+2\sum_i\binom{\tau_i}2,\qquad W=D_0 a-\mu .
$$
One may increase $K_0$ to any larger integer. For $a\ge K_0$ we have $h\ge5e$ and $W-w=2J$. The difference vanishes at negative $J$. Use (4), now expanding the occupied groups by permutation cycles. For clarity, a cycle of length $r$ on a group of index $p'$ with exterior indicator $\epsilon'$ contributes the binary character $U_{f-p'-\epsilon'}(z^r)$, with the usual exterior sign if appropriate. The $P$ extraction and rational cycle weights are independent of $a$.

Set $\alpha=f-a$, $\beta=n-a$, so $\{\alpha,\beta\}=\{0,Y\}$. The exterior complement and pure symmetric count in (5) are
$$
          U=\alpha+L+j-l,\qquad V=\beta+L-l-v .
$$
They must be nonnegative. Each is at most $N$, and $U+V+d=D_0-2k$. Thus all lists and their support conditions are fixed for $a\ge K_0$. Write $i_+,i_-$ for the counts of the two exterior powers in the numerator of the prefactor, ordered so their binary weight is $i_+-i_-$. The highest exponent of this raw product is $(D_0-2k)a+C$, where
$$
            C=U(\alpha-U)+\alpha V+l_0+i_+-i_-
                     +\sum_{\text{cycles}}r(\alpha-p'-\epsilon').
$$
Thus start at index $ka+(-\mu-C)/2$ relative to $W$. The constant is integral by parity. Multiply by $1-q$, by $1+q+\cdots+q^{l_0}$ and by the normalized rectangle and cycle factors. The two rectangles have denominator lengths $1,\ldots,U$ and $1,\ldots,V$, and numerator lengths $a+\alpha-U+i$ and $a+\alpha+i$ in those ranges. A cycle has denominator length $r$ and numerator length $r(a+\alpha-p'-\epsilon'+1)$.

Expanding all numerators therefore expresses the difference as a fixed rational linear combination of coefficients
$$
                 [q^{J-ja-c'}]\prod_{i=1}^{d'}(1-q^{r_i})^{-1},
       \quad 0\le j\le D_0,\quad |c'|<K_0,\quad
                d'\le D_0,\quad 1\le r_i\le N .                               \tag{37}
$$
Here $j$ is a new index. To check the cutoff, $l_0+s\le L+e$ since $l\le L+j_{\rm ext}$ and the exterior occupied count $j_{\rm ext}$ is at most $e-s$. Hence $|C|\le D_0 N+N-1\le2N^2-1$, while $\mu\le2N^2-3N+1$. The sum of absolute constant shifts from selected rectangle and cycle numerators is at most $D_0 N$. The first difference and the finite reciprocal polynomial add at most $N$. These bounds give $|c'|<4N^2$.

For nonnegative input degree the coefficient of the product in (37) is polynomial on each residue modulo
$$
                         P_0=\operatorname{lcm}(1,2,\ldots,N),
$$
of degree at most $d'-1$ for $d'>0$, by partial fractions at roots of unity. The empty product gives just a point at zero. For negative degree the coefficient is zero.

**Step 2. Integer coordinates.** For $J\ge0$ cover the range $2J\le W$ by strips with index $0\le i\le i_0=\lfloor(D_0-1)/2\rfloor$. Put $J=ia+u$ with $u,v\ge0$ and
$$
 a=\begin{cases}
    u+v & i<i_0,\\
    2u+v+\mu & i=i_0,\ D_0\text{ odd},\\
    u+v+\lceil\mu/2\rceil & i=i_0,\ D_0\text{ even}.
   \end{cases}                                                               \tag{38}
$$
In the last strip $w=v$ or $w=2v+2\lceil\mu/2\rceil-\mu$, respectively. Since $K_0>\mu$, the strips have the asserted full ranges at $a\ge K_0$. Boundaries may overlap. All second rows obtained here are legal since $J\ge0$ implies $m\ge\nu_1$ at these degrees.

Check $a\le3K_0+\mu$ directly. This includes $u,v<K_0$. In each coordinate use either a singleton below $K_0$ or a progression $r+P_0 n$ with $K_0\le r<K_0+P_0$ and $n\ge0$. For every resulting unbounded grid the difference is a polynomial in the free indices of total degree at most $D_0-2$. Indeed $J-ja=(i-j)a+u$. For $j<i$ it is at least $K_0$, and for $j>i+1$ at most $-K_0$. For $j=i$ it is $u$. For $j=i+1$ it is $-v$ outside the last strip and at most $-v$ in the last. In the odd last strip it is $-u-v-\mu$. Thus after the fixed shift in (37) the input is constant or stays strictly on one side of zero with fixed residue. This proves polynomiality even for empty denominators.

The one-degree improvement follows by including $1-q$ before partial fractions. At one the pole order drops by one. At other roots the order is at most $\lfloor D_0/2\rfloor$ since the sum of denominator lengths is at most $D_0$. One can alternatively use the degree bound $D_0-1$ throughout interpolation and check vanishing above total degree $D_0-2$ exactly.

**Step 3. Certifying positivity.** Use the Newton basis $\binom nr$ and its products in two variables. The coefficients are the forward differences at zero, so finite tables determine them exactly. A positive constant coefficient and nonnegative other coefficients certify positivity at all nonnegative integers. On each grid $J>L$ is either always true or always false. In the latter case $i=0$ and $u\le L$ is fixed, with exact equality by Proposition 2 at $a\ge K_0$.

On a half-line where positivity is required, shift forward one step at a time until this coefficient test holds, recording the exceptions removed. This terminates for an eventually positive polynomial, since each nonzero order of forward difference has positive leading coefficient. We justify eventual positivity and termination on quadrants next.

By [the bounded tensor estimate](../binary-holes/Bulk.md) and [the leading constants](../binary-holes/Comparison.md#4-applying-the-binary-estimates), along any sequence with $w/a\to z_0\in[0,D_0)$,
$$
       T-S=(w+1)a^{D_0-3}\big(c_\tau b_{D_0}(z_0)+o(1)\big),                   \tag{39}
$$
where $c_\tau>0$ is the difference of the two constants in that calculation and $b_{D_0}$ is continuous and strictly positive on $[0,D_0)$. At $D_0=4$ the obligatory single factor from $\tau=(1)$ ensures the cycle hypothesis there. This proves eventual positivity on all the required half-lines except possibly $i=0$ with fixed $u$. For that case Proposition 2 applies as $a$ grows. In fact on a quadrant of the first strip the difference depends only on $u$, since $v\ge K_0$ removes every $j\ge1$ in (37).

For a quadrant in a later strip, the highest homogeneous part of its polynomial has degree $d_0=D_0-2$. By (39) it is strictly positive on the closed quadrant of directions except possibly the ray $v=0$ in the last strip. To see this, divide by the $d_0$-th power of the scaling parameter on each ray, using just the linear parts of $a,w$ in (38). For every nonzero direction $a$ grows linearly and $w/a$ has limit strictly below $D_0$. In the last strip the leading form is divisible by the second coordinate and the quotient is strictly positive at the first axis as well, by (39) and continuity at $z_0=0$. These statements hold on every residue grid, since the bounded offsets disappear under scaling.

Whenever a componentwise maximal nonzero Newton coefficient is negative, subdivide along the sum of the two generating rays in the free integer coordinates. Start with the coordinate vectors. Each pair of consecutive new rays is an integer basis, so the two resulting quadrants cover every lattice point. Recompute the Newton coefficients by finite differences. This subdivision terminates. Indeed on any nested sequence of subdivisions the normalized rays approach one another. Their determinant has absolute value one while the product of their coordinate sums tends to infinity. For a homogeneous polynomial positive on the compact set of normalized directions, all coefficients in two sufficiently close directions are positive. At coincident directions the coefficients are its value times positive binomial coefficients, so this follows by continuity. In the final strip apply this argument to the quotient by the second coordinate, then multiply by the nonnegative linear factor. Thus all top-degree coefficients are positive except possibly the pure power along the central ray. The same holds in the Newton basis, up to positive factorials. Every lower order is dominated componentwise by some positive top order even when that pure power is missing. Consequently no infinite branch is possible, and the finitely branching subdivision tree is finite.

When all componentwise maximal nonzero coefficients are positive, translate the origin diagonally until all coefficients are nonnegative with positive constant. Indeed for any order the new coefficient at shift $(t,t)$ is the sum over orders above it of the old coefficients times products of binomials in $t$ of the order differences. The highest nonzero total orders in this sum are maximal and positive. Each diagonal step discards two half-lines, which are handled by the one-variable test. They are eventually positive by (39), including directions with bounded $w$. Record repeated points only once. This completes the algorithm and the proof of Theorem 4.

## 12. Consecutive degrees at full height

**Theorem 5.** Suppose $b=a+1$, $h=a-2$ and $e\le3$. Then $T\ge S$ for **every** $a$ and every legal second row. For $a\ge6$ and $e>0$ there is strict inequality exactly at $J\ge1$ with the sole exception (3).

Here $h=a-2$ means that $\lambda$ has exactly $a$ nonzero parts for the nonempty tails. In particular when $\nu=(3,2,1^{a-4})$ the first strict row for every $a\ge6$ is
$$
                              m=3+\binom{a-3}2 .                               \tag{40}
$$
Strictness extends to the last legal row $\lfloor(a^2-1)/2\rfloor$. At $a=100$ these are $4659$ and $4999$, respectively.

The case $e=1$ is also within the injectivity statement of [Mingchang Liu, Maps and rank defects in the Foulkes problem](https://hexagonmath.org/pdf/2612.05491v1#page=1). The argument below measures ordinary multiplicities.

**Proof with an integer certificate.** The column case is equality. For $e=1$ use (12) for $a\ge10$ and the [finite check](boundary.py) for $3\le a\le9$. For $e=2,3$ use (37) and (38) alone, with $K_0=64$, $D_0=2e+1$, $N=e+1$ and $P_0=6,12$ respectively. Hence $K_0\ge4N^2$. No limiting estimate or bound on unknown constants is used.

The [certificate](cones.py) first checks all legal $m$ for $2+\ell(\tau)\le a\le3K_0+\mu$. In each remaining grid of Step 2 take $D_0$ values starting at zero in each free progression index. Form differences in one index and then the other. The program takes one further sample in each free direction as a check on the degree. Check all Newton coefficients are nonnegative and those above total order $D_0-2$ vanish. The constant term is positive when $J\ge1$ is required. When $J=0$ the grid has $i=u=0$ and its polynomial vanishes. The following are the counts of unbounded grids and of the signs of the Newton coefficients, including the padded zero orders.
$$
 \begin{array}{c|r|r|r}
     \tau &\text{grids}&\text{positive}&\text{zero}\\ \hline
     (2)       &2412&8502&5718\\
     (1,1)     &2412&8502&5718\\
     (3)       &6720&42036&29196\\
     (2,1)     &6720&42036&29196\\
     (1,1,1)   &6720&42036&29196
 \end{array}
$$
The [recorded totals](cones.txt) include 7368332 initial comparisons and 24984 unbounded grids. The finite initial interval has six exceptions to the strictness rule for $e=2,3$, all with $a<6$, and no negative differences.

For reproducibility the [coefficient routine](../relative-gap/mixed_check.py) uses (4) with the cycles in Step 1. For each group of size $s$ count cycles of lengths $r$ with multiplicities $m_r$ and weight $\prod_r(r^{m_r}m_r!)^{-1}$, including $(-1)^{r-1}$ per exterior cycle. Expand $h_{p'}$ at the $r$-th powers of the $P$ letters. Take the Schur coefficient by the ordinary alternant. A common factor $e!$ clears the cycle denominators and is divided out exactly at the end. Each binary factor is expanded by multiplying $1-q^i$ in descending order and dividing by such factors in ascending order, through the required degree. For small $a$ use the actual top of each cycle product, omitting negative binary orders. The condition $e\le h+2$ needed by that routine holds in this application. These operations use only integers.

The finite computation here certifies a sign on whole infinite grids through polynomiality. The argument does not assert a uniform limit on the number of grids as the extra shape, gap or missing rows vary.
