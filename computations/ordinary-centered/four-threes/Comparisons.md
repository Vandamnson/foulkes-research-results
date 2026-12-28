# Estimates for the two interacting rows

Use the notation of the [main proof](Proof.md). In particular $M=r+2$ and $b>a\ge M$.

## 1. The four rows

For every row $(g,t,m,\beta)$ of (4) with $t\ge2$, we prove
$$
                          Z_{b,a}\succeq Z_{a,b}.                             \tag{1}
$$
We use the [marked-maximum formula (14)](../rectangular-correction/Proof.md#6-marked-partitions) and [the cancellation by height and maximum](../three-rectangle/Proof.md#2-a-cancellation-by-height-and-maximum). We give the parameters and verification since the threshold here differs by one.

Put $n=t-1$, $H=g-1$, $K=m-H$, $x=a-m-t$, $y=b-m-t$, $C=gt+\binom t2$. With $q=z^{-2}$ write $G(i,j)=z^{ij}\mathcal G(i,j)$, so $\mathcal G$ is the ordinary Gaussian polynomial. The two orientations use
$$
 F(x,y)=q^C\sum_{j=0}^{x+K} q^j\mathcal G(n,j)\mathcal G(y,n+j+g)
$$
and $F(y,x)$. For a palindromic factor $f$ of degree $D$ shifted by $q^l$, use the character $[ab+\beta+1-2l-D] z^D f(z^{-2})$ by reflection. This is the marked formula, with negative Gaussian arguments and empty sums giving zero.

Suppose $0\le x<y$. At $j\le x$ in the first sum and $j\le y$ in the second, split by the exact height of the partition in the second Gaussian, removing one full column of that height. The common square cancels. Pair across its diagonal and pair the last $K$ entries of the two original sums in order. This gives
$$
 \begin{aligned}
 A_0&=G(n,u+\sigma)G(v,n+u+\sigma+h),\\
 B_0&=G(n,v+\sigma)G(u,n+v+\sigma+h),\\
 D(E)&=[E]A_0-[E+(\sigma+h-2\epsilon)(v-u)]B_0                               \tag{2}
 \end{aligned}
$$
at $0\le u<v$, $\epsilon=\mathbf1_{\sigma>0}$. There are two lists.

* For $0\le u\le x<v\le y$, take $\sigma=0$, $h=H$ and $E=ab+\beta+1-2(C+u+v)-nu-(n+u+H)v$.
* At $u=x,v=y$, take $1\le\sigma\le K$, $h=g$ and $E=ab+\beta+1-2(C+x+\sigma)-n(x+\sigma)-(n+x+\sigma+g)y$.

Use $W=n+u+\sigma+h$, $C_*=m^2+2tK-t+\beta+1$, $C_0=C_*-(t+1)K$. Then
$$
       E\ge (m-1)u+C_*-(t+1)\sigma+
               \begin{cases}(m-g)v&\sigma=0,\\(K-\sigma)v&\sigma>0.\end{cases} \tag{3}
$$
This uses $a\ge m+t+u,b\ge m+t+v$ and is equality for $\sigma>0$. In order down the table in (4) of the main proof, the three rows of the following array give the constant and linear coefficients as vectors in the four cases. Write $j=r-2$.

| Quantity | Constant | Coefficient of $j$ | Coefficient of $j^2$ |
|---|---|---|---|
| $C_0-(n+K+g)$ | $8,14,28,24$ | $8,9,15,14$ | $2$ |
| $C_0+(m-1)(M-m-t)$ | $6,9,12,8$ | $4,4,7,6$ | $1$ |
| $C_0-n^2$ | $11,20,36,32$ | $6,9,17,16$ | $1$ |

Thus $E\ge W+2$. When $x<0$, only the first orientation can occur and its smallest length is at $j=x+K$ in the marked sum if nonempty. There it is $(m-1)x+C_0$, positive by $a\ge M$ and the second row above. At $u=0$ the [zero-boundary proof](../three-rectangle/Proof.md#the-zero-boundary) applies directly using $E>W$.

Take $u\ge1$. As $t\ge2$, both prefixes in [the two-path argument](../three-rectangle/Proof.md#two-nonempty-prefixes) are nonempty. If $n+u\ge16$ and $u+v+\sigma\ge16$, that argument proves (2) genuine. Indeed the reflection step uses $2\le h\le4$, the contiguous moves use only $h=3,4$, and every product has its two shorter indices summing to at least 16. The initial length exceeds $W$ by at least two, as required. If $u+v+\sigma\le15$ and $n\ge50$, (3) gives $E\ge n^2$ and the degree $n(u+\sigma)+vW\le15n+15\cdot19<n^2$. Hence the [large-prefix part of the thin-range estimate](../three-rectangle/Proof.md#6-proof-of-the-thin-ranges) also applies. That estimate uses only the index sum, $n\ge50$, and these degree and length bounds.

## 2. The image

For the five products in the main proof, use $u=a-(2r+3)$ and $v=b-(2r+3)$. We need (2) with
$$
        r\ge3,\quad n\in\{r-2,r-1,r\},\quad
        \sigma=2r-n,\quad h=3,\quad \epsilon=0,\quad E\ge W .
$$
In particular this case uses the full increment $(\sigma+3)(v-u)$ in (2). At $u=0$ the same zero-boundary proof works with all positive increments, allowing a zero bracket at the first step. If $u\ge1$ and $n+u\ge16$, we also have $u+v+\sigma\ge16$ since $\sigma\ge n$. Use [the positive-increment proof for the image](../occupied-threes/Estimates.md#3-the-five-rows-at-the-connecting-map). The two indices start at $u+\sigma,v$ and end at $v+\sigma,u$. Each smaller bracket encountered along the path is strictly below the available length, starting with $E\ge n+u+\sigma+3$. The increases total $\sigma(v-u)$ by the change in the product of the indices, plus $3(v-u)$ from the three exchanges in a reflection and the second exchanges of the contiguous moves.

### Verification for short indices in Sections 1 and 2

We specify the endpoint checks common to both comparisons. Put $d=v-u$, $\gamma=\sigma+h-\epsilon$, $D=n(u+\sigma)+vW$ and let $A,B$ be the normalized products of (2) obtained by using $\mathcal G$. Write $F=A-q^{\epsilon d}B$. The degrees of $A,B$ are $D,D-(\sigma+h)d$. At length $E_0$ the required test is
$$
                    F_l\ge F_{D+E_0-l}\qquad(0\le2l<D+E_0).                  \tag{4}
$$
This is just weight subtraction. For an arbitrary larger length it suffices also to check $F_l\ge F_{l+1}$ from $\lfloor(D+E_0)/2\rfloor$ onwards. Equivalently in conjunction with (4), check the coefficients of
$$
                    (1-q)(A-q^{\gamma d}B)\quad(0\le 2l\le D-E_0)
$$
by reversal. These are [the two endpoint tests (10) and (11)](../three-rectangle/Proof.md#6-proof-of-the-thin-ranges).

For $n+u\le15$, $v\le349$, and also for the first comparison with $n+u\ge16$, $u+v+\sigma\le15$, $n\le49$, the [integer calculation](endpoints.cpp) checks (4) at the right side of (3) or at $E_0=W$ for the image. It checks the suffix whenever $E$ can exceed the tested value. The code uses $2\le r\le51$, which covers these ranges as $n\ge r-2$, and omits $t=1$ and $r=2$ in the image calculation as specified. The recurrences and signed arithmetic are [the direct endpoint calculation](../three-rectangle/Arithmetic.md#1-direct-coefficient-comparisons) with the new parameters. In the first range $W\le37$, $v+W\le386$, and $\binom{386}{37}2^{37}<2^{220}$ bounds the dimension of either product. In the second range $v+W\le68$, so $3^{68}$ suffices. The differences are therefore safe in 256 bits. The [counts](endpoints.txt) are $1,362,115$ and $36,624$.

For $n+u\le15$ and $v\ge350$, take $E_0=W$, except at $W=4$ where we take $E_0=v$. That case has $\sigma=0$, $m-g\ge1$ in Section 1. The [progression calculation](rays_test.py) applies the [unbounded endpoint test](../three-rectangle/Arithmetic.md#4-the-endpoint-calculation) and [its version for the image](../occupied-threes/Estimates.md#3-the-five-rows-at-the-connecting-map). In both cases its inputs are precisely $(n,u,\sigma,h)$, and the formula uses the respective $\epsilon$ above. The first and second tests use the same two growing numerator lists, with offsets $1,\ldots,W$ for $A$ and
$$
            \sigma+1,\ldots,\sigma+n,\qquad n+\sigma+h+1,\ldots,n+\sigma+h+u
$$
for $B$. The fixed factor of $A$ is $\mathcal G(n,u+\sigma)$. All hypotheses for the initial interval and the subsequent coefficient bounds are checked by the routines at the stated threshold. The indices $2\le r\le16$ suffice since $r-2\le n\le14$. Both tests pass over [2,549 distinct inputs](rays_test.txt), counting the image separately. This proves the comparisons of Sections 1 and 2.

## 3. Seven sites

Let $r=2$, $a\ge7$ and write
$$
 x=a-7,\quad y=b-7,\quad d=y-x,\quad m=x+y.
$$
In each of the two remaining rows of (4), $t=1$. The marked sum counts exactly those partitions with some part at least $g$. The subtracted character at seven sites in (12) removes all partitions in that rectangle, since it is the same exterior sum with just index zero and a minus sign. This leaves minus the rectangle of width $g-1$. Comparing the two orientations by exact height $k=x+1,\ldots,y$ and deleting one column gives the negative of
$$
        Q=\sum_{(g,\beta)=(3,-13),(4,-17)}
                    \ \sum_{k=x+1}^{y} [ab+\beta+1-gk] G(g-2,k).             \tag{5}
$$
This is [the marking with one required part](../occupied-threes/Proof.md#the-six-sites-at-r3), using the new offsets. All lengths in (5) are positive. We claim
$$
                             [2]D_5(7)\succeq Q .                            \tag{6}
$$
This uses exactly the available $V_2$ at seven sites.

The [direct test](seven.py) checks $m\le44$, including $x=0$ and both gap parities. Let $m\ge45$ and put $P=m+5$. In the [common-root expansion](../two-column-splitting/Proof.md#4-an-odd-width-gaussian-difference) the parts of (6) with exterior index $i\ge2$ on the left are genuine. At even gaps use exterior Lefschetz and at odd gaps of at least three use [Theorem 1 for positive twists](../odd-exterior/Proof.md#1-the-comparison). At gap one $x\ge22$ and indices $2\le i\le5$ are away from all possible losses in [the exterior classification](../exterior-drops/Proof.md#3-the-exterior-differences).

Use only the first part,
$$
        [2][5] T_1 G(6,P),\qquad T_1=G(x+1,y-1)-G(x-1,y+1).
$$
The factor $[2]T_1$ is genuine as in (18) of the main proof. Put $K=(x+1)(y-1)$. Then $[2][5]T_1$ contains $U_{K+5}$, and also $U_{K+3},U_{K+1}$ for $d\ge2$. Indeed for $d\ge2$ the first three weight coefficients of $T_1$ are at least $1,1,1$. At $x=0$ this is a single string. For $x\ge1$ the larger Gaussian starts with $1,1,2$ before subtraction at position $d$.

The highest order in the product is
$$
                   H=6P+K+5=ab-13-2(x+1).
$$
At $k=x+1+l$ the two terms in (5) start at $H-2l$ and $H-2l-4$. At $H-2j\ge0$ the first needs at most one copy for $j\ge l$. The second needs at most $1+\lfloor(j-l-2)/2\rfloor$ for $j\ge l+2$ by the two-row Gaussian bound. Thus the total cost is bounded by
$$
 \begin{cases}
   1+\lfloor j/2\rfloor&d=1,\\
   j+1+\lfloor j^2/4\rfloor&d\ge2.
 \end{cases}                                                                \tag{7}
$$
It is also at most $y(\lfloor y/2\rfloor+2)$ by unimodality. The least possible order in (5) is at least $ab-17-6y$, so only $j\le3y-x+1<3P$ matters.

Write $f(j)=[q^j]\mathcal G(6,P)$ and $p(j)=[q^j]\prod_{i=1}^6(1-q^i)^{-1}$, both zero at negative arguments. The top string supplies $f(j)-f(j-K-6)$ by weight subtraction. Since $K+6\ge P$, this equals $p(j)$ for $0\le j<P$. It covers (7) at $j\ge11$ in this range and at all $j<P$ when $d=1$. At $0\le j\le10$ for $d\ge2$ add $p(j-1)+p(j-2)$ from the next two strings, using $P\ge50$.

For $P\le j<3P$ choose $i=2,3,4,5$ with $iP/2\le j<(i+1)P/2$. By unimodality up to $3P$,
$$
 f(j)-f(j-K-6)
 \ \ge\ f(\lfloor iP/2\rfloor)-f(\lfloor(i-1)P/2\rfloor)
 \ \ge\ P(\lfloor P/2\rfloor+2).
$$
The last inequality and the bounds involving $p$ above are checked in [seven.py](seven.py). To justify the finite checks, $p(j)$ for $j\ge0$ is a quasipolynomial of degree at most five with period dividing 60 by partial fractions. Through $\lfloor5P/2\rfloor$ the expansion of $f$ uses at most two of the six numerator factors. At the indicated half multiples of $P$ all arguments of $p$ stay on the same side of zero for $P\ge50$, since the largest two-index shift is eleven. Thus step 120 suffices for the last test. The code verifies nonnegative initial differences up to order five at the start of every progression and checks the sixth difference vanishes. See [the output](seven.txt). This proves (6). $\square$
