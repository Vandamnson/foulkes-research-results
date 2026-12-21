# The area below two rows in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The proof and the earlier drafts it uses await independent mathematical review. There is no formal verification. The unrestricted conjecture remains open.

## 1. A bound approaching the smaller degree

For a partition $\lambda=(ab-B-p,B,\nu)$ of $ab$, put $p=|\nu|$, $d=b-a$ and
$$
                 c_\lambda=[s_\lambda]\big(h_b[h_a]-h_a[h_b]\big).
$$
We work in characteristic zero. Throughout, rows may be padded by zeros and logarithms are natural.

**Theorem 1.** For every fixed $\epsilon>0$ and all sufficiently large $a$,
$$
         \boxed{\quad b\ge a,\qquad p\le(1-\epsilon)a
                                  \quad\Longrightarrow\quad c_\lambda\ge0 .\quad}    \tag{1}
$$
There is no further restriction on the height, width, second row or gap. In particular a sequence of failures with $a\to\infty$ would require $\liminf p/a\ge1$. We do not obtain a numerical onset.

Here is the more precise assertion proved in this paper. Write $H=\log a$ and $\Delta=a-p$.

**Theorem 2.** Suppose $a\to\infty$, $b>a$, $B>0$ and
$$
       L=a/\sqrt B\longrightarrow\infty,\qquad L\le H^2,\qquad
                        \Delta\ge\sqrt B\,(\log L)^2 .                             \tag{2}
$$
Then eventually $c_\lambda\ge0$. There is equality for $\nu_1\le1$. For $\nu_1\ge2$ let $m\ge1$ and let $\rho=(\rho_i)_{i\ge1}$ range over lists of partitions. Use the alphabet $X$ and put
$$
 \begin{aligned}
 H_2&=\sum_{i\ge2}h_i(X),\qquad n(\tau)=\sum_{j\ge1}(j-1)\tau_j,\\
 A_{\rho,m}&=[s_\nu]\,h_m[H_2]\prod_{i\ge1}s_{\rho_i}[h_i(X)],\\
 E_\rho&=|\rho_1|+\sum_i n(\rho_i),\qquad
 B_0=a+1+\min_{A_{\rho,m}>0}(E_\rho-m).
 \end{aligned}                                                                   \tag{3}
$$
Only $2m+\sum i|\rho_i|\le p$ is needed. A positive coefficient exists by taking a horizontal pair and using singleton factors for the remaining shape. In (2) we have eventually
$$
                            c_\lambda>0\quad\Longleftrightarrow\quad B\ge B_0.     \tag{4}
$$
At $B=B_0$ the difference is the sum of the multiplicities at the minimum. Section 8 gives a relative formula including zeros.

**Deduction of (1).** On a sequence of failures the diagonal is impossible. The [quadratic second row theorem](../quadratic-second/Second.md#1-result-and-outline) gives $B=o(a^2)$. By [redistribution](../redistribution/Comparison.md#1-the-proposed-bound), $B+p>a^2/(10^7 H)^2$, so $B\ge a^2/H^4$ eventually. Since $(\log L)^2/L\to0$, (2) now applies. This deduction uses two earlier proposals. The proof of Theorem 2 uses neither.

**Example.** Let $a=t^4$, $b=a+1$, $B=t^8/\lfloor\log t\rfloor$ rounded down, $u=\lfloor a/(\log t)^{1/3}\rfloor$, and take $\nu=(a-2u,1^u)$. For large $t$ these form partitions as above. We have $\Delta=u$, $L\sim\sqrt{\log t}$ and (2) holds. Both the third row and the area below two rows are asymptotic to $a$. The rule (4) gives a support test even in this range. Section 9 gives examples with a nonzero source.

**Idea.** We use the interpolation from [A linear area bound](../linear-area/Area.md), denoted by A. Its small second row theorem needs $p\le a/64$. In its error estimate a single row $h_i$ is allowed to occupy an entire extra level of a symmetric algebra. Instead we put it into a single box of the partition $\rho_i$. A branching estimate pays for the sum over all these insertions without a power of $a$ per row. In particular it pays for the multiplicity $i$ arising from a divided difference. We keep one full level of marked factors. The other full levels then cost at most one per shift.

This leaves a difficulty when a single row is very large. We divide it among unused indices of the list. If $E_\rho$ is large, we also move a few boxes from the bottoms of long columns. Otherwise the extra hook denominators already give enough growth.

## 2. The exact expansion

We recall the input from [A, Sections 2 and 3](../linear-area/Area.md#2-interpolation-with-fixed-columns), renaming the linear functional $\mathcal L$ to distinguish it from $L$ in (2). Put
$$
 \begin{gathered}
 U=q^a,\quad V=q^b,\quad x=(1-s)V+sU,\quad 0\le s\le1,\qquad
 (y)_j^-=\prod_{h=0}^{j-1}(1-yq^{-h}),\\
 \mathcal L(z^j)=L_j=\frac{(U)_j^-(V)_j^-}{(UV)_j^-(x)_j^-},
 \qquad G=\prod_{i=1}^a\frac{1-q^{b+i}}{1-q^i},\\
 u_i=\mathbf 1_{i=1},\qquad Z_i=\frac{q^{u_i}-xq^{1-i}}{1-q},\qquad
 F_\rho=\prod_i s_{\rho_i}[Z_i]=q^{E_\rho}D_\rho Q_\rho,\\
 D_\rho=\prod_{i,\square\in\rho_i}(1-q^{h(\square)})^{-1},\qquad
 Q_\rho=\prod_{i,\square\in\rho_i}(1-x q^{1-i-u_i+c(\square)}).
 \end{gathered}                                                                \tag{5}
$$
Here $h,c$ are hook length and content, with content equal to column minus row. Treat $x$ as a single letter and substitute its value after the plethysms. The last product follows by principal specialization at $x=q^f$ for large integers $f$, then polynomial continuation. For every list of transverse degree $\sum i|\rho_i|\le p$ all exponents in the subtracted terms of $Q_\rho$ and the factors defining $L_j$ for $j\le p$ are at least $\Delta$. Indeed $i+\ell(\rho_i)-1\le i|\rho_i|$ for a nonempty part of the list. This observation also applies to smaller lists.

Write $J_\rho=m+\sum_i|\rho_i|$, with $m$ understood, and
$$
 K=B-a-1+m-E_\rho,\qquad \Pi=\prod_{h\ge1}(1-q^h)^{-1},
 \qquad Z_{\rho,m}=G D_\rho Q_\rho L_{J_\rho} .
$$
Before integration in $s$ from zero to one, the main terms of the difference are
$$
                   A_{\rho,m}\,[q^K]\,(1-q^d)Z_{\rho,m}.                        \tag{6}
$$
We describe the exact remainder and how to bound it. Use
$$
 \begin{gathered}
 H(X)=\sum_{i\ge0}h_i(X),\quad H_+=H-1,\quad Y=X/q,\quad
 \mathcal S[T]=\sum_{j\ge0}h_j[T],\\
 P(z)=\mathcal S\left[z\frac{H_+(X)-xqH_+(Y)}{1-q}\right],
 \quad A(z)=P(z)/H(zX)=\mathcal S\left[z\sum_{i\ge1} Z_i h_i(X)\right].
 \end{gathered}
$$
In $H(zX)$ the power of $z$ is the number of boxes. In $A(z)$ it counts generators. In the rest of this paper $H$ without an argument in an estimate means $\log a$.

By A (5), extract $q^B s_\nu$ from
$$
  q^{a+1}(1-q^d)G\,\frac{\mathcal L[P(z)C(z)]}{H(X)H(Y)},\qquad
 C(z)=\sum_{k\ge1}\frac{q^{k-1}(1-q)}{1-q^k}x^{k-1}
       \left(\frac{P(z/q^k)}{P(z)}-1-z^k H_+(Y^k)\right).                         \tag{7}
$$
Here $Y^k$ means individual $k$th powers. This identity comes by differentiating $\mathcal L[P]$ in $x$. The endpoints give the two Gaussian rectangles after specifying how many factors have positive transverse degree. The two inverse series and $1-q$ in the original extraction are the Weyl factors. The column specialization is constant in $x$ before differentiation since $(x)_j^-$ cancels the elementary specialization numerator. This proves the equality in Theorem 2 for columns. These identities apply for $p<a$, as do the algebraic recursions A (7)–(10). We justify the coefficient truncations below.

In those recursions the unshifted constant term in $x$ of the auxiliary factor gives
$$
                  \mathcal L\left[A(z)\big(\mathcal S[z q^{-1}H_2]-1\big)\right].
$$
The Cauchy identity gives (6). In particular we do not expand the $x$ in $A(z)$ or $L_j$.

## 3. Counting levels and rows

We give details of the remainder since the number of levels matters here. An error of order $r$ in A (10) has
$$
                     r=k-1+\sum h+\sum l\ge1.                                    \tag{8}
$$
The $h$ are the successive shifts from A (9), including the first if used. The $l$ are the exterior degrees in the negative levels of ratios of $P$. The outside factors are $q^{a+1}(1-q^d)G$ and the factor $f_k=q^{k-1}(1-q)/(1-q^k)$. With $C$ an absolute constant, allowed to increase, the other scalar coefficients have absolute sum at most $C^r$ and powers at least $ra$, before the shifts of individual generators below. This includes the number of choices of shifts and degrees. Indeed the shift coefficients at $h$ start at $ah$ and have absolute sum at most $4(h+1)$, while $x$ starts at $a$. The choices are compositions with a bounded number of cuts and weak compositions over at most $r+1$ levels.

The untouched $A(z)$ supplies a list $\alpha$ with weight $F_\alpha$ and transverse character $\prod_i s_{\alpha_i}[h_i]$. The power $j'$ to which $\mathcal L$ is actually applied lies between $\sum|\alpha_i|$ and $p$. Outside $A(z)$ we can use the following bounds, taken on absolute Schur coefficients before multiplication by the untouched factor.

* There is at most one positive level $h_n[H_2]$ at each depth $v=1,\ldots,r+1$. It has scalar weight $q^{-vn}$ and contributes $n$ to $j'$. We allow $n=0$.
* There are at most $C r$ individual rows $h_i$, $i\ge1$, of total size $W$. Each can cost a factor $i$. Their combined scalar shift downwards is at most $(r+1)W$.
* We may discard the column part of the product outside $A(z)$ before applying these two bounds, then discard the column of each majorant as well.

Here is a verification from the recursions. A ratio $P(z/q^h)/P(z)$ has positive levels at depths $1$ through $h$, with the singleton portion at depth $v$ equal to $H(zq^{-v}X)$. Its companion negative level is $\mathcal S[-z x q^{1-v}H_+(Y)]$. In $R_h,T_h$ of A one singleton portion is omitted. A substitution $z\mapsto z/q^h$ moves each existing level $h$ steps deeper and inserts the new levels in front of it. The two successive recursions have the same order convention. The initial $R_k$ uses $k$ depths if present. Thus no depths coincide, and their maximum is $k+\sum h\le r+1$. This is also true when some initial factors carry no levels.

A singleton portion at a fixed depth contributes just one row, or a constant. An exterior power of degree $l$ is bounded by $l$ ordered factors by inclusion in the tensor power. At depth $v$ an individual factor of size $i$ there costs $v-1+i\le(r+1)i$ in downward shift. The series $H(Y^k)$ and $H(Y^k)/H(Y)$ are bounded by $H(Y)^k$ and $H(Y)^{k-1}$ by taking the trace of a cycle on the tensor power and splitting off the mean, as in [A, Section 4](../linear-area/Area.md#4-the-terms-used-for-comparison). The divided difference of $H(zZ)$ at $z=1$ has coefficient $1+z+\cdots+z^{i-1}$ on $h_i(Z)$. This costs $i$, and all substitutions together move a box down at most $1+\sum h$ in these terms.

In A (7)–(8) the projection onto columns uses at most $k-1+\sum l$ boxes before multiplication by $H(zY)$ in the correction. Indeed positive levels of sizes at least two cannot occur there, each remaining singleton portion contributes at most one box and each exterior factor at most one per ordered row. Bound a projected column of length $j$ by $h_1^j$. The division by $z-1$ uses cancellation at $z=1$ at fixed $x$ degree before substitution for $x$. Replacing each $z^j$ by $(z^j-1)/(z-1)$ costs at most $j\le r+1$ and increases no shifts. A term involving the initial projection can use a different $k$ from another in that cancellation. The bounds apply separately after this replacement. All extra numerical costs here fit in $C^r$. The projected factors of A (8) have zero column coefficient, which persists under shifts and products by Pieri. This proves the third assertion. It is essential to apply it to the factors outside $A(z)$.

**Truncation.** Every term has starting degree at least
$$
                      a+1+E_\alpha+r\Delta-p .                                  \tag{9}
$$
This follows by charging at most $r+1$ per transverse box and using (5). In particular all coefficient operations in (7) and the recursions are valid. At intermediate steps the bound without the initial $a+1$ follows in the same way for the shift series, or one can expand first at $q$ near zero in finite transverse degree. To contribute we need
$$
  r\le B/\Delta,\qquad E_\alpha\le B,\qquad
       \max_i\ell(\alpha_i)\le 1+\sqrt{2B}.
$$
We only retain these terms. By (2), $r=o(\sqrt B)$, and all lists of (6) with $K\ge0$ also have height at most $1+\sqrt{2B}$ in every component.

**Choice of a mark.** Keep the deepest nonempty positive level as the marked factor $h_m[H_2]$. Its weight relative to $q^{-m}$ costs at most $q^{-rm}$ at positive $q<1$. If there is no such level, choose one individual row of size $i\ge2$ and replace it by $h_2 h_{i-2}$, using $h_2$ as a mark with $m=1$. For $i>2$ the weight $i$ is at most $3(i-2)$, and for $i=2$ it costs two. If there are only $j$ singleton rows, their noncolumn part is bounded by $(j-1)h_2 h_1^{j-2}$ for $j\ge2$. Indeed the common orthogonal complement of the adjacent symmetric pair spaces is the alternating power. Use the same mark. For $j<2$ nothing remains. A single $h_2$ can always be enlarged to $H_2$.

We keep $W$ as the original size of the individual rows, including any artificial mark. All unmarked positive levels are now at depths $1$ through $r$. This saves a full level even when several levels have high occupation.

## 4. Adding a single box

For $q=e^{-t}$, $t>0$, write $M=1/t$. The real estimates below will be used with
$$
 M\le C\sqrt B,\qquad t\Delta\longrightarrow\infty,\qquad
                1+\log(1+at)+t\sqrt B=o(t\Delta).                               \tag{10}
$$
The last two properties follow from the first and (2). Indeed $at\ge L/C$ and $\Delta/a\ge(\log L)^2/L$. For contributions to a fixed list $\beta$ we always have $\sum i|\beta_i|\le p$.

First include the unmarked positive levels in the list, using the singleton part only in the separate row estimate. If the result is $\gamma$, put $j_2=\sum_{i\ge2}|\gamma_i|$. Summing over the initial list and the occupations of these levels costs at most
$$
       F_\gamma\exp\{rtj_2+O(rtp\,e^{-t\Delta})\}.                                \tag{11}
$$
In fact for $i\ge2$ we add the letters $q^{-1},\ldots,q^{-r}$ to $Z_i$, applying Pieri for each depth. We may fill any gaps and drop all occupation restrictions since the weights at this radius are positive. The branching sum is $s_{\gamma_i}[(q^{-r}-xq^{1-i})/(1-q)]$. In (5) the quotient gains $q^{-r|\gamma_i|}$ and replaces every $1-y$ in the numerator by $1-yq^r$ with $0\le y\le e^{-t\Delta}$. Use $1-q^r\le rt$. The singleton index $i=1$ is unchanged.

For an individual factor $h_i$ we apply the single-box Pieri formula inside $s_{\gamma_i}[h_i]h_i$. If $\eta$ results from deleting a corner of a nonempty partition $\tau$ of size $n$, write $\eta\lessdot\tau$. We have
$$
       \sum_{\eta\lessdot\tau}
            \frac{s_\eta[Z_i]}{s_\tau[Z_i]}
      \ \le\ \frac{(1-q)n\,q^{1-\ell(\tau)-u_i}}{1-e^{-t\Delta}},
                           \qquad i\,n\le p.                                      \tag{12}
$$
For a removed box in row $j$ the initial power changes by $q^{1-j-u_i}$. The single removed numerator costs at most $(1-e^{-t\Delta})^{-1}$. In the hook quotient there is $1-q$ and a product of factors $(1-q^h)/(1-q^{h-1})\le h/(h-1)$, over the changed hooks. The corresponding integer hook quotient equals $n f^\eta/f^\tau$ by the hook length formula, where $f^\tau$ counts standard tableaux. Sum by removing the largest entry. This proves (12).

Thus, for a final list of component heights $O(\sqrt B)$, summing over all possible individual factors with their weights $i$ costs per step at most
$$
                \frac{(1-q)p\,e^{O(t\sqrt B)}}{1-e^{-t\Delta}}
                                  \le \exp(o(t\Delta)).                         \tag{13}
$$
Indeed $\sum i|\beta_i|\le p$. Each intermediate height is bounded by the final height. The lists obtained by adding at most $r$ strips per component and $O(r)$ boxes have heights $O(\sqrt B)$ by (9). This bound does not require an upper bound on any row length.

**Meaning of the assignments.** For fixed initial list, occupations and row sizes the character bounds are sums of Schur-positive products. Split the scalar coefficient for $\nu$ among the final lists in proportion to the bounding multiplicities, assigning zero to a vanishing bound. Such splits use only the transverse characters. In particular they are independent of $q$ and of all radii chosen later. Different $z$ powers with a common bound may be handled separately, using the total weight $i$ in (13). After the split, summing in reverse at the positive radius gives (11) and then (13) on the successive lists, starting in reverse with the single boxes. The marked multiplicity in (6) is retained throughout. The estimates below use a common upper bound for any scalar shifts that have been suppressed before doing the sums.

## 5. The cost of the shifts

We compare to a main list before coefficient extraction, with the common factors $q^{a+1}(1-q^d)G$ and the individual $f_k$ set aside. We first work at a positive radius and take absolute values of the errors after evaluating the initial list and $L_{j'}$, keeping their factors in (5) intact.

**Ordinary assignments.** Suppose
$$
                              W\le r\Delta/2.                                     \tag{14}
$$
Use (11) and (13) with final list $\rho$. Relative to the marked weight $q^{-m}$ the total cost in downward shift, including $rj_2$ from (11), is at most
$$
          rj_2+r m_{\rm nat}+(r+1)W\le rp+W .                                    \tag{15}
$$
Here $m_{\rm nat}$ is $m$ for a retained positive level and zero for an artificial mark. The first two counts only use boxes outside the individual rows. This bound holds before the sum over added boxes, since at the intermediate list $\gamma$ the total occupied degree bounds $j_2$ and the remaining factors have the prescribed total degree. In applying (11) one first fixes these remaining factors and the mark. Then use (15) and (14) before dropping constraints in (13).

The consecutive ratios $L_{j+1}/L_j$ are at most one, by pairing the $U$ term with $x$ and the $V$ term with $UV$. They are at least $(1-e^{-t\Delta})^2$ through index $p$. Every positive level counts in $j'$, so $J_\rho-j'\le C r$. Thus replacing $L_{j'}$ by $L_{J_\rho}$ costs at most $\exp(O(r e^{-t\Delta}))$. Since $tp e^{-t\Delta}=o(1)$ by (10), the sum for this $r$ assigned to $(\rho,m)$ is bounded, after including the factors starting at $ra$, by
$$
       A_{\rho,m}\,q^{-m} F_\rho L_{J_\rho}
                        \exp\{-rt\Delta/2+o(rt\Delta)\}.                        \tag{16}
$$
All little-oh bounds are uniform under (2) and (10). They include $C^r$.

There is also a starting-degree bound relative to the individual main term. The strips can increase $E$ by at most $rj_2$, since inserting a horizontal strip increases each column height by at most one and $n(\tau)$ is the sum of the binomial coefficients of those heights taken two at a time. Each individual box costs at most $O(\sqrt B)$ in $E$. Apply (15) to see that an assigned error starts at least $r\Delta/3$ after its main term for large $a$. In particular these errors vanish if $K<\Delta/3$.

**A large individual row.** In the remaining case $r<2p/\Delta=O(H^2)$, and some row has size at least $c\Delta$ for an absolute $c>0$. After forming a possible artificial mark there is still such a row, with $c$ decreased. Hold one such $h_w$ out of (13), choosing the first largest if necessary. Write $\beta$ for the list after all the other insertions. Put
$$
                 A'_{\beta,m,w}=[s_\nu]\,h_m[H_2]\,h_w
                                            \prod_i s_{\beta_i}[h_i].
$$
By exactly the preceding argument, with (15) and $W\le p$ in place of (14), the bound at this stage is
$$
 A'_{\beta,m,w}\,q^{-m} F_\beta L_{m+\sum|\beta_i|}
        \exp\{at+o(rt\Delta)+O(H)\}.                                            \tag{17}
$$
Here the $O(H)$ includes the weight at most $p$ of the reserved row. Also $r\Delta\le 2a$. Relative to the start $a+1+E_\beta-m$, a contributing error can start at most $2a$ earlier, using the same strip and box estimates. We will change the comparison list for these errors.

## 6. Splitting the reserved row

Put $N=\lfloor a^{1/4}\rfloor$. If $E_\beta\le B/2$, make no deletions. Otherwise delete $l=\lceil H^8\rceil$ corners, each in a row numbered at least $a/H^5$. Each time we can choose such a corner. Indeed the total drop so far is at most $l(a+1)=o(B)$, and if every component has height below $a/H^5$ then $E\le p(1+a/H^5)=o(B)$ by (2). A bottom corner in a tallest component works. The index $i$ of each such component is at most $H^5$ since $i|\beta_i|\le p$. Write $\beta'$ for the remaining list and $l=0$ in the first case. In the second case
$$
                     E_\beta-E_{\beta'}\ge aH^3/2 .                              \tag{18}
$$
Each deletion bounds the previous transverse character by the new one times $h_i$, by the single-box rule.

The reserved row and the $l$ removed factors have total size $w'$ between $c\Delta$ and $p$. Replace them by $N$ factors with distinct degrees in
$$
                      [D/2,2D],\qquad D=w'/N ,
$$
of the same total size, using only indices absent from $\beta'$. We give details to ensure we can sum the resulting comparisons. We have $D\gtrsim a^{3/4}/H^2$. At most $2p/D=O(NH^2)$ occupied indices lie in this interval. Choose the first $N-2$ degrees on the side of $D$ opposite the current cumulative deviation from the mean, at distance at most $D/8$, avoiding occupied and previously chosen degrees. At zero deviation either side works. The deviation stays at most $D/8$. For the last two choose one in $[7D/8,9D/8]$ and force the other by the total. At most $O(NH^2)$ choices are forbidden by the two exclusion lists and their equality. Thus all choices can be made by a deterministic rule. Endpoints are interpreted by taking integers in the indicated intervals.

The ordered input list of degrees padded with zeros dominates the new list. Its largest degree is $w$ and its sum is $w+O(H^{13})$, while the first $l+1$ new degrees have sum at most $2(l+1)D=o(w)$. The inclusion of the old tensor product in the new follows from the tableau weight rule, or by successive unit transfers between symmetric powers. For a transfer from $u$ to $v$ with $u\ge v+2$ the inclusion follows by Pieri, and the usual dominance algorithm takes a unit from a surplus to a later deficit and sorts again.

Let $\rho$ be $\beta'$ with a single box at each of the new indices. Since all are distinct and absent, no extra symmetry has been imposed. In particular
$$
           A'_{\beta,m,w}\le A_{\rho,m},\qquad
             E_\rho=E_{\beta'},\qquad
               J_\rho=m+\sum|\beta_i|+N-l .                                    \tag{19}
$$
All preimages together for this $\rho,m$ cost at most
$$
                            \exp\{O(N\log H+H^9)\}.                              \tag{20}
$$
Indeed there are only $O(NH^2)$ occupied indices above $c\Delta/(2N)$ in the output, so the new ones can be specified in at most $\binom{O(NH^2)}{N}$ ways. Record $w$, $r$ and at most $l$ deleted boxes with index and coordinates, using polynomially many choices per box. Multiplicities of the earlier insertions were already summed in (17).

The hook product satisfies $D_\beta/D_\rho\le(1-q)^{N-l}$ at the real radius. Removing a box reduces the other affected hook lengths, and each new singleton contributes $(1-q)^{-1}$. In $Q_\beta/Q_\rho$ deleted numerators cost at most one and the new ones at most $(1-e^{-t\Delta})^{-N}$. We have the analogous estimate with exponent $2N$ for the change of $L_j$. Consequently (17), divided by $A_{\rho,m} q^{-m} F_\rho L_{J_\rho}$ and summed over preimages, is bounded by
$$
 (1-q)^{N-l}\exp\left\{-t(E_\beta-E_\rho)+O(at+N\log H+H^9)\right\},               \tag{21}
$$
using the worst case within each of the two choices of $l$. A zero denominator here means there is no assignment. When $l=0$ we have $K\ge B/3$. When $l>0$, (18) and the starting estimate after (17) give $K\ge aH^3/3$ for a contribution. In particular the new assignments do not affect any $K<\Delta/3$.

## 7. Coefficient extraction

All estimates will be relative to a main term with $A_{\rho,m}>0$. If $K<\Delta/3$ there are no assigned errors. The upper factors $Z_{\rho,m}/(\Pi D_\rho)$ equal one through all nonnegative powers below $\Delta$. Thus (6) gives exactly
$$
                    A_{\rho,m}\,[q^K]\,(1-q^d)\Pi D_\rho                         \tag{22}
$$
there, with the convention of zero for negative $K$.

For larger $K$ choose a circle separately for each final list and interpolation parameter. The assignments are fixed before this choice, and (9) permits finite truncation for the coefficient in question. All denominators in the retained terms are nonzero for $0<|q|<1$. Put $q_0=e^{-t}$ and use $q=q_0e^{i\theta}$ on the circle. For a product $Z$ denote the negative first and the second derivatives of $\log Z(e^{-t})$ by $\mu$ and $\sigma^2$.

**Large indices.** For $K>a^{19/10}$ use $Z=Z_{\rho,m}$ and solve $\mu=K$ in
$$
                  cK/(p+\sqrt K)\le M\le C\sqrt K .                             \tag{23}
$$
Here $K\le B$, so $M\gtrsim a^{9/10}$ and (10) holds. We detail the bounds to explain uniformity as $\Delta/a$ goes to zero. On the complex disk of radius $t/2$ about $t$ the log of the correction
$$
       (G/\Pi)Q_\alpha L_j,\qquad
          G/\Pi=\prod_{i>a}(1-q^i)\prod_{i=1}^a(1-q^{b+i}),
$$
is $O((M+a)e^{-t\Delta/2})=o(M)$ for any of our initial or final lists and counts. Use absolute geometric series for the logarithms. The same bound holds on the whole coefficient circle. On a disk of radius $t/4$ the first three derivatives cost $o(M^{j+1})$ in order $j$ by Cauchy's estimate.

The partition product $\Pi$ has mean comparable with $M^2$, variance comparable with $M^3$ and third log derivative $O(M^4)$ on the smaller disk for the last bound. These estimates follow by differentiating the geometric series, using the indices in $[M,2M]$ for the two lower bounds. The inverse hooks add nonnegative means and variances and cost $O(pM^j)$ in derivative order $j$. This proves existence and uniqueness in (23) for suitable absolute $c,C$, by the endpoint bounds on the mean and positivity of the variance. In particular $\sigma^2\gtrsim M^3$. The ratio of the third derivative bound to $\sigma^3$ tends to zero.

For clarity, we record the inversion estimates used here and at smaller indices. Uniformly for $M\to\infty$,
$$
 \frac{|\Pi(q)|}{\Pi(q_0)}\le\exp(-cM\min(1,M^2\theta^2)),\qquad |\theta|\le\pi.      \tag{24}
$$
On the indices in $[M,2M]$ bound the logarithm by $-c\sum(1-\cos h\theta)$. Use the quadratic bound for $M|\theta|\le1$, a uniform Riemann sum on $1\le M|\theta|\le10$, then the geometric sum bound $\pi/|\theta|$. Each hook factor has normalized modulus
$$
                \left(1+\frac{2e^{-ht}(1-\cos h\theta)}
                                    {(1-e^{-ht})^2}\right)^{-1/2}.
$$
On $|\theta|\le1/(20MH)$ those with $h\le 20MH$ give Gaussian decay on the scale of their combined variance, since $|h\theta|\le1$ and each addition to one is $O(M^2\theta^2)$. The other hooks give $o(M^3)$ variance by exponential decay. The normalized modulus of the correction is at most $\exp(o(M^3)\theta^2)$ on $|\theta|\le t/4$ by the second derivative bound, and $\exp(o(M))$ globally. On the arc from $1/(20MH)$ to $t/4$ one must use the quadratic bound on this correction. Combining the estimates gives $C e^{-c\sigma^2\theta^2}$ on the central arc and $O(e^{-cM/H^2})$ outside it.

Since $|1-q^d|/(1-q_0^d)\le 1+M|\theta|$, Taylor expansion on bounded intervals of $\sigma\theta$ and the Gaussian integral give
$$
 [q^K]\,(1-q^d)Z=(1+o(1))
                 \frac{q_0^{-K}(1-q_0^d) Z(q_0)}{\sqrt{2\pi\sigma^2}} .          \tag{25}
$$

**Small indices.** Let $\Delta/3\le K\le a^{19/10}$. Use $Z=\Pi D_\rho$ and solve $\mu=K$ first. The mean decreases continuously from infinity to zero as $t$ increases. We have $M\le C\sqrt K$ by the partition mean, so $t\Delta\gtrsim a^{1/20}/H^2$. All upper corrections differ from one by $O((1+M+a)e^{-t\Delta})$ on the circle, uniformly including the initial lists.

If $M\ge a^{1/4}$ the same inversion (25) holds for this $Z$. For the Taylor remainder, the absolute third derivative on the vertical line from hooks with $h\le20MH$ is at most
$$
      \sum_{h\le20MH}\frac{h^3 e^{-ht}(1+e^{-ht})}{(1-e^{-ht})^3}
                          \le C MH\,\sigma^2 ,
$$
with repetitions. Longer hooks cost $o(M^4)$. This suffices since $MH/\sigma\to0$. The other steps use (24) without the correction.

If $M<a^{1/4}$ change $t$ to give mean $K-a^{4/5}$, keeping $M=1/t<a^{1/4}$. This is possible since $a^{4/5}=o(\Delta)$ under (2). At the new radius we claim
$$
 [q^K]\,(1-q^d)Z\ \ge\
        q_0^{-K}(1-q_0^d) Z(q_0)\,a^{-C}\exp(-2ta^{4/5}).                       \tag{26}
$$
Use the probability distribution proportional to the coefficients of $(1-q^d)Z$ times $q_0$ to their index. It omits a geometric variable of mean at most $M$ from $\Pi$. Its variance is $O((1+M)^3+pM^2)=O(a^{3/2})$ by the geometric variance formula. With probability tending to one its index lies in $[K-2a^{4/5},K-2]$ by Chebyshev. Some index there has at least inverse polynomial probability. Inject its objects at index $K$ by adding a fixed partition of the difference avoiding $d$. Use ones unless $d=1$, in which case use twos and threes. This proves (26). On this circle $ta^{4/5}=o(t\Delta)$ as needed.

**Errors on the circles.** In the small range divide all integrals by $A_{\rho,m}q_0^{-K}(1-q_0^d) Z(q_0)$. The upper corrections in the main integral then cost at most a polynomial times $e^{-t\Delta}$ by the previous bounds. For assigned errors use (16) and (21) on the initial lists. All inverse hooks are bounded by their positive values and the correction moduli divided by their real values are bounded. The omitted $f_k$ cost at most $2/(1-q_0)$ and the factor $1-q^d$ has the preceding relative bound. These polynomial losses and the inverse of the lower bounds in (25) or (26) are absorbed by $\exp(-ct\Delta)$ after summing (16). In (21) only $l>0$ is possible since $B/3>a^{19/10}$ eventually. Then (18) gives $\exp(-ctaH^3)$ after losses, since $ta\ge a^{1/20}/C$ and $l=o(N)$. More explicitly, if $M\ge a^{1/4}$ the factor $(1-q_0)^{N-l}$ absorbs $\exp(O(N\log H+H^9))$, and for $M<a^{1/4}$ use $ta>a^{3/4}$. Thus the result throughout the small range is (22) times $1+o(1)$.

In the large range use the same normalization with the full $Z$. Apply (24) and the upper correction estimates to each initial list on its circle before performing the real bounds (16) and (21). In (24) keep only the partition decay and bound the hook ratios by one. For $|\theta|\le t/4$ the factor $f_k$ is bounded absolutely since $|1-q|\le C t$ and $|1-q^k|\ge1-e^{-kt}$. Elsewhere it costs $O(M)$. The integral introduces a factor
$$
                O\left(\int_{-t/4}^{t/4}(1+M|\theta|)
                     e^{-cM^3\theta^2}\,d\theta + M^2 e^{-cM}\right)
                            = O(M^{-3/2}).
$$
Compared with (25) this costs $O(\sqrt{1+p/M})$ by the variance upper bound. Its logarithm is $o(t\Delta)$ by (10), so (16) is negligible. In (21) we have $1-q_0\le a^{-9/10}/c$. For $l>0$ the energy drop absorbs $O(at)$, and for $l=0$ use $K\ge B/3$ in (23) to get $at=O(H^4)$. In both cases (21) is at most $\exp(-c N H)$, also negligible. This finishes the coefficient comparison.

## 8. The formula and the support boundary

In (2) the preceding estimates give
$$
 \begin{aligned}
 c_\lambda&=(1+o(1))\sum_{\rho,m} A_{\rho,m}\int_0^1 R_{\rho,m}(s)\,ds,\\
 R_{\rho,m}(s)&=
 \begin{cases}
 [q^K]\,(1-q^d)\Pi D_\rho,&K\le a^{19/10},\\[3pt]
 \displaystyle\frac{e^{tK}(1-e^{-td})Z_{\rho,m}(e^{-t})}{\sqrt{2\pi\sigma^2}},
                                    &K>a^{19/10}.
 \end{cases}
 \end{aligned}                                                                  \tag{27}
$$
In the second line of the cases use (23) with the full $Z=Z_{\rho,m}$. In both ranges the relative errors just proved are uniform, and a zero term incurs zero error. There is no probabilistic assumption about the distribution of the lists.

Every summand is nonnegative. At $K=0$ the coefficient in (22) is one. For $K\ge2$ the partition part alone permits the index, using ones if $d>1$ or twos and threes otherwise. For $K=1$ only $d=1$ and absence of hooks could give a zero. In (2), however, $K=1$ implies $E_\rho=B-a-2+m>0$ eventually, hence the list has a hook of length one. A minimizing list in (3) therefore gives a positive contribution at every $B\ge B_0$ in the stated range. At equality only $K=0$ can contribute and there are no corrections, by (22). This proves (4) and Theorem 2.

The scale restriction in (2) matters. For example in the direct calculation at $(a,b)=(9,10)$, both $\nu=(7)$ and $\nu=(7,1)$ give $B_0=7$. At $B=7$ the differences are zero and two, whereas the sums at the minimum in (3) are one and three. These are exceptions to applying the asymptotic first-value formula at small degrees. Both differences obey the ordinary inequality.

## 9. A family with positive source

Take $a$ tending to infinity and set
$$
 \begin{gathered}
 b=a+1,\qquad B=2\left\lfloor\frac{a^2}{2\log a}\right\rfloor,\qquad
 p=2\left\lfloor\frac a2\left(1-(\log a)^{-1/3}\right)\right\rfloor,\\
 1\le h\le\lfloor a/4\rfloor,\qquad w=p-2(h-1),\qquad
                        \nu=(w,2^{h-1}).
 \end{gathered}
$$
Here $L\sim\sqrt{\log a}$, $\Delta/a\sim(\log a)^{-1/3}$, so (2) holds. The height may grow linearly, and for $h=o(a)$ the third row itself is asymptotic to $a$. Since $\nu$ has even parts, $h_{p/2}[h_2]$ contains $s_\nu$. For example, in the symmetric algebra on quadrics take the product of initial principal minors of the generic symmetric matrix with powers $(\nu_i-\nu_{i+1})/2$. It is a nonzero highest vector of weight $\nu$. Thus $B_0=a+1-p/2$ and (4) gives strict comparison.

To see that the source is positive, use $a$ vector arguments and initial minors, with the first coordinate denoted by $x$. Take a squared determinant on the first $h+2$ arguments and a determinant on the first three to the power $w-2$. The resulting weight begins with three parts $w$ and has $h-1$ further parts two. Each argument has used at most $w$ letters. On disjoint pairs take binary determinants with even powers at most $2\lfloor(b-w)/2\rfloor$, summing to $B-w$. This is possible for large $a$, since $B=o(\lfloor a/2\rfloor(b-w-1))$. Complete the degree at each argument to $b$ with powers of $x$. All factors are highest and the resulting weight is $(ab-B-p,B,\nu)$. Symmetrize on the arguments. For generic real arguments with all $x$ positive, the terms are positive since all determinant exponents are even. The symmetrization is therefore nonzero.

**Remaining range.** The conclusion for a hypothetical unbounded sequence of failures strengthens the area restriction from [A](../linear-area/Area.md#1-results). Along the endpoint with $\lambda_1/(ab)\to1$, [The first row](../binary-minors/Minors.md#11-consequences-for-possible-failures) gives $p<a^{9/5}H^5$ and $a^2/H^2\lesssim B=o(a^2)$. By (2) one must also have
$$
                     p>a-\sqrt B\,\log^2(a/\sqrt B)
$$
eventually. The proof uses the margin $a-p$ in (9), (10) and (16). It leaves $p\ge a$ open in this regime and does not exclude the other endpoint $\lambda_1/(ab)\to0$.
