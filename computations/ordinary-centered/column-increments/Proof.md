# Completing the mixed comparison for transverse width two

Research draft of 1 January 2027, developed with OpenAI Codex. Work in characteristic zero. The argument uses [the three-corner calculation](ColumnMixed.md) and earlier finite checks cited there. Independent review is pending.

Fix $\nu=(2^l,1^{m-l})$ and $B\ge2$, with $m\ge l\ge1$. Put $p=m+l$ and
$$
 D(a,b)=[s_{(ab-B-p,B,\nu)}](h_b[h_a]-h_a[h_b]).
$$
Set the coefficient to zero for a nonpositive degree or an illegal label.

**Theorem.** For every $1\le a<b$,
$$
                  D(a,b)-D(a,b-1)-D(a-1,b)+D(a-1,b-1)\ge0 .
$$
Consequently the first step $D(a,b)\ge D(a,b-1)$ also holds, by summation in $a$. The convention fixes the entire tail $(B,\nu)$ at all four orders. A second summation starting at the diagonal gives the ordinary comparison, as in [the mixed difference identity](../mixed-layers/Proof.md#1-two-increments). The increment at two legal labels also appears in [M. Liu, §4.1](https://hexagonmath.org/pdf/2612.06971v1#page=7). For an empty tail or a single column below the first two rows the order difference is zero by [binary specialization](../even-gap-transfer/Proof.md#6-comparison-at-even-gaps). Thus all third parts at most two are covered.

Only the band $a\le v=ab-p-2B<b$ remains after [the three-corner theorem](ColumnMixed.md). In this band only $D(a,b)$ and $D(a,b-1)$ can contribute. At $g=b-a=1$ the predecessor is diagonal and we have the ordinary result. Thus take
$$
                 g\ge2,\qquad r=v-a,\qquad 0\le r<g,\qquad \delta=g-r-1.
$$
We may take $l\ge2$ by [the single-two proof](../hook-increments/Proof.md). We use the centered characters of [the three-corner calculation, §§1–3](ColumnMixed.md), with $[j]=U_{j-1}$ and $G(i,j)=\operatorname{Sym}^jU_i$, zero for a negative entry. Extend brackets to all integers by $[-j]=-[j]$. Write $B_j^n=G(j,n-j)$ and let $c_d$ be the coefficient of $U_d$.

For a centered summand $V$ of the order difference at $(a,b)$ and its predecessor $V_-$ at $(a,b-1)$, our comparison reads
$$
             c_{a+r}(V)-c_r(V_-)=c_0\big([a+r+1]V-[r+1]V_-\big).             \tag{1}
$$
We use the reflection identity
$$
        [u+h]G(u,N)=[h]G(u,N-1)+[u+N+h]G(u-1,N),                            \tag{2}
$$
for $u,N\ge0$, $u+N>0$ and arbitrary integral $h$. This follows from
$[u+h][u+N]=[h][N]+[u+N+h][u]$ by factorial cancellation.

## 1. The hook

Put $x=a-p$, $y=b-p$, $n=x+y$, $N=b+x$. The hook vanishes at both corners for $x<0$. For $x\ge0$ its order difference is $H C(a,b)$, with genuine $H=[m-l+1]$ and
$$
                   C(a,b)=\frac{[g][N]!}{[a][b][x]![y]![p-1]!}
$$
by [the three-corner calculation, §4](ColumnMixed.md#4-the-hook-term). We have
$$
\begin{aligned}
 [a+r+1] C(a,b)-[r+1] C(a,b-1)
 &= [b+r]G(x,b-1)G(y-1,p-1)\\
 &\quad -[a+r+1]G(x-1,b)G(y,p-1).
\end{aligned}                                                               \tag{3}
$$
Indeed divide by $[N-1]!/([x]![y]![p-1]!)$ and use
$[g][N]+[a][x]=[b][y]$ and $[a+r+1][b-1]-[r+1][g-1]=[a][b+r]$.

Apply (2) to the first Gaussian in each product, with $u=b-1,b$ respectively and $h=r+1,-\delta$. The result is
$$
\begin{aligned}
 & [N+r+x]\,R(x,y)G(n-1,p-1)\\
 &\quad +[r+1]G(x-1,b-1)G(y-1,p-1)
       +[\delta]G(x-2,b)G(y,p-1),\\
 &\hspace{6em} R(x,y)=\frac{[g][n-1]!}{[x]![y]!}.                            \tag{4}
\end{aligned}
$$
For the first line, the pieces with $G(n-1,p-1)$ have remaining factor
$$
 [N+r]B_x^{n-1}-[N+r-g]B_{x-1}^{n-1}=[N+r+x]R(x,y)
$$
since $[N+r][y]-[N+r-g][x]=[N+r+x][g]$. When $x=0$ simply omit the second product in (3). The same formulas apply.

The last two terms in (4) are genuine. In the first term the scalar test after multiplication by $H$ uses the coefficient at $N+r+x-1\ge n-1$ in $R(x,y)G(n-1,p-1)H$. This is nonnegative by [the high-weight argument for the hook](ColumnMixed.md#4-the-hook-term).

## 2. The occupied terms

For $s>a$ the source vanishes. The target comparison is nonnegative by site inclusion as in [the three-corner calculation, §3](ColumnMixed.md#3-applying-the-comparison-on-each-occupied-degree).

Fix $s\le a$ and $2\le t\le s-2$, and reset
$$
                    x=a-s,\qquad y=b-s,\qquad n=x+y,\qquad N=n+t .
$$
Use [the common-root expansion](ColumnMixed.md#2-the-polynomial-with-two-parameters) in (1). Up to fixed genuine multipliers, each $1\le i\le\min(t,y)$ gives
$$
        V=G(u,N) Z_n,\qquad V_-=G(u,N-1) Z_{n-1},
        \qquad Z_d=B_J^d-B_K^d ,
$$
where $J=x+i,\ K=x-i,\ u=s-i\ge2$. At $i=y$ the predecessor is zero, consistent with this expression. The indices $J,K$ are held fixed in $Z_{n-1}$.

Use (2) at $h=r+J+1$ and $u+J=a$. The expression inside (1) becomes
$$
   [a+N+r+1]G(u-1,N) Z_n+G(u,N-1)\mathcal F,
       \qquad \mathcal F=[J+r+1]Z_n-[r+1]Z_{n-1}.                            \tag{5}
$$
The first term has nonnegative scalar coefficient after any genuine multiplier. Indeed if $K<0$ the claim is immediate. Otherwise the exterior jump from $K$ to $\min(J,n-J)$ is of size $\min(2i,g)\ge2$. In even dimension it is even and the symplectic injection applies. In odd dimension the exceptional single step cannot occur. We take a coefficient at $a+N+r\ge n+1$, so [the high-weight lemma](ColumnMixed.md#1-an-exterior-estimate-for-high-weights) applies.

For $\mathcal F$ use the identity
$$
        [j+r+1]B_j^n-[r+1]B_j^{n-1}=[n+r+1]B_{j-1}^{n-1},
$$
which is (2). Thus for $K<0$ the remainder is genuine. For $K\ge0$, factorial cancellation also gives
$$
 [n+r+1](B_{K+1}^{n-1}-B_{K-1}^{n-1})
       =[n-K+r]B_{K+1}^n-[K+r+1]B_K^n.
$$
Combining the formulas yields
$$
 \mathcal F=[n+r+1](B_{J-1}^{n-1}-B_{K+1}^{n-1})
              +[w+r]B_j^n-[w-\delta]B_{j-1}^n,                            \tag{6}
$$
with $j=K+1$ and $w=n-K=y+i$. In particular $w-\delta=J+r+1$.

In the first term the jump from $K+1$ to $\min(J-1,n-J)$ has size $\min(2i-2,g-1)$. If $n-1$ is even, $g$ is odd and the jump is even. If $n-1$ is odd, the desired coefficient is at $n+r\ge n$. In the exceptional case of the high-weight lemma, the Gaussian $G(u,N-1)$ contains at least as many $U_4$ as scalars by [the invariant shift, Lemma 4](../two-column-splitting/Proof.md#5-two-small-shifts-of-an-invariant), since $u\ge2$ and $N-1\ge4$. Pair each scalar with a $U_4$ and apply the lemma to those pairs and all remaining nonscalars. The result is nonnegative with any other genuine factors.

It remains to show the last pair in (6) is genuine. We prove this next, completing the theorem.

## 3. The pair of exterior powers

**Lemma.** Let $j,i\ge1$, $g\ge2$, $0\le r<g$, $w=j+2i+g-1$, $n=w+j-1$, $\delta=g-1-r$. Then
$$
                  [w+r]B_j^n-[w-\delta]B_{j-1}^n                            \tag{7}
$$
is genuine.

### 3.1. Both indices large

Suppose $j\ge6$ and $n\ge53$. Use
$[j]B_j^n=[w]B_{j-1}^n$. For even $\delta$ write (7) as
$$
       ([w+r]-[j])B_j^n+([w]-[w-\delta])B_{j-1}^n .
$$
For odd $\delta$ take instead the average of the two expressions
$$
       ([w+r]-[j\pm1])B_j^n+([w\pm1]-[w-\delta])B_{j-1}^n .
$$
Indeed $[d+1]+[d-1]=[2][d]$. Every difference in parentheses has the form $[A]-[B]$ with $A\ge B$ of the same parity and $A+B\le2n$. For the first use $w+r+j+1=n+r+2\le2n$. For the second use $2w\le2n$ and, in the odd case, $\delta\ge1$.

The difference is $[(A-B)/2](z^{(A+B)/2}+z^{-(A+B)/2})$. Both Gaussians have smaller side at least five and larger side at least nine, since $w\ge j+3$ and $n\ge53$. Thus each summand is nonnegative by [the symmetric shift theorem, Theorem 2 with $Z=1$](../folded-products/Proof.md#1-claims).

### 3.2. Small indices

Write
$$
              A=G(j,w-1),\qquad B=G(j-1,w),\qquad W=w-1.
$$
We want to assign each copy of $U_f$ in $B$ a distinct copy of $U_e$ in $A$ such that the Clebsch–Gordan interval of $U_{W-\delta}U_f$ is contained in that of $U_{W+r}U_e$. On the required parity this means
$$
            e\ge f-g+1,\qquad |e-W-r|\le |f-W+\delta|.                      \tag{8}
$$
In particular $e=D=f+g-1$ always works if available.

For $j=1$ the single source $U_0$ uses $e=W$. The condition follows from $W-\delta=2i+r$. For $j=2$ the source is $U_w$. The target contains precisely $U_{2(w-1)-4t}$ for $0\le2t\le w-1$. Since $D=2(w-1)-2i$, take $e=D$ for even $i$ and $e=D-2$ for odd $i$. In the latter case $g\ge2$ and $f-W+\delta=1+\delta$, so (8) holds.

For $3\le j\le5$ assume $w\ge120$. For an occurrence of $U_f$ write
$$
                    f=(j-1)w-2k,\qquad D=j(w-1)-2(k+i).
$$
If $k+i<w$, the multiplicities at $f$ in $B$ and at $D$ in $A$ count partitions of $k$ with parts in $2,\ldots,j-1$ and partitions of $k+i$ with parts in $2,\ldots,j$ respectively. This follows by consecutive weight subtraction before any Gaussian numerator terms enter. For $i\ge2$ append a fixed partition of $i$ into twos and threes. For $i=1$ and $k>0$ increase a largest part by one. It becomes the unique largest part, so this is injective. For $i=1,k=0$ use the partition $(2)$ at $e=D-2$ instead. No $k=1$ input competes, and (8) holds because $f=(j-1)w$ and $g\ge2$.

If $k+i\ge w$, use $e=D$ at $D\ge48$ and $e=D+48$ otherwise. In the latter case $f+\delta\le D<48$ and $W\ge119$, so increasing $D$ by 48 preserves (8). Also
$$
                    \frac{j(w-1)-e}{2}\ge w
$$
since $e\le95$ in the shifted case. Thus there is no overlap with the preceding range. At most two input indices can now use the same output index. We finish by checking the following bound.

**Small-index estimate.** For $3\le j\le5$, $w\ge120$, $L\ge w$ and $e=j(w-1)-2L\ge48$,
$$
                   c_e(G(j,w-1))\ \ge\ 2\max_{f\ge0} c_f(G(j-1,w)).         \tag{9}
$$

Put
$$
    F_j(t)=[q^t]\prod_{d=2}^j(1-q^d)^{-1},\qquad
    P_j(t)=[q^t]\prod_{d=1}^j(1-q^d)^{-1},
$$
zero at negative arguments. For $t\ge0$ we use
$$
       t/6-1\le F_3(t)\le t/6+1,\qquad
       P_2(t)=\lfloor t/2\rfloor+1,\qquad
       |P_3(t)-(t+3)^2/12|\le1 .
$$
The first follows by counting solutions to $2a+3b=t$. The last follows by summing those solutions or by the identity $P_3(t)=\lfloor((t+3)^2+3)/12\rfloor$, checked on the six residues using $P_3(t)-P_3(t-3)=P_2(t)$. Also
$$
                   F_4(t)=P_3\big((t-3(t\bmod2))/2\big)
$$
by fixing the parity of the number of threes.

For the right side of (9), before doubling, the upper bounds at $j=3,4,5$ respectively are
$$
                    1,\qquad w/4+1,\qquad (2w+6)^2/48+1 .
$$
Indeed the multiplicity at index $k$ is at most $F_{j-1}(k)$ for $k\le(j-1)w/2$. To see this without any alternating-sum estimate, view binary highest vectors as translation-invariant symmetric polynomials in $j-1$ variables of degree at most $w$ per variable, by dehomogenizing the first letter. Dropping the cap gives the polynomial algebra on centered elementary symmetric functions in degrees $2,\ldots,j-1$.

On the left the multiplicity is
$$
             [q^L]\ \frac{\prod_{a=0}^{j-1}(1-q^{w+a})}
                                 {\prod_{d=2}^{j}(1-q^d)} .
$$
The single numerator terms subtract $P_{j-1}(L-w)$ by cancellation of the geometric sum. For $j=3,4$ no further terms occur as $L<2w$.

* For $j=3$ the left side is at least $(3w-2L)/6-2\ge 51/6-2>2$.
* For $j=4$ it is at least
$$
                  (L+3)^2/48-(L-w+3)^2/12-2 .
$$
This is concave on $w\le L\le2w-26$. At both endpoints it exceeds $w/2+2$ for $w\ge120$.

For $j=5$ the left side is
$$
    F_5(L)-P_4(L-w)+Q(L-2w),\qquad
    Q(t)=[q^t]\frac{q}{(1-q)(1-q^2)^2(1-q^3)} .
$$
Indeed the pair numerator terms sum to $q{5\brack2}_q$ after extracting $q^{2w}$, and $L<3w$. At $t\ge0$ the following bounds hold:
$$
\begin{aligned}
       720F_5(t)&\ge t^3+21t^2-720,\\
       720P_4(t)&\le 5t^3+75t^2+720t+720,\\
       720Q(t)&\ge 10t^3+90t^2-720.
\end{aligned}
$$
Each sequence is polynomial of degree at most three on each residue class, with periods $60,12,6$ respectively. This follows by partial fractions since all poles are roots of unity of multiplicity at most four and each rational function is proper. The [exact check](column_band.py) tests the four initial forward differences of each bound, in steps of its period. All are nonnegative after orienting the inequality.

Substitute these bounds, using $Q=0$ at negative arguments, and subtract $2((2w+6)^2/48+1)$ from the resulting estimate before comparison. The same script checks every mixed forward difference of the polynomial gap through degree three at the origin of each of the two parametrizations
$$
 \begin{array}{lll}
          w=120+x+y,& L=w+y+c,& x,y\ge0,\quad 0\le c\le120,\\
          w=53+x+2y,& L=2w+y,& x,y\ge0 .
 \end{array}
$$
For the first parametrization use every integer $c$ from 0 through 120. It covers $w\le L\le 2w$ because $L-w=y+c$ may be any integer from zero through $w$ as $y$ runs from zero through $w-120$. In this range take the $Q$ term as zero, including at $L=2w$. The second covers $2w\le L\le(5w-53)/2$, exactly the remaining range under $e\ge48$. All differences are nonnegative, so the polynomial gap is nonnegative by Newton expansion. This proves (9).

### 3.3. Finite range

It remains to check $n<53$ or $j\le5,w<120$. The [same program](column_band.py) runs through $j\le5$ with $j+3\le w<120$ and through $j\ge6$ with $j+3\le w\le53-j$. For each $i\ge1$ with $g=w-j+1-2i\ge2$ and each $0\le r<g$, the two products in (7) have degrees differing by $2(g+i-1)$.

Let $A_k,B_k$ be the ordinary Gaussian weights of $A,B$ from §3.2 starting at the top, with zero extension. Through the midpoint of the first product the test is
$$
      A_k-A_{k-w-r}\ \ge\ B_{k-d}-B_{k-d-(w-\delta)},\qquad d=g+i-1 .
$$
This is exactly consecutive weight subtraction after centering, and all $692{,}407$ comparisons pass. This finishes the pair lemma and the theorem.

## 4. Reproduction

Run here with assertions enabled. The scripts import [the Gaussian routines](../hook-increments/hook_mixed.py).

```sh
python3 -B column_band.py | diff -u column_band.txt -
```

There is also a supplementary check of (3), (4), (5) and (6), starting from the original Gaussian products. It tests the scalar signs on hooks for each permitted $H$, as well as all multiplicities in each summand of (5) in the tested range.
```sh
python3 -B band_identities.py | diff -u band_identities.txt -
```
