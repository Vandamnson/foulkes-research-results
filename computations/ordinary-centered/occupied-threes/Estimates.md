# Coefficient estimates for the occupied comparison

This note proves the three inequalities used at the first two site counts and at $2r$ sites in [the main argument](Proof.md). All character notation below is as there.

## 1. The early rational product

We prove nonnegativity of the multiplicities of
$$
       [d][N+2] F,\qquad
       F=\frac{[N]!}{[t]![i]![j]![t+i+3][t+j+3][i+2][j+2]},
       \qquad N=t+i+j+3,\quad d=j-i,
$$
for $t\ge3$, $0\le i<j$, $d$ odd. The full product is a Laurent polynomial by (3)–(4) of the main argument, applied with $s=t+1$, $x=i+1$, $y=j+1$. Set $L=\max(t,j)$ and $m=N-L$.

### Large parameters

Take $N\ge261$ and $m\ge53$. First let $i\ge1$. For the expansion of $F$ at infinity write $p(u)$ for the coefficient of $z^u$. By [the formal midpoint estimate](../three-rectangle/Formal.md#1-the-product-and-the-comparisons),
$$
          p(u)\ge p(u')\quad
            (u\ge1-2N,\ u'>|u|,\ u'\equiv u\bmod 2).                         \tag{1}
$$
Indeed $3L\ge N-3$. The two other factorials are nonempty. The four extra indices are at most $m+1$ or greater than $L$, with the only possible repetition $t+i+3=j+2$ at $m$ when $L=j$. At $L=t$ the two smaller indices $i+2,j+2$ are at most $m$. Thus on removing the highest monomial and putting $q=z^{-2}$ the fraction is the two-prefix series there. The ordinary comparisons, together with the one at $u'=|u|+2$ for negative $u$, give (1).

At $U_{w-1}$, $w\ge1$, multiply the full product by $z-z^{-1}$ and take the coefficient at $w$. We obtain the sum of $p$ over $d$ consecutive positions in steps of two centered at $w-N-2$, less that at $w+N+2$. Cancel any overlap and match the remaining positions in reverse order. Each left entry is smaller and the two entries sum to $2w>0$. The left entries start at least at $-N-d\ge1-2N$. Thus (1) suffices. This use of coefficients at infinity works even though $F$ alone need not be a polynomial.

For $i=0$ absorb $[d]=[j]$ and cancel $[N]$, leaving as base
$$
            \frac{[N-1]!}{[t]![j-1]![1]![t+3][j+2][2]} .
$$
Now the largest factorial is $L'=\max(t,j-1)$, $N-1-L'\ge52$ and $3L'\ge N-1-4$. The extra indices again satisfy the hypotheses, including a possible coincidence at $t+3=j+2$. Use (1) for $N-1$ with the single pair $w-N-2,w+N+2$. The bound on the left entry holds since $N\ge261$.

### Direct finite tests

For $N\le260$, and for $261\le N\le700$ with $m\le52$, [early.cpp](early.cpp) starts from the Gaussian multinomial on $t,i,j$. In its normalized polynomial at $q=z^{-2}$ multiply by the five factors $1-q^a$ for
$$
                   a=N-2,N-1,N,N+2,d
$$
and divide by $1-q^a$ for $a=t+i+3,t+j+3,i+2,j+2$. This gives the first differences of the normalized full product. The program tests them through the midpoint using the same recurrence and sign convention as in [the direct coefficient calculation](../three-rectangle/Arithmetic.md#1-direct-coefficient-comparisons). At fixed $N$ use both choices of $t$ with prescribed $\min(t,N-3-t)$, then the smaller index $i$ before $j$. In the second range both loop indices are at most $49$ since $m-3\le49$. The input coefficient sum is bounded by $3^{260}$ in the first range or $\binom{700}{49}2^{49}$ in the second. Each numerator factor costs at most a factor two in absolute coefficient bounds and each reciprocal factor at most $700^2$ by the degree bound. Thus 512-bit residues suffice including the sign test. The [output](early-small.txt) records 1,090,168 products.

### One unbounded index

For $N\ge701$, $m\le52$, write $V=\max(t,j)\ge701-m$ and $z_0$ for the other index in $t,j$. In [early.py](early.py) use every $i+z_0=m-3$ with $i\ge0$. For growing $j$ take $z_0\ge3$. For growing $t$ take $z_0>i$ and $z_0-i$ odd. Thus the first list may test additional parities, which do no harm.

Here is the input to [the bound for a growing index, (12)–(13)](../three-rectangle/Arithmetic.md#2-bounding-coefficients-with-one-unbounded-index). Cancel $[V]!$ in the product, so the first differences use numerator indices $V+1,\ldots,N,N+2,j-i$ and denominator indices $1,\ldots,i$, $1,\ldots,z_0$ and the four extra indices above. Remove coincident numerator and denominator entries. If a fixed numerator $d$ remains, use one denominator index one to form $F_0=1+q+\cdots+q^{d-1}$. Otherwise use $F_0=1$. For the remaining numerator offsets $I$ relative to $V$ and denominator list $J_0$, set $J=(1,J_0)$, writing the extra one first. We have $n=|I|=|J|$. The series of first differences is
$$
              \frac{(1-q)F_0(q)\prod_{a\in I}(1-q^{V+a})}
                                  {\prod_{b\in J}(1-q^b)} .
$$
The upper limit for twice the coefficient position is $nV+\alpha$ where $\alpha=\sum I-\sum J+\deg F_0$. The lists are independent of $V$, since all nonconstant indices have slope one and the fixed indices are below every moving index throughout this range.

Use the [endpoint calculation](../three-rectangle/endpoints.py) with $L=701-m$, one positive term and no index shift. The initial interval up to $t'=12$ in that calculation is nonnegative by the reciprocal series prior to the first growing numerator, including cancellation of the extra one. The check $12(nL+\alpha)\le16n(L+\min I)$ makes the two ranges meet at every $V\ge L$. All [1,452 profiles](early.txt) with $m>4$ pass.

When $m=4$ one has $i=0,j=1$ and the character is
$$
                      \frac{[t+6][t+2][t+1]}{[2][3]} .
$$
With $A(l)=\lfloor l/6\rfloor+\mathbf1_{l\bmod6\ne1}$ for $l\ge0$, and zero otherwise, its first differences for $2l\le3t+3$ are
$$
               A(l)-A(l-t-1)-A(l-t-2)-A(l-t-6).
$$
Indeed $A$ counts solutions of $2a+3b=l$, and two numerator exponents already exceed the midpoint. [Direct calculation](special.py) checks $3\le t\le35$. At $t\ge24$ the differences up to $t+5$ are nonnegative since after $t$ the subtractions sum to at most two and $A(l)\ge4$ there. From $t+6$ the difference decreases by two on increasing $l$ by six, so the last six positions suffice. Increasing $t$ by twelve and $l$ by eighteen preserves these last six values since the first count gains three and each subtracted count gains one. This proves the remaining range.

## 2. The first twist at five

Use $x=a-5\ge1$, $y=b-5$, $d=y-x$ odd, $D=x+y$. We have
$$
                 D_1(5)=G(4,D+1) T_1(x,y)
$$
by (11) of the main proof. For $D\le43$ the [direct products](special.py) are genuine except possibly at $(1,2),(1,4),(2,3)$, and there the entire sum (3) of the main proof passes. Assume $D\ge45$. At gap one the [adjacent theorem](../adjacent-twists/Proof.md#1-the-result) applies since $x\ge22$. At $d\ge3$ [the classification of exterior differences](../exterior-drops/Proof.md#4-applying-the-classification) gives $T_1\succeq0$ except possibly at $x=1,3$.

For $m\ge40$, $H_m=G(4,m)$ satisfies
$$
\begin{aligned}
       \mu_6 H_m+\mu_{10}H_m &\ge\mu_0 H_m,\qquad
                       \mu_2 H_m=0 && (m\ \text{even}),\\
       \mu_4 H_m&\ge2 && (m\ \text{odd}).
\end{aligned}
$$
Indeed the multiplicities of the specified orders are polynomials of degree at most two on residues modulo twelve here, by [the partition coefficient formula](../end-twos/Proof.md#verification-of-the-bounds). Positive slopes are at least one and the offsets at most $10+5$, so all argument signs are fixed. [The calculation](special.py) checks equality or nonnegative forward differences of orders zero through two at each initial residue.

At $x=1$ use
$$
        T_1=G(2,d)-1\succeq U_2+U_6+U_{10}-U_0 .
$$
Only a scalar loss is possible in multiplying $U_2-U_0$ by $H_{D+1}$, and the first bound covers it. At $x=3$ the difference $H_{D-4}-G(2,D-2)$ dominates $Q_2+U_4$, where $Q_2=U_0-U_2+U_4$. In fact it dominates $Q_2$ by the classification, $\mu_4 H_{D-4}\ge2$, and $G(2,D-2)$ has no $U_4$ by odd parity of $D-2$ in the quadratic power formula. In $H_{D+1}$ pair each scalar with a $U_4$ by [the quartic bound (12)](../end-twos/Proof.md#5-the-free-terms). Each pair gives a genuine product with $Q_2+U_4$ by Clebsch–Gordan. Every unused constituent has order at least four, so its product with $Q_2$ is genuine as well. This completes the first twist.

## 3. The five rows at the connecting map

Take $r\ge4$, $t=r-3,r-2,r-1$, $s'=2r-3-t$, $1\le x<y$, $E\ge W=2r+x$. We prove (15) of the main proof. It is the [two-prefix comparison](../three-rectangle/Proof.md#4-the-two-paths) with $n=t,u=x,v=y,s=s',h=3$ and with the full length increment $(s'+3)(y-x)$. We give the changes explicitly.

For $t+x\ge16$, $x+y+s'\ge16$ as $s'\ge t-1$. Start with indices $(i,j)=(x+s',y)$ and length $E\ge t+i+3$. If $i<j$ reflect as there, using all three exchanges with **positive** length increments $j-i$. The input length for each exchange is greater than its smaller bracket, as required in [Lemma 3, case 1](../three-rectangle/Proof.md#3-an-exchange-of-brackets). The resulting length is at least $t+\max(i,j)+3$. For $i\ge j$ move from $(i,j)$ to $(i+1,j-1)$ until $j=x$, using at each move both positive increments $i+1-j$ and $3$. In the first exchange the smaller bracket is $j$ and in the second $t+i+1$, both strictly below the current length. The length bound persists. Throughout, $\min(i+j,t+\min(i,j))\ge16$, so the rational products satisfy the coefficient test by Proposition 4 of the cited proof. The increments of the first kind in the moves total $s'(y-x)$ by the change of $ij$, and the others including the reflection give $3(y-x)$. This proves the inequality.

For $t+x\le15$ we have $r\le17$ and $W\le35$. Use the [endpoint calculation (10)–(11)](../three-rectangle/Proof.md#6-proof-of-the-thin-ranges) with $\epsilon=0$ and $\gamma=s'+3$, at $E_0=W$. More explicitly put $i=x+s'$ and
$$
 \begin{aligned}
 A&=\mathcal G(t,i)\mathcal G(y,W),\qquad
 B=\mathcal G(t,y+s')\mathcal G(x,t+y+s'+3),\\
 D&=ti+yW,\qquad F=A-B .
 \end{aligned}
$$
Here $\mathcal G$ is the ordinary Gaussian polynomial. Weight subtraction gives $F_l-F_{D+E-l}$ for $2l<D+E$. Thus it suffices to check this at $E=W$ and prove $F_l\ge F_{l+1}$ for $l\ge\lfloor(D+W)/2\rfloor$. For $y\le349$ [image.cpp](image.cpp) tests both directly for $r=3,\ldots,17$. The [108,589 checks](image-small.txt) are safe in 256 bits as in [the dimension bounds for the endpoints](../three-rectangle/Arithmetic.md#1-direct-coefficient-comparisons), since $t+x\le15,W\le35$ and $y+W\le384$.

For $y\ge350$ use [image.py](image.py) with the [same scaled estimate](../three-rectangle/Arithmetic.md#4-the-endpoint-calculation). The first test is
$$
              (1-q^W)A-B+q^{W+\gamma(y-x)}B
                \qquad(2l\le D+W-1)
$$
and the suffix test by reversal is
$$
                   (1-q)(A-q^{\gamma(y-x)}B)
                \qquad(2l\le D-W).
$$
For the latter test the possible extra adjacent comparison when $D+W$ is odd is already in the first. The offsets of the $y$-dependent numerator of $A$ are $1,\ldots,W$ with denominator $P_W=\prod_{j=1}^W(1-q^j)$. Those for $B$ are $s'+1,\ldots,s'+t$ and $t+s'+4,\ldots,t+s'+3+x$ with denominator $P_t P_x$. The initial range through $l\le y-x$ covers the start at $t'=12$ in the scaled estimate by the checked inequality at $350$ and the slopes. In the suffix test $A$ is genuine and $\gamma>1$. In the first test the series before the growing factors is nonnegative since
$$
         \mathcal G(t,i)/P_{W-1}
               =1/\big(P_t P_i\prod_{j=t+i+1}^{W-1}(1-q^j)\big)
               \ \ge_{\rm coeff}\ 1/(P_t P_x).
$$
Both tests pass on the [316 families](image.txt), including redundant checks at $r=3$.

## 4. The six-site cost

Take $x=a-6\ge1$, $y=b-6$, $d=y-x$ odd and $D=x+y$. We prove $D_4(6)$ dominates (16) of the main argument. For $D\le43$ [cost.py](cost.py) checks all 231 pairs directly. Assume $D\ge45$, so $y\ge23$. In the common-root identity (11) the terms with $i\ge2$ are genuine. At gap at least three use [the individual products in Theorem 1](../odd-exterior/Proof.md#1-the-comparison). At gap one $x\ge22$ and $2\le i\le4$ are away from the losses in [Theorem 3 for exterior powers](../exterior-drops/Proof.md#3-the-exterior-differences).

It therefore suffices to use the term
$$
           [4]T_1(x,y)\,G(5,P),\qquad
           P=D+4,\qquad T_1=G(x+1,y-1)-G(x-1,y+1).
$$
The first factor $[4]T_1$ is genuine by [the exterior classification](../exterior-drops/Proof.md#4-applying-the-classification). At $x=1$ use $U_3(U_2-U_0)\succeq0$ and otherwise $U_3 Q_R\succeq0$ at every even $R>0$. Write $K=(x+1)(y-1)$. The factor contains $U_{K+3}$, and also $U_{K+1},U_{K-1}$ when $d\ge3$. Indeed the negative Gaussian begins $d$ coefficient positions down, and the first three coefficients of the first Gaussian are $1,1,2$.

Let $f(j)$ be the weight coefficients of $G(5,P)$ indexed down from its top, extended by zero, and put $p(j)=[q^j]\prod_{i=1}^5(1-q^i)^{-1}$. For the latter we also use zero at negative indices. The highest order of the product is
$$
                  H=5P+K+3=ab-12-2(x+1).
$$
Use order $H-2j\ge0$. In (16) the summand at height $k=x+1+l$ has highest order $H-2l$ for $h=3$, $H-2l-4$ for $h=4$. The former contributes at most one and the latter at most $\lfloor (j-l-2)/2\rfloor+1$ for $j\ge l+2$, by weight subtraction on the string and the partition bound for $\mathcal G(2,k)$. Thus the total needed is at most
$$
 \begin{cases}
      1+\lfloor j/2\rfloor & d=1,\\
      j+1+\lfloor j^2/4\rfloor & d\ge3 .
 \end{cases}                                                                  \tag{2}
$$
For all gaps it is also at most $y(\lfloor y/2\rfloor+2)$, since each coefficient of $\mathcal G(2,k)$ is bounded by $\lfloor k/2\rfloor+1$ by symmetry and unimodality. The smallest possible order in (16) is at least $ab-16-6y$ by Clebsch–Gordan, so only $j\le3y-x+1$ matters.

For $0\le j\le P$ the top string supplies $p(j)$ and the next two strings when used supply $p(j-1)+p(j-2)$. This follows by weight subtraction, since $K+1\ge P$ and $f(j)=p(j)$ through $P$. These bounds dominate (2). For $P<j\le2y$ use just the top string, giving
$$
                f(j)-f(j-K-4)=f(j)\ge p(P)\ge p(y+5).
$$
Here $K\ge2y-2$ and $2y$ is below the middle of $G(5,P)$. For $2y<j\le3y-x+1$ with $j>P$, both $j$ and $5P-j$ are at least $2y$ and $j-K-4\le y$. Thus
$$
        f(j)-f(j-K-4)\ \ge\ f(2y)-p(y)\
                \ge\ p(2y)-\sum_{i=0}^5p(y-i).
$$
The last inequality follows by bounding partitions excluded by the five numerator factors of the Gaussian, using $P\ge y$. No two of those factors can contribute together at $2y$. Both lower bounds in this paragraph are at least $y(\lfloor y/2\rfloor+2)$.

For completeness [the four polynomial tests](cost.txt) verify the two comparisons with (2) on $j\ge0$ and the last two inequalities on $y\ge23$. On each residue modulo $60$ the expressions are polynomials of degree at most four, since the denominator of $p$ divides $(1-q^{60})^5$. The numerator after clearing has degree $300-15=285$, so the binomial-polynomial formula even gives zero at $-1,-2$ as needed at the start. The program verifies all forward differences of orders zero through four with step $60$ are nonnegative at the first argument of each progression. This proves the inequalities and completes the comparison.
