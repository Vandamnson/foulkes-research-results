# A partition estimate between short second rows and the binary saddle

Local research draft, 13 December 2026. Independent review pending. Characteristic zero. This argument concerns the ordinary Foulkes multiplicities.

Let $\lambda=(A,B,\nu)\vdash ab$, $a<b$, $m=|\nu|$, $d=b-a$. Write
\[
           c(\lambda)=[s_\lambda](h_b[h_a]-h_a[h_b]).
\]

**Theorem 1.** For all sufficiently large $a$ the comparison $c(\lambda)\ge0$ holds if
\[
          m\le a/4,\qquad B\le (a/(200\log a))^2.
\]
Here $\log$ denotes the natural logarithm. The proof has no upper bound on $b$.

**Corollary 2.** There are absolute constants $c>0$ and $a_0$ such that for every $a_0\le a\le b$ the ordinary comparison holds whenever
\[
                     \boxed{\displaystyle m\le c\,a/\log a.}
\]
Indeed the diagonal is equality. Above the second-row cutoff in Theorem 1 the hypothesis $m\le\epsilon\min(a,\sqrt B)$ of [Connected.md](Connected.md) holds for $c\le\epsilon/200$. The cutoff exceeds $3a/2$ eventually. Below it use Theorem 1. This combines a new estimate with the logarithmic comparison in the cited draft. Neither proof yields an explicit onset.

## 1. Positive terms of a signed expansion

All series in $q$ are Laurent series with a finite negative part at each fixed transverse degree. Use the auxiliary alphabet $X$ and put
\[
 \begin{gathered}
 H=\sum_{j\ge0}h_j(X),\quad H_+=H-1,\quad H_2=H-1-h_1,\quad
 E=\sum_{j\ge0}(-1)^j e_j,\quad
 \mathcal S[U]=\sum_{j\ge0}h_j[U],\\
 (q)_j=\prod_{\ell=1}^j(1-q^\ell),\quad
 Q=\prod_{\ell\ge2}(1-q^\ell)^{-1}.
 \end{gathered}
\]
A factor $1/(1-q)$ in an alphabet means the alphabet $1,q,q^2,\ldots$. For $i,h\ge0$ define
\[
 \begin{split}
 P_i&=E(X)E(X/q)\,\mathcal S[q^{-i}H_+/(1-q)],\\
 C_h&=e_h[H(X/q)/(1-q)],\\
 P&=E(X)\mathcal S[H_+/(1-q)]
     =\mathcal S[(q h_1+H_2)/(1-q)],\\
 S&=P\big(\mathcal S[q^{-1}H_2]-1\big).
 \end{split}
\]
In particular $P_1=P\mathcal S[q^{-1}H_2]$ and $P_0 C_1=P/(1-q)$. The shift $q^{-1}H_2$ shifts an entire factor once, whereas $H(X/q)$ shifts it once for each box.

The exact expansion, after extracting $s_\nu$ and assuming $m\le a/4$, is
\[
\begin{split}
 c(\lambda)=[q^B s_\nu]\ Q
 \sum_{i,h\ge0}(-1)^{i+h}
 \frac{q^{\alpha_{i,h}}}{(q)_i}
 \left(q^{ib+ha}-q^{ia+hb}\right)P_i C_h.                     \tag{1}
\end{split}
\]
Here
\[
   \alpha_{i,h}=\binom{i+1}{2}-ih+h
               =\binom{i-h}{2}+i-\binom h2,
\]
using $\binom{x}{2}=x(x-1)/2$ also for negative $x$. The negative term matters because $C_h$ includes its scalar exterior powers without factoring out a common shift. The degree $i+h=0$ cancels. The contributions at $i+h=1$, including $Q$, sum to
\[
           q^{a+1}(1+q+\cdots+q^{d-1}) Q S .                   \tag{2}
\]
The key point is that $P_i C_h$ is Schur-positive with nonnegative Laurent coefficients whenever $i+h>0$.

**Proof of the expansion.** Take binary letters $1,q$ and the other letters $X$. As in [Growing-tails.md, Section 3](Growing-tails.md), extract $q^B s_\nu$ after multiplying the difference by $(1-q)E(X)E(X/q)$. For the orientation with outer degree $l$ and inner degree $c$, the latter power is
\[
       h_c(1,q,X)=\frac{H(X)}{1-q}-q^{c+1}\frac{H(X/q)}{1-q}
\]
through transverse degree $m\le c$. The two terms represent the full alphabet and its excluded part. The symmetric algebra series for the outer operation accordingly factors as
\[
 \mathcal S[y/(1-q)]\,
 \mathcal S[y H_+/(1-q)]\,
 \sum_{h\ge0}(-1)^h y^h q^{(c+1)h} C_h .
\]
For the coefficient of $y^l$ let $j$ be the degree taken from the middle factor. The first factor supplies $1/(q)_{l-j-h}$, read as zero for a negative subscript. For any integer $n$ we have
\[
 \frac{1}{(q)_n}=\frac{1}{(q)_\infty}
        \sum_{i\ge0}\frac{(-1)^i q^{in+i(i+1)/2}}{(q)_i}.
\]
Indeed expand $\prod_{k\ge n+1}(1-q^k)$ by number of selected factors. Factoring out the least possible power of $q$ leaves the generating function of partitions with at most $i$ parts. The product vanishes for $n<0$ because of its factor at $k=0$.

Insert this expansion and sum over $j$. The factor $q^{-ij}$ produces $P_i$ after the cross factors. The remaining exponent is
$il+hc+\alpha_{i,h}$ and $(1-q)/(q)_\infty=Q$. Subtracting the two orientations gives (1). To check rearrangements, split off the terms with no transverse letters inside the exterior power:
\[
 C_h=\sum_{k=0}^h \frac{q^{\binom{h-k}{2}}}{(q)_{h-k}}\,
          e_k[H_+(X/q)/(1-q)] .                                  \tag{1a}
\]
The scalar factor counts $h-k$ distinct nonnegative integers. In transverse degree at most $m$ one has $j+k\le m$. The letters of $X/q$, including those in the cross factors, cost at most $m$ negative powers in total. The identity
\[
      \alpha_{i,h}+\binom{h-k}{2}
               =i+\binom{h-k-i+1}{2}-(i-1)k                      \tag{1b}
\]
shows that, even with $q^{-ij}$, the total degree in $q$ is bounded below by $(a-m)i+ah-m$. Hence every fixed coefficient uses a finite sum, even under the weaker assumption $m<a$.

**Proof of positivity.** For $i\ge1$, the two exterior series in $P_i$ just cancel the copies of $h_1$ at levels $0,-1$. The remaining symmetric algebra is positive, as is $C_h$. For $i=0$ we need $h\ge1$. Then $P_0 C_h=P E(X/q) C_h$. In the alphabet $Y=X/q$ the character $e_h[H(Y)/(1-q)]$ represents the alternating part of polynomials on $h$ vector sites, each carrying an additional scalar variable of degree one in $q$. Split the vector variables into their mean and their sum-zero parts. The mean is fixed by the site permutations and its polynomial algebra has character $H(Y)$. It factors out of the alternating part, leaving a genuine representation. Thus $E(Y) C_h$ is positive and is coefficientwise bounded by $C_h$ by including the constant in the mean factor. Substituting $Y=X/q$ preserves positivity of the Laurent coefficients.

## 2. A comparison on a fixed transverse shape

Use $\preceq$ for coefficientwise order in Schur functions and Laurent powers of $q$. For scalar series it denotes coefficientwise order in $q$. Assume $\nu_1\ge2$, since the column and empty cases are equality by [Growing-tails.md, Section 3](Growing-tails.md). We show, for $r=i+h>0$,
\[
 \boxed{\displaystyle
      [s_\nu]P_i C_h\ \preceq\
        \frac{2q^{-(r+1)m}}{(1-q)^{h+3}}\,[s_\nu] S .}            \tag{3}
\]

First bound $C_h$ by its tensor power $H(X/q)^h/(1-q)^h$. When $i=0$ use the preceding mean argument before doing this, leaving $P$ in place of $P_i$. We compare the resulting product with $P$. View $P$ as a symmetric algebra with one copy of $h_j(X)$ at each level $t\ge0$ for $j\ge2$, and one copy of $h_1$ at each level $t\ge1$. Each generator of type $h_j$ has transverse size $j$ and level $t$ gives $q$ degree $t$.

* Shift every surviving level in $P_i$ up by $r+1$, or do the same with $P$ if $i=0$. The resulting levels start at least at $h+1$. All the types used exist at those levels of $P$.
* For the $k$th factor $H(X/q)$, $1\le k\le h$, use the constant if its chosen degree is zero, and otherwise the generator of the chosen type $h_j$ at level $k$. This raises its $q$ degree by $k+j\le(r+1)j$.

The chosen levels are disjoint. This is injective on the decomposition by multiplicities of all the generators: distinct choices can be recovered from the new multiplicities, with their full tensor product representations. The total rise of $q$ degree is at most $(r+1)m$. After shifting $P$ down by $(r+1)m$ a nonnegative slack degree restores the input degree, so a single factor $(1-q)^{-1}$ suffices. This proves
\[
      [s_\nu]P_i C_h\preceq
           q^{-(r+1)m}(1-q)^{-h-1}[s_\nu]P.
\]

To finish, split $P$ according to whether a generator of type $h_j$ with $j\ge2$ was used. The part with such a generator is bounded by $P H_2/(1-q)$, by polarization in those generators. This is bounded by $S/(1-q)$ because $S$ includes $Pq^{-1}H_2$ and $q^{-1}/(1-q)$ dominates $1/(1-q)$.

The part using singletons only has Schur coefficient $s_\nu[R]$ for the alphabet $R=q+q^2+\cdots$, by Cauchy. Choose $\rho$ obtained by removing a horizontal two-strip from $\nu$, possible since $\nu_1\ge2$. For example remove the bottom boxes of the two rightmost columns. Pieri twice gives
\[
        s_\nu[R]\preceq q^2(1-q)^{-2}s_\rho[R].
\]
On the other hand $[s_\nu] S$ contains $q^{-1}s_\rho[R]$ by horizontal Pieri and $h_2\subset H_2$. Therefore the singleton contribution is bounded by $(1-q)^{-2}[s_\nu]S$, since $q^3/(1-q)^2\preceq 1/(1-q)^2$. Adding the bounds proves (3).


## 3. Absorbing all remaining terms

Write $S_\nu=[s_\nu]S$, whose exponents are at least $-m/2$ since each factor of degree $-1$ uses at least two boxes and $P$ has no negative powers. To use (3) we must control the negative part of $\alpha_{i,h}$. For $r=i+h\ge2$ we claim the total absolute bound for the terms of (1) at this $r$ is
\[
       4(r+1) q^{ra-(2r-1)m} S_\nu\,
                           \frac{Q}{(1-q)^{r+3}} .               \tag{4}
\]
If $i=0$ or $h=0$ the exponent $\alpha_{i,h}$ is nonnegative, and (3) suffices since $r+1\le 2r-1$. For $i,h\ge1$ use (1a) before the tensor power bound in Section 2. Bound its exterior factor by $H_+(X/q)^k/(1-q)^k$ and $(q)_{h-k}^{-1}$ by $(1-q)^{-(h-k)}$. In the level injection take $k$ extra factors rather than $h$, still shifting the old levels by $r+1$. All $k$ can be used together: in the first $h$ levels the first $k$ are occupied by one generator each and the others are empty, so $k$ is recoverable. For this joint injection the bound for the rise of degree including the prefactors is
\[
       (r+1)m-\alpha_{i,h}-\binom{h-k}{2}
            \le (r+1)m+(i-1)m\le (2r-1)m,
\]
by (1b), $k\le m$ and $i\le r-1$. Thus the same single slack factor and the comparison of $P$ with $S$ prove (3) with $q^{\alpha_{i,h}}$ included on the left and the exponent $-(2r-1)m$ on the right.

Finally $(q)_i^{-1}\preceq(1-q)^{-i}$ by mapping each part size to its own register of unit increments. Dropping any extra positive shift is allowed at this step because the scalar series contains $(1-q)^{-1}$ and its coefficients are nondecreasing. Summing bounds for the two orientations and $r+1$ choices yields (4).

For a monomial of degree $s$ in $S_\nu$, set $X=B-a-1-s$. The first summand of (2) gives $[q^X]Q$ per copy. The cost in (4) is
\[
        4(r+1)[q^{X-\Delta_r}]\frac{Q}{(1-q)^{r+3}},\qquad
        \Delta_r=(r-1)a-(2r-1)m-1\ge (r-1)a/5
\]
for $a\ge20$, $m\le a/4$. Only $X\ge\Delta_r$ can cost anything, and $X\le B$.

For the partition function $p(n)$, the [Hardy–Ramanujan estimate, DLMF 27.14.8](https://dlmf.nist.gov/27.14.E8) gives
$p(n)\asymp e^{K\sqrt n}/(n+1)$ for $n\ge0$, with $K=\pi\sqrt{2/3}>2$.
We have $[q^X]Q\ge p(X)/(X+1)$ for $X\ge2$. Indeed $Q$ counts partitions without parts one. Increasing the largest part shows these counts are nondecreasing from two onwards, and the counts at zero and one are at most the count at two. Summing them up to $X$ gives $p(X)$. For $n\ge0$ we have
\[
       [q^n] Q(1-q)^{-r-3}\le (n+1)^{r+3} p(n)
\]
by recording $r+3$ nonnegative integers at most $n$. Thus for $X\ge\Delta_r$ the cost divided by $[q^X]Q$ is bounded by
\[
   C(r+1)(B+1)^{r+5}
       \exp\left(-K\,\Delta_r/(2\sqrt B)\right)
       \le C(r+1) a^{2r+10-40(r-1)}
\]
for all sufficiently large $a$, using $B\le(a/(200\log a))^2$ and $B+1\le a^2$. The sum of the last bounds over $r\ge2$ tends to zero. The estimate holds monomial by monomial even where $S_\nu$ has sparse support. If $X<\Delta_2$ all costs vanish.

This proves Theorem 1. In fact for noncolumn tails, uniformly under its hypotheses, we have the coefficient comparison
\[
    c(\lambda)=(1+o(1))\,[q^B]q^{a+1}(1+\cdots+q^{d-1}) Q S_\nu .
\]
When the coefficient on the right is zero the left side is zero as well. The argument therefore accommodates exact zeros, which a strict positivity estimate would miss.

The remaining restriction in Corollary 2 comes from the cost of the powers of $(1-q)^{-1}$ in (4). The comparison of scalar partition counts can pay this cost while $a/\sqrt B$ is larger than a suitable multiple of $\log a$. For larger $B$ the alternative method in [Connected.md](Connected.md) requires the tail size to be sufficiently small compared with $\min(a,\sqrt B)$.

