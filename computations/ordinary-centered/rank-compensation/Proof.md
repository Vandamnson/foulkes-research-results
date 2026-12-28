# Controlling the scalar comparison by two moments

Research draft, 28 December 2026. Work over the complex numbers. Independent review is pending.

## 1. The remaining scalar

Use the notation and the occupied decomposition of [the splitting theorem](../four-splitting/Proof.md#1-binary-multiplicities). Thus
$$
 \nu=(4^u,3^v,2^w,1^f),\quad u\ge2,\qquad m=u+v+w+f,\quad L=m+2,\quad p=|\nu|.
$$
Write $U_j=\operatorname{Sym}^j\mathbb C^2$, $[j]=U_{j-1}$ with $[0]=0$, $G(s,d)=\operatorname{Sym}^d U_s$, and write $c_j$ for multiplicity of $U_j$ upon restriction to $\mathrm{SL}_2$. We use zero for negative symmetric powers.

**Theorem.** For $1\le a\le b$ and $\lambda=(A,B,\nu)$ a partition of $ab$,
$$
                [s_\lambda]h_b[h_a]\ \ge\ [s_\lambda]h_a[h_b].
$$

By [the binary kernel comparison](../binary-kernel/Proof.md#5-ordinary-multiplicities) and [the free case](../four-splitting/Proof.md#8-ordinary-multiplicities), it remains to consider $b=a+1$, $A=B$, hence $p$ even. At site count $s$ between $L$ and $p$ write
$$
 W_t=M_{s,s-t}+\delta_s(\mathbf1_{t=s-3}U_s-\mathbf1_{t=s-2}U_0),\qquad
 \delta_s=\mathbf1_{\{v=f=0,\ s=2u+w+3\}},\quad -1\le t\le s-2 .
$$
These are virtual generators. The terms $M_{s,s-t}$ themselves are genuine. The occupied character at inner degree $c$ is
$$
              P_{s,c}=\sum_t G(s,c-s+t) W_t\qquad(c\ge3).                 \tag{1}
$$
The parenthesis weighted by $\delta_s$ is treated as a single genuine module in the binary kernel comparison. We will retain it temporarily for moment calculations.

## 2. A character identity

For any fixed $s$ as above put
$$
 R=\sum_t\dim W_t,\quad T=\sum_t t\dim W_t,\quad V=\sum_t t^2\dim W_t,\qquad
 M=\sum_{j,t}j(j+2)(j+1)c_j(W_t).
$$
Thus $M$ is three times the sum of the squares of the binary weights with signed multiplicity. In particular $M\ge0$ and $V\ge0$, since the extra terms at $\delta_s=1$ contribute $(s+1)s(s+2)$ and $(s+1)(s-3)^2-(s-2)^2$ respectively, with $s\ge7$.

Take a transverse alphabet $X$ and put
$$
 H=\sum_{r\ge0}h_r,\quad A_+=H-1,\quad C=\sum_{r\ge1}(r-1)h_r,\quad
 B_+=\sum_{r\ge1}(r-1)^2 h_r,\quad D=\sum_{r\ge1} r p_r .
$$
Here $p_r$ is a power sum. In the computations of this section abbreviate $A_+,B_+$ by $A,B$. Write $Y_i=Y(X^i)$ for the Adams operation on such a series, and $\langle Y\rangle=[s_\nu]H^{-2}Y$. All series can be truncated in transverse degree $p$.

**Lemma 1.** We have
$$
 R=\langle A^s\rangle,\qquad
 T=\frac{s-1}2(R+\langle A_2 A^{s-2}\rangle)-\langle CA^{s-1}\rangle,           \tag{2}
$$
and
$$
\begin{aligned}
 M+3sV={}&3s\left((s-1)T+\langle B A^{s-1}-(s-1)C_2 A^{s-2}\rangle\right)\\
 &+\frac{2s(s-1)(s-2)}3\left(\langle A_3 A^{s-3}\rangle-R\right)
 -6\langle D A^s\rangle .                                                    \tag{3}
\end{aligned}
$$

*Proof.* Take $c$ sufficiently large. By occupied shear acyclicity, [Section 2 of the splitting theorem](../four-splitting/Proof.md#2-geometry-and-the-section-range), the alternating character is
$$
 P_{s,c}(z)=[s_\nu]\prod_{x\in X}(1-xz)(1-xz^{-1})
                   h_s\left[\sum_{r\ge1} U_{c-r}(z) h_r(X)\right].
$$
We denote characters on $\operatorname{diag}(z,z^{-1})$ by the same symbols as modules. At $z=1$ the product gives $H^{-2}$. Write
$$
     s!\dim P_{s,c}=R c^s+F c^{s-1}+I c^{s-2}+\cdots .
$$
By (1) the dimension polynomial comes from $\prod_{i=0}^{s-1}(c+t-i)$. Alternatively, in the cycle expansion of $s!h_s$ each $i$-cycle contributes $c A_i-C_i$ at $z=1$. The identity gives $R=\langle A^s\rangle$, and including transpositions gives
$$
 F=sT-\binom s2 R=-s\langle C A^{s-1}\rangle+\binom s2\langle A_2 A^{s-2}\rangle,
$$
proving (2). Adding triples and disjoint pairs gives
$$
\begin{aligned}
 I/\binom s2
 &=V-(s-1)T+(3s^2-7s+2)R/12\\
 &=\left\langle (C^2-C_2)A^{s-2}-(s-2)A_2 C A^{s-3}
    +\frac{2(s-2)}3 A_3 A^{s-3}+\frac{(s-2)(s-3)}4 A_2^2 A^{s-4}\right\rangle .
\end{aligned}
$$

Let $\partial=z\,d/dz$. Take $Q$ to be the coefficient of $c^s$ in
$$
     s!\left(3\partial^2 P_{s,c}(1)-s(c^2+(1-s)c)\dim P_{s,c}\right),
$$
where derivatives precede evaluation. The Gaussian character has
$$
     3\partial^2 G(s,d)(1)=s d(d+s+1)\dim G(s,d).
$$
Indeed at $z=e^y$ the character is $\prod_{i=1}^s \sinh((d+i)y)/\sinh(iy)$, so this follows by expansion to second order. All first derivatives of binary characters vanish at one. Formula (1) gives
$$
          Q=(2s^2+s)V-(s^3-s)T-s^2 R+M .
$$
For the cycle calculation the product preceding $h_s$ contributes $-6\langle D A^s\rangle$ by logarithmic differentiation. An $i$-cycle with transverse degree $ir$ contributes the normalized second derivative $i^2((c-r+1)^2-1)$, including the factor three. Thus
$$
\begin{aligned}
 Q={}&s(s-1)F-6\langle D A^s\rangle\\
 &+\left\langle s(3B-A)A^{s-1}+2s(s-1)C^2 A^{s-2}\right.\\
 &\hspace{12mm}-\binom s2(10 C_2 A^{s-2}+4(s-2) A_2 C A^{s-3})\\
 &\hspace{12mm}\left.+12\binom s3 A_3 A^{s-3}+12\binom s4 A_2^2 A^{s-4}\right\rangle .
\end{aligned}
$$
For example the transposition contributes $2c^2$ beyond the subtracted quadratic term. Its own linear contribution at degree $2r$ is $-8(r-1)c$. Together these give the coefficient $-10$ of $C_2$. Subtract $2s(s-1)I/\binom s2$ from both expressions for $Q$ and use $F=sT-\binom s2R$. This gives (3). $\square$

## 3. Bounding the second moment

**Lemma 2.** Suppose $s\ge11$ and either $u+v\ge4$ or $k=s-L\ge3$. Then
$$
                  M\le3s\big((s-1)T+(2s+7)R\big).                           \tag{4}
$$

*Proof.* Write $d_\tau(n)=s_\tau(1^n)$ as a polynomial in $n$. The Cauchy identity gives
$$
 R_q^\tau=[s_\tau]H^{-2}A_+^q
           =\left.\Delta^q d_\tau(n-2)\right|_{n=0},\qquad
                      \Delta Y(n)=Y(n+1)-Y(n).
$$
This number is nonnegative whenever $\tau$ has width at least three. In fact, with $l=\ell(\tau)$, the first column and the next two cells of the top row give the falling factorial $n^{\underline{l+2}}$ in the hook-content numerator. All remaining factors have the form $n-l-2+c$, $c>0$. Multiplying $n^{\underline i}$, $i\ge l+2$, by one of them gives $n^{\underline{i+1}}+(i-l-2+c)n^{\underline i}$. The finite difference at zero picks $q!$ times the coefficient of $n^{\underline q}$.

We also have $R_q^\tau\ge0$ at every width if $q\ge l+2$. Width at most one follows by degree. For width two let $h$ be the second column length. At $q=l+2$ the only possible nonzero evaluations are at $n=0,l+2$, since $d_\tau(-1)=0$. Thus
$$
        R_{l+2}^\tau=\binom lh+(-1)^{l+2+|\tau|}(l-h+1)\ge0
$$
by the hook-content formula. For larger $q$ induct on $h$ starting at zero. Adding cell $(h,2)$ multiplies the polynomial by a positive constant times $n-h$. The two contributing differences have indices $q,q-1\ge l+2$ with nonnegative multipliers $q-h,q$.

For $i\le3$ these observations allow Schur-positive estimates inside $\langle Y A_+^{s-i}\rangle$ when $Y$ is supported on shapes with at most $i$ rows. Indeed a remaining shape $\tau$ satisfies $\ell(\tau)\le m$, so $k\ge3$ suffices. Alternatively, when $u+v\ge4$, removing $i$ horizontal strips cannot empty the third column. The stated support gives this strip test by Pieri, since a Schur function of length at most $i$ occurs in a product of $i$ complete functions. Terms of width above four can be ignored.

It follows that
$$
 \langle B_+ A_+^{s-1}\rangle\le9R,\qquad
 \langle C_2 A_+^{s-2}\rangle\ge-2R,\qquad
 \langle (A_+)_3 A_+^{s-3}\rangle\le R.
$$
For the last two, the Adams operation is the character trace of the indicated cycle permuting equal tensor factors. Each multiplicity trace has absolute value at most the corresponding multiplicity. In $C_2$, the weight $r-1$ is at most two except at $r=4$, where the only possible shape from $h_4^2$ is $(4,4)$ and its swap sign is positive. This follows also from the determinant to the fourth power in two letters. Unequal factor sizes in $A_+^i$ have nonnegative multiplicities.

Finally $\langle D A_+^s\rangle\ge0$. Let $\kappa=\sum_{(i,j)\in\nu}(j-i)$. We claim
$$
        [s_\nu]D H^n=d_\nu(n)\frac{p n^2+2\kappa n-p^2}{n(n^2-1)}.             \tag{5}
$$
For positive $n\ge m$ the left side is half the trace of $(E_{11}-E_{22})^2$ in the Schur module of shape $\nu$ in $n$ letters, by the Cauchy identity with two auxiliary letters $z,z^{-1}$ and the others one. Denote this half trace by $b$. Each $\operatorname{tr}(E_{ij}E_{ji})$ for $i\ne j$ equals $b$ by the commutator identity and cyclicity of trace. For example pair $[E_{12},E_{21}]$ with $E_{11}$. The sum of the diagonal squares has trace $p^2 d_\nu(n)/n+(n-1)b$, by expanding the square of the sum. The central operator $\sum E_{ij}E_{ji}$ has eigenvalue $np+2\kappa$ by applying it to a highest vector. Comparing traces proves (5) as a polynomial identity.

Since $s\le p\le4m$, we have $m\ge3$. The cells $(2,2),(3,2),(2,3)$ cancel the denominator in (5), leaving the earlier falling factorial intact upon replacing $n$ by $n-2$. The numerator is nonnegative at $m$ by the trace interpretation and has positive derivative there, since $2\kappa\ge-p(m-1)$ by summing over columns. It has nonnegative coefficients in $n-m$. Thus the same falling factorial argument proves the asserted sign. In (3) discard $3sV\ge0$ from the left and use the estimates above. This yields (4). $\square$

The [numerical check](moments.py) of (2), (3) and the polynomial form of (5) recovers the virtual generators by two Koszul inversions of ordinary Weyl multiplicities. It uses the signed term at degree two from (1). See [the output](moments.txt).

## 4. The binary estimate

Put $n=s-1$ and $\Gamma=\lfloor n/6\rfloor+1$. At $x=a-s=1$ the adjacent difference is
$$
\begin{aligned}
 D_t(s)&=G(s+1,2)G(s,t+1)-G(s+2,1)G(s,t+2)\\
       &=[t]G(n,t+3)(U_2-U_0)+G(n-1,t+3)G(2,t-2)\qquad(t\ge1)
\end{aligned}
$$
by [the common-root formula](../adjacent-twists/Proof.md#2-successive-exterior-powers). Here $[t]\,(U_2-U_0)=[t+2]+[t-2]$ if $t\ge2$. The possible loss at $t=1$ is bounded by
$$
 c_0(G(n,4))=\#\{(i,j)\in\mathbb Z_{\ge0}^2:2i+3j=n\}\le\Gamma .               \tag{6}
$$
For completeness the Gaussian formula gives the left side as $f(2n)-\sum_{j=1}^4 f(n-j)$, where $f$ counts partitions with parts two through four. Both sides are quasipolynomials of period dividing twelve and degree at most two from $n=4$ on, by partial fractions. The three values per residue class checked in [binary.py](binary.py) prove equality. The count restricts $j$ to one parity. It is positive from $n=2$ on, also directly for two and three.

**Lemma 3.** For $s\ge11$, $1\le t\le s-2$, $j\ge0$, $j\equiv s(t+1)\pmod 2$,
$$
             c_j(D_t(s))\ge
              \Gamma(j+1)\left(t-2-\frac{j(j+2)}{12s^2}\right).              \tag{7}
$$

For $t=1$ use (6) and Clebsch–Gordan. For $t=2$ the right side is nonpositive. For $t\ge3$ we prove (7) for the summand $[t+2]G(n,t+3)$ alone. It suffices to consider $j\le s\sqrt{12(t-2)}$. At $11\le s\le200$ this is the [direct finite test](binary.txt). At each $n$ compute the Gaussian weights by multiplying successively by $(1-q^{n+i})/(1-q^i)$ for $i=1,\ldots,s+1$. If $g_r$ is the coefficient at $q^r$ for $i=t+3$, extended by zero, the multiplicity in question is
$$
       g_r-g_{r-t-2},\qquad r=(n(t+3)+t+1-j)/2.
$$
This is weight subtraction after multiplication by the string $[t+2]$.

### 4.1. Four fixed degrees

We first verify for $n\ge200$, $l\in\{6,7,8,9\}$ and $0\le e\le(l-2)n+20$ of parity $ln$ that
$$
 c_e(G(n,l))\ge (e+1)n^3/K_l,\qquad
                K_6=K_7=100000,\quad K_8=K_9=5000.                           \tag{8}
$$
The same [finite test](binary.py) checks this through $n=600$. We detail the remaining polynomial certificate in [envelope.py](envelope.py).

Set $z=(ln-e)/2$ and $f_l(b)=[q^b]\prod_{i=2}^l(1-q^i)^{-1}$, zero for $b<0$. The multiplicity in (8) equals
$$
      \sum_{S\subseteq\{1,\ldots,l\}}(-1)^{|S|}
                         f_l(z-n|S|-\textstyle\sum S).                       \tag{9}
$$
For nonnegative indices, the pole at one gives a polynomial $P$ of degree $d=l-2$. The function remaining after subtracting $P$ is polynomial of degree at most $r=\lfloor l/2\rfloor-1$ on each progression of step $M_l=\operatorname{lcm}(1,\ldots,l)$, since every other pole has order at most $r+1$. The quasipolynomial extends with value zero at the negative indices strictly greater than $1-l(l+1)/2$, by solving the denominator recurrence backwards. The script computes $P$ by inverting $\prod_{i=1}^l(1+\cdots+q^{i-1})$ at $q=1$ through order $d$. It interpolates the remainder on each progression using $r+1$ values and checks one more. Taking the maximum absolute value of each monomial coefficient gives a polynomial $B$ with nonnegative coefficients bounding the absolute remainder at $b$ by $B(|b|)$.

Here $n-10\le z\le ln/2$. At $z=n-y$, $1\le y\le10$, use only the empty subset. Otherwise take the sectors $an\le z\le(a+1)n$ for $1\le a\le\lfloor(l-1)/2\rfloor$, truncating at the center. Put
$$
 z=an+x,\qquad n=x+y\text{ if }2a+1<l,\qquad
 n=2x+y\text{ if }2a+1=l,\qquad x,y\ge0.
$$
Keep the subsets of size $i\le a$ in (9), since larger sizes contribute zero. Their arguments are at least $-\sum S>1-l(l+1)/2$. Thus for each retained subset we can use the polynomial lower bound
$$
        (-1)^i P(z-ni-\textstyle\sum S)-B(z-ni+\textstyle\sum S).
$$
Multiply the sum of these bounds by $K_l$ and subtract $(e+1)n^3$. The result has total degree at most $d$. In the first band, with fixed $y$ and $n=200+x$, the script verifies nonnegative forward differences of orders zero through $d$ at $x=0$. In the sectors it verifies all mixed forward differences of total order through $d$ at $(200,0)$ and $(0,200)$. By the binomial expansion the polynomial is nonnegative on each corresponding integer orthant. These cover $n>600$. This proves (8). See [the difference counts](envelope.txt).

### 4.2. Passing to all degrees

Let $n\ge200$. By Clebsch–Gordan we need the sum of $c_e(G(n,t+3))$ for
$$
                  |j-t-1|\le e\le j+t+1,\qquad e\equiv j+t+1\bmod 2 .
$$
All these inputs satisfy
$$
             e\le(n+1)\sqrt{12(t-2)}+t+1\le (t+1)n+20.                       \tag{10}
$$
Indeed $\sqrt{12(t-2)}\le t+1$ by $(t-5)^2\ge0$. This suffices through nine. From ten on the square root is at most $9(t+1)/10$ by squaring. At $t=3,4$ apply (8) with $l=t+3$, using $n^3/100000\ge\Gamma$ and $\sum_e(e+1)=(j+1)(t+2)$.

At $t\ge5$ take $l=8$ or $9$ so $h=t+3-l$ is even and nonnegative. For each $e\ge2$ in the interval we claim
$$
                  c_e(G(n,t+3))\ge(e+1)n^{5/2}/15000 .                       \tag{11}
$$
If a highest vector of weight $r\le e$ occurs in $G(n,h)$, multiplication by that vector injects the highest vectors of weight $e-r$ in $G(n,l)$ into those of weight $e$ in $G(n,t+3)$, by the domain property of the symmetric algebra.

For $e\le3n$ take $r=0$ or $2$. Indeed $G(n,4)$ has an invariant by (6) and $G(n,2)$ contains the weights $2n,2n-4,\ldots,2n-4\lfloor n/2\rfloor$ as highest weights by Clebsch–Gordan with the swap signs. Products give the assertion for every even $h$. Now $e-r+1\ge(e+1)/3$, giving (11) by (8).

If $e>3n$, products of quadratic vectors provide all highest weights from $nh$ down to zero for even $n$ or $h$ for odd $n$, in steps of four. Choose the least such $r\ge e-3n$, taking the maximum if there is no such $r$. As $h\le n$, we have $e-r\ge2n$. Also $e-r\le\max(3n,e-nh)\le(l-2)n+20$ by (10). Hence (8) gives at least $2n^4/5000$. This implies (11) since $e+1\le5n^{3/2}$ by the first inequality in (10) and $t\le n-1$.

Finally $n^{5/2}/15000\ge\Gamma$ from $n=200$ on. Dropping inputs zero and one loses at most three from the sum of the dimensions $(j+1)(t+2)$. The rest has sum at least $(j+1)(t-2)$. This proves (7). $\square$

## 5. The comparison at one site count

Keep the pairing of the last generator $M_{r,r+1}$ with the entire $M_{r+1,r}$ at the next site count, as in [equation (14) of the splitting theorem](../four-splitting/Proof.md#8-ordinary-multiplicities). These contributions are genuine. All correction terms weighted by $\delta_s$ are genuine in the comparison by [the binary kernel theorem](../binary-kernel/Proof.md#5-ordinary-multiplicities). At $s=a-1$, $s\ge11$, it therefore suffices to handle
$$
             \sum_{t=1}^{s-2} M_{s,s-t} D_t(s)
$$
when the term at $t=1$ is still available. If it was used in the pairing, all the remaining terms are already genuine.

Every summand of $M_{s,s-t}$ has parity $s(s-t)-p\equiv s(t+1)\bmod 2$ by its binary degree, since $p$ is even. Apply (7) and use $c_0(U_i U_j)=\mathbf1_{i=j}$. The scalar multiplicity is at least
$$
                  \Gamma\left(T-2R-\frac{M}{12s^2}-s^2\delta_s\right).       \tag{12}
$$
Indeed the terms at $t=0,-1$ can only decrease the bound when included. The virtual correction contributes $s$ to $R$, $s^2-3s-1$ to $T$ and a nonnegative amount to $M$. Thus $s^2$ more than covers its removal.

In the range of Lemma 2, if $2T\ge7R$, the expression in parentheses is at least
$$
 \left(\frac34+\frac1{4s}\right)T-\left(\frac52+\frac7{4s}\right)R-s^2\delta_s
                \ \ge\ \frac{s-7}{8s}R-s^2\delta_s.                          \tag{13}
$$

We verify the last sign of (13). If $\delta_s=0$ it follows from $R\ge0$. In general
$$
                R\ge \binom{p-L}{s-L}d_\nu(m).                               \tag{14}
$$
Indeed start with $n^{\underline L}$ in the proof of Lemma 2. Each further factor is $n-L+c$ with $1\le c\le L+1$. Choose any $s-L$ of them at which to raise the falling index. Each of the other factors contributes at least its value $c$ at $L$. The ratio $s!/L!$ absorbs the omitted values $c$ of the chosen factors. Summing proves (14), using $R_L^\nu=d_\nu(m)$.

For $\delta_s=1$ we have $s=2u+w+3$, $s-L=u+1\ge3$ and $p-s=s-6$. Thus $R\ge\binom{s-3}3$, which suffices for $(s-7)R\ge8s^3$ at $s\ge129$ by direct expansion around 129. Through 128 the [rank calculation](rank.py) checks (14) against the required bound and uses the exact rank at $(u,w)=(4,0),(5,0)$, the only two cases needing it. See [the output](rank.txt).

## 6. A finite test of the first moment

We detail how to cover the infinite parameter space with a polynomial calculation of total degree at most five. Keep $k=s-L$ and put
$$
              \mu=\nu'=(m,m-f,u+v,u),\qquad l_i=\mu_i+4-i.
$$
For $j=1,\ldots,4$ set $b_{s,j}=\sum_\tau R_{s-1}^\tau$ over horizontal $j$-strip removals from $\nu$. Each $\tau$ still has width four. Formula (2) gives
$$
 \begin{aligned}
 R&=\sum_{j=1}^4 b_{s,j},\\
 T&=(s-1)(b_{s,2}+b_{s,4}+b_{s-1,2}+b_{s-1,4})-
                       \sum_{j=2}^4(j-1)b_{s,j}.                              \tag{15}
 \end{aligned}
$$
Indeed $1+(A_+)_2=H(X)H(-X)$ and $A_+^2+(A_+)_2=H(X)(A_+(X)+A_+(-X))$.

Write $\mathcal D(l)=\prod_{i<j}(l_i-l_j)$. The hook formula for a partition with these column lengths gives the factor $\mathcal D(l)/\prod_i l_i!$ multiplying its content product. In every strip removal retain the common factor
$$
  d_*(n)=\frac{\mathcal D(l)}{\prod_i l_i!}
       \prod_{i=1}^4\prod_{r=1}^{\mu_i-1}(n-2+i-r)
    =\sum_{a\ge L-1} d_a n^{\underline a},\qquad d_a\ge0.
$$
The last assertion follows as in Lemma 2 by removing one entire row of four, possible since $u\ge2$. For a strip of size $j$ the sum of the polynomials $d_\tau(n-2)$ is $d_*(n) F_j(n)$ with
$$
 F_j(n)=\sum_{|I|=j}\frac{\mathcal D(l-\mathbf1_I)}{\mathcal D(l)}
                    \prod_{i\in I}l_i\prod_{i\notin I}(n+2-l_i).
$$
The inadmissible removals have a zero Vandermonde. The numerator over the common denominator is alternating in $l$, hence divisible by $\mathcal D(l)$. Thus $F_j$ is polynomial of total degree at most four and of degree at most $4-j$ in $n$.

For $0\le h\le\min(k,3)$ set
$$
   B_{h,j}=\Delta^h F_j(s-1-h),\qquad
   C_{h,j}=h\Delta^{h-1} F_j(s-1-h)
$$
with $C_{0,j}=0$. By the Newton expansion starting at $s-1-h$,
$$
 b_{s,j}=(s-1)!\sum_h d_{s-1-h}B_{h,j}/h!,\qquad
 (s-1)b_{s-1,j}=(s-1)!\sum_h d_{s-1-h} C_{h,j}/h!\quad(j=2,4)
$$
where the even restriction concerns the second formula only. Thus $2T-7R$ is a nonnegative linear combination of
$$
 Y_h=2\sum_{j=2,4}\big((s-1)B_{h,j}+C_{h,j}\big)
                     -\sum_{j=1}^4(2j+5)B_{h,j}.                            \tag{16}
$$
Here the first sum means $j\in\{2,4\}$. In variables $(u-2,v,w,f,k-h)$ the degree is at most $5-h$ since each difference reduces the total degree by at least one.

The [rank calculation](rank.py) evaluates (16) on integer vectors of nonnegative entries of sum at most $5-h$. Forward differences give every coefficient in the product binomial basis. In each variable in order $u-2,w,f,k-h,v$, try consecutive shifts $0,1,\ldots$. As soon as a shift makes all coefficients nonnegative, the entire shifted orthant is covered and this branch terminates. For preceding values fix that coordinate and recurse. Both operations use Vandermonde convolution of binomial coefficients. In the last variable, if the leading coefficient is negative, keep the entire family for separate treatment. A guard in the search raises an error if a branch fails to terminate within the indicated loop. No sign is inferred from a truncated search.

Taking the union over $h$ gives 945 individual inputs and 14 families $(u,w,f,k)$ with $v$ free. For individual inputs outside those families one may still have $2T\ge7R$ by (15), which we test with the original hook formula and differences. For a width-four shape, the evaluations at $n=0,1$ of $d_\tau(n-2)$ vanish, so the script only sums over $n\ge\ell(\tau)+2$.

## 7. The remaining twist-one tests

Write $H_s=M_{s,s-1}$ and $Z_s=M_{s,s+1}$. We describe the exclusions in the function named "relevant" in [rank.py](rank.py). We only need $p$ even, $11\le s\le p$ and $H_s$ unused in the pairing. By [the last-degree formula](../four-splitting/Proof.md#1-binary-multiplicities) the pairing uses $H_s$ exactly when $f=0$ and $(k,u-w)=(1,1)$ or $(2,3)$. In addition the following cases need no moment test.

1. If $w>u$, the second column has length $m-f>N=2u+v$. The [two-variable calculation and positivity of the quotient](../hook-generators/Proof.md#3-eliminating-the-first-two-transverse-variables) give $H_s=U_f J_s$ with $J_s$ genuine. Indeed $Z_s=0$, the negative-twist extraction at zero and one there applies to (1), and the correction degrees two and three cannot enter these extractions at $s\ge11$. The elimination and quotient only need $m-f>N$, independently of the sufficient hypotheses used there to obtain a splitting. Thus $f>0$ gives the sign by $(U_2-U_0)U_f=U_{f+2}+U_{f-2}$ with $U_{-1}=0$. Also $H_s=0$ if $k+2<w-u$, since $s-m-(m-f)<-N$. The Laurent polynomial before division in [equation (10) there](../hook-generators/Proof.md#4-positivity-after-division) has no exponents below $-N$ by transverse degree, and division by $1+u^{-1}$ in its site variable cannot lower the least exponent.
2. If $f\ge3$ and $w+f\ge u+2$, apply [the shift argument](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity) with the site count shifted along with $f$. This includes $w=0$. The argument requires $m\ge N$ for each of the three tails, which holds even after subtracting two. All three have positive numbers of ones, so (1) has neither the last generator nor a correction for them. The pole calculation gives $(U_2-U_0)H_s$ equal to the sum of the two neighboring generators, hence genuine.
3. If $p>3s-3$, then $H_s=0$ by the extraction below.

For Lemma 2 we excluded $u+v\le3$ and $k\le2$ simultaneously. By items 1 and 2, in that range we need only $w\le u+4$ and $f\le4$. The script adds all the relevant inputs of this box to the remaining cases from Section 6, omitting those already in one of the 14 families. The [resulting list](rank.txt) has 166 individual inputs in addition to those families.

### 7.1. Computing the generator

In the notation of [the complementary-minor calculation](../four-splitting/Proof.md#71-reducing-to-two-gaussian-factors), put
$$
 \beta_{L+j}=(4^j,3^f,2^w,1^v),\qquad
 T_d(n)=\Phi_{\beta_n}\left(\bigwedge^n\operatorname{Sym}^d(U\oplus Z)\right).
$$
At the two continued twists $-1,-2$, the calculation there gives
$$
  H_s=\sum_{j=0}^k(-1)^{k-j}T_4(L+j)-U_s T_3(s)
                      +\bigwedge^2 U_s\, Z_s.                                \tag{17}
$$
Indeed $T_3(s)=M_{s,s}+U_s Z_s$. The alternating sum in (17) is $H_s+U_s M_{s,s}+G(s,2)Z_s$ by the continued Gaussian formula. Elimination gives (17), using $U_s^2-G(s,2)=\bigwedge^2 U_s$. Here and below products denote tensor products.

For $n=L+j$ the transpose of $\beta_n$ is $(v+w+f+j,w+f+j,f+j,j)$. Use [the four-variable coefficient (10)](../four-splitting/Proof.md#71-reducing-to-two-gaussian-factors) with this transpose. Its required transverse degree minus site count is
$$
            w+2f-u-2+3j\le 3s-8-p .
$$
The empty subset in that calculation has exterior degree at most $d+1$, while all other contributions have nonnegative transverse degree minus site count. Thus at $p>3s-3$ both $T$ terms vanish. This inequality means $u-w>2f+3+3k$, excluding both possibilities for $Z_s$ as well. This proves item 3.

For clarity the [test program](edge.py) uses the following two exact extractions.

* When $w+2f-u+3+3k\le8$, the positive part of the transverse degree minus site count is bounded above by eight. Expand it and the empty and last three singleton factors, with the signed permutations from the Vandermonde. Leave the first singleton intact. Thus (17) is an integer linear combination of terms
$$
   z^eG(3,v+B),\qquad z^eG(2,v+B)G(1,s),\qquad G(2,s-1)G(1,v),                 \tag{18}
$$
using the last term for $\bigwedge^2 U_s Z_s$ when present. The integers $B,e$ are independent of $v$.
* For larger costs among the individual inputs, use the [direct occupied negative-twist extraction](../neighboring-tails/Proof.md#4-three-twists-and-the-shift-identity). If $Y_t$ there is taken at site count $s$, then $H_s=Y_1-U_sY_0+\bigwedge^2 U_sY_{-1}$ by the same elimination. This check uses the original transverse partition, without taking a complement.

For each individual input compute
$$
             c_0\big((z^2+z^{-2})G(4,s-1)H_s\big)                             \tag{19}
$$
by weight subtraction and check it is nonnegative. This suffices at twist one, since $G(4,s-1)=G(s-1,4)$ by Gaussian symmetry.

### 7.2. The unbounded families

Each of the 14 families satisfies the bound for (18). At $v=0,1,2$ the script also checks agreement of both extractions. At $0\le v<60$ it tests (19) directly for all relevant inputs. For $v\ge60$ use the product formula
$$
     G(i,v+B)=z^{i(v+B)}
                  \prod_{r=1}^i\frac{1-z^{-2(v+B+r)}}{1-z^{-2r}} .
$$
All second arguments are nonnegative here, as checked in the script. Multiply also by $1-z^{-2}$ to extract the scalar by constant term. With $q=z^{-2}$ use common denominator
$$
                (1-q)^2(1-q^2)^2(1-q^3)^2(1-q^4).
$$
For example the first term of (18) combined with $G(4,s-1)$ and the scalar extraction needs one extra numerator factor $1-q$, and each of the other two terms needs $1-q^3$. Write $P(b)$ for the coefficient of $q^b$ in the reciprocal of this denominator. Each numerator monomial $z^{iv+e}$ contributes $P((iv+e)/2)$ times its signed coefficient. The index is integral at the required parity $v\equiv f\bmod2$.

On each progression of step 24 from $60\le v<84$ of this parity, the index either stays negative or stays nonnegative, by checking the slope and initial value. In the latter case $P$ is polynomial along the progression of degree at most six by partial fractions with period dividing twelve. Thus the program can verify the sign of the whole expression by nonnegative forward differences of orders zero through six at the beginning, also checking zero seventh difference. It compares the first value of the earliest progression with direct extraction. The [output](edge.txt) covers all 168 progressions. This completes the scalar tests.

## 8. Conclusion

The diagonal gives equality and at $a<L$ the source vanishes by Pieri. At the adjacent gap for $a\le11$ use the [ordinary check](small.py) by [Weyl extraction](../root-contraction/involution.py), covering every width-four tail of even area with at least one four, $m\le a-2$ and $p+8\le a(a+1)$. The [output](small.txt) includes the single-four tails for comparison of the computational ranges. The packing base exceeds the dimension of the plethysms in at most $a$ letters, which bounds the multiplicities in the extraction.

For $a\ge12$ the [adjacent theorem](../adjacent-twists/Proof.md#1-the-result) leaves only $s=a-1$ at twist one. If that site is present, (12) and (13) prove the sign under the moment criterion. Sections 6 and 7 cover everything outside it. All other gaps and leading rows were settled by the reductions of Section 1. This proves the theorem. $\square$
