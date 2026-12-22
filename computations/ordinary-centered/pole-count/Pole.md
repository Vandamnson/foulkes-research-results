# The pole at one in ordinary Foulkes multiplicities

Research draft of 21 December 2026. The argument and its inputs await independent mathematical review. There is no formal verification. The unrestricted conjecture remains open.

## 1. An area bound at every height

Let $b\ge a$ and $\lambda=(ab-B-p,B,\nu)$ be a partition of $ab$, with $p=|\nu|$. Work in characteristic zero. We study
$$
                     c_\lambda=[s_\lambda](h_b[h_a]-h_a[h_b]).
$$

**Theorem 1.** For all sufficiently large $a$ and every $b\ge a$,
$$
          \boxed{\quad p\le a+\frac{a}{10^8(\log a)^{2/3}}
                              \quad\Longrightarrow\quad c_\lambda\ge0 .\quad}    \tag{1}
$$
The height and the individual rows of $\nu$ are unrestricted. There is no numerical onset.

**Theorem 2.** Put
$$
       H=\log a,\quad L=a/\sqrt B,\quad R=\sqrt B/(\log L)^{3/4},\quad Z_0=(aB)^{1/3}.
$$
Suppose that
$$
     b>a,\qquad a\longrightarrow\infty,\qquad L\longrightarrow\infty,\qquad
     L\le H^2,\qquad a/2\le p\le a+Z_0/1000 .                                     \tag{2}
$$
Then $c_\lambda\ge0$ eventually. In fact the relative formula of Section 7 holds, allowing equality.

To deduce (1) consider a sequence of failures. The [earlier area result](../nearly-linear/Margin.md#1-a-bound-approaching-the-smaller-degree) gives $p>a/2$ eventually. The [quadratic second row argument](../quadratic-second/Second.md#1-result-and-outline) gives $B=o(a^2)$ and [redistribution](../redistribution/Comparison.md#1-the-proposed-bound) gives $B+p>a^2/(10^7 H)^2$. Hence $L\le 2\cdot10^7H$ eventually. Since $Z_0=a/L^{2/3}$ and $1000(2\cdot10^7)^{2/3}<10^8$, this gives (2), a contradiction.

We use three drafts from this investigation. Write G for [Counting occupied factors](../generator-count/Count.md), M for [The area below two rows](../nearly-linear/Margin.md), and D for [Long columns](../column-remainders/Columns.md). In G the bound on height enters when the two exterior factors of binary extraction are expanded as ordered singleton rows. Here we remove the contribution of one scalar pole from each endpoint first. After subtraction a long exterior column either occurs with very few nonlinear factors or brings enough scalar degree to pay for its rows. For the pole contribution itself an exact factorization removes the exterior letters. It matters that the inner degree changes between orientations. The residues need not agree.

There is a second problem at the differentiation step. The cutoff has to respect the cancellation of the pole and the projection onto columns. We count a subtracted generator by its entire transverse size. Only after the exterior factors have been eliminated do we change back to counting occupied factors in the untouched product.

## 2. The counting estimate

Use G (3)–(5) with $\delta=1/10$, $J=\lfloor(1-\delta)a\rfloor$, $V_i=h_i(X)$ and $H_{\ge2}=\sum_{i=2}^J V_i$. The reference number $\mathcal B$ uses a mark $h_m[H_{\ge2}]$ with $m\ge1$, and pairs $(i,v)$ of multiplicity $n_{iv}$, carrying $h_{n_{iv}}[V_i]$. Here $1\le i\le J$, $v\ge u_i=\mathbf1_{i=1}$. Include the multiplicity of $s_\nu$ in the product, weighted by the ordinary partition number $\mathsf p(X_0)$, for
$$
         m+\sum n_{iv}\le J,\qquad
         X_0+\sum v n_{iv}-m=B-a-1,\qquad X_0\ge2.
$$
Sum over all these choices. We allow $\mathcal B=0$.

**Lemma 3.** Take retained pairs of sizes $2\le i\le J$ at scalar exponents $v\ge0$, singleton rows $V_{t_v}$ with $v\ge0$ and a further list of individual rows. Let their total transverse size be $p$, of which the singletons and further rows supply at least $ca$ for fixed $c>0$. Allow a scalar cost $I\ge0$ in addition to the singleton cost, and put
$$
     T=I+\sum v t_v,\qquad X_0+T+\sum v n_{iv}\le B+C_1a,\qquad X_0\ge0.
$$
Here $I$ is integral and $C_1$ fixed. Suppose the further list has $O(R+\sqrt T)$ rows. For fixed retained pairs and singleton profile allow at most $\exp(o(R)+C_2\sqrt T)$ choices of lists and labels including numerical weights, with fixed $C_2$. The row and label constants and the term $o(R)$ are uniform over the groups defined by $T$. Then the sum of the multiplicities of $\nu$ in these products, weighted by $\mathsf p(X_0)$, is at most $e^{-c'R}\mathcal B$ for some $c'>0$.

**Proof.** In [G, Lemma 3](../generator-count/Count.md#3-a-counting-lemma) set $N=\lceil C_3\max(R,\sqrt T)\rceil$, $U=\lceil C_4N^2/a\rceil$ with constants chosen successively. Fix the input constants first, then $C_3$ for the number of rows and finally $C_4$ for the number of choices. The scalar budget released is now $T$ including $I$. The distinct exponents of the singletons number at most $1+\sqrt{2T}$. Choose $C_3$ large enough that these and the further list use at most $N/20$ rows. The number of removals in G (7) is still $o(R/\log L)$ when needed, since $T<3NU$ forces $\sqrt T<R$ eventually. The sum of degrees to redistribute is at least $ca$ and at most $2a$. The mark and $N$ new pairs in G (8) fit alongside the retained factors since $p/2+N+1\le J$ eventually. All other scalar room estimates there use (2) and $p\le2a$. The additional preimage cost in the logarithm is $o(R)+C_2\sqrt T=O(N)$, independent of $C_4$. Increase $C_4$ as in G. This gives the claimed exponential saving. No positivity assumption on $\mathcal B$ is used in that comparison.

We will repeatedly record $s=O(B/a+1)$ further factors. This is $o(R)$. Ordered positive sizes of sum at most $2a$, including a weight at most the product of those sizes and a factor exponential in $s$, have total cost $\exp(o(R))$ by the binomial bound and arithmetic-geometric mean. Indeed $s(1+\log(2a/s))=o(R)$ uniformly. If scalar levels are also recorded, an unordered multiset of $s$ pairs of positive sizes and nonnegative levels of total size at most $2a$ and total level at most $2B$ costs
$$
           \exp\left(O\left(s\left(1+\log\frac{aB}{s^3}\right)\right)\right)
                       =\exp(o(R))                                              \tag{3}
$$
for $s\ge1$. Use the product estimate at the end of G, Section 3. The exponent is increasing up to any fixed multiple of $B/a$ eventually, where it is $O((B/a)\log L)=o(R)$.

**Lemma 4.** Put $N=\lfloor Z_0/30\rfloor$. Suppose we have the inputs of Lemma 3 with $I=0$ and at most $Z_0/500$ retained pairs, counted with multiplicity. Instead of its row and label allowances, suppose that expanding the retained factors into individual rows gives, together with the further rows and the singleton rows, at most $N/10$ rows in all. Allow $\exp(o(Z_0))$ choices and total numerical cost for the labels and further list at fixed retained pairs and singleton profile. Then the same sum is at most $e^{-cZ_0}\mathcal B$. We do not require that a positive fraction of the boxes come from the singletons and further rows.

**Proof.** Expand the retained symmetric powers by inclusion in tensor powers. Redistribute all the row degrees into one mark $V_2$ and $N$ distinct pairs. Set $D_0=(p-2)/N$ and $U_0=\lfloor B/(4N)\rfloor$. Then $NU_0\le B/4$, $D_0\to\infty$, $2D_0<J$ and
$$
                  U_0D_0\ge \frac{B}{5N}\frac{a}{3N}\ge1800N .
$$
Use the choices of [G (8)](../generator-count/Count.md#3-a-counting-lemma) with no forbidden old pairs. The new degrees lie in $[D_0/2,2D_0]$ and sum to $p-2$. Each scalar level is between one and $U_0$. The bounded deviation construction chooses the next degree within $D_0/8$ of the average on the side compensating the accumulated deviation. For the last two use a common level, choosing one degree in the same interval and forcing the last by the sum. At most $2N$ previously used pairs and $U_0$ equal-pair choices are lost at that step. Thus there are at least
$$
                       (U_0D_0/32)^{N-1}/N!\ge e^{3N}
$$
unordered outputs eventually. Here $\log(1800/32)>4$. The old degrees dominate the new ones by the prefix averages, since there were at most $N/10$ old rows. Pieri gives the inclusion of the old tensor product in each new one. Each output has only $N+1\le J$ factors including the mark, and its residual partition size $B-a-\sum v$ exceeds two eventually. We can use just one partition there.

For $m\ge1$ old retained pairs the multiset estimate in (3), now with explicit constants, is
$$
              \exp\{m(7+\log(2aB/m^3))\}\le e^{2N}
$$
eventually. Indeed weight each pair by $y e^{-u i-zv}$ with $u=m/a$, $z=m/(2B)$ and $y=m^3/(2aB)$. The logarithm of the product of geometric series is at most $4y/(uz)=4m$ by $y\le1/2$, $z\le1$. Each permitted multiset contributes at least $y^m e^{-3m}$. The displayed exponent increases through $m=Z_0/500$, where its ratio to $Z_0$ is $(7+\log(2\cdot500^3))/500<2/30$. The empty multiset costs one. The singleton profiles and the old partition weights together cost $\exp(O(\sqrt B+\log a))=\exp(o(Z_0))$ by the partition bound. Summing over the remaining labels and polynomially many counts preserves the saving. This proves the lemma.

## 3. The endpoints and their poles

Put $Y=X/q$, $\mathcal H(X)=\sum_{i\ge0}V_i$, $\mathcal S[F]=\sum_{j\ge0}h_j[F]$, and $\Pi=\prod_{i\ge1}(1-q^i)^{-1}$. We work through degree $p$ in $X$. The tag $y$ and the slot variable $z$ are single letters. Write $\mathcal T$ for keeping tag degrees through $J$ and summing them. For a choice of positive sizes $1,\ldots,M$ define
$$
 \begin{aligned}
    P_M(z,x)&=\mathcal S\left[
     \frac{z}{1-q}\left(y\sum_{i=1}^M V_i
                        -xq\sum_{i\ge1} y^i q^{-i} V_i\right)\right],\\
                E&=1/(\mathcal H(yX)\mathcal H(yY)),\\
    W_{n,f,M}&=[z^n]\, E P_M(z,q^f)/C_f(z),\qquad C_f(z)=\prod_{v=0}^f(1-zq^v).
 \end{aligned}                                                                   \tag{4}
$$
Here $(n,f)$ is $(b,a)$ or $(a,b)$. The first sum for $M=\infty$ uses all sizes. All negative factors are left in the second sum for both choices of $M$.

**Claim.** With $U=q^a$, $V=q^b$, set
$$
      c^0=[q^Bs_\nu]\,(1-q)\mathcal T(W_{b,a,J}-W_{a,b,J}).
$$
Then
$$
                       |c_\lambda-c^0|\le e^{-cR}\mathcal B                      \tag{5}
$$
for some $c>0$. Throughout the proof constants in such savings may decrease.

At $y=1,M=\infty$, (4) uses scalar levels $0,\ldots,f-i$ for $i\le f$, as in [binary Weyl extraction](../linear-area/Area.md#2-interpolation-with-fixed-columns). The term at $i=f+1$ vanishes. Larger sizes give a virtual negative of the levels $f-i+1,\ldots,-1$, which must be removed for the true endpoint. Only one such row is possible by (2), and the remaining transverse degree is at most $Z_0/1000$. Both exterior columns can then be bounded by ordered singleton rows. The choices of their lengths and the large row and its scalar exponent cost a polynomial. All other factors are true levels, the remaining pure factor count is bounded by ordinary partitions, and the negative scalar shifts total $O(a)$. The number of remaining occupied factors plus the two exterior lengths is at most $Z_0/1000$. Even using the large row this fits $N/10$ in Lemma 4, and the retained count is at most $Z_0/500$. Use that lemma with the exterior lengths recorded as labels. Thus this change costs at most the error in (5), also with the factor $1-q$.

**Removing the pole.** For the difference between the full and cut expressions, subtract from each $W_{n,f,M}$ its pole contribution
$$
                  W^{\rm pole}_{f,M}=
                        \frac{E P_M(1,q^f)}{\prod_{v=1}^f(1-q^v)}.              \tag{6}
$$
This just evaluates the numerator of the simple pole $1/(1-z)$ in (4) at $z=1$, with the remaining denominator included. We estimate (6) only after taking the difference of orientations. We have already charged the discrepancy from the true endpoint at $y=1$. The full version for this pole calculation uses (4) with $M=\infty$, including the virtual sizes.

In (6) cancel the positive singleton at scalar level zero. The remaining expression is
$$
 \begin{aligned}
       \Pi\,\mathcal S\left[
              y\frac{qV_1+\sum_{i=2}^M V_i}{1-q}\right]
          \sum_{s\ge0}(-q^{f+1})^s
               \frac{e_s[\mathcal H(yY)/(1-q)]}{\mathcal H(yY)} .
 \end{aligned}                                                                   \tag{7}
$$
Indeed the scalar part of the exterior series gives $\prod_{v>f}(1-q^v)$. The $s=0$ term is independent of $f$, hence cancels for each choice of $M$ and cutoff. For $s\ge1$ the quotient is nonnegative and bounded coefficientwise in Schur characters by its numerator. As in the [one-pole calculation](../binary-asymptotics/Partition-shift.md#1-positive-terms-of-a-signed-expansion), take alternating polynomials on $s$ vector sites with one scalar variable per site. Splitting off the mean of the vectors factors out its symmetric algebra $\mathcal H(yY)$, including the tag on each box. This proves both assertions by using the constant of that factor for the bound.

Only $s=O(B/a+1)$ can contribute since the negative shift from $Y$ is at most $p$. Expand the numerator into multisets of $s$ pairs $(i,v)$ with $i\ge0$, $v\ge0$. Bound each exterior power on a pair by the ordered product of its rows. Positive sizes satisfy (3). For the zero sizes we must also use a small count. The zero sizes form a subset of $s_0\le s$ distinct scalar levels, since the row of size zero has dimension one. For $s_0>0$ weight each by $e^{-s_0v/(2B)}$ and divide by $s_0!$ in the ordered sum. The count is at most
$$
               e^{s_0}\left(1+2B/s_0\right)^{s_0}/s_0!
                      =\exp(o(R)),
$$
since $s_0(1+\log(B/s_0^2))=o(R)$ uniformly. The total positive scalar level available is at most $B+p\le2B$ eventually.

For the difference of the full and cut versions of (7), either a positive row above size $J$ was used or the tag exceeded $J$. Pull out the large positive rows individually, of which there are boundedly many. Write $k$ for the singleton size, $m_+$ for the count of positive nonlinear factors and $D_-$ for the transverse degree of the alternating quotient. In the second case the alternating quotient is homogeneous of transverse degree $D_-$, so $k+2m_++D_-\le p$. Thus
$$
             2J<2(k+m_++D_-)\le p+k+D_- .
$$
Thus in either case the singletons and further rows supply a fixed positive fraction of $a$. The scalar condition of Lemma 3 holds with $I=0$ by dropping positive costs and allowing the shift by at most $p$. This proves (5) for the pole contributions.

## 4. The remainder of an endpoint

Fix the positive nonlinear pairs and the negative nonlinear pairs of (4). Write $m_+,m_-$ for their counts and $D_-$ for total negative transverse size. Use $A=n-m_+-m_-$, which is positive since $m_++m_-\le p/2$. The singleton part, including $E$, gives the same scalar alphabet for both choices of $M$. Its contribution on a shape $\tau$ of size $k$ to $W-W^{\rm pole}$ is $y^k$ times
$$
  \Phi_\tau=[z^A]\,\frac{s_\tau[zV_f^{\rm sc}-1-q^{-1}]}{C_f(z)}
            -\frac{s_\tau[V_f^{\rm sc}-1-q^{-1}]}{\prod_{i=1}^f(1-q^i)},
       \qquad V_f^{\rm sc}=1+q+\cdots+q^{f-1}.                                 \tag{8}
$$
This follows by Cauchy as in [D, Section 1](../column-remainders/Columns.md#1-the-scalar-factor). We compare full and cut versions with these data fixed, before absolute values. Only positive nonlinear sizes above $J$ or
$$
                        k+m_++D_->J
$$
need to be estimated. Here $k+2m_++D_-\le p$, since every negative nonlinear pair of size $i$ contributes degree $i$. The same inequality as after (7) guarantees the required transverse size in Lemma 3. Pull out all positive sizes above $J$ and bound the negative factors by ordered rows within each pair. Their levels give unordered multisets as in (3). The count $m_-$ is $O(B/a+1)$ by charging $(f+1)m_-$ and allowing at most $p$ for the negative shifts in (8) and the fixed factors together.

We explain how each bound for (8) is converted to a bound on the multiplicity. Put $l=\ell(\tau)$. A straight character $s_\gamma[zV_f^{\rm sc}]$ with $\gamma\subseteq\tau$ gives scalar exponent $\sum v t_v$ and coefficient equal to the multiplicity of $s_\gamma$ in $\prod_v V_{t_v}$, by Cauchy. Since $s_\tau$ occurs in $s_\gamma V_1^{k-|\gamma|}$ by Pieri, we may use the singleton profile $t_v$ and $k-|\gamma|$ further rows of size one. This bounds the product of that scalar multiplicity and the desired multiplicity after multiplying by the fixed nonlinear character. All intermediate shapes of size at most $p$ cost $\exp(O(\sqrt a))=\exp(o(R))$ choices for a bounded number of diagrams, by the partition bound used in G. In particular one must retain the scalar multiplicity in this step.

**Few occupied factors or short first column.** Write $\sigma$ for $\tau$ minus its first column. If $l\le R$ or $A-|\sigma|\le2R$, expand both terms of (8) using two vertical strips. At most $2l$ extra singleton rows arise, the downward scalar costs are bounded by $p$, and both the pure rectangle and the denominator at $z=1$ are bounded by $\Pi$ coefficientwise. For $l\le R$ use Lemma 3 with $I=0$.

For $A-|\sigma|\le2R$, put $m=m_++m_-$. Since $p\ge2m+k$, we have
$$
                 2R\ge A-|\sigma|\ge a-p+l+m,\qquad
                      l+m\le Z_0/1000+2R.
$$
In particular $m\le Z_0/500$ eventually. Including the at most $1+\sqrt{2(B+p)}$ positive singleton levels gives at most $2l+m+O(\sqrt B)\le Z_0/500+o(Z_0)<N/10$ rows, using $\sqrt B=o(Z_0)$. Lemma 4 applies. The extra singleton list is specified by its length and the possible intermediate diagrams cost $\exp(o(Z_0))$ choices.

**Long first column with spare slots.** In the remaining case $l>R$ and $A-|\sigma|>2R$. We have $aR/B\to\infty$.
Apply the first-column expansion [D, Section 3](../column-remainders/Columns.md#3-proof). The first term of $U_\tau$ contributes exactly its pole value since $A\ge|\sigma|$. The second term has zero pole value and starts at least at $1+f(A-|\sigma|)-\ell(\sigma)>B+p$ eventually. Thus in both parts of (8) it suffices to bound the error of the first-column expansion.

Write $Z=zV_f^{\rm sc}$. Before division by $C_f(z)$ the error is a signed sum, over $0\le j<\tau_1$ and $l+j+2\le i\le f$, of
$$
              q\,[i-l-j-1]_q\,e_i[Z]\,
                           s_{\sigma/(j)}[Z-1-q^{-1}] ,                        \tag{9}
$$
where $[t]_q=1+\cdots+q^{t-1}$. This follows by subtracting the extended elementary sum in D. For the pole term set $z=1$ in this numerator. The pure factors in both parts are again bounded by $\Pi$. Remove the horizontal strip of size $j$ by skew Pieri and then the two vertical strips. The resulting $\gamma$ has
$$
                    k-|\gamma|\le l+j+2l\le3i .
$$
The elementary factor in (9) chooses $i$ distinct nonnegative scalar levels of sum $I\ge\binom i2$. Thus the number of further rows here is $O(1+\sqrt I)$, and the number of level subsets is at most $2\mathsf p(I)$, allowing for zero. These are exactly the extra row and label allowances of Lemma 3 with $T=I+\sum v t_v$. The bound $I\le B+p$ forces $i=O(\sqrt B)$, so the number of terms in the short polynomial is polynomial in $a$ even when $f=b$ is unbounded. Counts and total shifts also cost polynomial factors. The positive scalar total is bounded by $B+p$, since negative shifts cost at most $p$. This proves (5) for the remainders and completes the proof of the claim.

The order of subtraction is important. At an individual orientation the first term of $U_\tau$ generally depends on $f$. We subtract the pole at that same orientation in (8). The separate estimate (7) compares the two poles.

## 5. Interpolation through the cutoff

Use $P(z)=P_J(z,x)$, $d=b-a$, $x=(1-s)V+sU$, $0\le s\le1$, and
$$
 \begin{gathered}
       G_0=\prod_{i=1}^a\frac{1-q^{b+i}}{1-q^i},\qquad
       \mathcal L(z^j)=L_j=
         \prod_{v=0}^{j-1}\frac{(1-Uq^{-v})(1-Vq^{-v})}
                                  {(1-UVq^{-v})(1-xq^{-v})}.
 \end{gathered}
$$
Apply the substitution for the single letter $x$ after plethysm. Every power of $z$ in $P$ is at most its tag degree. Thus $G_0\mathcal T E\mathcal L[P]$ at $U,V$ in place of $x$ gives exactly $\mathcal T W_{b,a,J},\mathcal T W_{a,b,J}$, by the two Gaussian rectangles. Differentiate as in [G, Section 4](../generator-count/Count.md#4-tagging-the-occupied-factors). With
$$
  \begin{aligned}
    f_k&=\frac{q^{k-1}(1-q)}{1-q^k},\\
    C(z)&=\sum_{k\ge1} f_k x^{k-1}
       \left(\frac{P(z/q^k)}{P(z)}-1-z^k\sum_{i\ge1} h_i((yY)^k)\right),
  \end{aligned}
$$
we obtain
$$
     c^0=[q^Bs_\nu]\,q^{a+1}(1-q^d)G_0
                   \int_0^1\mathcal T E\mathcal L[P(z)C(z)]\,ds.                \tag{10}
$$
In the cycle term each letter of $yY$ is raised to the $k$th power. Its tag at transverse size $ki$ is $ki$ exactly, since the negative part of $P$ has tag $i$ on size $i$. Thus the modification in G (14) is unnecessary.

Use [the two recursions](../linear-area/Area.md#3-removing-the-exterior-factors) as in G, Section 6. The levels of $P(z/q^k)/P(z)$ at depth $v=1,\ldots,k$ are
$$
           \mathcal S\left[yzq^{-v}\sum_{i=1}^J V_i\right],\qquad
           \mathcal S\left[-zxq^{1-v}\sum_{i\ge1}y^iq^{-i}V_i\right].
$$
The positive singleton portion is unchanged. Projection onto a column sees only singletons in $P$, so its cancellation holds at every tag degree. The divided differences used before the moment identity lower the maximum $z$ power by one, also in the projected correction after combining at fixed $x,y$ degrees. All other factors have $z$ degree at most the tag. Thus only $L_j$ with $j\le J$ are needed.

The result inside the integral is $\mathcal T\mathcal L[A(z)F(z)]$ with
$$
                     A(z)=P(z)/\mathcal H(yzX).
$$
Here $F$ is the entire auxiliary expression produced by the recursions, including their shift coefficients and the $f_k$. In the terminology of [M, Section 3](../nearly-linear/Margin.md#3-counting-levels-and-rows), its order is $r=k-1+\sum h'+\sum l$, where the $h'$ are shifts and $l$ are occupations at negative levels. Its order-zero term is $\mathcal S[yzq^{-1}H_{\ge2}]-1$. We recall the properties used for higher orders.

* The scalar powers before shifts start at $ra$, with coefficient cost at most $C_5^r$ apart from the single $f_k$ and the row weights. The positive nonlinear levels occur at distinct depths at most $r+1$, with one tag and one $z$ power per generator.
* There are $O(r)$ individual rows, each of size $i$ with tag $i$, weight at most $i$ and downward scalar shift at most $(r+1)i$. This includes negative levels, where the shift is $v-1+i$, and projected columns expanded into singletons. The sum of $z$ powers on these rows is at most their total size $W$.
* The column part of the auxiliary expression vanishes after summing at fixed $x,y$ degree, before multiplication by $A$. Combine the contributing values of $k$ in the projection identities before taking absolute bounds. Individual cycle terms need not have vanishing projection.

Here is a direct check of the bookkeeping. At depth $v$ and positive nonlinear occupation $n$, the tag and $z$ power are both $n$ and the shift is $vn$. Its singleton part of size $i$ has tag and $z$ power $i$, and shift $vi$. A negative row of size $i$ has tag $i$ and $z$ power one. Its shift before paying for $x$ is $v-1+i$. An exterior power of occupation $l$ there is bounded by $l$ ordered rows. The two cycle expressions of [the recursions](../linear-area/Area.md#3-removing-the-exterior-factors) use at most $k$ rows each by $\mathcal H((yY)^k)=\prod_{\zeta^k=1}\mathcal H(\zeta yY)$. Every term has tag equal to transverse size, and its $z$ power before division is at most that size.

A shift of size $h'$ moves all old depths down by $h'$ and inserts at most one positive level per depth from one to $h'$. Omitting a singleton portion leaves that depth available for its nonlinear factors. The successive blocks thus have disjoint depths, with maximum $k+\sum h'\le r+1$. The divided difference of a row of size $i$ contributes powers zero through $i-1$ of $z$, all with tag $i$. Their later shifts therefore cost at most $(r+1)i$ including the initial shift. The column projection before its extra singleton factor uses at most $k-1+\sum l$ boxes. Each positive singleton portion and each ordered negative row contributes at most one box there. The division by $z-1$ in that correction can be effected by replacing $z^v$ by $(z^v-1)/(z-1)$ after the fixed-degree cancellation at one. It costs at most $r+1$ terms. At fixed initial $x$ degree all the contributing values of $k$ have the same $k-1+\sum l$. This allows the projection to be taken before the estimates at each order.

The scalar coefficient for a shift of size $h'$ is the coefficient of $w^{h'}$ in
$$
                 1-\frac{(1-Uw)(1-Vw)}{(1-UVw)(1-xw)} .
$$
It starts at $ah'$ and has absolute coefficient sum at most $4(h'+1)$. The choices of shifts, cuts between the two recursions and negative occupations are bounded by an exponential in $r$ by compositions. This gives the bounds of G (17)–(19), with the increased tag for a row in a negative level. The [explicit row count](../prefix-area/Prefix.md#4-the-second-use-of-the-prefix) is at most $32r$. In either version of $A$ below, a term through the retained cutoff has downward scalar shift outside $A$ at most $(r+1)J$, while $A$ itself starts at nonnegative powers since its allowed sizes are at most $J$. Thus $r=O(B/a+1)$ for a contribution, and the shift expansions are finite for the coefficient in question.

## 6. Changing the tags after the recursions

Change only $A$, leaving $F$ unchanged. Write
$$
        A^\flat(z)=\mathcal S\left[yz\sum_{i=1}^J
                             \frac{q^{u_i}-xq^{1-i}}{1-q}V_i\right].
$$
We claim that the change from $A$ to $A^\flat$ in (10) after the recursions costs at most $e^{-cR}\mathcal B$. In $A$ the negative sizes above $J$ are already beyond the cutoff. Restrict them to $J$ before comparison. Expand the remaining negative part in exterior powers and keep track of its multiset of pairs $(i,v)$, $v\ge0$. A pair contributes $-zxq^{1-i+v}$ at the letter level, with tag $i$ in $A$ and one in $A^\flat$. Write $s_-$ for their count and $D_-$ for their total transverse degree. The moment index is unchanged. A term retained in both versions has identical weight once we sum its tag coefficients.

The discrepancy consists exactly of terms whose new tag is at most $J$ and whose old tag exceeds $J$. Let $n_1$ be the positive singleton count in $A^\flat$, and $j_2$ the count of positive nonlinear generators in $A^\flat$ and all auxiliary levels. Then
$$
 \begin{aligned}
      n_1+j_2+W+s_-&\le J<n_1+j_2+W+D_-,\\
                    n_1+W+D_-&>2J-p .
 \end{aligned}                                                                   \tag{11}
$$
For clarity, the minus sign in the alphabet gives a signed exterior expansion. A selected negative pair of size $i$ contributes positive transverse degree $i$ in every term of that expansion. Thus
$$
            p\ge n_1+2j_2+W+D_-,\qquad
           2(n_1+j_2+W+D_-)\le p+n_1+W+D_- ,
$$
which proves the second line of (11). These are counts before any marking. We use absolute bounds here, restoring the column of each majorant if needed.

Bound each negative pair group by ordered rows of its own size. Record the negative pairs by (3), and the $O(r)$ individual rows of $F$ as in Section 2. Here are the details of the scalar budget and label counts.

**Scalar budget.** Use [G (16)](../generator-count/Count.md#5-passing-to-unrestricted-scalar-exponents) with no hook factors, after expanding the explicit powers of $x$. The moments have count at most $J$. Thus one can replace the coefficient of $(1-q^d)G_0L_{j'}f_k$ by the ordinary partition count $\mathsf p(X_0)$ at the residual scalar size, with cost $\exp(o(R))$. The other scalar coefficients from the shift polynomials have total absolute size at most $C_5^r$, and powers of $x$ substitute convex combinations of $U,V$.

Translate the scalar levels on all positive nonlinear pairs up by $r+1$, including the unshifted pairs from $A^\flat$. Auxiliary depths then become $0,\ldots,r$, disjoint from the translated levels of $A^\flat$. There are no new coincidences. Keep all positive singleton levels unchanged. Let $S$ be the sum of these translated positive levels with their multiplicities, including the unchanged singletons, and $V_-$ the sum of scalar levels $v$ of the negative pairs from $A^\flat$. The grade equation implies
$$
 \begin{aligned}
   X_0+S+V_-+as_- &\le B+ D_- +(r+1)(j_2+W)-ra\\
                   &\le B+p+J-r(a-J).
 \end{aligned}                                                                   \tag{12}
$$
Indeed the individual shifts cost at most $(r+1)W$, the new levels cost $(r+1)j_2$, and the negative pairs have exponent at least $as_-+V_--D_-$. We dropped the positive outside power. The second line of (12) uses $j_2+W\le J$ from the new tag in (11). The old tag exceeds the cutoff here. In particular $s_-=O(B/a+1)$, $V_-\le2B$ eventually and Lemma 3 applies with $I=0$.

**Labels.** At fixed $r$ the shift histories, choices of occupations in the negative auxiliary levels and cuts into blocks cost $C_6^r$ by compositions as in M. For the positive nonlinear levels one recovers the original level from the translated scalar exponent, even if its occupation is large. The cycle bounds and the ordered sizes of individual rows cost $\exp(o(R))$ by Section 2. For divided differences one may sum the possible $z$ powers at cost at most $i$ per row of size $i$, already allowed there. The projection correction costs at most $r+1$ choices for the quotient by $z-1$. The scalar index, counts and moment index each have polynomially many possibilities, since only total exponents through $B+O(a)$ in (12) matter. For powers that may involve arbitrarily large $b$, one may instead sum with their absolute weights before counting, using (12) for every contributing exponent. Thus (11) and Lemma 3 give the claimed error.

## 7. Relative comparison

At this point the untouched factor $A^\flat$ and all the main terms are the ones in G (18). Write $\mathcal M$ for [G (22)](../generator-count/Count.md#7-relative-comparison) with our cutoff $J$. We claim
$$
                       c_\lambda=(1+o(1))\mathcal M,\qquad
                                  \mathcal M\ge0.                               \tag{13}
$$
We detail why the estimates of G apply.

After changing the tags the positive scalar exponents subtracted in the principal specialization numerators and moment products are at least $\delta a/2$ eventually. Indeed all component sizes and counts are at most $J$, and the smaller of an occupied size and its component height is at most $\sqrt p$. The starting estimates give $r=O(B/a+1)$ and initial energies at most $B+O(a)$, hence component heights $O(\sqrt B)$. Those bounds use only (2) and the tag cutoff.

For $W>r(a-J)/2$ we have $r=O(1)$, $W\ge\delta a/2$. Apply G (16) to the untouched specialization and translate the positive levels as in (12). All individual rows serve as further rows in Lemma 3. This gives at most $e^{-cR}\mathcal B$.

For $W\le r(a-J)/2$ keep the deepest positive nonlinear level as a mark, forming a marked pair from the noncolumn part if necessary. The projection cancellation at fixed tag remains valid since only the untouched factor was changed. The new tag on each negative auxiliary row is at least one. Thus the reverse strip and corner estimates in [G, Section 6](../generator-count/Count.md#6-the-shifted-terms) still apply. The assigned count is at most $J$. The bound on the cost of the shifted levels and rows is $rJ+W$, since each individual row of size $i$ uses $i$ tags and has shift at most $ri+i$. The same bound covers the initial exponent change for the strips by the combined column calculation after [equation (21) of the prefix argument](../prefix-area/Prefix.md#5-comparison-of-the-errors). The separate corner cost is $O(r\sqrt B)=o(ra)$. Therefore G (20)–(21) hold, including the starting delay $r(a-J)/3$.

The coefficient comparison in G, Section 7 now gives $(1+o(1))\mathcal M$ for the main and small-row terms, and $\mathcal M\ge e^{-o(R)}\mathcal B$. Those estimates use $p=O(a)$, the cap margins just proved, and $L\to\infty$, $L\le H^2$. The strict positivity argument following G, Lemma 3 would use a height hypothesis and is omitted. If $\mathcal M=0$, (5) and both counting errors vanish because $\mathcal B=0$. For the small-row terms the starting delay and the exact low-index extraction in G give equality as well. This proves (13) and Theorem 2.

The restriction on $p-a$ enters the pole subtraction in Section 4. If $f(A-|\sigma|)$ is too small to eliminate the second term in D, Proposition 1, the argument needs $l+m$ small enough for Lemma 4. When $p-a$ is a positive fraction of $a$ the present argument does not guarantee that inequality.

## 8. A family outside the two earlier shape tests

Put $H=\log a$ and take
$$
 \begin{gathered}
     b=a+1,\qquad B=2\lfloor a^2/(2H^2)\rfloor,\qquad
     h=\lfloor Z_0/2000\rfloor,\qquad
     p=2\lfloor(a+Z_0/2000)/2\rfloor,\\
     w=p-2(h-1),\qquad \nu=(w,2^{h-1}).
 \end{gathered}
$$
Then $L\sim H$ and $Z_0\sim a/H^{2/3}$. Thus $p>a$, $w=a-Z_0/2000+O(1)$ and (2) holds eventually. All parts of $\nu$ are even. The term with $m=p/2$ marked pairs and no ordinary pairs occurs with multiplicity one by the symmetric square identity. It fits under $J$ and gives $K=B-a-1+m\ge2$. Hence $\mathcal B>0$ and the comparison is strict eventually.

The source is positive. On $a$ vector arguments take a squared initial determinant on the first $h+2$, and on the first three an initial determinant to the even power $w-2$. This gives weight $(w,w,\nu)$. Use binary determinants on disjoint pairs among the remaining arguments with even powers summing to $B-w$, each at most $2\lfloor b/2\rfloor$. There is room since $h=o(a)$ and $B=o(a^2)$. Complete each argument to degree $b$ with the first coordinate. This gives weight $\lambda$. Symmetrization is nonzero by evaluation on generic real vectors with positive first coordinate.

The ratio $h/\sqrt B$ tends to infinity, exceeding the height test of G. For the [prefix test](../prefix-area/Prefix.md#1-main-result) the sum of $p$ and even the first row of $\nu$ is $2a+O(1)$. The required deficit there is at least $4\sqrt B\,\log^2 L$, which tends to infinity. This explains the role of the pole subtraction in this example. The method here still gives no fixed positive fraction above $p=a$ at arbitrary height.
