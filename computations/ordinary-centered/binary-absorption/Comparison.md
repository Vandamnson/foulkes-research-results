# A comparison by allocating ordinary partition coefficients

Local research draft, 16 December 2026. Independent review pending. In characteristic zero take $b\ge a$, $\lambda=(ab-m-p,m,\nu)\vdash ab$, $p=|\nu|$ and $s=\ell(\nu)$. Zero parts are omitted. Put
\[
   S=[s_\lambda]h_a[h_b],\qquad T=[s_\lambda]h_b[h_a].
\]

**Theorem for review.** If $a$ is sufficiently large and
\[
  p\le a/32,\qquad
            \frac a{\sqrt m}\ \ge\ 200(s+\log a),                     \tag{1}
\]
then $T\ge S$. Take the left side as infinite if $m=0$. In this range (4) below gives a uniform relative estimate with a nonnegative leading term, including exact equality if it vanishes. The threshold in $a$ has not been computed.

For example, take $m=2a$, $s=\lfloor a^{9/20}\rfloor$ and $\nu$ a rectangle of height $s$ and width $\lfloor a^{11/20}/100\rfloor$. This gives $p\sim a/100$ with a power of $a$ many rows. More generally, when $m=O(a)$ one can take a sufficiently small constant times $\sqrt a$ rows and a sufficiently small constant times $a$ boxes. There is no lower bound on the gap $b-a$.

## 1. Positive comparison series

Use $Y$ for the character alphabet of $V$ of dimension $s$, $u$ for the second letter and $X=(u,Y)$. All extractions are made in bounded $Y$-degree. We use the [singleton decomposition](../growing-height/Singleton.md) and give the details here. Define
\[
 \begin{aligned}
 Q_f(z)&=\prod_{1\le|\alpha|\le f}(1-zX^\alpha)^{-1},
   &Q_f^\circ(z)&=(1-zu)Q_f(z),\\
 W&=(1-u)\prod_i(1-Y_i),& D&=\prod_i(1-Y_i/u),\\
 A_j&=[z^j]Q_a(z),
   & B_j&=[z^{\le a}]\bigl(Q_j(z)-Q_{j-1}(z)\bigr).
 \end{aligned}
\]
Here $[z^{\le a}]$ sums the indicated coefficients. Weyl extraction with first letter set to 1 gives
\[
 T-S=\sum_{a<j\le b}[u^m s_\nu(Y)]\,DW(A_j-B_j).                    \tag{2}
\]
Indeed the total degree fixes the exponent of the first letter. The term with no other letter fills all unused places. Subtract the common term with count and degree both capped by $a$ to obtain (2).

Write $\mathcal S[F]$ for the character of the symmetric algebra on a graded representation of character $F$. With $h_r=h_r(Y)$ put
\[
 \begin{aligned}
 P_i &=\prod_{d\ge i}(1-u^d)^{-1},\qquad H_i=\mathcal S[u^i h_1],\\
 \mathcal A&=\prod_{i\ge1} H_i\prod_{r\ge2,\,i\ge0}\mathcal S[u^i h_r],
                  &\mathcal E&=\prod_{r\ge2}\mathcal S[u^{-1}h_r].
 \end{aligned}
\]
Thus $P_1$ counts ordinary partitions, and $P_2$ excludes parts of size one. In (2) temporarily use the replacements
\[
 \begin{aligned}
   u^{-j}\widetilde A_j&=Q_\infty^\circ(u^{-1})
            =P_1\mathcal A H_0H_{-1}\mathcal E,\\
   u^{-j}\widetilde B_j&=Q_\infty(1)D^{-1}
            =P_1\mathcal A H_0H_{-1}.
 \end{aligned}
\]
All negative powers are bounded below at fixed $Y$-degree. The factors $H_0,H_{-1}$ cancel with the corresponding Weyl factors. As $(1-u)P_1=P_2$, these replacements yield
\[
 \begin{aligned}
  L_j&=[u^{m-j}s_\nu]P_2\mathcal A(\mathcal E-1)\ \ge 0,\\
  L&=\sum_{a<j\le b} L_j .                                         \tag{3}
 \end{aligned}
\]
All displayed coefficients in (3) are nonnegative by their representation interpretation.

We prove, for $b>a$, $a<m\le a^2$, $p\le a/32$, $s(s+1)\le a/8$ and all sufficiently large $a$, that
\[
          |T-S-L|\ \le\ C a^{30}4^s e^{-a/(3\sqrt m)}L_{a+1}.       \tag{4}
\]
This implies (1) since the multiplier tends uniformly to zero. If $b=a$ both differences and $L$ vanish. If $\nu$ is empty or a column, (3) vanishes by horizontal Pieri, and the exact difference vanishes by [binary column cancellation](../binary-asymptotics/Growing-tails.md), Section 3, whose product identity holds for all $a,b$. For $m\le a$ and $p\le a/32$ we use the exact support bound (6) below, which gives $T-S=L$.

## 2. Schur-positive bounds on the two errors

Order characters coefficientwise in the basis $u^d s_\eta(Y)$ through $Y$-degree $p$. Write $\preceq$ for this order. Put
\[
         R=\sum_{d\ge a-p}u^d\sum_{l=0}^p h_l .
\]
For $p<a$ and $j>a$ we claim
\[
 \begin{aligned}
 0&\preceq u^{-j}(\widetilde A_j-A_j)
                  \preceq 2R P_1\mathcal A H_0H_{-1}\mathcal E,\\
 0&\preceq u^{-j}(\widetilde B_j-B_j)
                  \preceq 2R P_1\mathcal A H_0H_{-1}.              \tag{5}
 \end{aligned}
\]

For the first bound,
\[
           u^{-j}A_j=\sum_{c=0}^j u^{-c}[z^c]Q_a^\circ(z).
\]
This keeps the shifted generators $u^{i-1}h_r$ with $1\le i+r\le a$, excluding $(i,r)=(1,0)$, at count at most $j$. A term omitted by the degree cutoff has a generator with $i+r>a$, hence $i-1\ge a-p$. Mark and remove one such generator. This gives an upper bound by one copy of $R$ times the full product. In detail, decompose by generator occupancies, use the first offending type in a fixed order and polarize one occurrence. The map on each positive occupancy $c$ is injective since multiplication back acts by $c$. For the marked type and remaining occupancies the original occupancies are unique.

At count $>j$ at most $p$ generators involve $Y$, leaving at least $a-p$ pure parts. Conjugation of the pure partition gives one of the same weight with a part at least $a-p$. Mark its largest part and remove it. The $l=0$ part of $R$ suffices for this bound. Taking the sum of the two bounds proves the first line of (5).

For the second line, through degree $p<j$ one has $h_j(u,Y)=u^jH_{-1}$, so $\widetilde B_j$ is a distinguished degree-$j$ generator times an unrestricted residual multiset of nonempty generators. The subspace with residual count at most $a-1$ and every residual degree $<j$ agrees exactly with the summand of $B_j$ having just one degree-$j$ generator. The rest of $B_j$ has at least two of degree $j$. Polarizing one occurrence in the entire degree-$j$ layer embeds this part in the complementary space of $\widetilde B_j$, leaving another degree-$j$ generator. Thus the discrepancy is nonnegative and bounded by the distinguished factor times the residual terms of count at least $a$ or containing a degree at least $j$. The same pure partition conjugation handles the count. For the high degree mark a generator $u^i h_r$ with $i+r\ge j$, whence $i\ge a-p$. This proves (5).

For absolute errors replace $DW$ by
\[
                  (1+u)\sum_{l=0}^s e_l(Y)
                                \sum_{t=0}^s u^{-t}e_t(Y).
\]
All subsequent products preserve Schur order. Both majorants after multiplication by $u^j$ have $u$-degree at least $j+(a-p)-p$. Indeed the sum of all negative exponents is bounded in magnitude by total $Y$-degree. In particular
\[
                 m<2a+1-2p \quad\Longrightarrow\quad T-S=L          \tag{6}
\]
for $p<a$, with no height restriction.


## 3. Reallocating the auxiliary factors

Assume now the hypotheses of (4), $\nu_1\ge2$. Write $\mathsf p(n)=[u^n]P_1$, $g(n)=[u^n]P_2$, and
\[
                  F_r=[u^r s_\nu]\mathcal A(\mathcal E-1).
\]
Expand (5) and the unsigned Weyl factors. Write $\mathcal E$ as $1+(\mathcal E-1)$ and denote the chosen summand by $J$. With the overall fixed factors 2 from (5) suppressed, each summand in the absolute error bound is
\[
 \mathsf p(n)[u^U s_\nu]\, h_l h_f h_g e_v e_t\mathcal A J,
 \qquad U=m-j-d-n-w+g+t .                                         \tag{7}
\]
Here $d\ge a-p$, $l$ comes from $R$, $f,g$ are the degrees in $H_0,H_{-1}$, $w\in\{0,1\}$, $v,t\le s$ and $n\ge0$. The index $g$ in $h_g$ is distinct from the function $g(n)$. Only $l+f+g+v+t\le p$, $U\ge-p$ matter, so $j,d,n\le m+2p\le 2a^2$ and $U\le m+p$. There are $O(a^{11})$ possible tuples, uniformly in $b$.

Apply [the polynomial injections](Minors.md) in the following order.

* First absorb the three complete symmetric inputs, increasing the grade by at most $3(p+1)$.
* Absorb the two exterior inputs, increasing the grade by at most $s(s+1)$ and using at most $4^s$ copies. Both steps preserve $J$.
* If $J=\mathcal E-1$, the desired factor is already present. If $J=1$, separate the resulting grades $q$ in $\mathcal A$. Each is between zero and $2a^2$ for sufficiently large $a$. By Section 3 of [Minors](Minors.md) we can expose $h_2$ on the $\nu$-isotypic space at cost at most $p+1$ in grade and $O(a^4)$ copies per $q$. Place it in $u^{-1}h_2\subset\mathcal E-1$. This argument uses the hypothesis $\nu_1\ge2$.

The injections are into direct sums. Counting all choices of $q$ separately gives the bound
\[
     [u^U s_\nu]h_l h_f h_g e_v e_t\mathcal A J
       \ \le\ C4^s a^6\sum_{r\le U+4(p+1)+s(s+1)} F_r.             \tag{8}
\]
There is no lower tail beyond $r=-p$.

## 4. Pure partitions pay for the remaining copies

For any $r$ on the right of (8) with $F_r\ne0$, put $N=m-a-1-r$. Direct substitution yields
\[
 \begin{aligned}
 N&\ge n+(j-a-1)+a-6p-s(s+1)-4\ \ge n+a/2,\\
 N&\le m+p\le2m .
 \end{aligned}                                                       \tag{9}
\]
The term $g(N)F_r$ occurs in $L_{a+1}$. For $N\ge2$ we have
\[
                          g(N)\ge\mathsf p(N-2)/(N+1).
\]
Indeed remove the $x$ ones from a partition of $N-2$ and add a prescribed collection of twos and threes of total weight $x+2$. Recording $x$ makes this reversible. By the [Hardy–Ramanujan estimate, DLMF (27.14.8)](https://dlmf.nist.gov/27.14.E8),
$\mathsf p(n)$ is bounded above and below by absolute positive constants times $\exp(K\sqrt n)/(n+1)$ for every $n\ge0$, with $K=\pi\sqrt{2/3}$. Since
\[
        K(\sqrt{N-2}-\sqrt n)
           \ge K\frac{a/2-2}{2\sqrt{2m}}\ge \frac a{3\sqrt m}
\]
for large $a$, the comparison is
\[
              \mathsf p(n)\le C a^4 e^{-a/(3\sqrt m)}g(N).          \tag{10}
\]
For each tuple in (7) sum (10) times $F_r$ over the range in (8), obtaining at most $C a^4 e^{-a/(3\sqrt m)}L_{a+1}$. Finally use (8) and the polynomial number of tuples. This proves (4) with room in the power of $a$. The proof never divides by $L$ or assumes that $L_{a+1}>0$.

## 5. A strictness criterion

Suppose (1) holds, $b>a$, $\nu_1\ge2$ and $a$ is sufficiently large. Choose any horizontal two-strip $\nu/\eta$ and let $d(\eta)=\sum_i i\eta_i$. Then
\[
                   m-a-d(\eta)\in\{0,2,3,\ldots\}
                       \quad\Longrightarrow\quad T>S.              \tag{11}
\]
Indeed use $u^{-1}h_2$ in $\mathcal E-1$ and $s_\eta$ from the linear generators in $\mathcal A$. At grade $d(\eta)$ the latter occurs by taking the $\eta_i$th symmetric power of the $i$th copy and applying Pieri row by row. The remaining grade is supplied by $P_2$. Thus $L_{a+1}\ge1$, and (4) or (6) gives the result. This is only a sufficient test.

