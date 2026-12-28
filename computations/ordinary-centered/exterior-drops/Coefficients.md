# Classifying the exterior differences

We prove [Theorem 3](Proof.md#3-the-exterior-differences). Throughout $N=2h$, $D=N-1$, $1\le j<h$ and $P_t=\prod_{i=1}^t(1-q^i)$. Write $T=j(D-j)$, $d=h-j$. The exterior difference $Z_j$ equals $z^{-T}F(z^2)$, where
$$
 \begin{aligned}
    F(q)&=\frac{P_D}{P_jP_{D-j}}-q^d\frac{P_D}{P_{j-1}P_{D-j+1}}\\
        &=\frac{(1-q^d)P_N}{(1-q^h)P_jP_{N-j}} .                            \tag{1}
 \end{aligned}
$$
The coefficients of $F$ are nonnegative. For instance $F/(1-q^d)$ has nondecreasing coefficients at distance $h$ by (1), and more directly the coefficients of $(1-q^h)F$ through the middle of $F$ are nonnegative by symmetry and unimodality of $P_N/(P_jP_{N-j})$. The latter is a Gaussian, hence a binary character after centering. Indeed the middle degree of that Gaussian is $(T+j)/2$. Summation in steps of $h$ and reciprocity of $F$ give the assertion. We need the differences at distance one,
$$
                     \mu_{T-2k}(Z_j)=[q^k]\,(1-q)F(q),\qquad 0\le2k\le T.
$$

## 1. Finite calculation

At $h\le200$ the [direct calculation](finite.py) uses the first line of (1), including the shift by $d$. The Gaussian at $j$ comes from the preceding one by multiplication by $(1-q^{N-j})/(1-q^j)$. Reconstruct the other half by reciprocity, subtract the shifted list at $j-1$ and compare consecutive entries through the middle. Integers have unbounded precision. The program verifies the Gaussian dimension at each step.

The [output](finite.txt) includes 19,900 pairs and 133,349,900 coefficients. It lists all drops for $h\le22$. For $23\le h\le200$ it verifies the entire list in Theorem 3 as well as the supplementary inequalities. For $j=1$ the statement is immediate and for $j=2$ one uses the alternating-square decomposition in [Lemma 4](Proof.md#3-the-exterior-differences). These two calculations apply to every $h$ where the index occurs.

## 2. Small exterior indices

Suppose $3\le j\le28$ and $h\ge201$. Put $L=h-j$, $C=\binom j2$. We have $T/2=jL+C$ and
$$
 (1-q)F(q)=\frac{(1-q^L)(1+q^{L+j})
                   \prod_{i=1}^{j-1}(1-q^{2L+2j-i})}
                    {\prod_{i=2}^j(1-q^i)} .                                \tag{2}
$$
Write the numerator as $\sum_{a,s} b_{a,s}q^{aL+s}$ and the reciprocal denominator coefficient as $p(k)$, zero at negative indices. Below $L$ nonnegativity is immediate.

### Indices three and four

For $j=3,4$, $p(k)$ is polynomial of degree at most $j-2$ on each residue class of nonnegative $k$ modulo 12. Indeed multiply its series by $(1-q^{12})^{j-1}$ to obtain a polynomial of degree less than $12(j-1)$. On each residue the binomial polynomial from the denominator gives the coefficient even at the beginning, since the possible negative quotients $-1,\ldots,-(j-2)$ are zeros. The calculation is [here](small.py).

At positions $k=tL+x$ with $1\le t<j$, $20\le x\le L-20$, write
$$
              x=20+r+12a,\quad L-x=20+s+12b,\qquad 0\le r,s<12 .
$$
Then $\sum b_{i,l}p(k-iL-l)$ is polynomial of total degree at most $j-2$ in $a,b$. Indeed every $l$ with $i<j$ is less than 20, and terms with $i>t$ vanish. At distance at most 19 from $tL$, $1\le t\le j$, use $L=60+r+12a$ and a fixed signed distance, restricting to $L\le k\le jL+C$. Again the active terms do not change since all shifts are below 40. These ranges cover everything needed.

The [check](small.txt) verifies nonnegative coefficients in the product binomial basis by the forward differences at zero, with the following refinements. At $k=jL+C-1$ the polynomial is exactly $-\mathbf1_{L\text{ odd}}$, tested by $j-1$ evaluations. For odd $L$ the two neighbors have values at least one, as do the three entries around $k=(j-1)L+C$ in (4) of the theorem. The same calculation applies for $L\ge60$. Thus $\mu_2(B_4)=0$ also follows for $h\ge64$ since $\mu_2(B_2)=1$ and exactly one of $h-3,h-4$ is odd. The base checks in [layers.py](layers.py) cover $23\le h\le64$.

### Indices five to twenty-eight

Apply the [partial fraction bounds](../hook-coefficients/Proof.md#2-finite-range-and-two-small-parameters) to the list $1,\ldots,j$. Thus for $k\ge0$
$$
              |p(k)-P(k)|\le R(k),
$$
where $P$ is the part from the pole at one and $R$ has nonnegative coefficients. Both have degree at most $j-2$. These polynomials are constructed in the [shared arithmetic](../hook-coefficients/narrow.py).

Take intervals with endpoints $v_1=L$ and $v_t=tL+\lfloor t(j-1)/2\rfloor$ for $2\le t\le j$. For $v_t\le k\le v_{t+1}$ the following polynomial is a lower bound for the coefficient of (2).

* For $a\le t$ use $\sum_s b_{a,s}P(k-aL-s)$. Subtract $\sum_s |b_{a,s}|$ times $R$ at the largest possible argument $v_{t+1}-aL-\min_s s$, or use an upper bound for that argument by replacing its constant part at $L=201-j$ by its positive part.
* For an argument that can be negative also subtract $|b_{a,s}|$ times the largest $|P(-w)|$ at $1\le w\le s-(v_t-aL)|_{L=201-j}$. This accounts for the zero extension.
* For $a>t$ the argument is at most $(v_{t+1}-aL-s)|_{L=201-j}$. For negative $b_{a,s}$ subtract its absolute value times the largest reciprocal coefficient up to this bound. Use zero for empty ranges.

Substitute $L=201-j+u$ and $k=(v_t+w v_{t+1})/(1+w)$. Clear $(2+2w)^{j-2}$ and the common positive denominator. The [certificate](strips.py) checks every coefficient is nonnegative in $u,w$ on all [372 intervals](strips.txt). Continuity includes the right endpoint. This proves the required sign for this entire range.

## 3. Large exterior indices

Take $j\ge29$ and $N=2h\ge402$. In this section put
$$
                m=j+1,\qquad L=N-m,\qquad 0<m/N\le1/2.
$$
The exponent lists of (1) are
$$
         \mathcal A=(L+2,L+3,\ldots,N,d),\qquad
         \mathcal B=(1,2,\ldots,j,h).
$$

### Initial coefficients

Through degree $L$ we have only
$$
                   \frac{1-q^d}{(1-q^h)\prod_{i=2}^j(1-q^i)}
$$
in the difference series. For $d\ge2$ add a fixed choice of twos and threes of total $d$ to a partition to see nonnegativity. When $d=1$ we have $L=h$. In this case write $a_j(k)$ for the coefficient at $k$ of $(1-q)/\prod_{i=2}^j(1-q^i)$. We need $a_j(k)\ge0$ except at $k=1$, where it is $-1$. The factor $(1-q^h)^{-1}$ contributes an extra one at $k=h$.

Here are details for the [initial check](small.py). At $j=7$ the coefficient is nonnegative at all $k\ne1$ and is at least one at $k\ge30$. This follows by direct calculation through 420, then on $k=421+r+420b$ for $0\le r<420$ by the forward differences through degree five of the coefficient minus one. Polynomiality follows from the period-420 denominator as in Section 2, taking the difference after both reciprocal indices are nonnegative. At each subsequent $j$ use
$$
                       a_j(k)=a_{j-1}(k)+a_j(k-j)
$$
with negative indices zero. Only $k=j+1$ needs a separate check. This is tested directly through $j=29$. Thereafter $a_{j-1}(j+1)\ge a_7(j+1)\ge1$, since each intervening update at $j+1$ uses a second argument at least two. This proves the claim inductively, and the two neighbors of $k=1$ have value one.

### Remaining coefficients

For $L<k\le T/2$ we apply [Sections 3 and 4 of the coefficient argument](../hook-coefficients/Proof.md#3-reduction-to-an-integral), with $k,T$ for its $\ell,D$ and the exponent lists above. We give all changes in the estimates. Equation (1) gives the required nonnegative, nonconstant reciprocal polynomial. For the positive parameter $s$ determined by $\mu_s=k-1/2$, the mean bound uses a single prefix,
$$
               L<\mu_s\le\frac{\pi^2}{6s^2}+\frac1s .
$$
In particular $s\le0.165$, and $s\le0.11$ when $m<100$. The same two integral representations and the threshold $sL=6$ apply.

**Large tilt.** In the [large tilt estimate](../hook-coefficients/Edge.md) use the one prefix $1,\ldots,j$ for $J_0$. The scale bounds and the integral through $u=1$ use only its total length $m-1$, the decreasing weighted averages on prefixes, at most two extra denominators and the upper bounds on the numerator list. We now have one extra denominator and $m-1$ large numerator terms starting at $L+2$. The proof there therefore gives the same lower bound $1/5$ and leaves its absolute integral (7) to control.

For $s\ge1/200$ on a parameter interval $[p,q]$ in that proof use
$$
          L\le M=\lfloor1.7/p^2+1/p\rfloor,\qquad
          j\ge v=\max(29,400-M).
$$
Discard the interval if $v>M$ since $j\le L$. Use just the product $R_v$ defined there for the lower bound on $e^{2A_0}$. The [single-prefix calculation](edge.py) gives an upper bound of $0.118$.

For $s\le1/200$ the preliminary truncation still gives $A_0\ge0.08\min(m,1/s)$. In the remaining four fifths of $A_0$ use the first 29 terms. For $\theta\le0.1$, $\operatorname{sinc}(1.45)>0.68$ and $\lambda(0.15)>0.998$, giving $0.46$ in place of $0.54$. For $0.1\le\theta\le0.3$ the ten-term bound is unchanged. For $\theta\ge0.3$ the exponent from the sine squares is at least
$$
            0.8\left(14.75-\frac1{4\sin(0.15)}\right)>10 .
$$
Here $\log\coth(sj'/2)\ge\log(1/(15s))$ at $1\le j'\le29$, so use $(15s)^{10}$. The resulting [upper bound](edge.txt) is $0.112$. This proves the required sign for $sL\ge6$.

**Central angles at smaller tilt.** Use [the central calculation](../hook-coefficients/Center.md) with $\alpha=m/N\le1/2$. Pair $N$ with $h$ and $d$ with one. The $m-2$ remaining pairs $(L+1+i,1+i)$ satisfy the same bounds for regular pairs. For $R_0$ the upper bound $m B(\alpha)$ there still holds, since $d\le h$ and we can include the missing numerator $L+1$ in an upper estimate. In $H_*/m$ replace the contribution of the two exceptional denominators by
$$
                     \big(T(z,b)+T(z,1/2)\big)/M_*
$$
in the notation of the verification on each box. Indeed $1/N\le b$ and $h/N=1/2$. The [modified verification](scale.py) checks the same inequalities on [3,372 boxes](scale.txt). All normalized denominators are at most $1/2$. There are exactly $m$ terms on each side, enough for the phase and remainder bounds. Thus the central integral exceeds $0.35$.

**Remaining angles.** In [the outer angle proof](../hook-coefficients/Outside.md) take the second prefix to have length zero. The total prefix length is $m-1$, the upper cap $L$ holds, and the partial summation and minimization estimates allow a zero length. The large numerator sum is bounded by adding the missing exponent $L+1$. The exponent $d$ has the same separate bound as there. Thus both pointwise inequalities, including the unbounded corner, follow from the original box check. The maximum modulus argument and the absolute bound $0.30$ follow unchanged. Combining these bounds proves Theorem 3. $\square$
