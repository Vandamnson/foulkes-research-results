# Source estimate when the common base is at most the inner target degree

Local research draft, 15 December 2026. Use $b=a+q$ at fixed $q\ge1$ and
\[
 \lambda=(c+\alpha_1,\ldots,c+\alpha_r,\ c^{a-r-l},
                                            c-\beta_l,\ldots,c-\beta_1),
 \qquad \delta a\le c\le a
\]
of area $ab$, with $r,l$ fixed and $\delta>0$. Use $r\ge1$ by padding the upper list if necessary. Put $d=a-c$ and $B=\prod_{i>1}(1+\alpha_i/a)$. For $B=o(a)$ we prove $T\ge S$ eventually.

## 1. Exterior powers

Pass to odd $c$. A nonzero source would give $a$ distinct modes of degree difference $d+q$ whose positive and deficit exponents sum to $\alpha,\beta$. Ignore the first positive coordinate, recoverable by the degree. Give every other positive coordinate the price $1/(1+\alpha_i/a)$ and every deficit coordinate price one. The total price is at most $(r+l)a$, so at least half the chosen modes cost at most $2(r+l)$. There are only $O(B)$ such modes, a contradiction.

## 2. Symmetric powers

At even $c$ use [Few](Few.md) with $A=\alpha$, $E=(c^q,\beta)$, $p=q+l$, $m_0=b$. Its condition at $d=1$ follows from [Degree one, Section 3](../harmonic-products/Degree-one.md), applied to the positive limiting initial segments of $A/a$ and $E/a$. The latter starts at one, and $|A|/a\to1+\lim |E|/a$. Normalize the first list to sum one. The construction uses neither trailing segment of size $o(a)$ and retains a strict positive limiting last entry in each initial segment. Hence it gives the required partitions. The result is
\[
                      \liminf N^{-1}\log T>0,\qquad N=a/L_0
\]
with $L_0$ from Few (1). In this application $d\le a$, so all powers of $d+L_0$ have logarithm $o(N)$.

Write $L=L_0$, $D=d+L$ and $U_i,V_j$ as in Few. Use $s$ for the number of positive coordinates consisting of the first one and all others with $A_i/N\ge D$. Those $s$ coordinates receive zero price. Denote the remaining positive indices by $I$. Put $R_i=1+A_i/N$ there, and $R_{r+j}=1+\beta_j/N$ on the $l$ old deficit indices. The first $q$ target deficit scales are of order $L$, and the source lacks these coordinates. Thus
\[
               D^{s-1}\prod R_i=O(N/L^q),                         \tag{1}
\]
where the product includes all priced coordinates. The zero-price modes have total number $H=\binom{d+q+s-1}{s-1}$. Their contribution up to $a$ sites is bounded by $\binom{a+H}H$, whose logarithm is $o(N)$ since $H=O(N/L^q)$ and $a=NL$. Indeed $u(1+\log(a/u))$ is increasing for $u\le a$.

For all other modes allow unrestricted counts. Evaluate each priced coordinate at $\exp(-1/(K R_i))$ with $K\ge1$ fixed, and set the site variable and unpriced letters to one. Restoring the specified exponents costs at most $(r+l)N/K$ in logarithm. At priced exponent vector $t\ne0$ put $v=\sum_i t_i/(K R_i)$. The degree left on the zero-price coordinates is at most $d+q$ plus the old deficit total, hence there are at most $O_K(D^{s-1}(1+v)^{s-1})$ choices there, since the old deficit scales are $O(L)$.

For arbitrary $R_i\ge1$ in a fixed number of coordinates,
\[
              \sum_{0\ne t\ge0}(1+v)^{s-1}
                     [-\log(1-e^{-v})]=O_K\!\left(\prod R_i\right).   \tag{2}
\]
In fact on $v\ge1$ use exponential decay and geometric sums. On $v\le1$, split by one positive index $i$. The other exponents have $O_K(R_j)$ choices and the logarithm is at most $C+\log(KR_i/t_i)$. Summing in $1\le t_i\le KR_i$ costs $O_K(R_i)$ by integration. This proves (2) with no loss depending on the largest scale. An empty list of priced coordinates has no such modes.

Now (1) bounds this positive-price log product by $O_K(N/L^q)=o(N)$. The source is bounded by the weight count before the contractions. Sending $K$ to infinity after the limit gives $\log(1+S)=o(N)$ and proves the comparison.
