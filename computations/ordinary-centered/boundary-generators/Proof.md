# Boundary generators and a shifted Schur formula

Research draft, 28 December 2026. Work over the complex numbers. The proof uses finite exact checks. Independent mathematical review is pending.

## 1. Ordinary comparison

Let $v\ge2$, $f\ge1$, $\nu=(3^v,1^f)$ and
$$
     m=v+f,\qquad p=3v+f,\qquad r=m+1,\qquad \beta=f-v .
$$
Take $1\le a<b$, $\lambda=(A,B,\nu)\vdash ab$ with $A\ge B\ge3$. Write $g=b-a$. Equality at $a=b$ is immediate.

**Theorem 1.** The inequality
$$
                       [s_\lambda]h_a[h_b]\le [s_\lambda]h_b[h_a]             \tag{1}
$$
holds if one condition from **each** of the following two lists holds.

*Occupied terms*

- $g$ is even.
- $2v\le 3f+7$.
- $f\ge5$ and $2v\le4f+12$.
- $a\le r+2$, or $f\ge5$ and $a\le r+3$.

*Correction*

- $g\equiv v\bmod2$.
- $a\le r+v$.
- $g\le v+1$ and $(a-r)(a-r+1)\le va+\beta+1$.
- For each integer $H$ from $\max(a-v,r)$ to $\min(a,b-v-1)$, set $W=a+b-v-H$, $E=ab+\beta+1-HW$. Either
$$
                 E\ge (H-r)\min(H,W-r)\qquad\text{or}\qquad H\le E\le W .     \tag{2}
$$

Thus, for example, if $f\ge5$ and $v\le2f+6$, the result applies at all gaps of the indicated parity, at every gap when $a\le 2v+f+1$, and also throughout the displayed short-gap range. At the adjacent gap and $a\ge r+v$ one may replace the third correction test by the weaker condition
$$
      X(X+1)\le v(r+v+1)+\beta+1,\qquad X=a-r-v\ge0 .                         \tag{3}
$$
This permits an additional interval in $a$ of order $\sqrt{v(r+v)}$ at that gap. The unrestricted conjecture remains open here.

There are two separate ingredients. We calculate explicitly the two highest degrees in the [occupied decomposition](../shared-row/Proof.md) at its boundary $f<2v-1$. The extra polynomial part in a transverse coefficient calculation matters. We also express the correction character as shifts of two-row Schur characters times Gaussian polynomials. That identity works for arbitrary parameters of the correction, including those arising for other transverse shapes.

Use binary characters with the conventions
$$
  [k]=\frac{z^k-z^{-k}}{z-z^{-1}},\qquad
  U_i=\operatorname{Sym}^i\mathbb C^2=[i+1],\qquad
  G(d,j)=\operatorname{Sym}^j U_d,\qquad {n\brack i}=G(i,n-i).
$$
A negative argument of $G$ gives zero, and the bracket allows signed indices. Write $V\succeq0$ for a genuine character, with all irreducible multiplicities nonnegative.

## 2. Retaining the generator at the cutoff

We use the notation $K_{n,c}$, $P_{s,c}$ of [Sections 1 and 2 of the occupied calculation](../shared-row/Proof.md#1-ordinary-comparison). Thus $K_{n,c}$ collects the multiplicities of $(A,B,\nu)$ in $h_n[h_c]$ on $U_{A-B}$. The occupied character $P_{s,c}$ keeps the image after projecting off pure binary sites at $n=s$. If $a<r+1$ the source vanishes by Pieri. For $a\ge r+1$, the exact formula for $K_{b,a}-K_{a,b}$ has occupied terms
$$
   \sum_{s=r+1}^{p} \big(G(a,b-s)P_{s,a}-G(b,a-s)P_{s,b}\big)               \tag{4}
$$
and the correction treated in Section 5. The formula at all $f\ge1$ follows from the [one-row calculation and its width-three table](../third-width-transfer/Proof.md#5-the-exact-formula). Only the exact character identity is used here. The generation hypothesis there is used for a sign argument and does not enter the identity.

Write $M=v+1$, $s=r+\rho$, $1\le\rho\le2v-1$, $J=s-M=f+\rho$, $K=\rho J-2v$. At $c\ge1$ we have
$$
 P_{s,c}=\sum_{j=2}^s F_{s,j}G(s,c-j)+{\bf1}_{\rho\le v}
       \sum_{h=0}^\rho (-1)^{\rho-h}{M\brack h}\,T_h\,G(s,c-s+h),            \tag{5}
$$
with $F_{s,j}\succeq0$ and
$$
     T_h=[h(J+1)-2v-\rho]\ \ (h<\rho),\qquad T_\rho=[\max(K,0)].
$$
Indeed [Sections 2.1–2.3 and (7)–(9) of the occupied calculation](../shared-row/Proof.md#21-the-two-cohomology-degrees) allow all $f\ge1$. In the Tor tail starting at $k=M-\rho$ the two line cohomology terms giving a signed bracket combine for every index above $k$. At $k$ only the positive part of $[K]$ occurs. This gives (5), including at $K<0$. The same calculation gives generation of the occupied module in degrees at most $s$ since its degree-zero Tor in (8) has that bound. Thus the even-gap assertion for (4) follows at once from [exterior transfer, (5)](../even-gap-transfer/Proof.md#3-one-map-at-all-twists).

We record the top of the free contribution. Put
$$
 \mathcal J_\rho=
 \begin{cases}
       \mathbf S_{(v-\rho,1^\rho)}U_3 & 1\le\rho\le v-1,\\
       0 & \rho\ge v.
 \end{cases}
$$

**Proposition 2.** At every $f\ge1$,
$$
 \begin{aligned}
   F_{s,s}&={\bf1}_{\rho=1}G(2,v-2),\\
   F_{s,s-1}&=U_f\mathcal J_\rho &&(\rho\ge2),\\
   F_{s,s-1}+[M][\max(K,0)]&=[f-1][2]G(3,v-1) &&(\rho=1).
 \end{aligned}                                                               \tag{6}
$$
In the last line the left side is exactly the coefficient of $G(s,c-s+1)$ in (5). It vanishes at a single trailing one. At $\rho\ge4$ the second line vanishes because $U_3$ has dimension four.

## 3. The polynomial term at infinity

Use the occupied Euler polynomials $Y_0,Y_1$ of [the negative-twist calculation, (5)](../hook-generators/Proof.md#2-evaluating-the-occupied-series-at-two-negative-twists) with transposed shape $(m,v,v)$. The variable $u$ counts sites. By [Section 2.4 of the occupied calculation](../shared-row/Proof.md#24-the-two-highest-degrees), before its size restriction on $f$,
$$
 \begin{aligned}
      [u^s]Y_0&=F_{s,s},\\
      [u^s]Y_1-U_s F_{s,s}
         &=F_{s,s-1}+{\bf1}_{\rho=1}[M][\max(-K,0)] .                        \tag{7}
 \end{aligned}
$$
In fact, after the cancellation with the Tor tail in (5), the remaining terms besides the free part have degrees at most $r$. Only the second strand at $k-1$ can reach $s-1$ when $\rho=1$.

To evaluate $Y_t$, take $t=0,1$. In the three variables $x_1,x_2,x_3$ use the Vandermonde $\prod_{i<j}(x_i-x_j)$ and exponents $m+2,v+1,v$. In the notation
$$
 \begin{gathered}
   A_0=\{u\},\qquad A_1=\{uz,uz^{-1}\},\qquad
   D_t(X)=(1+zX)(1+z^{-1}X)\prod_{\alpha\in A_t}(1-\alpha X),\\
   E_Y(V)=\sum_jY^j\bigwedge^j V,\qquad S_Y(V)=\sum_jY^j\operatorname{Sym}^j V,
 \end{gathered}
$$
the series multiplied by the Vandermonde is
$$
 \frac{S_{u x_1x_2x_3}(U_{t+2})\prod_{i<j}E_{u x_i x_j}(U_{t+1})}
      {D_t(x_1)D_t(x_2)D_t(x_3)} .
$$
Expand in $x_3$ through degree $v$ first. As in [Lemma 4 of the hook calculation](../hook-generators/Proof.md#3-eliminating-the-first-two-transverse-variables), the polynomial part in $x_1$ has degree at most $v+1<m+2$. Take the poles $1/\alpha$ for $\alpha\in A_t\cup\{-z,-z^{-1}\}$. After doing so, the single factor at $X=x_2$ becomes
$$
        R_\alpha(X)=\frac{(1-\alpha X)E_{u X/\alpha}(U_{t+1})}{D_t(X)}.
$$
The finite poles in $X$ give exactly the contribution already computed in that lemma. The fixed pair vanishes at positive degree in $x_3$. There is no moving pair at $t=0$. At $t=1$ the moving pair gives
$$
                 u^{m+v} U_f\sum_{j=0}^{v-1}u^{-j}\mathbf S_{(j+1,1^{v-j-1})}U_3 .
$$
These evaluations of the poles do not use the strict inequality on the second part of the transposed diagram.

Here the polynomial part in $X$ can reach degree $v+1$. For this to happen the factor $X-x_3$ must supply $X$, and every occurrence of $x_3$ must be accompanied by $X$. The factor $R_\alpha$ is bounded at infinity. With $L_\alpha=R_\alpha(\infty)$, the additional contribution is therefore the sum over $\alpha$ of
$$
 \frac{\alpha^m L_\alpha}
      {\prod_{\gamma\in A_t\cup\{-z,-z^{-1}\},\,\gamma\ne\alpha}(1-\gamma/\alpha)}
          [Y^v] E_{uY}(U_{t+1})S_{uY/\alpha}(U_{t+2}).                       \tag{8}
$$

Take the Laurent expansions in $u$ at infinity. For fixed poles the last coefficient has degree $v$, $L_\alpha$ has degree one and the denominator has degree at least one. These terms cannot reach $s\ge m+2$.

- At $t=0$, $\alpha=u$ has $L_\alpha=1$. Only the top exterior degree two can contribute, giving $u^{m+2}G(2,v-2)$ at the required site counts.
- At $t=1$, $\alpha=uz^a$ for $a=\pm1$ has $L_\alpha=-z^{-2a}/u$. The only possibility is exterior degree three, giving at $s=m+2$
$$
     -G(3,v-3)\sum_{a=\pm1}\frac{z^{a(m-2-(v-3))}}{1-z^{-2a}}
                   =-[f+2]G(3,v-3).
$$
This is zero at $v=2$.

Thus the first line of (6) follows. For $Y_1$ the coefficient is $U_f\mathcal J_\rho-{\bf1}_{\rho=1}[f+2]G(3,v-3)$. Using (7) proves the second line of (6). At $\rho=1$ use
$$
 \begin{split}
 [f+1]\mathcal J_1-[f+2]G(3,v-3)-[v+f+3]G(2,v-2)\\
                =[f-1][2]G(3,v-1)+[v+1][2v-1-f].                          \tag{9}
 \end{split}
$$
For direct algebra, $\mathcal J_1=[4]G(3,v-1)-G(3,v)$ by Pieri. Multiply (9) by $[2][3]$. Its two sides become
$$
 \begin{aligned}
 &[f+1][3][v-1][v+1][v+2]-[f+2][v-2][v-1][v]
          -[v+f+3][3][v-1][v],\\
 &[f-1][2][v][v+1][v+2]+[v+1][2v-1-f][2][3].
 \end{aligned}
$$
They agree on expanding the brackets and using $[1]=1$. The [coefficient check](coefficients.py) also verifies the Laurent identity in three independent variables. Since $K=f+1-2v$ here, (7) now gives the third line. This proves Proposition 2.

## 4. Signs of the occupied terms

Take $s\le a$, since at greater $s$ there is only a genuine target. Write $x=a-s$, $y=b-s$ and $D=x+y$ in this section. The factor for twist $h=s-j$ is
$$
 D_h=G(a,y)G(s,x+h)-G(b,x)G(s,y+h).
$$
It is zero at $h=0$. For $2\le h\le s-2$ it is genuine by [positive twists](../odd-exterior/Proof.md#1-the-comparison) and [adjacent twists](../adjacent-twists/Proof.md#1-the-result). At $h=1$ and $s\ge6$ it is genuine for gaps at least two by the [first twist calculation](../occupied-splitting/Proof.md#5-the-first-positive-twist). At gap one it is a genuine remainder plus a genuine multiple of $U_2-U_0$, by the adjacent result. Thus at $s\ge6$ a genuine multiplier $V$ suffices if the multiplicity of $U_2$ in $V$ is at least that of $U_0$. This is equivalent to $(U_2-U_0)V\succeq0$ by Clebsch–Gordan. In particular any genuine multiple of $U_j$, $j\ge1$, works.

The free terms with $h\ge2$ are now settled. The coefficient at $h=1$ in the free part when $\rho\ge2$ has the required property by (6). The whole coefficient there at $\rho=1$ also works by (6), including $s=5$ where $v=2,f=1$ makes it zero. This settles $\rho=1$ and $\rho>v$.

If $K\ge\rho-1$ and $3\le\rho\le v$, use [the alternating sum identity and (11) of the occupied calculation](../shared-row/Proof.md#3-cancelling-the-alternating-sum). All the resulting bracket lengths $K-\rho+i+j(M+D+1)$ are nonnegative. We detail the small adjustment to the other factors at this smaller $f$. They require
$$
 {M\brack i}\,G(n,P)\big(G(x+i,y-i)-G(y+i,x-i)\big)\succeq0,
 \qquad n=s-i-j,\qquad P=D+\rho ,                                            \tag{10}
$$
where $1\le i\le\min(y,\rho)$ and $0\le j\le\rho-i$. Now $n\ge v+2\ge5$.

For $i>x$ there is no subtraction. For $i\le x$ the even width, odd width at least 259, and smaller odd width with gap at least three use exactly the exterior arguments of [Section 4 there](../shared-row/Proof.md#4-a-positive-expansion-for-the-comparison). Indeed the long estimate needs only $n\ge5$. The small gap-at-least-three estimate uses $M\ge2$ at $i=1$ and the invariant shift with $n\ge4$.

For $y=x+1$, $1\le i\le x\le128$, at $x=1$ use $U_v(U_2-U_0)\succeq0$. For $x\ge2$, apply [Section 5 of that calculation](../shared-row/Proof.md#5-the-adjacent-products) with these changes.

- In the endpoint test $0<v<nP$ follows already from $v\le n-2$.
- For $n+P\ge280$, $n\le8$ would imply $\rho\le v\le6$ and $n+P\le8+257+6<280$. Thus the small index in the integral, if at most eight, is still $P$.
- For the 40 exceptional Gaussian pairs in the [finite list](../adjacent-twists/spectrum.txt) take both orientations with $n\ge5$, $3\le v\le n-2$, $3\le\rho\le v$, $P=2x+1+\rho$ and $1\le i\le\min(x,\rho)$. The [exact calculation](exceptions.py) checks [660 products](exceptions.txt). All 84 losses before the exterior multiplier have $i=1$ and disappear on multiplication by $U_v$.

This proves (10).

At $\rho=2$, if $f\le2v-1$, the relation contribution at $h=1$ has coefficient $[M][2v-1-f]$, and the coefficient at $h=2$ is genuine by construction. If $f>2v-1$ use the [original occupied theorem](../shared-row/Proof.md#1-ordinary-comparison). This covers $\rho=2$ without a size restriction.

It remains to extend $\rho=3\le v$ when $K<2$ and $f\ge5$. Then $v\ge(3f+8)/2$ and $v-4\ge f$. The $h=3$ term in (5) has nonnegative coefficient. At $h=2$ the coefficient in the second sum has sign given by $-[K-(f+4)]$, hence is genuine as well. At $h=1$ combine the two contributions. Removing a column of height four in $\mathcal J_3$ gives the multiplier
$$
                         U_fG(3,v-4)-[v+1][2v-1-f].                           \tag{11}
$$
It suffices to verify it is genuine and has at least as many copies of $U_2$ as of $U_0$.

Put $q=v-4$. In $G(3,q)$ there is a copy at each weight
$$
                      3q-4j,\qquad 0\le j\le\lfloor q/2\rfloor .
$$
Indeed in the polynomial algebra on $U_3$, multiply powers of the highest vector and a highest vector of weight two in $\operatorname{Sym}^2 U_3=U_6+U_2$. The products are nonzero. Tensoring these strings with $U_f$ covers in steps of two the entire interval from $3q-4\lfloor q/2\rfloor-f$ through $3q+f$. The strings overlap since $f\ge5$ and all listed weights are at least $f$. The subtracted product in (11) is multiplicity free, with weights from $v-f-2$ through $3v-f-2$ of that same parity. The lower endpoint is at least $3q-4\lfloor q/2\rfloor-f$ and the upper is at most $3q+f$ by $2f\ge10$. The subtraction thus preserves genuineness. It also leaves the multiplicities at zero and two unchanged since $v-f-2\ge(f+4)/2>2$. This proves the required assertion for (11).

Finally $\rho(f+\rho)-(\rho-1)$ is increasing for $\rho\ge1$. At three it is $3f+7$, and at four it is $4f+13$, with $2v$ even. These are exactly the cutoffs used in the occupied list of Theorem 1. If $a$ is small, only $\rho\le a-r$ need be considered. This finishes the proof for (4).

## 5. A shifted Schur formula for the correction

Use fresh variables in this section. For $W>H\ge r\ge1$ put $x=H-r$, $y=W-r$, $d=y-x$, $N=x+y+r$. The correction character of [the exact formula, (6)](../third-width-transfer/Proof.md#2-the-criterion) is
$$
 C(H,W,r)=G(W,x)G(r,y-1)-G(H,y)G(r,x-1)
          =\frac{[d]}{[H]}{N\brack x}{W-1\brack y}.                         \tag{12}
$$

**Proposition 3.** For either choice of the common sign,
$$
 C(H,W,r)=\sum_{k=0}^x z^{\pm(xy-kN)}G(r-1,k)\,
                         \mathbf S_{(y-k-1,x-k)}U_{r+k}.                      \tag{13}
$$
In particular $[E]C(H,W,r)$ is genuine whenever $E\ge x\min(y,H)$.

**Proof.** Split the $N$ weights of $U_{N-1}$ into the first $H$ and the last $y$. Their centers are $y$ and $-H$. In the exterior power of degree $x$, choose $i=x-k$ from the first and $k$ from the second. This gives
$$
        {N\brack x}=\sum_{k=0}^x z^{xy-kN}{H\brack i}{y\brack k}.
$$
Here $i=x-k$ inside the sum. Reflection gives the opposite signs. Use $\displaystyle {y\brack k}{W-1\brack y}=G(r-1,k){W-1\brack i+d}$. The remaining factor is
$$
 \frac{[d]}{[H]}{H\brack i}{W-1\brack i+d}
  =\frac{[d][H-1]![W-1]!}{[i]![H-i]![i+d]![H-1-i]!}
  =\mathbf S_{(i+d-1,i)}U_{H-i}.
$$
For the last equality, expand the two-row Jacobi–Trudi determinant as
$G(H-i,i+d-1)G(H-i,i)-G(H-i,i+d)G(H-i,i-1)$ and cancel factorials. This proves (13).

The shifts $xy-kN$ range from $-xH$ to $xy$. Multiply either expression by $z^E$, subtract the reflected Laurent polynomial, and divide by $z-z^{-1}$. Thus the shifts become brackets $[E\pm(xy-kN)]$. One choice makes every length nonnegative exactly when $E\ge\min(xH,xy)$. This proves the assertion. $\square$

**Completion of Theorem 1.** In the [exact difference, Section 5.2](../third-width-transfer/Proof.md#52-keeping-both-ends-of-each-string) the correction to (4) is
$$
                   \sum_{H=\max(a-v,r)}^{\min(a,b-v-1)}
                           [E] C(H,W,r),\quad W=a+b-v-H .
$$
In this range $W>H$ and $E\ge va+\beta+1>0$. For the parity test use even inner gaps by [exterior transfer](../even-gap-transfer/Proof.md#3-one-map-at-all-twists). For $a\le r+v$ the source correction is zero and the target correction is genuine by [the positive expansion (13)](../shared-row/Proof.md#6-the-remaining-correction), which needs only positive bracket lengths here. Condition (2) follows from Proposition 3 and the [interval identity (17)](../third-width-transfer/Proof.md#6-positivity-and-the-families-in-section-1).

For the short-gap criterion, $(H-r)(W-r)$ increases with $H$ and $E$ decreases, at constant $H+W$ with $H<W$. At $g\le v+1$ the largest $H$ is $b-v-1$ if the range is nonempty, giving $W=a+1$. Thus $(H-r)(W-r)\le(a-r)(a-r+1)$, proving sufficiency. If $g=1$, the only possible $H$ is $a-v$ and $E=va+\beta+1+v$. The test $(H-r)(W-r)\le E$ becomes precisely (3). This completes the proof.

The shifts in (13) can be quadratic. The proof does not imply positivity of the unshifted character at all odd gaps. It also leaves the early occupied relations with $K<\rho-1$ open in general, in particular when there are many threes and very few ones.
