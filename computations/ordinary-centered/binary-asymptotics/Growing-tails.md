# Ordinary Foulkes with a growing number of boxes below the first two rows

Local research draft, 13 December 2026. Independent mathematical review pending. Characteristic zero. The unrestricted question is still open in this work.

## 1. Result

Write $\lambda=(A,B,\nu)\vdash ab$, $m=|\nu|$, $d=b-a$, $N=a+b$ and
\[
        c(\lambda)=[s_\lambda]\big(h_b[h_a]-h_a[h_b]\big).
\]
Pad the first two parts with zeros when necessary.

**Theorem.** There are absolute constants $\epsilon>0$ and $a_0$ with the following property. For $a_0\le a\le b$,
\[
                      m\le\epsilon a^{1/4}
             \quad\Longrightarrow\quad c(\lambda)\ge0.
\]
There is no other restriction on the shape of $\nu$, the two top rows or the gap. More precisely:

* For $B\le 3a/2$, $m\le a/4$ suffices.
* For $B>3a/2$, $m\le\epsilon\min(\sqrt a,B^{1/4})$ suffices. Here the comparison is strict if $a<b\le a^2$ and $\nu_1\ge2$.

In particular any fixed tail below the first two rows is covered for all sufficiently large $a$, including when $A=B$. We give no numerical onset. For $b>a^2$ we use the stronger large-gap result of [OpenAI, Quadratic stabilization of the canonical Foulkes–Howe map](https://github.com/openai/math/tree/main/preprints/Quadratic-Stabilization-of-the-Canonical-Foulkes-Howe-Map-September-25-2026), which gives the ordinary comparison already at $b\ge a(a-1)$. The argument below for $a<b\le a^2$ uses only ordinary characters. The diagonal is equality.

We first dispatch short second rows by exact cancellation. For the other rows the proof uses the following two facts.

1. After removing a Gaussian polynomial, the first surviving term of the difference on a small arc is governed by the multiplicity of $+1$ for a transposition in the symmetric group representation of shape $\nu$. A comparison with the sign representation keeps the error uniform even when this multiplicity is small.
2. Near equal top rows a first difference of weights is much smaller than the weights themselves. On the unit circle we take that difference inside the integral and use exact reflection symmetry. Further from equality we take the difference on a circle of radius less than one.

## 2. Short second rows

This section gives the cancellation argument in the range needed here. In an auxiliary alphabet $X$ write
\[
 H=\sum_{j\ge0}h_j,\quad H_+=H-1,\quad H_2=H-1-h_1,\quad
 E=\sum_{j\ge0}(-1)^j e_j,\quad \mathcal S[F]=\sum_{k\ge0}h_k[F],
 \quad A_n=E h_n[H],\quad A_\infty=\mathcal S[H_2].
\]
All operations on infinite series are by degree. Put $\rho=(B,\nu)$ and assume $m\le a/4$, $B\le 3a/2$. We may take $B>0$, as the one-row case is equality.

First-row Weyl extraction at total degree $nl=ab$ gives
\[
    [s_\lambda]h_n[h_l]=[s_\rho]E h_n[H_{\le l}],
       \qquad H_{\le l}=\sum_{j=0}^l h_j .
\]
Indeed set the first letter to one after including the cross factors of the Weyl denominator. The remaining degree fixes the first exponent. Since $|\rho|\le 7a/4<2(a+1)$, truncation for either orientation gives exactly
\[
 [s_\rho]A_n-
 \sum_{l<j\le B}[s_\rho] h_j A_{n-1}.                             \tag{1}
\]
To see this, divide the generating series for $h_n[H]$ by that for the excluded alphabet $\sum_{j>l}h_j$. Only the constant and linear terms of the inverse can contribute. The upper limit uses horizontal Pieri.

Every shape left after removing a horizontal $j$-strip in (1) has size at most $7a/4-a-1<a-1$. Thus one may replace $A_{n-1}$ there by $A_\infty$, since
$h_n[H]=\sum_{i\le n} h_i[H_+]$ and $E\mathcal S[H_+]=\mathcal S[H_2]$.
The ordinary difference equals
\[
 \sum_{i=a+1}^b \left([s_\rho]E h_i[H_+]-[s_\rho] h_i A_\infty\right).
                                                                    \tag{2}
\]
Fix $i$ in this sum, and put $t=B-i$, allowing negative $t$. By horizontal Pieri and branching,
\[
 [s_\rho]h_i A_\infty=[s_\nu(X)y^t] A_\infty[X+y].
\]
For $t<0$ both sides vanish. Otherwise the remaining shape $\eta$ must have $\eta/\nu$ a horizontal $t$-strip and $\eta_1\le B$, the latter automatic since $|\eta|=m+t\le B$.

For the first term of (2) expand $h_i[H_+]=\sum_{k=0}^i h_{i-k} h_k[H_2]$ and apply the same argument. The remaining size is $m+t+k\ge2k$, so $k\le m+t$, $k\le i$, and $m+t+k\le2(m+B-i)\le B$. The last two bounds follow from $m\le a/4$, $B\le3a/2$ and $i>a$. Thus the unrestricted branching calculation gives
\[
 [s_\rho]E h_i[H_+]
 =[s_\nu(X)y^t](1-y) E(X)\mathcal S[y^{-1} H_2[X+y]]
 =[s_\nu(X)y^t]\mathcal S[y^{-1}H_2(X)]\, A_\infty[X+y].
\]
The last identity follows from
$y^{-1}H_2[X+y]=y^{-1}H_2(X)+H_+(X)+yH(X)/(1-y)$.
At fixed transverse degree the negative powers of $y$ are bounded. After subtracting, only the positive outer degrees of $\mathcal S[y^{-1}H_2(X)]$ remain. These and $A_\infty[X+y]$ are Schur-positive, proving (2) nonnegative.

## 3. Binary extraction for the remaining range

From now on $B>3a/2$, $a<b\le a^2$. It suffices to work on arbitrary sequences with
\[
              a\to\infty,\qquad m=o(\min(\sqrt a,B^{1/4})).
                                                                    \tag{3}
\]
Indeed, failure for every choice of $\epsilon,a_0$ gives failures with $a\ge j$, $m\le j^{-1}\min(\sqrt a,B^{1/4})$ for every $j$. We may assume $a>2m$.

Use binary letters $1,q$ and transverse letters $X$, with at least $m$ transverse variables. Set
\[
 \begin{split}
 D_\nu(q)&=[s_\nu(X)]\,E(X) E(X/q)
          (h_b[h_a]-h_a[h_b])(1,q,X),\\
 g_{a,b}(q)&=\prod_{j=1}^a \frac{1-q^{b+j}}{1-q^j},\qquad
 F_\nu(q)=D_\nu(q)/g_{a,b}(q).
 \end{split}
\]
Here $D_\nu$ is a Laurent polynomial. The two cross factors have been included, so the remaining binary Weyl factor gives exactly
\[
              c(\lambda)=[q^B](1-q)D_\nu(q).                     \tag{4}
\]
Symmetry of the binary letters and homogeneity also give
\[
              D_\nu(q)=q^{ab-m}D_\nu(1/q).                       \tag{5}
\]
These are full binary expressions, before discarding any weights outside the dominant range.

**Column cancellation.** $D_{(1^m)}=0$, including $m=0$. Before multiplying by the cross factors, each transverse column coefficient is symmetric in the two parameters. Indeed apply the symmetric-function involution on $X$ and specialize to a single letter $x$. The generating function in outer degree $l$ with inner degree $c$ becomes
\[
                \frac{\prod_{i=0}^{c-1}(1+x u q^i)}
                     {\prod_{i=0}^c(1-u q^i)}.
\]
In the logarithm of the generating series, the involution after the $j$th Adams operation replaces $h_r$ by $(-1)^{(j-1)r}e_r$ on the $j$th powers, directly from the power sums. Thus only degrees zero and one survive. The coefficient of $u^l x^k$ is
\[
             q^{\binom{k}{2}}\frac{(q)_{l+c-k}}{(q)_{l-k}(q)_{c-k}(q)_k},
             \qquad (q)_h=\prod_{j=1}^h(1-q^j),
\]
by expanding the two products, with zero for $k>\min(l,c)$. This proves the cancellation, which persists after multiplication by the same involuted cross factors. Henceforth $\nu_1\ge2$.

Let $\chi=\chi^\nu$, $f=\chi(1)$ and define
\[
              \eta=1+\chi((12))/f,\qquad
              C_\nu=\frac{f}{m!}\binom m2\eta>0.
\]
In fact $\eta/2$ is the dimension fraction of the $+1$ space of a transposition. If this fraction were zero, all transpositions would act by $-1$, forcing the sign representation. More generally, for a permutation $\pi$ expressible as a product of $h$ transpositions,
\[
             |\chi(\pi)/f-\operatorname{sgn}(\pi)|\le h\eta .     \tag{6}
\]
In a unitary model, telescope the product against the product of the negative identity matrices. The trace norm of each single difference is $f\eta$, unchanged under unitary multipliers. This proves (6).


## 4. The normalized character on a small arc

Let $q=\exp(-t+i\theta)$, $0\le t\le1$, and set
\[
 L=\min(a,1/t),\quad M=\min(N,1/t),\quad
 u=q^a,\quad v=q^b,\quad s=1-q,\quad
 \alpha=1-u,\quad\beta=1-v,\quad\gamma=1-uv,\quad
 T=\frac{\alpha\beta}{s\gamma}.
\]
Use $1/0=\infty$ in the minima. Ratios at $q=1$ are read by continuity. All constants in the estimates below are absolute unless indicated.

**Small-arc lemma.** Suppose $L\to\infty$, $m^2/L\to0$. Uniformly for $|\theta|\le c_0/M$, where $c_0>0$ is a sufficiently small fixed number,
\[
 \boxed{\displaystyle
   F_\nu(q)=C_\nu q^a\,T^{m-1}\frac{1-q^d}{1-q^N}
                         \big(1+O(m^2/L)\big).}                 \tag{7}
\]

### 4.1. Cycle expansion

For a symmetric function $P$ homogeneous of degree $m$ use the linear form
\[
                \mathcal L(P)=[s_\nu]P-f[s_{(1^m)}]P.
\]
We can use $\mathcal L$ in place of $[s_\nu]$ when taking the difference, by the column cancellation. Let $E_e$ be the degree $e$ piece of $E(X)E(X/q)$.

The inner alphabet of positive transverse degree is the sum of
$h_h(X)(1+q+\cdots+q^{a-h})$, $1\le h\le m$, through degree $m$ in the target orientation. Use $j$ outer factors of this alphabet and take the remaining factors from the binary part. After division by $g_{a,b}$ the binary factors give
\[
 P_j(v)=\frac{g_{a,b-j}}{g_{a,b}}
       =\prod_{i=0}^{j-1}\frac{1-v q^{-i}}{1-uv q^{-i}} .
\]
In $P_j(u)$ interchange $u,v$. The cycle formula for the $j$th symmetric power gives a sum over **ordered** lists of $l$ pairs $(k_i,h_i)$ of positive integers with
\[
             j=\sum_i k_i,\qquad e+\sum_i k_i h_i=m.
\]
The contribution to $F_\nu$ is
\[
 \frac{1}{l!\prod_i k_i}
 \mathcal L\left(E_e\prod_i h_{h_i}(X^{k_i})\right)
 \left\{P_j(v)\prod_i
       \frac{1-u^{k_i}q^{-k_i(h_i-1)}}{1-q^{k_i}}
                        -(u\leftrightarrow v)\right\}.          \tag{8}
\]
The notation $X^k$ means taking the $k$th powers of the letters. The ordered lists and $l!$ are the exponential expansion of the cycle formula. All the $q$-dependent data outside the braces are the same in both orientations.

Define the loss $\ell=m-l=e+\sum_i(k_i h_i-1)$. Only the pairs different from $(1,1)$ will affect the estimates. The sum of their $k_i h_i$ together with $e$ is at most $2\ell$. On expanding the expression inside $\mathcal L$ in power sums, each permutation type therefore needs at most $2\ell$ transpositions. Each $h_h(X^k)$ has sum of absolute power-sum coefficients one. For $E_e$ that sum is at most $(e+1)e^{te}$. Using (6) gives for $\ell\ge1$
\[
 \left|\mathcal L\left(E_e\prod_i h_{h_i}(X^{k_i})\right)\right|
                                      \le C^\ell f\eta .
\]
The $\ell=0$ term vanishes identically. For each $\ell\ge1$, at most $(C m)^\ell$ lists occur. To see this, distribute $\ell$ excess units among $e$ and the $l$ ordered positions, in $\binom{m}{\ell}$ ways. An excess of $h$ at one position allows at most $h+1\le2^h$ factorizations of $h+1$. Also $m!/l!\le m^\ell$.

### 4.2. Uniform antisymmetric estimates

On the small arc we have
\[
 \left|\frac{1-q^h}{s}\right|\asymp \min(h,1/t)
                    \quad(1\le h\le N).
\]
Indeed for $ht\ge1$ the numerator is bounded above and below by constants, and otherwise $|h\theta|\le c_0$ and the estimate follows by comparison with $h(t-i\theta)$. In particular $|\alpha|\asymp L|s|$, $|\beta|,|\gamma|\asymp M|s|$, $|T|\asymp L$ and $|s|\le C/L$. Put
\[
       \delta=\frac{s(u-v)}{\alpha\beta},
       \qquad T\delta=\frac{u-v}{\gamma}.
\]
We first work away from $q=1$. Set
\[
 A_j(v)=\prod_{i=0}^{j-1}
         \frac{1-(q^{-i}-1)v/\beta}{1-(q^{-i}-1)uv/\gamma},
 \qquad
 B_{k,h}(u)=\frac{s}{1-q^k}\frac{1-u^k q^{-k(h-1)}}{\alpha}.
\]
The first expression in braces in (8), divided by $T^m$, becomes
\[
                  T^{-\ell} A_j(v)
                       (\beta/\gamma)^{j-l}\prod_i B_{k_i,h_i}(u).        \tag{9}
\]
Here $B_{1,1}=1$. In the swapped expression $T$ is unchanged.

The following bounds preserve the factor that becomes small at small gaps or far from the middle:
\[
 \begin{split}
 A_j(v)&=1+O(m^2/L),&
 |A_j(v)-A_j(u)|&\le C m^2|\delta|,\\
 |B_{k,h}(u)|&\le C^{kh},&
 |B_{k,h}(u)-B_{k,h}(v)|&\le C^{kh}L|\delta| .
 \end{split}                                                       \tag{10}
\]
The same absolute bounds hold when swapped. For the first line, $|q^{-i}-1|\le C i|s|$ for $i\le m$ and the sum of the deviations of the numerator and denominator factors from one is $O(m^2/L)$. Subtract the numerator products by telescoping, using $v/\beta-u/\alpha=(v-u)/(\alpha\beta)$. The denominators agree. For the second line, split
\[
 \frac{1-u^k q^{-k(h-1)}}{\alpha}
   =q^{-k(h-1)}(1+u+\cdots+u^{k-1})
            +\frac{1-q^{-k(h-1)}}{\alpha}.
\]
The polynomial difference is bounded by $k^2|u-v|$, and $|u-v|\le C L|\delta|$. The difference in the last term is bounded by $Ckh|\delta|$, since $kh\le m$. Also $|s/(1-q^k)|\le C/k$. This proves (10). The two quantities $\beta/\gamma,\alpha/\gamma$ are bounded, and their difference is $T\delta$.

Consequently for $\ell\ge2$ the absolute value of the braces in (8) is at most
\[
                          C^\ell |T|^m |\delta| L^{1-\ell}.      \tag{11}
\]
Indeed telescope (9). There are at most $\ell$ nontrivial $B$ factors with total $kh$ at most $2\ell$, $j-l\le\ell$, and $m^2\le L$ eventually. Combining (11) with the count and character bounds proves that the total for $\ell\ge2$ is bounded by
\[
 \frac{f\eta}{m!}|T|^m |\delta|\sum_{\ell=2}^m (Cm^2)^\ell L^{1-\ell}
                 =O(m^2/L)\,C_\nu |T|^m|\delta| .                 \tag{12}
\]

### 4.3. The first surviving term

When $\ell=1$ there are three possibilities.

* If $e=1$, the linear form is zero on the product of $m$ first power sums.
* If there is a single $(1,2)$, (9) has $j=l=m-1$. The only nonconstant $B$ is $B_{1,2}(u)=1-(q^{-1}-1)u/\alpha$, whose difference is $O(|\delta|)$. By (10) and the factor $T^{-1}$, the total is bounded by the right side of (12).
* If there is a single $(2,1)$, we have $j=m$, $l=m-1$. The character factor is exactly $f\eta$. The ordered positions and the cycle weight give $(m-1)/(2(m-1)!)=\binom m2/m!$. The factors in (9) other than $A_m$ simplify to
\[
                     T^{-1}\frac{\beta}{\gamma}B_{2,1}(u)
                       =\frac{s}{1+q}\frac{1+u}{\alpha}.
\]
This has size $O(1/L)$, and subtracting its swapped version gives $2\delta/(1+q)$. Restoring $A_m$ changes the difference by $O(m^2|\delta|/L)$ by (10).

Since $2/(1+q)=1+O(1/L)$, the main term is $C_\nu T^m\delta$. This proves (7), including the removable limit at $q=1$.

Write $H(q)=T^{m-1}(1-q^d)/(1-q^N)$. On this arc $H$ is nonzero and
\[
   H(e^{-t})>0,\qquad
   H(e^{-t+i\theta})/H(e^{-t})=\exp\big(O(m M|\theta|)\big),       \tag{13}
\]
where the exponent can be complex. In fact each $(1-q^h)/s$ for $1\le h\le N$ has logarithmic derivative in $\theta$ bounded by $C M$. The geometric series has derivative bounded by $C\min(h,1/t)^2$ and the lower bound just proved applies to the series itself.


## 5. Bounds for the Gaussian polynomial

Write $g=g_{a,b}$, $r=e^{-t}$,
\[
             \mu(t)=-\frac{d}{dt}\log g(r),
             \qquad \sigma(t)^2=\frac{d^2}{dt^2}\log g(r).
\]
They are the mean and variance for the exponent when the weights are proportional to the coefficients times $r^j$. In particular $\mu(0)=ab/2$, $\mu'(t)=-\sigma(t)^2<0$ and $\mu(t)\to0$ as $t\to\infty$.

Here are the bounds we use for $0\le t\le1$ with $L\to\infty$:
\[
 \begin{split}
 \sigma(t)^2&\asymp L M^2,\\
 \frac{g(r e^{i\theta})}{g(r)}
   &=\exp\left(i\mu(t)\theta-\tfrac12\sigma(t)^2\theta^2
                  +O(L M^3|\theta|^3)\right)
                          && (|\theta|\le c_0/M),                 \tag{14}\\
 \left|\frac{g(r e^{i\theta})}{g(r)}\right|
   &\le (N+1)\exp(-c L\min(1,M^2\theta^2))
                          && (|\theta|\le\pi).                   \tag{15}
 \end{split}
\]
Here and below $c>0$ may change. Reducing the fixed $c_0$ if necessary, (14) bounds the modulus on its arc by $\exp(-c L M^2\theta^2)$ with no prefactor.

**Variance and Taylor expansion.** From the product,
\[
 \sigma(t)^2=t^{-2}\sum_{i=1}^a
       \big(\phi(it)-\phi((b+i)t)\big),\qquad
 \phi(x)=\left(\frac{x}{2\sinh(x/2)}\right)^2 .
\]
In this sum $i$ is an integer index. The function decreases strictly for $x>0$. For $Nt\le1$ the difference is comparable to $t^2((b+i)^2-i^2)$, since $-\phi'(x)/x$ extends positively and continuously to $[0,1]$. This gives the first bound, also at zero. For $Nt>1$, use $bt>1/2$ and $it\le1/4$ on the first $\lfloor L/4\rfloor$ indices for the lower bound. For the upper bound $\sum_{i=1}^a\phi(it)=O(L)$ by integrability and monotonicity.

To bound the third derivative of the logarithm along the small arc, use the factors $1-\exp(-h(t-i\theta))$ with $h$ in the two lists $1,\ldots,a$ and $b+1,\ldots,b+a$. If $Nt\le1$, subtract $\log(h(t-i\theta))$ in each logarithm. The variable terms cancel between the lists. The analytic logarithm of $(1-e^{-x})/x$ has bounded third derivative near the compact region $0\le\Re x\le1$, $|\Im x|\le c_0$, giving $O(aN^3)$. If $Nt>1$, each third derivative is bounded by
\[
              C h^3 e^{-ht}/(1-e^{-ht})^3 .
\]
This is at most $C t^{-3}$ per index and sums over all positive integers to $O(t^{-4})$, by splitting at $1/t$. Thus the bound is $O(L M^3)$ in both cases. Taylor expansion gives (14).

**The rest of the circle.** Consider independent Bernoulli variables indexed by $j=0,\ldots,N-1$ with odds $\xi r^j$, where
\[
                   \xi=r^{1-a}\frac{1-r^a}{1-r^{b+1}}.
\]
Use the limiting ratio at $r=1$. Their sum has a mode at $a$. Indeed,
\[
                [y^k]\prod_{j=0}^{N-1}(1+y r^j)
                        =r^{\binom{k}{2}}g_{k,N-k}(r)
\]
by the elementary subset enumeration, or induction on $N$. Consecutive probability ratios are $\xi r^{k-1}(1-r^{N-k+1})/(1-r^k)$ for $k$ versus $k-1$. They decrease and equal one at $a$. In particular the probability of sum $a$ is at least $1/(N+1)$.

If the success probabilities are $p_j$, coefficient extraction on $|y|=\xi$ for the same product at $r e^{i\theta}$ gives
\[
 \left|g(r e^{i\theta})/g(r)\right|
 \le (N+1)\max_\psi
   \exp\left(-2\sum_j p_j(1-p_j)\sin^2((\psi+j\theta)/2)\right).
\]
This follows by squaring the normalized modulus of each factor. Starting at $j=a-1$, on $\lfloor M/4\rfloor$ consecutive indices the odds are comparable to $L/M$, so $p_j(1-p_j)\ge c L/M$.

For any block of length $h$ tending to infinity, the sum of these sine squares without weights is at least $ch\min(1,h^2\theta^2)$ uniformly in $\psi$, $|\theta|\le\pi$. Indeed its minimum is $(h-|\sum_{j=0}^{h-1}e^{ij\theta}|)/2$. For $h|\theta|\le1$ use $h^2-|\sum e^{ij\theta}|^2=\sum_{j,k}(1-\cos((j-k)\theta))$. For $1\le h|\theta|\le 2\pi$ the geometric sum divided by $h$ in modulus is bounded away from one by uniform convergence to $|\sin(x/2)/(x/2)|$ in $x=h|\theta|$. Beyond $2\pi$ it is at most $\pi/(h|\theta|)$. This proves (15).

## 6. Away from the small arc

We record how (15) is used with the normalized character. Suppose $L\gtrsim\min(a,\sqrt B)$ and (3) holds. In particular $L\gtrsim\sqrt a$, $m^2=o(L)$, and $(m+1)\log a=o(L)$. On $c_0/M\le|\theta|\le\pi$ we claim
\[
     |D_\nu(r e^{i\theta})|
        \le g(r)\, r^a \exp\big(-c L+O((m+1)\log a)\big)           \tag{16}
\]
for $t=0$ or $a^{-4}\le t\le1$. In these bounds polynomial losses in $a$ are harmless since $b\le a^2$.

For positive $t$ use (8) **before** the normalization in (9). Every denominator $1-q^k$ or $1-uv q^{-h}$ has magnitude at least $1-r\gtrsim a^{-4}$. The two expressions in braces have identical denominators. Their numerator difference is antisymmetric as a polynomial in $u,v$, so its value has the factor $u-v$. In detail, pair each monomial with its swapped version and use
$|u^i v^j-u^j v^i|\le |i-j|\,|u-v|$ for $|u|,|v|\le1$.
The exponents are bounded by $2m$, the total number of monomials before collection by $2^{2m}$ per product, and all negative powers of $q$ cost at most $\exp(O(tm^2))$ in total per product, bounded since $t\le 1/L$. Therefore the braces have modulus at most $r^a\exp(O((m+1)\log a))$. The list and character counts in Section 4 obey the same exponential bound without $r^a$, since $f\le m!$. Multiplying by (15) proves (16). Preserving $r^a$ here avoids comparing an exponentially small main term to an error missing its shift.

For $t=0$, expand $D_\nu$ itself. Replace $g P_j(v)$ in (8) by $g_{a,b-j}$, and similarly in the other orientation. Each remaining quotient $(1-u^k q^{-k(h-1)})/(1-q^k)$ is a geometric sum with at most $a$ terms, or at most $b$ terms when swapped. Bound each Gaussian by (15) with its own parameters, ordering the two indices first. Its smaller index is at least $a-m$, the sum of the indices is at least $N-m$, and its value at one is at most $g(1)$. These facts give (16) on the stated arc and do not require dividing by any Gaussian at a root of unity.

For comparison, $C_\nu H(r)$ and its reciprocal are bounded by $\exp(O((m+1)\log a))$ in the same range. Indeed $f\eta$ is a positive integer, $T(r)\asymp L$ and $(1-r^d)/(1-r^N)$ is between $d/N$ and one.


## 7. Taking first differences

Let $x=(ab-m)/2-B\ge0$ and $\sigma_0=\sigma(0)$. We take the coefficient in (4) by integration with $q=r e^{i\theta}$, measure $d\theta/(2\pi)$ and multiplier $r^{-B}e^{-iB\theta}$. We prove strict positivity in (3) whenever $\nu_1\ge2$.

### 7.1. Equal and nearly equal rows

For $0\le x\le\sigma_0$ use $t=0$. By (5),
$D^\circ(\theta)=e^{-i(ab-m)\theta/2}D_\nu(e^{i\theta})$ is real and even. Thus the exact integrand for the coefficient, up to an odd part, is
\[
     D^\circ(\theta)\big(\cos(x\theta)-\cos((x+1)\theta)\big)
             =2D^\circ(\theta)\sin((x+1/2)\theta)\sin(\theta/2).    \tag{17}
\]
This identity applies equally to half-integral $x$.

On the small arc substitute $w=\sigma_0\theta$. For bounded $w$, equations (7), (13) and (14) give
\[
 \frac{D^\circ(w/\sigma_0)}{g(1)C_\nu H(1)}
                         = e^{-w^2/2}+o(1)
\]
uniformly. Indeed $\mu(0)=ab/2$, the remaining phase from the centering and $q^a$ is $(a+m/2)w/\sigma_0=o(1)$, and $mM/\sigma_0=O(m/\sqrt a)=o(1)$. The entire small arc has an integrable bound $C\exp(-c w^2+C(m/\sqrt a)|w|)$ for this normalized function. The arc in $w$ grows to the whole line.

Put $y=(x+1/2)/\sigma_0$. Divide the sine product in (17) by $(x+1/2)/\sigma_0^2$. The result differs from $w\sin(yw)/y$ by $o(1)$ on compact intervals, uniformly for $0<y\le2$, and is bounded by $w^2$. In particular the estimate is relative to the small scale needed even at $x=0$. The integral of $e^{-w^2/2} w\sin(yw)/y$ on the real line is $\sqrt{2\pi}e^{-y^2/2}$ by differentiating the Gaussian integral. The omitted arcs satisfy (16), which is negligible even after multiplying by $\sigma_0^3$ and dividing by $C_\nu H(1)$. Compact convergence and the integrable bound therefore give
\[
 \boxed{\displaystyle
 c(\lambda)=\frac{g(1) C_\nu H(1)}{\sqrt{2\pi}\,\sigma_0^3}
       (x+1/2)\left(\exp\left[-\frac{(x+1/2)^2}{2\sigma_0^2}\right]+o(1)\right).}
                                                                    \tag{18}
\]
This is positive eventually, uniformly in the stated sequential sense.

### 7.2. Further from equality

If $x>\sigma_0$, choose the unique $t>0$ for which
\[
                         \mu(t)=K=B-a.
\]
Here $B/3<K<ab/2-\sigma_0$. The product formula gives
\[
        K\le\sum_{i=1}^\infty \frac{i}{e^{it}-1}\le C t^{-2},
\]
where $i$ is the integer index. The second inequality follows by integrating the decreasing function $u/(e^u-1)$. Thus $t=O(1/\sqrt B)$, giving $L\gtrsim\min(a,\sqrt B)$ and $m^2=o(L)$.

We also have $t\sigma(t)\gtrsim1$. For $Nt\ge1$ this follows from (14) and $M=1/t$. For $Nt\le1$ integrate $\sigma(v)^2\asymp\sigma_0^2$ between zero and $t$ and use $\mu(0)-K>\sigma_0$. In either case $t\ge a^{-4}$ eventually, as $\sigma(t)\le C\sqrt a N$.

Write $\sigma=\sigma(t)$ and again set $w=\sigma\theta$. After removing the positive common scale
\[
                    r^{a-B} g(r) C_\nu H(r)(1-r),
\]
the small-arc integrand in (4) is
\[
 \frac{g(r e^{i\theta})}{g(r)}e^{-iK\theta}
 \frac{H(r e^{i\theta})}{H(r)}(1+O(m^2/L))
                    \frac{1-r e^{i\theta}}{1-r}.
\]
On bounded $w$ the first factor with its phase equals $e^{-w^2/2}+o(1)$ by (14). The second ratio equals $1+o(1)$ by (13), since $mM/\sigma=o(1)$. The last factor is
\[
                1-i\frac{r}{(1-r)\sigma}w+o(1)
\]
uniformly there, with bounded coefficient of $w$ by $t\sigma\gtrsim1$. Its odd term integrates to zero. On the full small arc the modulus of the normalized integrand is bounded by
$C(1+|w|)\exp(-c w^2+C(m/\sqrt L)|w|)$, giving uniformly vanishing tails. The remaining arcs are negligible by (16), since $\sigma/(1-r)$ is polynomially bounded in $a$. We obtain
\[
 \boxed{\displaystyle
 c(\lambda)=\frac{r^{a-B} g(r) C_\nu H(r)(1-r)}
                      {\sqrt{2\pi}\,\sigma(t)}(1+o(1)).}           \tag{19}
\]
This is positive eventually. Together (18), (19), the column equality and Section 2 prove the theorem.

## 8. Remaining scope

The input to the approximation is $m^2/L\to0$. When it fails, the estimates here do not show that the first transposition contribution dominates the terms with several nontrivial cycles. No bound on a general partition tail of size comparable to $a$ or $ab$ follows from this argument. The proof also supplies no explicit value of $a_0$ for reducing an arbitrary fixed tail to an enumerated list of pairs.

