# A long prefix in the ordinary Foulkes comparison

Research draft, 24 December 2026. All arguments, including the earlier project results used below, await independent review. We work in characteristic zero.

## 1. The result

Pad $\lambda\vdash ab$ with zeros, $b\ge a$, and put
$$
 S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a],\qquad
 B=\lambda_2,\quad q=\lambda_3,\quad \Lambda=\log a,\quad C=10^{13}.
$$
For $2\le k\le a$ and integers $r,d\ge0$ put
$$
       D_k(r,d)=\sum_{i=k+1}^a\big((r-\lambda_i)_++(\lambda_i-r-d)_+\big).
$$

**Theorem 1.** Fix $\delta>0$. For all sufficiently large $a$ depending only on $\delta$, one has $S\le T$ under the following hypotheses.

* There is an index $2\le k\le a$ with $k=2$ or $\lambda_k\ge a/\Lambda^{1/10}$.
* For this $k$, either $b-k\ge a^\delta$ or $\lambda_1\ge\delta a^2$.
* We have $D_k(r,d)\le a^{9/10}$ for some interval with
$$
       d\le a^{1/(30 C^2)}\qquad\text{or}\qquad
                          r=0,\quad d\le a^{1/(10 C)} .                        \tag{1}
$$

For instance, after two unrestricted rows, take any list of lengths at least $a/\Lambda^{1/10}$ through row $k\le a-\sqrt a$. All subsequent lengths may be arbitrary up to $a^{1/(10^{14})}$. The height may equal $a$ and the gap may equal one. The exponents on the short lengths are very small and there is no numerical onset. Intermediate lengths outside the area allowance are a genuine restriction of this result. The unrestricted ordinary conjecture remains open here.

**Corollary 2.** Under the hypotheses of [the earlier prefix problem](../durfee-interval/Frontier.md#1-statement), every legal index satisfies $S_m\le T_m$, including the first feasible index. In particular for every fixed $0<\gamma<1$, with $q_0=\lfloor\gamma a\rfloor$, we obtain
$$
     \lambda=(A,B,q_0^m,1^{H-2-m}),\qquad
               2\le H\le a,\quad 0\le m\le H-2,\quad b\ge a
                         \quad\Longrightarrow\quad S\le T                     \tag{2}
$$
for all sufficiently large $a$, subject only to the partition condition.

**Deduction.** Use $k=m+2$ and $[0,1]$. The earlier height bound gives $b-k\gtrsim a$. In the alternative with all the listed parts at most $(1-\delta)a$, we have $2A\ge ab-(1-\delta)a^2$. In the remaining alternative, for a fixed $C_0$, either $a-m\ge a/\Lambda^{C_0}$ or the deficit from length $a$ among the retained parts is at most $B$ and $B\ge a^2/\Lambda^{C_0}$. In the latter case $ab\ge2B+ma-B$, so $b-m\ge B/a$. In each case use a sufficiently small fixed constant in Theorem 1. $\square$

### 1.1. Strategy

The [growing-rank theorem](../durfee-interval/Interval.md), abbreviated D, handles the comparison except near a capacity for distinct monomials at an odd width. We prove a [uniform estimate for the exterior coefficient](Saddle.md) there. The cost of losing a leading letter in a signed correction must be strictly smaller than the gain from requiring one more exterior site. We quantify the difference even when the price of that letter approaches one.

We then use [the fixed-rank insertion argument](../leading-interval/Insertion.md), abbreviated I, with one change to the space of single labels. We take **only powers of the second variable**. This smaller space works because the longest row of each auxiliary shape is small. A sum of dimensions previously bounded by one can now grow by a power of $\log a$ per inserted label. The exterior estimate pays for that loss. The alternating factors in the exterior estimate require separate treatment when the long rows tie.

## 2. Reduction to one odd width

Take a sequence of failures with $a\to\infty$. Write $\lesssim$ for an upper bound up to a fixed factor, and $\asymp$ for two such bounds. By Pieri and diagonal equality we may take $\ell(\lambda)\le a$ and $b>a$. The [relative gap](../relative-gap/Ratio.md#1-main-assertion-and-inputs), [quadratic second row](../quadratic-second/Second.md#1-result-and-outline) and full-column bounds used in [D Section 1.2](../durfee-interval/Interval.md#12-inputs-and-deductions) give $g=b-a=o(a)$, $B=o(a^2)$ and $\lambda_a<6g$. When $k=a$ take $r=d=0$. Otherwise $r\le\lambda_a+a^{9/10}=o(a)$.

We first justify reducing $k$ to a power of $\Lambda$. Suppose $k\ge3$. In the case $b-k\ge a^\delta$, every row after $k$ through $b$ has length $o(a)$. Apply [the absolute row bound, Corollary 2](../absolute-rows/Absolute.md#1-a-product-and-a-family-of-bounds) at a fixed index $i_0$ with $1/(i_0-1)<\delta$. At least $a^\delta-O(i_0)$ of those short rows enter that bound. Its centering value is $o(a)$, for otherwise the absolute deviations would have order at least $a^{1+\delta}$ along a subsequence. The total area from row $i_0$ down is $o(a^2)$, so $\lambda_1\sim a^2$ as $B=o(a^2)$. In either case of the second hypothesis we may therefore apply [the first-row theorem](../binary-minors/Minors.md#1-the-first-row). The area below row two is at most $a^{9/5}\Lambda^5$. Hence $k=o(a)$ and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) gives $B\gtrsim a^2/\Lambda^2$.

By [the variation theorem at rank two](../thin-classes/Thin.md#1-the-comparison) with exponent $1/2$ its parameter $Z$ is $O(\Lambda^4)$. Now $r\lesssim a^{4/5}\Lambda^5$ by the area bound and the distance hypothesis. Every row through $k$ from the third differs from every one after $k$ through $b$ by at least $a/(2\Lambda^{1/10})$ eventually, since $\lambda_{k+1}\le r+d+a^{9/10}$. Thus
$$
        (k-2)(b-k)a/(2\Lambda^{1/10})\lesssim a^2\Lambda^8 .
$$
This gives $k=O(\Lambda^9)$. When $k=2$ replace it by 3 for the rest of the proof. The distance can only decrease.

Set $R=a^2/B$. By [D (6)](../durfee-interval/Interval.md#12-inputs-and-deductions), which uses only the distance and size hypotheses,
$$
 \begin{gathered}
     R\to\infty,\qquad R\lesssim\Lambda^2,\qquad
     \frac{a}{1+\log R}\lesssim q\lesssim a R^2,\qquad
     \lambda_1\sim a^2,\\
     r\lesssim a^{4/5}\Lambda^5,\qquad gr\lesssim a(1+\Lambda^8).
 \end{gathered}                                                               \tag{3}
$$
In particular $\lambda_k\ge a/\Lambda^{1/10}$ eventually also after the replacement. For the size hypotheses of D one can use $\sigma=1/10$ and $\rho=10\Lambda^{-1/4}$ in D (4) or (5), as applicable, since $\log k=O(\log\Lambda)$.

Write $L=(B,\lambda_3,\ldots,\lambda_k)$ and define
$$
 \mathcal L(p)=\sum_{v\in\mathbb Z_{\ge0}^{k-1}}(1-p\cdot v)_+,\qquad
 \mathcal C(P)=\min_{p_i>0}\big(p\cdot P+\mathcal L(p)\big).
$$
Use the sharper margin $\rho=30C\Lambda^{-3/10}$ in D (4). If $r\le a^{1/(20 C)}$ we can replace the interval by $[0,r+d]$ when $r>0$ and use $\sigma=1/10$. For larger $r$, (3) gives $g\le a^{1-1/(30 C)}$ eventually, and we take $\sigma=1/(30 C)$ with the original interval. Both choices give $\rho\sigma\ge\Lambda^{-3/10}$ and meet the rank bound eventually. D Theorem 2 forces a positive odd integer $j$ with
$$
          N:=a-\sum_{i=k+1}^a|\lambda_i-j|>(1-\rho)\mathcal C(L).             \tag{4}
$$
The original distance bound gives $j\le r+d+(a+a^{9/10})/(a-k)=O(a^{81/100})$. In particular $j<\lambda_k$ and [the support argument (5)](../leading-interval/Interval.md#21-a-bound-for-distinct-sites) gives $N\le\mathcal C(L)$. That finite argument applies to any number of leading letters. We recall the relevant expansions below.

By [D (7)–(7a)](../durfee-interval/Interval.md#13-deducing-the-height-bounds) at $2a$ and at $2N$, using all later coordinates in the first test and just the third in the second,
$$
 \begin{aligned}
   (1+\Lambda^{-1/10})^{k-2}&\le\prod_{i=3}^k(1+\lambda_i/a)<2R,\\
   N^3&>Bq/2 .
 \end{aligned}                                                                \tag{5}
$$
Indeed $\mathcal C(L)<2N\le2a$ eventually. Thus
$$
 \begin{gathered}
 k=O(\Lambda^{1/10}\log(2R)),\qquad
 W:=N/\sqrt B\gtrsim R^{1/6}/(1+\log R)^{1/3}\longrightarrow\infty,\qquad
                    a/\Lambda\lesssim N\le a .
 \end{gathered}                                                               \tag{6}
$$

### 2.1. Parameters of the exterior estimate

Use throughout
$$
 \epsilon=\Lambda^{-1/100}\min(\Lambda^{-1/10}\sqrt R,\Lambda^{-1/20}),
 \qquad
 w_0=\Lambda^{3/20}\max(k^{-1/2},R^{-1/4}).
$$
The two estimates that will pay for dimensions are
$$
             w_0\epsilon\gg\log\Lambda,\qquad w_0 W\gg k\log\Lambda,          \tag{7}
$$
where $\gg$ here means that the ratio tends to infinity. For the first, if $R\le\Lambda^{1/10}$ use $R^{-1/4}$ to get at least $\Lambda^{4/100}$. Otherwise use $k^{-1/2}$ and (6) to get at least a constant times $\Lambda^{4/100}/\sqrt{\log\Lambda}$. For the second, if $R\le\Lambda^{1/10}$ then $w_0\ge\Lambda^{1/8}$. Otherwise $w_0 W\gtrsim\Lambda^{1/10+1/60}/(\log\Lambda)^{5/6}$. Both suffice.

### 2.2. Steps

Divide $g$ as evenly as possible into $\lceil gN/(a(j+1)\Lambda)\rceil$ positive integers $e$. Increase the outer degree by one and decrease the inner by the chosen $e$ in each step. After the inner degree reaches $a$, increase the outer degree to $b$ by multiplication by a highest vector, injective in the symmetric algebra. Only the first part of the label changes and it remains legal by (3). As in [the fixed-rank steps](../leading-interval/Interval.md#31-steps-and-exact-identity), some step
$$
        (n-1,f+e)\longrightarrow(n,f),\qquad
        f\ge a,\quad f\sim n\sim a,\quad
        e=O((j+1)\Lambda^2),\qquad (n-a)(j+1)=O(\rho N)                      \tag{8}
$$
must strictly decrease the multiplicity. The last bound follows from $(j+1)+gN/(a\Lambda)=O(\rho N)$ by (3), (4), (6). The extra factor $\Lambda$ in the step size keeps this loss within the required margin even for slowly decreasing $g/a$.

## 3. What an error term must supply

Fix the decreasing step (8). Put $F=f-j$, $M_i=L_i-j$ and $x=x_2$. Use the exterior character $V$, coefficient $A(h,P)$, dimension $d(P)$ and prices $\mathcal P$ of [the exterior estimate](Saddle.md#1-data-and-conclusion). There is just one block of later variables, even if some ranks or scales are far apart. The group is
$$
                  \mathcal G=\mathrm{GL}_1\times\mathrm{GL}_{k-2},
$$
with the scalar character $x$ and defining later letters $x_3,\ldots,x_k$. The first letter is 1. Write $\mathcal T=(1,x,x_3,\ldots,x_k)$ and $\mathcal H_u=\{x^v:|v|\le u\}$, empty if $u<0$. For clarity, $P(n,f)$ below is the ordinary multiplicity with lower rows unchanged and total $nf$. The letter $P$ without arguments denotes a residual weight.

### 3.1. Exact expansions

Here we recall [I Sections 1–2](../leading-interval/Insertion.md#11-two-forms-of-the-expansion) and give the bounds that change with rank. Write $\gamma$ for the positive excesses over $j$ below row $k$. At $j\ge3$ take also the reversed positive deficits $\eta$ through row $n$. We have $\eta=(j,\eta_-)$ where $\eta_-$ is used at the old endpoint. For $j=1$ use the height $H=\ell(\lambda)$ and account for the deficit column by a variable $y$. Define
$$
 h_0=
  \begin{cases}
     n-|\gamma|-|\eta|=N-(n-a)(j-1), & j\ge3,\\
     H-|\gamma|=N,&j=1 .
  \end{cases}
$$
Thus $h_0=N+O(\rho N)$. In particular $H\ge N$ for $j=1$. The total number of auxiliary boxes at the new endpoint is at most $n$ in both cases. All auxiliary shapes have first row $\le a^{91/100}$ eventually by (3), (4) and $\lambda_{k+1}\le r+d+a^{9/10}$.

Take auxiliary alphabets $P_1$ for $\gamma$ and, for $j\ge3$, $P_2$ for $\eta$. For $j\ge3$ compare $P(n,f)$ with $P(n-1,f+e)$. For $j=1$ compare
$$
               G=P(n,f)-P(n-1,f),\qquad E=P(n-1,f+e)-P(n-1,f).
$$
Use $e'=0$ or $e$ for the increase of the cap. The site spaces, each written as the product of its character in the auxiliary and leading letters, are

| Case | Choice of sites | Auxiliary letters | Leading letters |
| --- | --- | --- | --- |
| $j\ge3$ | exterior | $h_i[P_1]h_t[P_2]$, $l=i+t$ | $\mathcal H_{F+e'+t-i}$ |
| $j=1$ | exterior | $h_l[P_1]$ | $\mathcal H_{F+e'-l}$ |
| $j=1$ | multiset | $h_l[P_1]$ | $\mathcal H_{f+e'-l}$ |

Take exterior or symmetric powers of these spaces, respectively, for each count, totaling the outer degree. At $j=1$ the multiset sites also use $y$, whose requested degree is the outer degree minus $H$. In addition to $\Delta$ use the corrections
$$
 \begin{array}{ll}
 j\ge3:&
  \displaystyle\prod_{p\in P_1,\tau\in\mathcal T}(1-p/\tau)
  \prod_{h\in P_2,\tau\in\mathcal T}(1-h\tau)
  \prod_{p\in P_1,h\in P_2}(1-ph),\\[4pt]
 j=1:&
  \displaystyle\prod_{\tau\in\mathcal T}(1+y\tau)^{-1}
        \prod_{p\in P_1}\left((1+yp)^{-1}\prod_{\tau\in\mathcal T}(1-p/\tau)\right).
 \end{array}                                                                  \tag{9}
$$
Extract the specified Schur functions in the auxiliary alphabets and $x^M$ in the leading letters. This is the [mixed character identity](../mixed-center/Mixed.md) with the deficit column extracted at $j=1$ by the exterior specialization as in I. The auxiliary lengths together with the $k$ leading letters fit the respective outer degrees. In $G$ use the larger outer degree and omit the unit in the unmarked multiset, since removing one such unit gives precisely the term subtracted. In $E$ retain only terms with at least one genuinely new site.

### 3.2. Bookkeeping

Unmarked means $l=0$. Remove the unmarked exterior sites of degree at most $F$ into the common product $V$. The principal contribution is the term with trivial correction (9) in $P(n,f)$ at $j\ge3$, or in $G$ at $j=1$. Errors consist of the nontrivial corrections there, the whole old endpoint at $j\ge3$, and $E$ at $j=1$.

For a correction record its auxiliary degree $J_R$ and $y$ degree $f_R$ (zero if absent). Set $q_R=J_R+f_R$. Up to signs these are genuine characters when split by the three degrees in (9). Bound the auxiliary factors by tensor powers of individual labels in the appropriate alphabets, and the leading factors by at most $q_R$ tensor factors $\mathcal T$ or $\mathcal T^*$. This is inclusion as summands since both symmetric and exterior powers embed in tensor powers. There are at most $C_4^{q_R}$ choices for an absolute $C_4$ and the leading dimension is at most $k^{q_R}$. Every leading weight costs at least $-(1-\epsilon)q_R$ at every price in $\mathcal P$.

A high site is a newly available marked site, a new unmarked exterior site, or, in $E$, an unmarked multiset site at degree $f$ or higher. Let $s_I,f_I$ count the high marked exterior and multiset sites, $J_I$ their total auxiliary degree, $\delta_I=J_I-s_I$. Let $l_V,l_H$ count the high unmarked exterior and multiset sites. Write
$$
                l_{\rm hi}=s_I+f_I+l_V+l_H .
$$
In $E$ this is positive. All high sites have leading total degree $u\ge F+1-l$ and $u\le f+e+l$, with at most $e+1$ values at prescribed type and auxiliary degrees. At fixed $u$ and later total $d_*$ the leading space is $x^{u-d_*}\operatorname{Sym}^{d_*}\mathbb C^{k-2}$. For an upper bound we can use ordered tensor factors within each such class, and single auxiliary labels of the indicated colors. Denote by $D_{\rm hi}$ the sum of the $d_*$.

For common marked sites fix the counts by type and auxiliary degrees. Write $J_c$ for their total auxiliary degree, $s,f_c$ for the exterior and multiset counts, and $\delta_c=J_c-s\ge f_c$. At $j=1$ set $k_0=n-H-f_c$. The principal unmarked multiset is
$$
                       H^+_{k_0}=h_{k_0}[\mathcal H_f\setminus\{1\}].
$$
A negative requested size gives zero. For corrections in $G$ include $H^+_{k_0-f_R}$ into $x^{-f_R}H^+_{k_0}$ by adding copies of $x$. In $E$ the low multiset has size $k'=k_0-1-f_R-f_I-l_H$. Include $h_{k'}[\mathcal H_{f-1}]$ into $x^{-k_0}H^+_{k_0}$ by multiplying each letter by $x$ and padding by copies of $x$. These inclusions are equivariant because $x$ has its own scalar group. Include the shifts in the error character.

For the old endpoint at $j\ge3$ put $(l_0,s_0)=(j,j-1)$ and otherwise $(0,0)$. The unmarked exterior counts for principal and error, and the number of missing single labels, are respectively
$$
 \begin{gathered}
 h=h_0+\delta_c,\qquad h'=h+q_R+\delta_I+s_0-l_V,\qquad
 b_*=J_R+J_I+l_0\le 2(q_R+\delta_I+s_0)+s_I .                                 \tag{10}
 \end{gathered}
$$
Indeed each marked exterior site consumes one site and $l$ auxiliary labels. In the multiset case the reduction of the outer degree in $E$ cancels the reduction in requested $y$ degree. The correction consumes $J_R$ auxiliary labels and $f_R$ multiset places. In the other case restoring the missing row of the deficit adds $j$ labels and one outer place.

## 4. Positivity and the cost of an error

### 4.1. Reading the coefficient

For any representation $Z$ on the leading letters outside $V$, its contribution at exterior count $h'$ after applying the roots is
$$
            \sum_{P'} A(h',P')\,[V_M\otimes Z^*]_{P'},                       \tag{11}
$$
where $V_M$ is the irreducible of $\mathcal G$ of weight $M$ and brackets are multiplicities. Initially we allow all rational dominant types and signed coefficients $A$. To verify (11), multiply $[z^{h'}]V$ by the roots between different blocks, taking 1 and $x$ as their own blocks. The result is symmetric on the later letters, with Schur coefficients $A(h',P')$ by the remaining roots. Multiply by $Z$ and use reciprocity. A negative count gives zero.

If $V_\nu$ occurs in $V_\mu\otimes Z$, then $\nu-\mu$ is a weight of $Z$. Indeed in a highest vector take the component of smallest lowering height on the first factor. Raising there must kill that component, since no component of smaller lowering height can cancel it. Hence it uses the highest line. Thus we can write
$$
              P'=M-u_c-u_R
$$
with $u_c$ a nonnegative common weight, including any common unmarked multiset, and $u_R$ a weight of the correction, high sites and shift together. This applies both before and after the bounds by inclusions, with the shift omitted when no multiset has been changed.

### 4.2. Price inequalities

Set
$$
         D=\epsilon q_R+\delta_I+s_0+l_{\rm hi}W+D_{\rm hi}/R .
$$
For each error $D\ge\epsilon$. We claim that for every $t\in\mathcal P$
$$
            h'-h+t\cdot u_R\ge D/4000 .                                      \tag{12}
$$
Every high site costs at least $(F+1-l)t_2+d_* /(2000R)$, since $t_i-t_2\ge 1/(2000 R)$ for $i\ge3$ eventually. Summing subtracts $J_I t_2=(\delta_I+s_I)t_2$. The correction and possible $G$ shift together cost at least $-(1-\epsilon+t_2)q_R$. In $E$ the extra negative cost $k_0t_2$ occurs only when $l_{\rm hi}\ge1$ and $F+1-k_0\ge H-(n-a)\ge N/2$ by (8). Otherwise $F+1\ge N/2$ as well. Hence for each high site we have at least $W/20$ before subtracting at most $1+t_2$ per site from $l_V$ and $s_I t_2$. Use $W\to\infty$, $t_2=o(\epsilon)$, and (10). The same lower bound holds without alterations for omitted shifts. In a principal term put $u_R=0,h'=h,D=0$.

Take a nonzero term in (11), and a minimizing price $p$ for $L$ in nondecreasing order, possible by rearrangement. By [Lemma 1](Saddle.md#1-data-and-conclusion) it belongs to $\mathcal P$. In some term of the original monomial expansion of $\Delta V$ the requested exponent occurs. Each root has nonnegative price, so $h'\le p\cdot P'+\mathcal L(p)$ by counting distinct monomials. Using $M\le L$ and (12) yields
$$
           \delta_c+p\cdot u_c+D/4000\le\mathcal C(L)-h_0=O(\rho N).           \tag{13}
$$
We record carefully what this implies. The common weight and the high-site weights together have total price $O(\rho N)$. For the latter assertion return to the inequality before (12), keep the entire high-site price, and use that $q_R$ offsets the correction and any $G$ shift, $l_V=O(\rho N)$ and $k_0p_2=O(\Lambda^2)$ when used. By (2) of the exterior estimate,
$$
       \min_i p_i L_i\gtrsim N\Lambda^{-1/10}/k\gg\rho N.
$$
For the correction itself use **unweighted** sizes. Each coordinate has absolute change at most $q_R=O(\rho N/\epsilon)=o(a/\Lambda^{1/10})$. A multiset shift of size $O(a)$ acts only on the second coordinate, which has size $B\gg a$. Thus, uniformly,
$$
              P'_i\sim L_i,\qquad h,h'\sim N,\qquad
                          b_*=O(\rho N/\epsilon).                             \tag{14}
$$
In particular $h'F-\sum P'_i>P'_2$ eventually since $B=o(aN)$. The ordered later rows in (11) now give a legal full label. Weyl extraction from $\bigwedge^{h'}(\operatorname{Sym}^F\mathbb C^k)$ shows $A(h',P')\ge0$. This justifies the bounds by representation inclusions, which could have failed for a signed residual coefficient. It also proves nonnegativity term by term in the principal contribution.

### 4.3. Replacing the missing labels

Use the space of individual scalar monomials
$$
         U=\langle 1,x,\ldots,x^u\rangle,\qquad
              u=\left\lfloor\epsilon B/(10^6 N)\right\rfloor,\qquad d_U=u+1 .
$$
It fits every common singleton exterior alphabet. Indeed $B/N=o(a)$ and $F\sim a$. We have $d_U\gtrsim a/\Lambda^3$, and every weight costs at most $\epsilon/10^5$ throughout $\mathcal P$. Each auxiliary shape has first row $o(d_U)$ by Section 3.1. This last estimate will permit many copies of a given scalar degree across different labels.

Let $\mu=M-u_c$ be any contributing intermediate type in (11), so $P'=\mu-u_R$ with $A(h',P')>0$. For any $b_*$ individual weights of $U$ with sum $u_*$, put $P=\mu-u_*$. Then $P_i\sim L_i$ by (13)–(14), since $p\cdot u_*\le\epsilon b_*/10^5=O(\rho N)$, and the later block is unchanged. Also $P\le M\le L$ and $h\ge h_0$, so $\mathcal C(P)-h\le O(\rho N)$. From (10), (12) and the choice of $U$,
$$
     h'-h+t\cdot(P-P')\ge D/8000\qquad(t\in\mathcal P).                         \tag{15}
$$
Indeed $\epsilon b_*\le 3D$ eventually. The absolute shift bound in (3) of the exterior estimate holds with a fixed power of $\Lambda$. To see this use $q_R\le D/\epsilon$, $D_{\rm hi}\le RD$, (10), and the total high leading degree bound $(f+e)l_{\rm hi}+J_I$. The scalar shift and each added power are at most $O(a)$. Therefore [Lemma 2](Saddle.md#1-data-and-conclusion) gives uniformly for a fixed $c>0$
$$
      A(h,P)>0,\qquad
           A(h',P')/d(P')\le e^{-cw_0D}A(h,P)/d(P).                           \tag{16}
$$

## 5. Summing the replacements

We detail the dimension comparison because a loss of order $\exp(k\log a)$ for each error would spoil (16).

### 5.1. Path counts and trace

For each auxiliary color separate the common marked exterior sites of degree one on $U$. For $l$ such choices use the exterior Cauchy identity
$$
       \bigwedge^l(P_i\otimes U)=\bigoplus_{\alpha_i\vdash l}
                      \mathbf S_{\alpha_i}(P_i)\otimes\mathbf S_{\alpha_i'}U,
$$
where a prime denotes transposition. Fix a summand for each color and put $C_{\boldsymbol\alpha}=\bigotimes_i\mathbf S_{\alpha_i'}U$. All other common auxiliary characters can be decomposed with their leading multiplicity spaces kept intact. Write $F_0$ for the corresponding remaining leading factor, including $H^+_{k_0}$ when present. Counts here are fixed outside the separated spaces. Adding individual labels to these spaces changes $J_c$ and $s$ equally, leaving $\delta_c$ and $h$ unchanged.

The correction and high auxiliary factors are bounded by the single labels of their colors as above. At the old endpoint for $j\ge3$ also tensor with $j$ individual labels of the second color. This bounds the old multiplicity by the multiplicity at the new shapes since $\eta_-\subseteq\eta$ and at least one path adds those boxes. In total there are $b_*$ new labels. Apply Pieri to the separated $\alpha_i$, adding $b_i$ labels to each for a total of $b_*$. The endpoint $\tilde\alpha_i$ has a factor $f^{\tilde\alpha_i/\alpha_i}$, the number of standard tableaux of the skew shape. We can work in symmetric functions in the auxiliary letters. Only endpoints contained in the requested auxiliary partitions contribute. Therefore all their transposes fit the $d_U$-dimensional space. With these endpoints the auxiliary multiplicities are those of the principal term, up to the path factors.

For fixed data and a single path let $Z_R$ be the leading error representation, including the shift. The two leading quantities to compare are
$$
 \begin{aligned}
   &\sum_{P'} A(h',P') [V_M\otimes F_0^*\otimes C_{\boldsymbol\alpha}^*
                                                  \otimes Z_R^*]_{P'},\\
   &\sum_P A(h,P)[V_M\otimes F_0^*\otimes C_{\tilde{\boldsymbol\alpha}}^*]_P.
 \end{aligned}                                                                \tag{17}
$$
The first is at most the second times
$$
           e^{-cw_0D}\dim Z_R\,
                       \frac{\dim C_{\boldsymbol\alpha}}{\dim C_{\tilde{\boldsymbol\alpha}}}.
                                                                                \tag{18}
$$

Here is a verification specialized to the scalar $U$. Choose a transposed Pieri inclusion of $C_{\tilde{\boldsymbol\alpha}}^*$ into $C_{\boldsymbol\alpha}^*\otimes(U^*)^{\otimes b_*}$ and let $Q$ project orthogonally to this copy. Regard each color as having its own full unitary group on $U$, with invariant inner products. The partial trace of $Q$ over the $b_*$ new factors is scalar on $C_{\boldsymbol\alpha}^*$ by irreducibility, equal to $\dim C_{\tilde{\boldsymbol\alpha}}/\dim C_{\boldsymbol\alpha}$ by the trace.

Decompose $V_M\otimes F_0^*\otimes C_{\boldsymbol\alpha}^*$ into its $\mathcal G$ isotypic spaces $Z_\mu$ and restrict to the compact group. The first line of (17) is the sum over $\mu$ of the trace on $Z_\mu\otimes Z_R^*$ of the operator of value $A(h',P')/d(P')$ on each type. The second is a trace with $Q$ and the operator of value $A(h,P)/d(P)$, with identity extensions understood. These commute. Each contribution to the latter trace after compression to the first-factor space $Z_\mu$ is nonnegative by Section 4.2 on the range of $Q$. For any $\mu$ contributing positively to the first line, all types on $Z_\mu\otimes(U^*)^{\otimes b_*}$ have the form in Section 4.3. Thus the second trace there is bounded below by the minimum of $A(h,P)/d(P)$ on these types times
$$
           \dim Z_\mu\,\frac{\dim C_{\tilde{\boldsymbol\alpha}}}
                                   {\dim C_{\boldsymbol\alpha}}
$$
by the partial trace. The first trace there is at most the maximum of $A(h',P')/d(P')$ times $\dim Z_\mu\dim Z_R$. This proves (18) by (16), including when $b_*=0$.

### 5.2. Cost of all paths

For each endpoint $\tilde\alpha$ of size $\tilde l$ and $b$ additions of one color, hook-content and branching give
$$
 \sum_{\substack{\alpha\subseteq\tilde\alpha\\|\alpha|=\tilde l-b}}
       f^{\tilde\alpha/\alpha}
           \frac{\dim\mathbf S_{\alpha'}U}{\dim\mathbf S_{\tilde\alpha'}U}
 \le\frac{(\tilde l)_{\downarrow b}}{(d_U-\tilde\alpha_1)^b}
 \le\Lambda^{5b}                                                              \tag{19}
$$
eventually, with the empty product one. In fact every new factor for a transposed box in the content product is at least $d_U-\tilde\alpha_1$. The remaining sum uses $\sum f^\alpha f^{\tilde\alpha/\alpha}=f^{\tilde\alpha}$. We used $\tilde l\le n$, $d_U\gtrsim a/\Lambda^3$ and $\tilde\alpha_1=o(d_U)$. This is where a restriction on $\tilde l$ itself would be too costly.

For a given principal summand and error data the counts outside the separated spaces, the auxiliary multiplicities there and the multiset factor are unchanged. The smaller separated counts are recovered by subtracting $b_i$. Hence (19) accounts for all paths and predecessors without an additional sum over common sites. Its total cost is absorbed in (18), since $\epsilon b_*\le3D$ and $w_0\epsilon\gg\log\Lambda$. Decrease $c$ by a fixed factor in the exponential from now on.

### 5.3. High sites and final comparison

Sum the corrections with their dimensions by
$$
             \sum_{q_R\ge0}(C_4 k e^{-cw_0\epsilon})^{q_R}=1+o(1).
$$
The positive part is $o(1)$ by (7). For each high site of auxiliary degree $l$ there are at most $l+1$ color splits and a bounded number of types. Its contribution to $\delta_I$ is at least $(l-1)_+$. Summing over $l$ with the remaining penalty costs a bounded constant. The later dimensions sum at each fixed total degree to at most
$$
     \sum_{d_*\ge0}\binom{k-3+d_*}{d_*}e^{-cw_0d_*/R}
             =(1-e^{-cw_0/R})^{-(k-2)}
             \le\exp(O(k\log\Lambda)).
$$
The scalar degree is determined. Hence after the at most $e+1$ choices of level, the sum of the one-site bounds is
$$
             O(e+1)\exp\big(O(k\log\Lambda)-cw_0W\big)=o(j+1)                 \tag{20}
$$
by (7) and (8). With level fixed each individual class costs $o(1)$ uniformly.

Use one class for each choice of type, auxiliary split, total degree and later degree. The direct sum formula for powers has one term per occupation list. Within each class we bounded by tensor powers, so the product of geometric series bounds the total. Its logarithm is at most twice the sum of the one-site bounds eventually. Thus for $j=1$ the nonempty part is $o(1)$, as required for $E$. At $j\ge3$ the old endpoint still has its factor $e^{-cw_0(j-1)}$, so even including all high choices the cost is $o(1)$. At the new endpoint all errors have a nontrivial correction and no high site.

If $P_0\ge0$ denotes the principal sum, we have proved
$$
 \begin{array}{ll}
 |G-P_0|+|E|\le o(1)P_0,& j=1,\\
 |P(n,f)-P_0|+P(n-1,f+e)\le o(1)P_0,& j\ge3 .
 \end{array}
$$
These estimates hold also when $P_0=0$ because any positive error in the majorant would supply a positive principal summand by (17)–(18). In either case a strictly decreasing step is impossible, completing the proof of Theorem 1. $\square$
