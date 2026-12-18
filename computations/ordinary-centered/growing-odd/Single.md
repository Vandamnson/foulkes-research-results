# One extra box below the first two rows

Research draft for independent review, 15 December 2026. This finite calculation is independent of the asymptotic estimates.

Let $b=a+q$ with $q\ge1$, $a\ge3$. Consider
\[
             \lambda=(\lambda_1,\lambda_2,2,1^{a-n-2})\vdash ab,
                  \qquad 1\le n\le a-2 .
\]
Thus the number of padded zero rows is $l=n-1$. Put $k=\lambda_1-\lambda_2$ and use centered quantum integers and binomials
\[
            [m]=\frac{z^m-z^{-m}}{z-z^{-1}},\qquad
            [m]!=\prod_{j=1}^m[j],\qquad
            {m\brack r}=\frac{[m]!}{[r]![m-r]!}.
\]
In particular $[m]=U_{m-1}$ for $m>0$.

**Proposition.** The ordinary gap $T-S$ is the binary $U_k$ coefficient of
\[
              \boxed{\displaystyle
            \frac{[q][b+n]!}{[a][b][a-n-2]![n]![q+n]!}.}          \tag{1}
\]
This rational expression is a symmetric Laurent polynomial since it equals a virtual binary character. In particular when $b=a+1$, (1) simplifies to
\[
                    {a-1\brack n+1}{a+1+n\brack n}.              \tag{2}
\]
The two centered binomials are the characters of $\bigwedge^{n+1}U_{a-2}$ and $\operatorname{Sym}^n U_{a+1}$, respectively, by principal specialization. This proves $T\ge S$ for **every** such adjacent pair, uniformly over the number of ones and both first row lengths. For larger $q$, the fact that a Laurent polynomial is symmetric does not by itself imply nonnegative binary multiplicities.

## 1. Four types of contributions

Use (1) of [Comparison](Comparison.md) at $c=1,\rho=(1)$, writing $f,h,u$ for binary degree, complementary exterior exponent in the leading term, and deficit column size. Here $n$ always denotes $l+1$, reserving the notation for this statistic throughout the present note. We have
\[
   \begin{array}{c|ccc}
    &f&h&u\\\hline
    S&b-1&n+q&n-1\\
    T&a-1&n&n+q-1 .
   \end{array}
\]
Write $V_f(i,j)=\bigwedge^i U_f\otimes\operatorname{Sym}^j U_{f+1}$, with negative indices giving zero. Its centered product is
\[
             V_f(i,j)=\frac{[f+1+j]!}{[f+1-i]![i]![j]!}            \tag{3}
\]
when $0\le i\le f+1$ and $j\ge0$. The whole character on either side is
\[
 \begin{split}
   \sum_{t=0}^{u}(-1)^t U_t\Big(&
           U_{f-1}V_f(h-t,u-t)+U_f V_f(h-1-t,u-1-t)\\
                          &-U_1 V_f(h-1-t,u-t)-V_f(h-2-t,u-1-t)\Big). \tag{4}
 \end{split}
\]
Indeed $t$ deficit letters are in the binary contraction product. Column extraction gives $U_t$ with sign $(-1)^t$. Each other site uses at most one deficit letter. The single positive letter can be on a separate site, on a site together with one deficit, in the positive binary crossing, or in the mixed contraction. These are the four summands. The unused deficit letters must contribute a column, giving the symmetric power in $V_f$ by exterior Cauchy. All column products here have multiplicity one by Pieri.

The last two summands cancel between the two sides at every $t$, by (3), since their pairs of lower indices interchange and the two other factorial arguments agree. The zero ranges agree as well. For the first two, reindex the second by increasing $t$ by one. The coefficient at $V_f(h-t,u-t)$ then uses
\[
                       U_t U_{f-1}-U_{t-1}U_f=[f-t]
\]
by the two-by-two determinant of quantum integers, with $U_{-1}=0$. Every nonzero contribution has $0\le t\le n$.

## 2. A telescoping factorial identity

Put $r=n-t$. By (3), the difference of these first two contributions from the two sides has common numerator $[b-1+r]!$. Combining the remaining factors uses
\[
     [a-1-t][q+r]-[b-1-t][r]=[q][a-n-1].
\]
At $r=0$ this formula includes the zero source term. Therefore the full difference is
\[
       [a-n-1]\sum_{r=0}^{n}(-1)^{n-r} P_r,\qquad
             P_r=\frac{[q][b-1+r]!}{[a-r]![r]![q+r]!}.
\]
Define $D_{-1}=0$ and $D_r=P_r[a-r][b+r]/([a][b])$ for $r\ge0$. Then
\[
              D_{r-1}+D_r
                    =P_r\frac{[r][q+r]+[a-r][b+r]}{[a][b]}=P_r.
\]
The last identity follows by substituting $b=a+q$ into the definition of the brackets. Thus the alternating sum is $D_n$. Multiplication by $[a-n-1]$ gives (1). At $q=1$ the omitted numerator factors $[a],[a+1]$ are consecutive, and separating the two remaining intervals gives (2).
