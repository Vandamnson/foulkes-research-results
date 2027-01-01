# The scalar estimate near a row

Here we prove (2) of [EqualMean](EqualMean.md) at the remaining parameters (4) for all $m\ge32$. Use that paper's notation, particularly equations (5) and (6) for the moments. Write
$$
 s=m+2+d,\qquad r=d+1,\qquad \rho=(m-j,\eta),\qquad |\eta|=j.
$$
For $d=1$ use all $j=0,1,2$, and for $d=2$ only $j=0$. Put
$$
                P_0=\binom{2m-1}{m},\qquad Q=P_0m^{d+j}.
$$
We give a rational interval certificate [edge_interval.py](edge_interval.py), with the [lower bounds](edge_interval.txt) reproduced in thousandths by rounding down. This certificate involves five families and a single rational variable $z=1/m$. Binary characters are not being evaluated at this $z$.

## 1. The numerical criterion

Write
$$
 \widehat R=R_*/Q,\quad \widehat A_i=\langle A_i A^{s-i}\rangle/Q,\quad
 \widehat C_i=\langle C_i A^{s-i}\rangle/Q,\quad
 \widehat E=\langle E A^{s-1}\rangle/Q,\quad
 \widehat D=\langle D A^s\rangle/Q.
$$
The subscript 1 on $C$ means no substitution. Put $v=s/m$, and let
$$
 \widehat T=(v-z)(\widehat R+\widehat A_2)/2-z\widehat C_1
            =T_*/(mQ).
$$

By (5) there the difference $12s^2(T_*-2R_*)-J_*$ divided by $m^3 Q$ is
$$
 (9v^2+3vz)\widehat T -24 v^2 z\widehat R
 -3v z^2\widehat E +3v(v-z)z\widehat C_2
 -4\frac{\binom{s}{3}}{m^3}(\widehat A_3-\widehat R)
 +6z^3\widehat D .                                                          \tag{1}
$$
We first account for passing to the free moments. In (6) there, sum over $h>r$ before estimating. At $M\ge4$ the extension of that alternating sum to $0\le h\le M$ vanishes in every component by binomial differences, since the factors after removing the signed binomial have degree at most three in $h$. Thus only indices $0\le h\le r\le3$ and the cutoff term at $h=r$ need bounds. At $M=3$ all indices already satisfy $h\le3$.

There $|b|\le5m$, and $b^2-1+h(M-h)(M+1)+3sh^2$ has absolute value at most $30m^2$. The sum of the binomials through three is at most $m^3$. Consequently the absolute differences in the three moments are bounded componentwise by
$$
                       10m^4(1,3,30m^2)\sum_M e_M .
$$

The sum of increments is at most $12m^j(3/2)^m$. Indeed the stable centered multiplicity is bounded by the weight-$\rho$ dimension in the symmetric algebra on the sums of single-site monomials of degrees at least two. At each degree profile, allocate the $j$ letters other than the first separately to at most $m$ factors. There are at most $m^j$ possibilities, since the first letters are then determined. The partition generating series on parts at least two evaluated at $2/3$ is less than 12. Its logarithm is bounded by $\sum_{l\ge2}(2/3)^l/(1-(2/3)^2)=12/5$.

Since $P_0\ge4^m/(2(2m+1))$,
$$
         10m^4\sum_M e_M/Q\le240 m^3(2m+1)(3/8)^m<1/1000 .
$$
Here and below the elementary geometric bounds are tested at $m=32$ and decrease by the consecutive ratio. Thus from (1) we need only subtract
$$
                          z(60v^2+30)/1000 .                                \tag{2}
$$

## 2. Evaluating the large coordinates

For $0\le l\le d$, put $n=m+l$. Write $D_l,T_l^{(2)},T_l^{(3)}$ for the dimension of $\mathbf S_\nu\mathbb C^n$ and its traces at a transposition and a three-cycle, respectively, **each divided by $P_0 m^{j+l}$**. Use the notation
$$
 B_i(Y,u)=z^u\sum_{l=0}^{d-u}(-1)^{d-l-u}
        \frac{\binom{s-i}{d-l-u}}{m^{d-l-u}}Y_l,
 \qquad B_i^+(Y,u)\text{ for the same sum without signs}.
$$
Use zero if $u>d$, and omit the second argument at $u=0$.

We claim the following bounds, writing $D_\bullet$ for the list of $D_l$:
$$
 \begin{aligned}
   \widehat R &= B_0(D_\bullet),\\
   \widehat A_2 &\ge B_2(T^{(2)})-B_2(D_\bullet,2)-1/100,\\
   \widehat A_3 &\le B_3(T^{(3)})+1/100,\\
   \widehat C_1 &\le B_1\left(\big((2m/(m+l)-1)D_l\big)_l\right)
                        + B_1(D_\bullet,1)+1/100,\\
   |\widehat C_2| &\le B_2^+(D_\bullet)+B_2^+(D_\bullet,2)+1/100,\\
   \widehat E &\le 7 B_1^+(D_\bullet)+1/100,\qquad
   -\widehat D\le 6 B_0^+(D_\bullet)+D_0 .
 \end{aligned}                                                              \tag{3}
$$

For the first six quantities expand $A^{s-i}$ by the binomial theorem into powers $H^h$. For $h\ge2$, the degree-$l'$ coefficient at a marked cycle of length $i$ uses
$$
            s_\nu[1^{h-2}+w(1,\xi,\ldots,\xi^{i-1})],\qquad w^i=y ,
$$
extracting $y^{l'}$, by Cauchy as in [the moment computation](EqualMean.md#21-its-moments). Subtract the constant term for a positive-degree site. The result vanishes unless $h-2+i\ge m$. At $h-2+i=m+l$ the coefficient from the binomial expansion is $(-1)^{d-l}\binom{s-i}{d-l}$. Thus summation gives $B_i$ with offset zero, and subtraction of the constant term uses offset $i$.

A random coordinate weight $Y$ of $\mathbf S_\nu\mathbb C^{m+l}$ has mean $2m/(m+l)$, and $\Pr(Y=0)\le l/(m+l)$ because the first column requires $m$ distinct labels. Thus $\mathbb E |Y-1|\le1$, also bounding the expected absolute cost for an average of two coordinates minus one. This gives the bound on $\widehat C_2$ before the small errors, including the subtracted constant. For $\widehat C_1$ use the exact mean. For the second cost use $\mathbb E(Y-1)^2\le7$. Indeed the normalized half-square difference of two coordinates is
$$
     \frac{p n^2+2\kappa_\nu n-p^2}{n(n^2-1)}\le 6,\qquad p=2m,\quad n=m+l,
$$
by the [trace identity](../rank-compensation/Proof.md#3-bounding-the-second-moment), since $2|\kappa_\nu|\le 2m^2$ by the row and column sums of contents. The variance of $Y$ is at most this expression. Removing the constant only decreases this nonnegative second cost, so its absolute value is bounded by the same estimate. The same trace identity handles $\widehat D$ at $h-2=n\ge m$.

### The small alphabet errors

For $h=0,1$ the unmarked $s_\nu[1^{h-2}]$ vanishes by width. At $1\le i\le3$ put $b=2-h$ and expand $s_\nu[P-1^b]$ in the $i$ positive letters $P=w(1,\xi,\ldots,\xi^{i-1})$. Only subdiagrams $\zeta$ of length at most $i$ with $\zeta_1\ge q-b$ can contribute, since the factor on the negative alphabet is $s_{\nu'/\zeta'}(1^b)$ up to sign, where primes denote conjugation. There are at most $3\cdot4\cdot3=36$ such choices because $\nu_2\le3,\nu_3\le2$.

We have $s_\zeta(1^i)\le2(m+3)^2$ by the three-row dimension formula. Counting each row separately gives $s_{\nu'/\zeta'}(1^b)\le32(m+1)$, since the first three skew rows have lengths at most $m,3,1$ and there are at most two further uncovered cells. Indeed $\zeta_1\ge q-b\ge3$, so the retained subdiagram covers at least one cell in each of the first three columns of $\nu$. All columns past the third have height one and at most $b$ of these are uncovered. Each degree cost has absolute value at most $m$ since $q\le m+1$. The sum of the two absolute binomial coefficients is at most $m+5$. Hence the total error before normalization is bounded by
$$
       2304(m+3)^3(m+5)m^2\le4096m^6<P_0/100.
$$

For $\widehat D$ apply the trace identity multiplied by $s_\nu(1^n)$ as a polynomial identity at $n=h-2$. The only possible terms below $m$ are at $n=-1,0,1$, since $s_\nu(1^n)$ has the required zeros by hook content. The absolute values of the derivatives of this dimension polynomial at these three indices, divided by $s_\nu(1^m)$, are bounded respectively by
$$
          (3/5)^{m-3}\left(\frac1{m+1},\ \frac1m,\ \frac1{m(m-1)}\right).
$$
Indeed at $-1$ use the zero at $(1,2)$ and take the first column product in absolute value, giving ratio one on that column. At zero and one use the first-column zeros. The other cells of the first row contribute at least $m-3$ ratios at most $3/5$, and every remaining ratio is at most one. If there is an additional zero the derivative vanishes. The absolute trace numerator at these indices is at most $8m^2$. After the binomial coefficients at $h=1,2,3$, the error is thus at most
$$
                   32m^3(3/5)^{m-3}s_\nu(1^m)\le s_\nu(1^m).
$$
This proves the last bound in (3).

## 3. Interval inputs for the three traces

All three evaluations in dimension $n=m+l$ use the identity
$$
             s_\nu=\sum_{u=0}^l(-1)^u e_{m+u}s_{\rho/(u)}
                       \qquad\text{in }n\text{ letters}.                      \tag{4}
$$
Indeed expand dual Jacobi–Trudi along its first row. After removing column $u+1$ the minor is dual Jacobi–Trudi for the indicated skew shape. The terms with $u>l$ vanish by rank. Evaluate the skew factor by the ordinary Jacobi–Trudi determinant of size $k\le3$.

The elementary factor in (4) takes these three values in order, with binomials of negative lower index treated as zero:
$$
        \binom n{l-u},\qquad
        \binom{n-1}{l-u-1}-\binom{n-1}{l-u},\qquad
        \binom{n-3}{l-u}.
$$
For the three-cycle, the elementary generating series is $(1+x)^{n-3}(1+x^3)$ and $l-u\le2$, which gives the last entry. With $H_t(a)=\binom{a+t-1}{t}$, the complete factors take values
$$
   H_t(n),\qquad
   \sum_{b=0}^t(-1)^b H_{t-b}(n-1),\qquad
   \sum_{3b\le t} H_{t-3b}(n-3).
$$
Only the first-row factor of the determinant can have large index $t=m-v'$ with $0\le v'\le j+u$. In the alternating sum keep $b=0,\ldots,9$ and enclose the remainder between zero and the next term in absolute value. In the three-cycle sum keep $b=0,1,2$. Bound the remainder by $3/2$ times the next term since the successive ratio is at most $(m/(2m-4))^3<1/3$.

To normalize a determinant summand divide the elementary factor by $m^{l-u}$, its first-row complete factor by $P_0$, and all remaining complete factors by $m$ to their respective degrees. These remaining degrees sum to $v'-u$. Therefore the last normalization factor is $z^{j+2u-v'}$. Each large complete factor divided by $P_0$ is a product of short factorial ratios:
$$
 \frac{H_{m-b}(m+a)}{P_0}
  =\frac{(2m+a-b-1)!}{(2m-1)!}\frac{m!}{(m-b)!}
                    \frac{(m-1)!}{(m+a-1)!}.
$$
Replace each factor $cm+i$ by $c+iz$ after cancelling the powers of $m$. All denominators stay positive.

Finally [edge_interval.py](edge_interval.py) divides $[0,1/32]$ into 64 equal closed intervals. On each it evaluates these normalized expressions with exact rational endpoints, using the four endpoint products for multiplication. It inserts the bounds (3) into (1), subtracts (2), and verifies a lower bound greater than $1/10$ in every interval. This proves the required scalar inequality for all five families.
