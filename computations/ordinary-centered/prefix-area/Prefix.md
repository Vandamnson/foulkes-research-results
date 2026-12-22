# Prefix sums in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The argument and the earlier drafts it uses await independent mathematical review. There is no formal verification. The unrestricted comparison remains open.

## 1. Main result

For $b\ge a$ let $\lambda=(ab-B-p,B,\nu)$ be a partition of $ab$ and set
$$
  c_\lambda=[s_\lambda](h_b[h_a]-h_a[h_b]),\qquad
       p=|\nu|,\quad P_j=\sum_{i=1}^j\nu_i,\quad w=\nu_1 .
$$
Pad with zeros, including for the empty tail. We work in characteristic zero.

**Theorem 1.** Fix $0<\epsilon\le1$. For all sufficiently large $a$ and all $b\ge a$,
$$
       \boxed{\quad p+P_{34\lceil4B/(\epsilon a)\rceil}
                         \le(2-\epsilon)a\quad\Longrightarrow\quad c_\lambda\ge0 .\quad}       \tag{1}
$$
There is no height restriction. The theorem allows a positive fraction of $a$ in the third row when there are sufficiently few other large parts. For example, it covers every sequence with $B=o(a^2)$, $p/a\to 3/2$ and $w=o(a^2/B)$ for $B>0$. It also covers all bounded widths $w$ with $p\le(2-\epsilon)a$ eventually, by using the preceding second row theorem when $B$ is of quadratic size and decreasing $\epsilon$ in (1) otherwise. No numerical onset is obtained.

[Theorem 3](Prefix.md#8-an-exact-finite-interval) gives a separate finite comparison through the first two corrections to a coefficient formula. It requires no lower bound on $a$.

Here is the more precise asymptotic assertion. Put $H=\log a$.

**Theorem 2.** Suppose $b>a$, $a\to\infty$, $L=a/\sqrt B\to\infty$, $L\le H^2$. Suppose there is a real number $\Delta$ at each index such that
$$
 \begin{gathered}
          \sqrt B\,\log^2 L\le\Delta\le a/4,\qquad
                   D=\lceil B/\Delta\rceil,\qquad
                          p+P_{34D}\le 2a-4\Delta .                            \tag{2}
 \end{gathered}
$$
Then eventually $c_\lambda\ge0$. Section 7 gives a relative formula, including exact zeros. For $w\ge2$ it yields the first positive difference at the threshold (4) below whenever that index is in the stated range.

We use [A linear area bound](../linear-area/Area.md), called A, and [The area below two rows](../nearly-linear/Margin.md), called M. The latter gives $p\le(1-\epsilon)a$ at arbitrary height. [Counting occupied factors](../generator-count/Count.md) reaches $p\le(2-\epsilon)a$ for heights below the first two rows at most $a/H^3$. The new argument gives another way to cross $p=a$. It also works when $p/a$ tends to two from below.

**Deduction of Theorem 1.** On a sequence of failures the diagonal is excluded, and [the quadratic second row theorem](../quadratic-second/Second.md#1-result-and-outline) gives $B=o(a^2)$. Since $p\le2a$, [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) gives $B>a^2/(10^7H)^2-2a\ge a^2/H^4$ eventually. Now take $\Delta=\epsilon a/4$ in (2). The lower bound for $\Delta$ holds since $(\log L)^2/L\to0$. This proves (1). The two asymptotic inputs in this deduction are not needed for Theorem 2.

**Method.** The exterior factors in binary Weyl extraction can involve columns of unbounded height. Imposing a cutoff on the number of factors while counting these exterior letters can be expensive. Instead we treat the three parameters of the interpolated expression as independent formal variables and truncate in their total degree. This makes sense even for the apparent singular denominators at long lists. The first few rows of $\nu$ bound the number of singleton factors that can occur at a small scalar grade. The same rows control the extra factors created while removing the exterior series. Only after this second bound do we restore the denominators at the coefficient radius.

## 2. Lists and the initial grade

Use a transverse alphabet $X$, a scalar variable $q$, and
$$
 \begin{gathered}
       H(X)=\sum_{i\ge0}h_i(X),\qquad H_+=H-1,\qquad H_2=H_+-h_1,\qquad
       Y=X/q,\qquad \mathcal S[F]=\sum_{n\ge0}h_n[F].
 \end{gathered}
$$
We use $H$ without an alphabet for $\log a$ in estimates. For a list of partitions $\rho=(\rho_i)_{i\ge1}$ write
$$
 \begin{aligned}
    n(\tau)&=\sum_{i\ge1}(i-1)\tau_i,\qquad
    E_\rho=|\rho_1|+\sum_i n(\rho_i),\qquad
    D_\rho=\prod_{i,\square\in\rho_i}(1-q^{h(\square)})^{-1},\\
   A_{\rho,m}&=[s_\nu]\,h_m[H_2]\prod_i s_{\rho_i}[h_i(X)],\qquad
   J_{\rho,m}=m+\sum_i|\rho_i|,\qquad K=B-a-1+m-E_\rho .
 \end{aligned}                                                                    \tag{3}
$$
Here $h(\square)$ denotes hook length. In main terms $m\ge1$ and $A_{\rho,m}>0$, so $2m+\sum i|\rho_i|\le p$. Every occupied index $i$ is at most $w$. Indeed $s_{\rho_i}[h_i]$ embeds in a tensor power of $h_i$ and the horizontal strip rule applies.
For $w\ge2$ put
$$
                        B_0=a+1+\min_{A_{\rho,m}>0,\ m\ge1}(E_\rho-m).            \tag{4}
$$
A horizontal two-strip and the remaining singleton shape give a positive multiplicity.

**Prefix estimate.** Consider an occurrence of $s_\nu$ in a product containing $s_{\alpha_1}(X)$ and $k$ individual rows of total size $W$. Assume all other factors are Schur-positive. Then
$$
             |\alpha_1|+W\le P_{k+2D}+n(\alpha_1)/(2D).                          \tag{5}
$$
Indeed multiply the indicated factors first. The intermediate partition is contained in $\nu$, and adding the $k$ horizontal strips increases each column height by at most $k$. Its area below row $k+2D$ is bounded by the area of $\alpha_1$ below row $2D$. This is at most $n(\alpha_1)/(2D)$. In fact one can replace the denominator by $4D-1$. For a column of height $y>2D$ the difference $\binom y2-(4D-1)(y-2D)$ is $(y-4D)(y-4D+1)/2\ge0$.

Suppose the other factors consist of $N$ generators of sizes at least two, possibly collected into symmetric powers or Schur functors, and possibly further factors that will not be counted. Write $E\ge n(\alpha_1)$. For $k\le32D$ put $j_\ast=|\alpha_1|+N+W$. By (2) and (5),
$$
     j_\ast\le\frac{p+|\alpha_1|+W}{2}
                   \le a-2\Delta+\frac{E}{4D},\qquad
                   w\le a-2\Delta.                                              \tag{6}
$$
For the second inequality on $w$ use $w\le p$ and $w\le P_{34D}$. The estimate on $j_\ast$ counts every box of each individual row. No bound on the number of boxes in uncounted exterior factors is required.

## 3. A formal truncation before differentiation

For now take $U,V,x$ independent of $q$ and assign each degree one. The parameter $UV$ has degree two. Work in total transverse degree at most $p$ with Laurent series in $q$ as coefficients. Put
$$
 \begin{gathered}
    (u)_j^-=\prod_{v=0}^{j-1}(1-uq^{-v}),\qquad
    \mathcal L(z^j)=L_j=\frac{(U)_j^-(V)_j^-}{(UV)_j^-(x)_j^-},\\
    P(z)=\mathcal S\left[z\frac{H_+(X)-xqH_+(Y)}{1-q}\right],\qquad
    G=\prod_{i=1}^a\frac{1-q^{b+i}}{1-q^i},\qquad d=b-a .
 \end{gathered}                                                                  \tag{7}
$$
The symbol $P(z)$ is a series, separately from the prefix $P_j$. In a plethysm $x$ is a single letter. The factor $G$ is independent of the three formal parameters. Write $[\,\cdot\,]_{\le D}$ for truncation in those parameters. We claim that $c_\lambda$ is exactly the coefficient of $q^B s_\nu$ in the value at $x=U$ minus the value at $x=V$ of
$$
            \frac{(1-q)G}{H(X)H(Y)}\,\big[\mathcal L[P(z)]\big]_{\le D},          \tag{8}
$$
after $U=q^a,V=q^b$, for all sufficiently large indices in (2).

**Cauchy expansion.** Use $u_i=0$ for all $i$ in $P(z)$. In $A(z)=P(z)/H(zX)$ we shall use $u_1=1$ and $u_i=0$ for $i\ge2$. With $E=\sum_i n(\alpha_i)+u_1|\alpha_1|$ the scalar coefficient of $\prod_i s_{\alpha_i}[h_i(X)]$ and $z^{\sum|\alpha_i|}$ in this expansion is
$$
 \begin{aligned}
    F_\alpha&=\prod_i s_{\alpha_i}\left[\frac{q^{u_i}-xq^{1-i}}{1-q}\right]
                           =q^E D_\alpha Q_\alpha,\\
    Q_\alpha&=\prod_{i,\square\in\alpha_i}
                            (1-xq^{1-i-u_i+c(\square)}).
 \end{aligned}                                                                  \tag{9}
$$
Here $c(\square)$ is the column number minus the row number. This is the principal specialization calculation in [M, Section 2](../nearly-linear/Margin.md#2-the-exact-expansion).

For a list with $j=\sum|\alpha_i|$, apply (6) with $k=W=0$ and $N=\sum_{i\ge2}|\alpha_i|$. In (8) the exterior factors are two signed sums of columns. For every choice of their lengths use the unsigned columns in (5), leaving both uncounted. Thus $j\le a-2\Delta+E/(4D)$. The largest downward shift per unit of formal degree in $Q_\alpha L_j$ is at most
$$
                 \max(j,w)+\sqrt{2a}
                       \le a-2\Delta+E/(4D)+\sqrt{2a}.                          \tag{10}
$$
Indeed the shift of a numerator of (9) is at most $i+\ell(\alpha_i)$, and $\min(i,\ell(\alpha_i))\le\sqrt{p}$ since $i|\alpha_i|\le p$. Each of $i,\ell(\alpha_i)$ is bounded by $\max(j,w)$. The expansion of a moment denominator is geometric, with shift at most $j$ per degree.

After specialization, including $x=(1-s)V+sU$ for any $0\le s\le1$, a homogeneous term of degree $v\le D$ starts at a power of $q$ at least
$$
      E(1-v/(4D))+(2\Delta-\sqrt{2a})v-p .                                      \tag{11}
$$
The last allowance is for the exterior factors. We have $p=O(a)=o(B)$, $\sqrt a=o(\Delta)$ and $B\le D\Delta$. Thus $E>2B$ cannot contribute. For $E\le2B$ we have $j\le a-3\Delta/2$ and every upper factor in (10) after substitution has its subtracted term starting at an exponent at least $5\Delta/4$ eventually. Truncating after degree $D$ now loses nothing through $q^B$ even if all the exterior shifts are used.

**Checking the two true endpoints.** At either endpoint only indices $i\le w<a$ are relevant. With inner degree $f$ each such generator has scalar levels $0$ through $f-i$. Its list contributes from grade $E$ onward by (9) at $x=q^f$. If a component has too many rows to fit in the available levels the specialization vanishes. Hence a true contributing list must have $E\le B+p<2B$ as well. For those lists $j<a$ and the endpoint moments are regular. At $x=U$, $G L_j$ counts the rectangle with sides $a,b-j$, and at $x=V$ it counts the rectangle with sides $b,a-j$. These are exactly the unused pure factors. Binary Weyl extraction gives (8). This argument avoids evaluating the untruncated $L_j$ on lists reaching $j=a+1$, where $x=q^a$ would give a zero denominator.

## 4. The second use of the prefix

Differentiate (8) with respect to $x$ before specializing and integrate on $x=(1-s)V+sU$, $0\le s\le1$. This is a polynomial identity. As in [A, equations (5)–(10)](../linear-area/Area.md#2-interpolation-with-fixed-columns), the integrand after specialization has outside factor $q^{a+1}(1-q^d)G$ and the remaining expression is
$$
 \begin{aligned}
  &\left[\frac{\mathcal L[P(z)C(z)]}{H(X)H(Y)}\right]_{\le D-1},\\
 C(z)&=\sum_{k\ge1} f_k x^{k-1}
            \left(\frac{P(z/q^k)}{P(z)}-1-z^k H_+(Y^k)\right),
      \qquad f_k=\frac{q^{k-1}(1-q)}{1-q^k}.
 \end{aligned}                                                                  \tag{12}
$$
Individual letters are raised to the $k$th power in $Y^k$. The cap degree drops by one on differentiation. The full identity used here holds as a power series in the three formal parameters, since each moment has constant term one and the geometric logarithmic derivative can be expanded in increasing degrees.

The identities for removing the two exterior factors also hold in this ring. In particular, the column cancellation used by A can be checked at every transverse degree by specializing the scalar alphabet to arbitrarily many levels and then continuing polynomially in $x$. The elementary specialization has the numerator $(x)_j^-$, which cancels the same factor in $L_j$. This gives zero on columns after differentiation and proves equality for $w\le1$. The shifts in A (9) have increasing minimum formal degree. Its substitution at $q^{-j}$ is therefore legitimate for every $j$, without an analytic assumption on that value.

**Bookkeeping from M.** Apply [M, Section 3](../nearly-linear/Margin.md#3-counting-levels-and-rows) up to, but excluding, its truncation argument. We recall the bounds and make the row count explicit. The main expression is
$$
                   \mathcal L\left[A(z)(\mathcal S[z q^{-1}H_2]-1)\right].        \tag{13}
$$
For a remaining term let $r=k-1+\sum h'+\sum l\ge1$, with $h'$ the successive shifts and $l$ the occupations of negative levels. Outside the untouched list $\alpha$ in $A(z)$ we have formal coefficients of degree at least $r$, with total absolute coefficient sum at most $C^r$ including the choices of shifts and occupations. Keep the single $f_k$ separate in this estimate. The individual rows below can also have a weight equal to their size. Each $h'$ costs at least $h'$ in degree by the geometric expansion of A (9). We always have $r\le D-1$ in (12).

* There is at most one positive level of generators of sizes at least two at each depth $1$ through $r+1$. If it has occupation $n$, its scalar shift downwards is at most $(r+1)n$ and the power of $z$ it contributes is $n$.
* There are at most $32r$ individual rows, of total size $W$, with scalar shift downwards at most $(r+1)W$ and combined $z$ degree at most $W$.
* As in M, the column of the auxiliary product may be deleted before the bounds and before multiplying by $A(z)$. This permits the marked-pair choice of M even if there is no positive level.

To see the numerical row bound, the singleton portions of all positive levels cost at most $k+\sum h'\le r+1$ rows. The negative levels cost at most $\sum l\le r$ ordered rows. Divided differences cost at most one row per shift plus one in the initial term when the size weight is retained. The two cycle expressions in A (7) cost at most $k$ rows each. Indeed $H(Y^k)=\prod_{\zeta^k=1}H(\zeta Y)$ by factoring each geometric denominator. For $H(Y^k)/H(Y)$ omit the factor indexed by one. The scalar phases have modulus one. The projection correction uses a column of length at most $k-1+\sum l$ and at most one more singleton portion. A column of this length is bounded by as many singletons. Even adding these alternative bounds gives at most $32r$. Substituting $z/q^{h'}$ adds $h'$ to the depths of the earlier factors, so the largest depth is at most $k+\sum h'$. In a negative level a row of size $i$ at depth $v$ uses $v-1+i\le(r+1)i$ in scalar shift. Division of the column correction by $z-1$ is made after combining at fixed $x$ degree, as in A. It does not increase any $z$ degree or change any scalar exponent.

**After removing the exterior factors.** Let $N$ in (6) now count all generators of sizes at least two in the untouched list and in all positive levels. For any absolute majorant with nonzero multiplicity use (5) on the $32r$ or fewer individual rows and $s_{\alpha_1}$. Thus the actual moment index $j'$ satisfies
$$
        \sum_i|\alpha_i|\le j'\le j_\ast=|\alpha_1|+N+W
                                     \le a-2\Delta+E_\alpha/(4D).              \tag{14}
$$
The bound includes the main term by taking $r=0$ and $W=0$. We drop zero multiplicities before specialization and before enlarging any row product to create a mark in Section 5. All counts in (14) refer to the original factors.

For a fixed total formal degree $v$ with $r\le v\le D-1$, the auxiliary shifts cost at most $rj_\ast+p$. At least $r$ of the formal degrees pay for these shifts. The remaining degree costs at most $\max(w,j_\ast)+\sqrt{2a}$ per unit by the proof of (10). Including the outside factor, the starting power is at least
$$
           a+1+E_\alpha(1-v/(4D))+(2\Delta-\sqrt{2a})v-p .                       \tag{15}
$$
This is the second use of the prefix. Again we may discard the lists with $E_\alpha>2B$. For each retained list and choice of auxiliary factors we have
$$
                      j'\le j_\ast\le a-3\Delta/2 .                            \tag{16}
$$
Keep $r\le D-1$ fixed and restore all formal degrees for that term, including the higher degrees of the shift coefficients. Indeed now (10) and (16) give a starting power at least $a+1+E_\alpha+(5\Delta/4)v-p$ for every restored degree $v\ge D$, strictly above $B$ eventually. We obtain a finite sum of rational expressions for the desired coefficient. There is no use of an infinite shift series after substituting $U,V,x$.

In particular the main terms of (13) are exactly
$$
        A_{\rho,m}\,[q^K]\,(1-q^d)Z_{\rho,m},\qquad
            Z_{\rho,m}=G D_\rho Q_\rho L_{J_{\rho,m}}                           \tag{17}
$$
before integration in $s$. Use only the lists of (3) with $K\ge0$. They have $E_\rho\le B$ since $m\le p/2\le a$, so (16) holds on every one of them. We use $Z_{\rho,m}$ after specialization only on the retained lists.

## 5. Comparison of the errors

We explain why the estimates of [M, Sections 4–6](../nearly-linear/Margin.md#4-adding-a-single-box) apply with $\Delta$ as in (2). In particular $a-p$ can now be negative. The replacement for the bound on area at the key step is (16).

Use $q_0=e^{-t}$ with $1/t\le C\sqrt B$. Then
$$
             1+\log(1+at)+t\sqrt B=o(t\Delta),\qquad
                  at\,e^{-c t\Delta}=o(1)\quad(c>0).                            \tag{18}
$$
These follow from $at\gtrsim L$ and $\Delta/a\ge(\log L)^2/L$. All moments through count $a-\Delta$ have consecutive ratios at most one and at least $(1-e^{-t\Delta})^2$ at $q_0$. In auxiliary and final lists the heights of components are $O(\sqrt B)$, since initially $E_\alpha\le2B$ and we add at most $r$ horizontal strips per component and $O(r)$ boxes, with $r\le D=o(\sqrt B)$. The singletons newly introduced in Section 6 satisfy the same height bound. Every occupied size is at most $w$ for a positive multiplicity, so every subtracted term in $Q$ starts at least at $\Delta$ by $w\le a-2\Delta$. Subshapes used only in positive upper bounds inherit the same property.

Retain the deepest nonempty positive level, if present, as the marked level of size $m$. With no such level make a marked pair from the individual rows as in M. A row of size $i\ge2$ is bounded by $h_2 h_{i-2}$, with its weight $i$ bounded by $3(i-2)$ for $i>2$. For only singleton rows take the noncolumn quotient and use the adjacent symmetric pair estimate in M. Write $m_{\rm nat}=m$ in the first case and zero for an artificial mark. Keep $W$ unchanged even in the latter case.

The other positive levels fit at depths $1,\ldots,r$. After absorbing them by strips, let $j_2$ be the count of all generators of sizes at least two in that intermediate list. By (14)–(16) we have
$$
                   j_2+m_{\rm nat}+W\le j_\ast\le a-3\Delta/2.                  \tag{19}
$$
Hence the analogue of M (15) for the combined shift relative to $q^{-m}$ is
$$
               r j_2+r m_{\rm nat}+(r+1)W
                                 \le r(a-3\Delta/2)+W .                         \tag{20}
$$
For fixed individual factors and retained mark this holds at the intermediate list. Use it before summing over the last single boxes.

Here are the costs of those sums. The sum over strips adds the letters $q_0^{-1},\ldots,q_0^{-r}$ to each scalar alphabet with $i\ge2$. Relative to the intermediate product $F$, the cost from M (11) is bounded by
$$
                 \exp\{t r j_2+O(rtp e^{-t\Delta})\}.
$$
An individual $h_i$ adds one box to component $i$. The sum over removable corners of a partition $\tau$ in that component, with weights given by the ratios of the two specialized Schur functions, is at most
$$
           (1-q_0)|\tau|q_0^{1-\ell(\tau)-u_i}/(1-e^{-t\Delta})
$$
by the hook calculation M (12). Summing with the weights $i$ of the individual factors costs at most
$$
            (1-q_0)p\exp(O(t\sqrt B))/(1-e^{-t\Delta})=\exp(o(t\Delta))
$$
as an upper bound per box. This uses $p\le2a$. The count after all insertions is at most $j_\ast$ from (14), since an individual box of the row product can use at most one position, including any artificial mark. The new count exceeds $j'$ by at most $O(r)$. Comparing moments in the direction needed therefore costs at most $\exp(O(r e^{-t\Delta}))$.

For the assignments, decompose the positive bounds on each fixed transverse product and split absolute scalar multiplicities proportionally among the allowed lists, before choosing radii. In the reverse estimates first sum over strips for each fixed intermediate list, then over single boxes. The bound (19) is unchanged for the strip sum since the count of higher factors in the intermediate list is fixed. After paying the uniform shift bound one can drop the restrictions on the reverse sums. This is the allocation in M, Section 4. It is unaffected by discarding terms according to (15).

**When $W\le r\Delta/2$.** Include the scalar factor starting at $ra$ and the numerical costs $C^r$. With $q^{a+1}(1-q^d)G$ and individual $f_k$ set aside, the sum of the real bounds assigned to $(\rho,m)$ at order $r$ is at most
$$
      A_{\rho,m}\,q_0^{-m} F_\rho(q_0)L_{J_{\rho,m}}(q_0)
                                     \exp(-rt\Delta/2).                         \tag{21}
$$
Indeed (20) leaves $rt\Delta$ before $o(rt\Delta)$ costs in the logarithm.

**The initial exponent and the shifts.** Let $\gamma$ be the intermediate list after the unmarked strips at depths $1,\ldots,r$, and $n_v$ the number of generators at depth $v$ in those strips. The combined bound needed for (20) is
$$
               E_\gamma-E_\alpha+\sum_{v=1}^r v n_v\le rj_2 .
$$
Consider one column of one component of index at least two. If its initial height is $h$ and it receives $k$ boxes then the increase in energy is $kh+\binom k2$. By the horizontal strip rule those boxes have distinct depths. Their sum of depths is at most $rk-\binom k2$. The sum of the two costs is at most $k(h+r)\le r(h+k)$ since $k\le r$. Sum over columns. The singleton component is unchanged.

Thus the $rj_2$ in (20) already pays for both costs. Individual insertions add $O(r\sqrt B)=o(r\Delta)$ in energy. Including the $ra$ in the scalar factor leaves a delay of at least $r\Delta/3$ relative to the assigned main term when $W\le r\Delta/2$. Every contributing error in this case is therefore assigned to a list in (17).

## 6. A large individual row

Suppose $W>r\Delta/2$. Then $r<4a/\Delta=O(H^2)$, and a row of size at least $\Delta/64$ occurs. After a possible artificial marking one still has a row of size $u\gtrsim\Delta$. Hold one such row outside the insertion bound. With $\beta$ the list after the other insertions, write
$$
         A'_{\beta,m,u}=[s_\nu]\,h_m[H_2] h_u(X)\prod_i s_{\beta_i}[h_i(X)] .
$$
Since $W\le2a$ and $r\Delta=O(a)$, the estimate (20) gives a real bound
$$
              A'_{\beta,m,u}\,q_0^{-m} F_\beta(q_0)L_{J_{\beta,m}}(q_0)
                                  \exp\{O(at+H)\}.                             \tag{22}
$$
This includes the size weight of the held row. The starting exponent of an error assigned so far is at most $3a$ earlier than $a+1+E_\beta-m$, by (20) and the $O(r\sqrt B)=o(a)$ cost of the single insertions.

Apply [the splitting construction of M](../nearly-linear/Margin.md#6-splitting-the-reserved-row). Here are all scale and count checks needed for the changed hypotheses. Set $N_0=\lfloor a^{1/4}\rfloor$. If $E_\beta\le B/2$ make no deletions, and set $l=0$. Otherwise remove $l=\lceil H^8\rceil$ bottom corners successively from tallest components. Each has row number at least $a/H^5$ eventually, since otherwise $E\le 2a(1+a/H^5)=o(B)$ and the preceding deletions have cost only $O(al)=o(B)$. The component indices are at most $2H^5$. The cumulative drop is at least $aH^3/2$. By Pieri each removal gives a separate one-row factor.

Redistribute the reserved row and these $l$ rows into $N_0$ different sizes between half and twice their mean, avoiding occupied indices. The mean is $\gtrsim a^{3/4}/H^2$ and there are $O(N_0H^2)$ forbidden indices there. Thus the bounded-deviation choice with the last two entries forced by their sum in M works. The input dominates the new degrees, since $l$ is polylogarithmic, the input row $u$ supplies all but $O(H^{13})$ of the sum and $u\gtrsim\Delta$. The ordered product embeds by the two-row Pieri inclusions. Add one box at each of the new indices, obtaining $\rho$. Then
$$
          A'_{\beta,m,u}\le A_{\rho,m},\qquad
          J_{\rho,m}\le a-3\Delta/2+N_0\le a-\Delta .
$$
Also $E_\rho$ is the energy after deletions, since the new indices are greater than one. If $l=0$ we have $K\ge B/3$, and otherwise an assigned contribution requires $K\ge aH^3/3$ by the starting exponent estimate after (22).

The number of preimages and the real estimates are the same as M (20)–(21). There are $O(N_0H^2)$ possible new indices in the output above half the smallest possible mean. Record the entire subset, the deleted corners and the polynomially many choices of $u,r$. At $q_0$ the hook product quotient $D_\beta/D_\rho$ is bounded by $(1-q_0)^{N_0-l}$, and the new numerators and change of moments cost $\exp(O(N_0 e^{-t\Delta}))$. Thus, relative to $A_{\rho,m} q_0^{-m}F_\rho L_{J_{\rho,m}}$, the sum of bounds from (22) is at most
$$
  (1-q_0)^{N_0-l}\exp\{-t(E_\beta-E_\rho)+O(at+N_0\log H+H^9)\},                 \tag{23}
$$
using the worst drop within each deletion case. These comparisons include all assigned terms and do not require a choice of radii for discarded lists.

## 7. Formula and strictness

Put $\Pi=\prod_{i\ge1}(1-q^i)^{-1}$. For (2) the resulting formula is
$$
 \begin{aligned}
       c_\lambda&=(1+o(1))\sum_{\rho,m} A_{\rho,m}
                                    \int_0^1 R_{\rho,m}(s)\,ds,\\
 R_{\rho,m}(s)&=
 \begin{cases}
   [q^K]\,(1-q^d)\Pi D_\rho,&0\le K\le a^{19/10},\\[3pt]
   \displaystyle\frac{e^{tK}(1-e^{-td}) Z_{\rho,m}(e^{-t})}
                          {\sqrt{2\pi\sigma^2}},&K>a^{19/10}.
 \end{cases}
 \end{aligned}                                                                  \tag{24}
$$
The sum uses only $m\ge1$, $A_{\rho,m}>0$ and $K\ge0$. In the second case $t$ solves $-\partial_t\log Z_{\rho,m}(e^{-t})=K$ with $cK/(p+\sqrt K)\le1/t\le C\sqrt K$, and $\sigma^2=\partial_t^2\log Z_{\rho,m}(e^{-t})$.

Here is the verification of the hypotheses for [the inversion in M, Section 7](../nearly-linear/Margin.md#7-coefficient-extraction). For each assigned list the starting estimates give the exact first line for $K<\Delta/3$. In particular an empty sum gives exact equality. In the remaining range the bounds on the positive circle are (21) and (23). All products have at most $2a$ hooks. The correction logarithms on the half-radius disk in the variable $t$, and on the coefficient circle, are bounded by $O((1/t+a+1)e^{-t\Delta/2})$ by the upper exponent bounds. At large indices $1/t\gtrsim a^{9/10}$ this is $o(1/t)$ by (18). The estimates for existence of the root, variance and inversion in M use $p=O(a)$ for the hook bounds. The ratio of the error integral scale to the main integral scale is $O(\sqrt{1+pt})$, which (21) absorbs. In (23) the $N_0-l$ new denominator factors absorb the preimage costs. For $l=0$ use $K\ge B/3$ to obtain $at=O(H^4)$, and for $l>0$ the drop absorbs $O(at)$.

For the smaller indices use the circle of $\Pi D_\rho$ as in M, including the change of mean when $1/t<a^{1/4}$. Here $t\Delta\gtrsim a^{1/20}/H^2$, which absorbs polynomial losses, and $ta^{4/5}=o(t\Delta)$. Only $l>0$ in (23) is possible since $B/3>a^{19/10}$ eventually. For $1/t\ge a^{1/4}$ use the new denominator factors to absorb the preimage count. At the smaller values of $1/t$ the drop alone suffices. This verifies the relative estimate in both cases. All the data of each assignment were fixed before using its final coefficient circle.

All terms in (24) are nonnegative. For $w\ge2$ a minimizing list in (4) gives a positive contribution exactly when $B\ge B_0$, by the argument after M (27). At residual index one and $d=1$ there is necessarily a hook of length one since $E_\rho=B-a-2+m>0$ eventually. At $B=B_0$ the difference is exactly the sum of the multiplicities at the minimum. For $w\le1$ we already have equality from Section 4.

To verify the first positive index when $B_0$ is in range, apply (2) at $B=B_0$, with $a,b,\nu$ fixed at each index of that sequence. Sections 3–4 discard only terms starting above $B_0$, so this calculation is valid simultaneously through $q^{B_0}$. The main terms start at or after $B_0$ by definition, and the small-$W$ errors start strictly later. In Section 6 a contribution through $B_0$ would yield a positive list with $K\ge B_0/3$ or $K\ge aH^3/3$. Either gives $a+1+E_\rho-m<B_0$, impossible. Consequently every earlier legal second row gives equality, even below $a^2/H^4$. This proves Theorem 2.

## 8. An exact finite interval

We now give a finite result using only the notation and algebra of Sections 2–3. It has no asymptotic inputs. It also explains four small discrepancies recorded in [the earlier support calculation](../nearly-linear/REVIEW.md#numerical-and-algebraic-checks).

Suppose $b>a$, $w\ge2$. Put $\beta=(\nu_2,\nu_3,\ldots)$,
$$
 \begin{gathered}
       T=2a-p-w+3,\qquad
       F(B)=\sum_{\rho,m} A_{\rho,m}\,[q^{B-a-1+m-E_\rho}]\,(1-q^d)\Pi D_\rho,\\
       e(\tau)=\mathbf 1_{\text{all parts of }\tau\text{ even}},\qquad
       e_i(\tau)=[s_\tau]\,h_i\,\mathcal S[h_2].
 \end{gathered}                                                                  \tag{25}
$$
Sum over lists with $m\ge1$ and $A_{\rho,m}>0$. Here $\Pi=\prod_{j\ge1}(1-q^j)^{-1}$ as in Section 7. Use zero at negative indices. By the symmetric square identity $\mathcal S[h_2]=\sum_\sigma s_{2\sigma}$ and Pieri, $e_i(\tau)$ counts even diagrams obtained by removing a horizontal strip of size $i$. In particular $e_0=e$ and $e(\varnothing)=1$. In this section $e_i(\tau)$ always denotes this number.

**Theorem 3.** At legal indices we have
$$
 \begin{aligned}
   B<T&\quad\Longrightarrow\quad c_\lambda=F(B),\\
   w\ge3,\quad B=T&\quad\Longrightarrow\quad c_\lambda=F(B)-e(\beta),\\
   w\ge4,\quad B=T+1&\quad\Longrightarrow\quad
         c_\lambda=F(B)-e(\beta)-e_{w-1}(\nu)-e_2(\beta)-e_3(\beta)+I,
 \end{aligned}                                                                   \tag{26}
$$
where
$$
             I=\mathbf 1_{B=w=\nu_2}\,e((\nu_3,\nu_4,\ldots)).
$$
Here $I=0$ if $\nu$ has only one row. In each stated range $c_\lambda\ge0$. The last term in (26) is needed at a tie. For instance at $a=6,b=7,\nu=(4,4),B=4$ it contributes one. At $a=9,b=10$ the tails $(7)$ and $(7,1)$ at $B=7$ fall on the second and third lines, respectively. The same holds for $a=12,b=13$ with tails $(9)$ and $(9,1)$ at $B=9$. In both pairs the values of $F$ are one and three and the differences are zero and two.

**Endpoint expansion.** Legality gives $w\le B$. In the three stated ranges this implies $w\le a$ and $p<2a$. For the last line use $3w\le2a+4$ and $w\ge4$. In the other lines use $3w\le2a+3$ for $w\ge3$ and $3w\le2a+2$ on the first line. Thus all relevant generators have sizes at most the inner degree.

Consider the orientation of outer degree $n$ and inner degree $f$, so $\{n,f\}=\{a,b\}$. First identify $x$ with the formal parameter $U$ or $V$ corresponding to the inner degree in (7). Cancel $(x)_j^-$ against the equal numerator product. Only then set $U=q^a,V=q^b$, so that $x=q^f$. At the Cauchy list $\alpha$ of $P(z)$, put $j=\sum|\alpha_i|$, $k=|\alpha_1|$, $E=\sum n(\alpha_i)$. If the two exterior degrees in $X,Y$ are $u,v$, we have $p'=p-u-v=\sum i|\alpha_i|$. Apart from the signed transverse products and $(1-q)G D_\alpha q^{E-v}$, the factor is
$$
     \frac{\prod_{r=0}^{j-1}(1-q^{n-r})}
          {\prod_{r=0}^{j-1}(1-q^{a+b-r})}
           \prod_{i,\square\in\alpha_i}(1-q^{f-(i-1-c(\square))}).              \tag{27}
$$
The denominator has positive exponents since $j\le p<2a$. This formula is exact even for $j>n$, when the first numerator vanishes. The second numerator vanishes if a component does not fit in its scalar alphabet. This follows directly by (9), or by the rectangle calculation when $j\le n$. The numerator factors have formal degree one and the denominator letters have degree two.

**Two selected factors.** Use $M$ for an individual letter of the first numerator of (27) and $Q$ for one of the second. In this section the letters name factors, not earlier papers. A selection of two distinct numerator factors has exponent, including $E-v$, at least
$$
  \begin{array}{c|c}
          MM&2n-p-w+3\\
          MQ,\ QQ&2a-p+1 .
  \end{array}                                                                  \tag{28}
$$
A denominator letter alone gives at least $2a-p+2$. Indeed $a+b-j+1\ge2a-p'+2$.

For $MM$ the two shifts sum to at most $2j-3\le p'+k-3$, and $E-k\ge-w$ since $\alpha_1\subseteq\nu$. For $MQ$ the first shift is at most $j-1$. If $i\ge2$, write $l=|\alpha_i|$. The other shift is at most $i+l-2\le(i-1)l\le p'-j$. If $i=1$ it is at most $\ell(\alpha_1)-1\le E$. This proves the mixed estimate. For $QQ$ in distinct components use $i+l-2\le il-1$ in each. For two boxes in the same component with $i\ge2$ use $2i+2l-5\le il-1$, since the largest shift is attained only at the bottom left box. For a common singleton component one shift is at most $k-1$ and the other at most $E$. This proves (28).

## 9. The first two corrections

For $B<T$ the degree-one truncation suffices. Indeed if every numerator exponent in (27) is positive, (28) proves this by expansion. If any exponent is nonpositive there is a zero exponent, since the shifts reach their maximum on a consecutive interval in the first column or the first numerator. The full product vanishes. In degree at most one the constant cancels with the selected zero letter and every remaining letter has the same exponent as its pair with that zero. This proves the assertion even if there are negative exponents.

Here is the degree-one term directly. Write $P^\circ(z)=P(z)|_{x=0}$. In the difference of the two endpoints only the $x$ coefficient is needed. The $x$ derivatives of $L_j$ and $P(z)$ at $U=V=x=0$ are $q(q^{-j}-1)/(1-q)$ and $-zqH_+(Y)P^\circ(z)/(1-q)$, respectively. Hence the first-order difference including the Weyl factors is
$$
 \begin{aligned}
 &q^{a+1}(1-q^d)G\,
       \frac{P^\circ(1/q)-H(Y)P^\circ(1)}{H(X)H(Y)}\\
 &\qquad =q^{a+1}(1-q^d)G\,
       \frac{P^\circ(1)}{H(X)}
                  \left(\mathcal S[q^{-1}H_2]-1\right).
 \end{aligned}
$$
Indeed the extra level in $P^\circ(1/q)$ splits into $H(Y)$ and $\mathcal S[q^{-1}H_2]$. By (9) the Cauchy expansion gives $F(B)$ with $G$ in place of $\Pi$. Their first possible discrepancy is at least $2a+2-p/2$, strictly beyond the stated indices, since $G/\Pi$ starts to differ from one at $a+1$ and $m\le p/2$.

Now consider $w\ge3,B=T$ or $w\ge4,B=T+1$. We show that the only degree-two terms needed are $MM$ in the orientation $n=a$, and identify any adjustment for higher terms. By (28), all other pairs and the denominator letters start above the desired index. With strictly positive numerator exponents, three or more letters cannot contribute. For $T+1$, three letters would require every pair to be of type $MM$ starting at $T$ and the third exponent to be one. Three distinct $M$ exponents cannot all be one.

**When a numerator vanishes.** If a zero letter exists select an $M$ zero if possible. The difference of the true product, which is zero, and its degree-two truncation equals the negative of all the pairs excluding that chosen zero and of the single denominator letters, with the common factors understood. This follows by cancelling the constant and the degree-one terms against selections including the zero. Only the $MM$ pairs with $n=a$ can matter.

If there is no $M$ zero, every $M$ has positive exponent, and pairing either with the $Q$ zero rules out these pairs as well. With $j=a+1$, excluding the zero increases the minimum pair exponent by two. With $j\ge a+3$, we have $k\ge 2j-p\ge 2w+2$ from $p+2w\le2a+4$. In this case $E-k\ge-w+2$ by counting the boxes below the first two rows of $\alpha_1$. This again puts every pair above $T+1$.

The remaining case is $j=a+2$. Excluding the zero increases the minimum pair exponent by one. To reach $T+1$ requires equality throughout the $MM$ bound for the original two largest shifts. In particular $E-k=-w$, so $\alpha_1$ has first row $w$ and at most two rows and all other components are rows. Also $2w\ge k\ge2j-p'=2j-p+u+v\ge2w+u+v$. It follows that $\alpha_1=(w,w)$, $p+2w=2a+4$, $u=v=0$, and all the remaining factors have size two, with $\alpha_2$ a row. The exceptional pair uses the shifts $a+1,a-1$. Its multiplicity is
$$
                          [s_\nu]\,s_{(w,w)}\,\mathcal S[h_2] .
$$
By removing the top two full rows this is zero unless $\nu_2=w$, when it equals $e((\nu_3,\nu_4,\ldots))$. Indeed the skew diagram is then the remaining straight diagram. Here $B=w$. The pair must be removed from the source truncation, giving precisely $+I$ in the difference.

**Summing all $MM$ pairs.** At count $j$ the sum of their shift weights is
$$
        \sum_{0\le r<t<j}q^{-r-t}
           =\frac{q^3(q^{-j}-1)(q^{-j}-q^{-1})}{(1-q)(1-q^2)} .
$$
Consequently their signed contribution at $n=a$ is obtained by extracting $q^B s_\nu$ from
$$
     -\frac{q^{2a+3}G}{1-q^2}
                   \big(P_2-(1+q^{-1})P_1+q^{-1}P_0\big),\qquad
       P_i=\frac{\mathcal S[q^{-i}H_+/(1-q)]}{H(X)H(Y)} .                       \tag{29}
$$
This uses only the numerator pairs in the formal expansion, before the preceding adjustment. The terms involving $P_0,P_1$ start at least at $2a+2-p$ since their downward shifts cost at most one per box. They make no contribution here.

In $P_2$ the singleton levels at zero and minus one cancel. At level minus two take $j_0$ singletons, giving $h_{j_0}$ with $j_0\le w$. Each other box costs at most one on average in downward shift, since a generator of size at least two costs at most two. Hence the lowest possible power is $-p-w$. It requires $j_0=w$ and only pairs at depth two for the rest. This gives $[s_\nu]h_w\mathcal S[h_2]=e(\beta)$. One step later the possibilities are

* the scalar coefficient one at $q$ in $G/(1-q^2)$ with the same generators,
* $w-1$ singletons at depth two and otherwise only pairs there,
* $w$ singletons at depth two and one pair at depth one or one triple at depth two, with all remaining pairs at depth two.

A singleton at positive scalar degree loses at least two steps. The three contributions are $e(\beta)$, $e_{w-1}(\nu)$ and $e_2(\beta)+e_3(\beta)$ by the same removal of the full top row. This proves (26).

**Nonnegativity.** For $B\le a$ we recall the elementary restriction in [redistribution, Section 2](../redistribution/Comparison.md#2-two-bounds-on-the-same-difference). Dehomogenizing in the first coordinate identifies the multiplicity for $h_n[h_f]$ with that of $(B,\nu)$ in translation-invariant symmetric polynomials on $n$ vector arguments of degree at most $f$ in each. Indeed raising into that coordinate becomes simultaneous differentiation, and homogenization reverses the operation. Horizontal Pieri bounds each degree by $B$, so both caps are automatic. Subtracting the mean identifies these polynomials with symmetric polynomials on sum-zero configurations. The sums of individual monomials over sites generate by expanding their products and removing coincidences inductively. They lift under restriction by a zero site, so this equivariant restriction is onto. Iterate from $b$ to $a$.

Suppose $B>a$. The product $(1-q^d)\Pi$ counts partitions avoiding $d$, so $F(B)$ is nonnegative. We exhibit contributions paying for each of the subtractions in (26). All use terms of (25).

* For $e(\beta)=1$ use a marked $h_w$ and marked pairs for the rest. The index $K$ is at least the number of marks. If $K=1$ and $d=1$, there is only the marked row, $\beta$ is empty and $B=a+1$. Use a marked $h_{w-1}$ and an ordinary singleton instead, giving $K=0$.
* For $e_{w-1}(\nu)$ use a marked $h_{w-1}$ and marked pairs for the rest. The remaining size is $|\beta|+1$ and must be positive even, so $K\ge2$. These terms have a different marked degree from the preceding choice.
* For $e_i(\beta)$ with $i=2,3$ use a marked $h_w$, the required marked pairs, and one ordinary generator of size $i$. The multiplicity is at least the stated number by the skew rule. These lists have a hook of length one and $K\ge1$.

The choices are disjoint, including the different degrees inside the symmetric power of $H_2$. For $K\ge2$ a partition avoiding $d$ exists, and a hook of length one also allows index one. This proves the finite comparison.

## 10. A tall example and what remains

Take $b=a+1$, $B=2\lfloor a^2/(2\log a)\rfloor$, $L=a/\sqrt B$ and $\Delta=\sqrt B\,\log^2 L$. Set
$$
 \begin{gathered}
       w=2\left\lfloor\frac{a}{2(\log a)^{2/3}}\right\rfloor,\qquad
       h=1+\left\lfloor\frac{2a-6\Delta-w}{4}\right\rfloor,\qquad
       \nu=(w,4^{h-1}).
 \end{gathered}
$$
Then $L\sim\sqrt{\log a}$, $h\sim a/2$ and $p=2a-6\Delta+O(1)$. Moreover
$$
       P_{34D}\le w+136D=o(\Delta)
$$
since $w=o(\Delta)$ and $B/\Delta^2=(\log L)^{-4}$. This proves (2) eventually. All tail rows are even. Taking $p/2$ marked pairs attains the minimum in (4) by the symmetric square identity, so $B_0=a+1-p/2$. In particular the comparison is strict eventually.

Both multiplicities are positive. To see this for the source, take $a$ vector arguments of degree $b$. On the first $h+2$ use an initial determinant to the fourth power and on the first three an initial determinant to the power $w-4$. These give weight $(w,w,\nu)$. On disjoint pairs of arguments take binary determinants with even powers summing to $B-w$, each power at most $2\lfloor(b-w)/2\rfloor$. There is room since $b-w\sim a$ and $B=o(a^2)$. Fill to degree $b$ in each argument with the first coordinate. The weight is now $\lambda$. Symmetrization is nonzero since every summand is positive on generic real arguments with positive first coordinates. Thus we have examples with growing width, height proportional to $a$, and $p/a\to2$.

For fixed $0<\epsilon\le1$, any sequence of failures with $a\to\infty$ and $p\le(2-\epsilon)a$ must eventually have
$$
   \ell(\nu)> a/(\log a)^3,\qquad
     P_{34\lceil8B/(\epsilon a)\rceil}>(2-\epsilon/2)a-p\ge\epsilon a/2 .
$$
Use [the height bound](../generator-count/Count.md#1-crossing-one-box-per-factor) and (1) with $\epsilon/2$. This leaves tails with many rows and substantial area in the initial rows. The argument also gives no general comparison for $p\ge2a$.
