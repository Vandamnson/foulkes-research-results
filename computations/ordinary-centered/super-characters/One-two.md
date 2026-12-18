# Two long rows with a single two below them

Local research draft, 13 December 2026. Characteristic zero. Independent mathematical review pending. This argument allows any number of missing rows. It uses the involution on just the transverse symmetric functions, as in the independent coefficient calculation in [Width-four.md](../root-contraction/Width-four.md).

Consider the ordinary difference $h_b[h_a]-h_a[h_b]$. For a fixed tail $\nu$ write $D_\nu$ for the sum of $U_{A-B}$ weighted by its ordinary difference at $(A,B,\nu)$, over valid top rows with $A+B=ab-|\nu|$. Write $U_i=\mathrm{Sym}^i\mathbb C^2$, $[j]=U_{j-1}=(z^j-z^{-j})/(z-z^{-1})$ for positive $j$, $[0]=0$, and $[n]!=\prod_{i=1}^n[i]$. Put $G(i,j)=\mathrm{Sym}^j U_i=[i+j]!/([i]![j]!)$.

**Formula.** Let $3\le a<b$, $N=a+b$, $d=b-a$. Then $D_{(1^m)}=0$ for $0\le m\le a-2$. For $1\le k\le a-2$ we have
\[
 \boxed{\displaystyle
 D_{(2,1^{k-1})}=
     \frac{[d]\,[N-k-1]!}
     {[a][b]\,[a-k-1]!\,[b-k-1]!\,[k-1]!}.}                  \tag{1}
\]
The fraction is an identity of characters. Its being a Laurent polynomial does not by itself imply nonnegative irreducible multiplicities.

**Corollary.** The ordinary comparison for every valid $(A,B,2,1^{k-1})$ holds in each of these ranges.
* $d=1$.
* $d=k$.
* $d>k$, $\gcd(a,b-k)=1$, and at least one of $k,a-k,d-k$ is even.

No bound on $a$ or the number of missing rows is used.

## 1. Turn the tail into exterior letters

Use two binary letters $z,z^{-1}$ and a transverse alphabet. Apply the symmetric-function involution $\omega$ on the transverse alphabet only. It takes $p_i$ to $(-1)^{i-1}p_i$ and transposes the Schur labels. Specialize the new transverse alphabet to $x,y$. Let $F_{n,c}(x,y)$ be the transformed character of $h_n[h_c]$. Writing $w$ for outer degree, its series is
\[
 \sum_{n\ge0} w^n F_{n,c}(x,y)=
 \frac{\prod_{i=0}^{c-1}(1+xwz^{c-1-2i})(1+ywz^{c-1-2i})}
      {\prod_{i=0}^c(1-wz^{c-2i})\prod_{i=0}^{c-2}(1-xywz^{c-2-2i})}.
                                                                    \tag{2}
\]
Indeed in the outer logarithm at power $j$ of $w$ the transverse complete function of degree $l$ becomes $(-1)^{(j-1)l}$ times the elementary function of degree $l$ on $j$th powers. This follows by expanding in power sums and applying the involution to the multiplied subscripts. Only $l=0,1,2$ survive and exponentiation gives (2).

Write $\Delta F=F_{b,a}-F_{a,b}$. The coefficient of $x^i y^0$ in $F_{n,c}$ is
\[
      C_i(n,c)=\bigwedge^i U_{c-1}\,G(c,n-i)
              =\frac{[n+c-i]!}{[n-i]![c-i]![i]!} .              \tag{3}
\]
The second expression follows by the binary Vandermonde formula. It is symmetric in $n,c$, also with coefficient zero beyond the smaller index. Consequently $\Delta F(x,0)=0$.

Extracting the desired binary multiplicities requires the two cross terms of the Weyl denominator per transverse letter. Before applying $\omega$ these are $\prod_v(1-v/z)(1-vz)$ on the transverse alphabet $v$. After $\omega$ they are
\[
             \frac1{(1+[2]x+x^2)(1+[2]y+y^2)}.
\]
This follows from the elementary-to-complete involution. For clarity the extraction is done in the full transverse symmetric functions, with the ordinary transverse Schur inner product and then the involution on **both** arguments. A Schur coefficient of length at most two after transposition is unchanged by specialization to $x,y$. The Weyl denominator for the binary letters themselves just takes highest-weight differences. Thus the appropriate transverse Schur coefficient after cross multiplication gives the correct binary multiplicities at every dominant weight with $B\ge\nu_1$. Justification that no unwanted binary constituents remain in (1) is given below.

This already proves the equality for $\nu=(1^m)$ since the transposed shape has one row. For $\nu=(2,1^{k-1})$ the transposed shape is $(k,1)$, so Schur extraction takes the coefficient of $x^k y$ minus that of $x^{k+1}y^0$. Every term involving $y^0$ in $\Delta F$ vanishes. In particular it suffices to divide the linear-$y$ series by $1+[2]x+x^2$.

## 2. The linear term and the division

By (2), the coefficient of $x^k y$ in $F_{n,c}$ is
\[
               [c]\, C_k(n-1,c)+[c-1]\,C_{k-1}(n-1,c).
\]
Let $B_k$ be the difference of these coefficients in the target and source. Substituting (3) and using
\[
 [a][b-k]-[b][a-k]=[d][k],\qquad
 [a-1][b-k+1]-[b-1][a-k+1]=[d][k-2]
\]
with $[-1]=-1$, gives
\[
 B_k=\frac{[d]\,[N-k-1]!}{[a-k]![b-k]![k-1]!}
       \left(1+\frac{[N-k][k-2]}{[a-k+1][b-k+1]}\right)
   =\frac{[d][a-1][b-1]\,[N-k-1]!}
           {[a-k+1]![b-k+1]![k-1]!}.
\]
The last equality uses $[X][Y]+[X+Y+u][u]=[X+u][Y+u]$.

Write $T_k$ for the right side of (1), and set $T_0=T_{-1}=0$. Then
\[
                  B_k=T_k+[2]T_{k-1}+T_{k-2}.
\]
For a direct check put $i=k-1$. Clearing the factorials gives the identity
\[
\begin{split}
 [a][a-1][b][b-1]
 ={}&[a-i][a-i-1][b-i][b-i-1]\\
 &+[2][i][N-i-1][a-i][b-i]\\
 &+[i][i-1][N-i][N-i-1].
\end{split}
\]
Expand $[a][b-1]=[a-i][b-i-1]+[i][N-i-1]$ and the version interchanging $a,b$. Combine the two cross terms by $[X][Y-1]+[X-1][Y]=[2][X][Y]-[X+Y]$, and use $[i][N-i-1]-[N-2i]=[i-1][N-i]$. This proves the recurrence, including its two starting cases. Thus $T_k$ equals the coefficient after the required division, so is a symmetric Laurent polynomial.

To check the top-row cutoff, equivalently write
\[
         T_k=\frac{[d][k]}{[a]}\,G(b,a-k-1)\,G(b-k-1,k).
                                                                   \tag{4}
\]
Its highest exponent is
\[
      (d-1)+(k-1)-(a-1)+b(a-k-1)+k(b-k-1)
                          =ab-2a-k^2-1 .
\]
Every binary weight has the correct parity $ab-k-1$. The least possible second row is therefore $a+\binom{k}{2}\ge2$. No omitted binary terms are possible and (1) follows.

## 3. Positive factorizations

When $d=1$ cancellation in (1) gives
\[
                  T_k=G(a+1,a-k-1)\ G(a-k,k-1).
\]
For $d=k$ the factorization is
\[
                  T_k=[k]\,G(b,a-k-1)\,G(a,k-1).
\]
Both are honest binary characters.

For $d>k$ use $[d][b-k]=[a][k]+[b][d-k]$ in (4), after replacing $[k]G(b-k-1,k)$ by $[b-k]G(b-k,k-1)$. This gives
\[
 \begin{split}
 T_k={}&[k]\,G(b,a-k-1)\,G(b-k,k-1)\\
       &+[d-k][a-k]G(a-k,k-1)\ R_{a,b-k},\\
 R_{p,q}={}&\frac{[p+q-1]!}{[p]![q]!}.
 \end{split}                                                     \tag{5}
\]
Under coprimality $R_{a,b-k}$ is the centered rational Catalan polynomial, parity-unimodal by [Stucky, Theorem 1.2, the rational Catalan specialization](https://arxiv.org/pdf/1812.04578#page=2). Thus $[j]R_{a,b-k}$ is genuine for every positive even $j$, as shown explicitly in [Contraction.md, Section 2](../root-contraction/Contraction.md). We can use either $d-k$ or $a-k$ if even. If $k$ is even use $[a-k]G(a-k,k-1)=[k]G(a-k-1,k)$. This finishes the corollary.

These formulas leave the question of irreducible positivity of (1) at the other gaps. They do not address arbitrary tails.

## 4. Exact checks and the remaining sign problem

[one_two.py](one_two.py) verifies (4) by integer polynomial division and checks the two product formulas and the cleared identity (5). Run it with Python 3.10 or later, assertions enabled, with the neighboring directories in the review archive. [one_two.txt](one_two.txt) records 910 consecutive triples with $3\le a\le15$, $1\le b-a\le10$, $1\le k\le a-2$. For 180 triples the formula and the one-column equality are also checked by direct transverse involution, and for 63 by a separate cycle and Weyl calculation. This is a check on signs and indices, with no use of extrapolation.

One equivalent remaining question for this family is ordinary unimodality of the uncentered polynomial (1). Its symmetry is automatic. Its coefficients are nonnegative because it is $[k]$ times the centered major-index polynomial of standard tableaux of shape
\[
                        (b-k-1,\ a-k,\ 1^k).
\]
Indeed the total shape size is $N-k-1$. The top two hooks of the first column have lengths $b,a$ and the bottom hooks there give $[k]!$. Removing that column leaves a two-row shape with hook product $[b-k-1]![a-k-1]!/[d]$. [Stanley’s major-index hook formula, as stated in Theorem 3.5 of Billey, Konvalinka and Swanson](https://users.fmf.uni-lj.si/konvalinka/fpsac2020b.pdf#page=6) gives the assertion after centering. Nonnegative weight coefficients of this polynomial alone would not prove the required first differences nonnegative.
