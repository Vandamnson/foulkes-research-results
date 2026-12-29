# Growth at a near-rectangular kernel of the adjacent transfer

Research draft of 29 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. Statement

Let $b=a+1$ be even, $b\ge4$. Move $d$ boxes from the last row of $(b^a)$ to the first. Write
$$
 \lambda=(b+d,b^{a-2},b-d),\qquad 0\le d\le b,\qquad
 S_{b,d}=[s_\lambda]h_a[h_b],\qquad T_{b,d}=[s_\lambda]h_b[h_a].
$$
At $d=b$ the [one-letter transfer](../adjacent-kernel/Proof.md#1-what-fails) kills a nonzero highest vector for every such $b$. The [one-deficit proof](../one-deficit/Comparison.md#1-moving-boxes-out-of-the-last-row) gives the ordinary inequality for this and much more general shapes. Here we quantify the multiplicity available in the target.

**Theorem 1.** If $b\ge8$ and $3\le d\le b$, then
$$
                            T_{b,d}\ge 2S_{b,d}.
$$
For $d=0,1,2$ there is equality of the two multiplicities. The smaller widths are tabulated in Section 5. Uniformly for even $b\ge d$ as $d\to\infty$,
$$
             \log T_{b,d}\sim \tfrac32\zeta(3)^{1/3}d^{2/3},
                \qquad \log S_{b,d}=O(\sqrt d).                       \tag{1}
$$
In particular at $b=d=20$ the source multiplicity is $136$ and the target multiplicity is $5722$.

Sections 2 and 3 give a coefficient formula and prove (1). Sections 4 and 5 give the explicit comparison by an independent family of binary covariants and finite integer certificates.

## 2. The exact character

Write $p_{\ge2}(d)$ for the number of partitions with all parts at least two, including the empty partition. By the [matrix model](../one-deficit/Comparison.md#2-the-two-multiplicities-on-matrices), the source counts degree $d$ symmetric polynomials in $a$ centered scalars. Removing the first elementary symmetric function leaves a polynomial ring on degrees $2,\ldots,a$. Thus
$$
                 S_{b,d}=p_{\ge2}(d)-\mathbf 1_{\{d=b\}}.              \tag{2}
$$

We allow an arbitrary partition $\alpha\vdash d$ of length at most $b-2$ in place of the first-row increment. Add its parts to the first rows and subtract $d$ from the last row. Write $T_{b,\alpha}$ for the corresponding target coefficient. Use an alphabet $X$ of size at least $\ell(\alpha)$ and at most $b-2$. For a graded vector space with character $Y$ write $\operatorname{Sym}[Y]$ for the character of the full symmetric algebra. Then, with $\delta=b-d$,
$$
 T_{b,\alpha}=[s_\alpha(X)u^0](1-u^{\delta+1})
       \operatorname{Sym}[u^{-1}X]\prod_{i\ge2}\prod_{j=-1}^i
                  \operatorname{Sym}[u^j h_i(X)].                      \tag{3}
$$
All formal extractions are finite in fixed $X$ degree.

Indeed the matrix model for the target uses $b$ sites of net degree one. By the determinant twist and duality in the cited model the positive alphabet has two letters $x,y$ with desired weight $(b,d)$, the negative alphabet $X$ has desired type $\alpha$, and the column character is trivial because $b$ is even. With $U_l=\operatorname{Sym}^l\mathbb C^2$, the [harmonic model](../harmonic-products/Algebra.md#1-harmonic-realization) gives the character

$$
 \prod_{z\in X}(1-xz)(1-yz)\,
    \operatorname{Sym}^b\left[\sum_{i\ge0}U_{i+1}\,h_i(X)\right].       \tag{4}
$$
Here the factors outside the symmetric power impose the bilinear relations by the Koszul character formula. At $X$ degree $d$, fix $m$ sites with $i>0$, so $m\le d$. Removing the $b-m$ remaining sites removes $U_{b-m}$. The other factors including the relations have binary degree $d+m$. Write $c_j$ for their weight of second exponent $j$, with coefficients in symmetric functions of $X$. On multiplying back by $U_{b-m}$, the difference at second exponents $d,d-1$ telescopes to
$$
                   c_d-c_{d-b+m-1}=c_m-c_{m-\delta-1}
$$
by symmetry. This is the required two-row multiplicity. To extract it, set $x=1$, $y=u$ and multiply by $u^{-1}$ per nonempty site, then take the constant term after multiplying by $1-u^{\delta+1}$. The two site factors with $i=1$ and shifted exponents $0,1$ cancel the relation factors. This proves (3).

For a single negative letter, denoted by $z$, formula (3) becomes
$$
 T_{b,d}=[z^du^0]\frac{1-u^{\delta+1}}{1-zu^{-1}}
                \prod_{i\ge2}\prod_{j=-1}^{i}\frac{1}{1-z^iu^j}.        \tag{5}
$$
Hereafter define $T_{b,d}$ for auxiliary odd $b\ge3$ by (5) alone. This is the symmetric harmonic count of (4), irrespective of the parity twist required for an actual ordinary coefficient. We will use this auxiliary count to construct multipliers.

## 3. The leading growth constant

For the product
$$
 R(z,u)=\prod_{i\ge2}\prod_{j=-1}^i(1-z^{i+j}u^j)^{-1}
$$
let $H_{n,\ge h}$ count the terms of cost $n$ (the $z$ exponent) with $u$ exponent at least $h$, with multiplicity. Let $H_n=[z^n]R(z,1)$, using zero for negative costs. In (5) the factor $(1-zu^{-1})^{-1}$ must contribute the entire surplus of the $u$ exponent. Consequently
$$
                 T_{b,d}=H_{d,\ge0}-H_{d-\delta-1,\ge-\delta-1}.       \tag{6}
$$
The difference from $H_d-H_{d-\delta-1}$ comes only from negative $u$ exponents. We will see that this is an exponentially small relative error on the $d^{2/3}$ scale.

At each cost $k\ge1$ the number of colors in $R(z,1)$ is
$$
                  k+2-\max(2,\lceil k/2\rceil)=k/2+O(1).
$$
Indeed $\max(2,\lceil k/2\rceil)\le i\le k+1$. In particular there is one generator of cost one. Removing it gives
$$
    J(z)=(1-z)R(z,1),\qquad
    [z^d]J(z)\le H_d-H_{d-\delta-1}\le H_d .                           \tag{7}
$$
Put $A=\zeta(3)/2$, where $\zeta(3)=\sum_{\ell\ge1}\ell^{-3}$. Both $R(z,1)$ and $J(z)$ have log coefficient asymptotic
$$
                      3(A/4)^{1/3}d^{2/3}.                             \tag{8}
$$

Here is an elementary proof. Write $G(z)$ for either product and $a_k$ for its number of colors at $k$. For $t\downarrow0$ set
$$
  F(t)=\log G(e^{-t})=\sum_{\ell\ge1}\ell^{-1}
                                 \sum_{k\ge1}a_k e^{-t\ell k}.
$$
For $j=0,1,2$,
$$
                 t^{2+j}(-1)^j F^{(j)}(t)\longrightarrow (j+1)!\, A.
$$
Indeed $v^{2+j}\sum_{k\ge1} k^j a_k e^{-vk}$ tends to $(j+1)!/2$ by a Riemann sum and stays bounded for all $v>0$, giving the summable majorant $C\ell^{-3}$. The upper coefficient bound follows from $[z^d]G\le \exp(td+F(t))$ at $t=(2A/d)^{1/3}$.

For a lower bound use the probability law on $n$ proportional to $e^{-tn}[z^n]G$. Its mean and variance are $-F'(t)$ and $F''(t)$. Fix $0<\varepsilon<1/4$ and set $t=(2A/((1-\varepsilon)d))^{1/3}$. The mean is $(1-\varepsilon+o(1))d$ and the variance is $O(d^{4/3})$. Hence some $n$ between $(1-2\varepsilon)d$ and $(1-\varepsilon/2)d$ has probability at least $1/(2d)$ for large $d$. Use fixed generators of costs two and three to fill $d-n\ge2$. Multiplication is injective on monomials. Thus $[z^d]G\ge\exp(F(t)+t(1-2\varepsilon)d)/(2d)$. Letting $\varepsilon\downarrow0$ proves (8).

For the omitted negative powers, give a term of exponent $j$ in $u$ an extra weight $e^{-tj/2}$. The total omitted from the two terms of (6) is at most
$$
                       2e^{td}R(e^{-t},e^{-t/2}).
$$
Now $t^2\log R(e^{-t},e^{-t/2})\to A'=2\zeta(3)/5$. Indeed the corresponding inner sum at $v=t\ell$ is
$$
          \sum_{i\ge2}e^{-vi}\sum_{j=-1}^i e^{-3vj/2}.
$$
After multiplication by $v^2$ it tends to $\int_0^\infty e^{-x}\int_0^x e^{-3y/2}\,dy\,dx=2/5$. The $j=-1$ terms give $O(v^{-1})$ before multiplication as $v\downarrow0$, and the smallest tilted cost is $1/2$, so the scaled inner sum stays bounded also for large $v$. Again use the majorant $C\ell^{-3}$.

Taking $t=(2A'/d)^{1/3}$, the error has upper log bound $(3(A'/4)^{1/3}+o(1))d^{2/3}$. Since $A'<A$, equations (7) and (8) prove, for some absolute $\eta>0$,
$$
          T_{b,d}=(H_d-H_{d-\delta-1})(1+O(e^{-\eta d^{2/3}}))
$$
uniformly in $\delta\ge0$. This gives the first part of (1). For the second, the unrestricted partition product at $z=e^{-t}$ has logarithm $\sum_{\ell\ge1}(\ell(e^{\ell t}-1))^{-1}\le t^{-1}\sum_{\ell\ge1}\ell^{-2}$. Take $t=d^{-1/2}$ in the coefficient upper bound for (2). For $d\ge6$ the count in (2) is positive even after discarding the single-part partition, by using the parts $2,d-2$.

## 4. Independent harmonic covariants

Use two positive letters $x,y$ and one negative letter $z$. Set
$$
 E=\bigoplus_{e\ge1} U_e z^{e-1},\qquad
 \mathcal R=\operatorname{Sym} E,
$$
and denote a single generator by square brackets. Its site count is one. The operators $\partial_x\partial_z,\partial_y\partial_z$ on $E$ extend by derivations $L_x,L_y$ on $\mathcal R$. As in the [harmonic products proof](../harmonic-products/Algebra.md#2-a-product-inequality), their common kernel is a subalgebra, and in site count $b\ge3$ its character is (4). In particular the highest lines of type $(b,d)$ there have dimension $T_{b,d}$.

For auxiliary variables $t=(t_1,t_2)$, put
$$
 f_e(t)=\frac{[(xt_1+yt_2)^e z^{e-1}]}{e!(e-1)!},
        \qquad F(t)=\sum_{e\ge1} f_e(t).
$$
Then $L_x F=t_1 F$, $L_y F=t_2 F$. Thus every coefficient of $F(t)F(-t)$ is harmonic, as is every coefficient of $f_1$. Write $C_{2i+2}$ for the part of degree $2i+2$, $i\ge1$. It uses two sites and has negative degree $2i$ (the exponent of $z$).

The coefficients of all these forms and of $f_1$ are algebraically independent. To see this, fix a finite initial list. At stage $i$ the new variables are the coefficients of $f_{2i},f_{2i+1}$. The differential in those variables is
$$
                  2 f_2\,\delta f_{2i}-2 f_1\,\delta f_{2i+1}.
$$

At $i=1$ this differentiates $f_2^2-2f_1f_3$. The displayed map is onto for relatively prime $f_1,f_2$. Modulo the linear form $f_1$, the first summand spans the one-dimensional graded quotient, and the second fills the ideal in degree $2i+2$. The full Jacobian is block triangular and surjective, proving independence.

For binary forms $P,Q$ let $(P,Q)_j$ be their transvectant, obtained by applying
$$
               (\partial_{t_1}\partial_{s_2}
                         -\partial_{t_2}\partial_{s_1})^j
$$
to $P(t)Q(s)$ and setting $s=t$. The operator commutes with $\mathrm{SL}_2$ by the determinant identity. At equal degrees $j$ it is a nondegenerate pairing, since each monomial pairs just with its complementary monomial, with a nonzero coefficient.

Set $D=(C_4,f_1^2)_2$, a binary quadratic, and define
$$
        I_{i,h}=(C_{2i+2},\, C_4 D^h f_1^{2i-2-2h})_{2i+2},
                    \qquad i\ge1,\quad 0\le h<i.                       \tag{9}
$$
Each is a harmonic $\mathrm{SL}_2$ invariant. Its site count and $z$ degree both equal $2(i+1+h)$, since $D$ uses four sites and two negative letters. Thus it transforms by the determinant to the power $2(i+1+h)$ on the positive letters.

The $I_{i,h}$ are algebraically independent. For $i=1$ the self-pairing of the quartic is nonconstant. For $i\ge2$ work over the field of the coefficients of $f_1,C_4$. The forms paired with $C_{2i+2}$ in (9) are linearly independent, since after a common factor their ratios are the successive powers of the nonconstant rational function $D/f_1^2$.

For example $f_1=t_1$ and $C_4=t_2^4+t_1^4$ give $D$ proportional to $t_2^2$. Nondegeneracy now gives independent linear functions on the new variables at each $i$. This proves the assertion with the initial invariant included.

There are $\lfloor k/2\rfloor$ such generators of site count $2k$, since $\lceil k/2\rceil\le i\le k-1$. Write
$$
                  A_m=[t^m]\prod_{k\ge1}(1-t^k)^{-\lfloor k/2\rfloor}.
$$
At $d=2m$ these products give at least $A_m$ independent balanced harmonic invariants. At $d=2m+7$ multiply by one fixed nonzero harmonic vector of type $(7,7)$ on seven sites, which exists by $T_{7,7}=3$ from (5). This auxiliary space uses the symmetric site character. For an explicit vector let $\omega$ be a primitive cube root of unity. The degree-six part in $t$ of $F(t)F(\omega t)F(\omega^2t)$ is
$$
             B=3f_1^2 f_4-3f_1 f_2 f_3+f_2^3 .
$$
It is harmonic since $1+\omega+\omega^2=0$. The transvectant $((B,C_6)_5,f_1^2)_2$ is balanced on seven sites. At $f_1=t_1,f_2=t_2^2,f_3=f_4=0,f_5=t_1^4t_2$ the inner pair is $(t_2^6,-2t_1^5t_2)_5$, a nonzero multiple of $t_2^2$, so the final value is nonzero.

Multiplication is injective in $\mathcal R$. At any $b\ge d$ multiply also by $[x]^{b-d}$, which raises the first part and preserves harmonicity. The same argument works with the entire vector space at $d$ sites. Thus for the indicated $d\ge3$,
$$
         T_{b,d}\ge T_{d,d}\ge A_m,\qquad d=2m\ \text{or}\ 2m+7.       \tag{10}
$$

## 5. An effective comparison

We give the details of a recurrence proof so that no analytic error term in Section 3 is needed to establish the finite threshold. Let $p(n)$ count all partitions and set
$$
          B_m=[t^m](1-t)^{-1}\prod_{k\ge1}(1-t^k)^{-2}.
$$
Then $p(n)\le B_{\lfloor n/2\rfloor}$. Indeed pad a partition of $n$ to length $2h\ge n$ and take the distinct nonnegative integers $\lambda_i+2h-i$.

Let $h+s$ of these numbers be even and the remaining $h-s$ odd. Split by parity, take integer halves rounding down and subtract the respective staircases down to zero. This gives two partitions $\rho,\sigma$ with
$$
                  n=2(|\rho|+|\sigma|)+s(2s-1).
$$
The size of the pair recovers $s$ since $s(2s-1)$ is injective on the integers. Reversing the process recovers the original partition. The pair has size at most $\lfloor n/2\rfloor$, giving the bound.

**Lemma 2.** For $m\ge180$ we have $A_m\ge2 B_{m+3}$.

Write
$$
          a_j=\sum_{i\mid j}i\lfloor i/2\rfloor,\qquad
          b_j=1+2\sum_{i\mid j} i .
$$
Logarithmic differentiation gives $m A_m=\sum_{j=1}^m a_j A_{m-j}$ and likewise for $B,b$. The following are finite integer checks in [bounds.py](bounds.py).
$$
 \begin{aligned}
           A_m&\ge2 B_{m+3} && (180\le m\le359),\\
           B_{363}&\ge 10\cdot364\sum_{i<183} B_i,\\
           \sum_{j=1}^{60}(2b_j-a_j)_+&=167 .
 \end{aligned}
$$
For $j>60$ the last summand is zero. Indeed only divisors $i\le7$ give positive contributions to $\sum_{i\mid j}i(4-\lfloor i/2\rfloor)$, totaling at most $50$, and $i=j$ more than offsets this and the extra two. Also $B_n/(n+1)$ is nondecreasing, by expanding two cost-one factors as $(1-t)^{-2}$ and observing this monotonicity for each shift with nonnegative coefficient.

Now let $m\ge360$ and assume the lemma below $m$ down to 180. Apply the recurrence restricted to $j\le m-180$ and use $b_j\le1+j(j+1)$ to get
$$
 \begin{aligned}
 \frac{mA_m}{2}
    &\ge\sum_{j=1}^{m-180}a_j B_{m+3-j}\\
    &\ge(2(m+3)-167)B_{m+3}
                         -2(m+4)^2\sum_{i<183}B_i\\
    &\ge(2(m+3)-167-(m+4)/5)B_{m+3}\ \ge\ m B_{m+3}.
 \end{aligned}
$$
This proves Lemma 2.

For either value of $d$ in (10) we have $p(d)\le B_{m+3}$. The remaining checks are
$$
 \begin{aligned}
             A_m&\ge 2 p_{\ge2}(d)
                    &&(96\le m<180,\ d=2m\text{ or }2m+7),\\
             T_{d,d}&\ge2p_{\ge2}(d) &&(9\le d\le198).
 \end{aligned}
$$
The first uses [the integer recurrence](bounds.txt) and the second uses [direct product expansion](coefficients.py) in (5). For the latter, initialize $a(0,0)=1$ and all other entries to zero. For each factor $(1-z^iu^j)^{-1}$ in the denominator expansion, including $(i,j)=(1,-1)$, add $a(n-i,h-j)$ to $a(n,h)$ in increasing $n$ through 198. Only $|h|\le n$ can contribute. Then $T_{b,d}=a(d,0)-a(d,-\delta-1)$ for the computed degrees. The ranges cover all $d\ge9$ by (10).

For $b=4,6,8$ the [same calculation](coefficients.txt) gives the following lists in order from $d=0$ to $d=b$.

| $b$ | $S_{b,d}$ | $T_{b,d}$ |
|---:|---|---|
| 4 | 1, 0, 1, 1, 1 | 1, 0, 1, 1, 1 |
| 6 | 1, 0, 1, 1, 2, 2, 3 | 1, 0, 1, 2, 4, 3, 4 |
| 8 | 1, 0, 1, 1, 2, 2, 4, 4, 6 | 1, 0, 1, 2, 5, 7, 12, 12, 12 |

For $d<8$ pass from eight sites to higher widths using multiplication by $[x]$. The source is unchanged. At $d=8$ the source increases to seven, so use $T_{10,8}=38$ from (5) before passing to higher widths. At $d\le2$ the second extracted coefficient in (5) vanishes for every $b\ge4$ since $\delta+1>d$, giving equality throughout. This completes the proof.

Formula (3) allows many upper rows, but the scalar count (6) and Theorem 1 specialize to one. Neither the size of the kernel in that family nor the unrestricted ordinary Foulkes conjecture is determined by the estimate.
