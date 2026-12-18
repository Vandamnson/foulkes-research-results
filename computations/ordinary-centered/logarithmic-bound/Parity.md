# The signed errors in a central restriction

This note strengthens [Correction](../conditional-moments/Correction.md) and [Potential, Sections 1–2](../conditional-moments/Potential.md). In [Third](Third.md) assume $d$ integral. Put
\[
 B=\max(1,\max_i|\lambda_i-d|/n),\quad
 F\ge B,\quad w=x/F^2,\quad H\ge\log(2+n+F),\quad w\ge A H,
 \qquad E=w^{-2}+1/n
\]
for sufficiently large absolute $A,H$. Use $\kappa_i$ for the cumulants of $X$ and set
\[
 \beta=\kappa_3/x^{3/2},\quad \gamma=\kappa_4/x^2,\quad
 R=(\gamma-1/x)/24-\beta^2/12,\qquad P_n=(2\pi x)^{-n/2}e^{nR}.
\]
Primes denote the statistics at the child's own mean and rank. Write $Y=n(x'/x-1)$, $V=n(R'-R)$, $p=\Pr(X=0)$ and $\mathbb E_0$ for conditional expectation at $X=0$. Interlacing gives $|x'-x|\le CF^2$ by Potential, so $|Y|\le n/2$ for every child here.

**Proposition.** With $m_1=\gamma/3+1/(6x)-\beta^2/2$,
\[
 \begin{split}
 p\sqrt{2\pi x}&=1+\gamma/8-5\beta^2/24+O(E),\\
 \mathbb E_0 Y&=m_1+O(E),\qquad \mathbb E_0 Y^2=2m_1+O(E),\\
 \mathbb E_0 Y^3&=O(E),\qquad \mathbb E_0 V=O(E),\\
 \mathbb E[\mathbf1_{X=0}P_{n-1}(\mu)/P_n(\lambda)]&=1+O(E).          \tag{1}
 \end{split}
\]
The signed third moment and the signed change of $R$ enter because absolute estimates alone lose a factor of $\sqrt w$.

## 1. Conditioning Lipschitz functions

Here are the absolute estimates used below. By [Transfer, Section 2](../logarithmic-traces/Transfer.md), for any fixed $j\ge1,C_0>0$,
\[
       \mathbb E_0 |Y|^j e^{C_0|Y|}\le C_j w^{-j/2}.
\]
If $U$ on the interlacing box has unit differences bounded by $L$, then with $\sigma=L\sqrt x$ and $U_c=U-\mathbb E U$,
\[
     \mathbb E_0 |U_c|^j e^{c |U_c|/\sigma}\le C_j\sigma^j             \tag{2}
\]
for an absolute small $c>0$ and fixed $j$ (constant functions are immediate). Indeed [Chain, (5)](../balanced-flags/Chain.md) gives the same unconditioned estimate with a larger exponent and with $2j$ in place of $j$ by testing both signs at a constant times $1/\sigma$. On $|Y|>1/4$ the unconditioned probability is $O(e^{-c_1 w})$. Cauchy–Schwarz absorbs $1/p\le C\sqrt x$ on this part for $A$ large, since $x\le C n F^2$. On $|Y|\le1/4$ propagate $\{|U_c|>s\}$ from level zero up to $\lfloor\sqrt x\rfloor$ levels as in Transfer, for $s>2\sigma$. Throughout, $|Y|\le1/2$ and $|U_c|>s/2$ since each edge changes $U$ by at most $L$. The dimension comparison there gives
\[
       \Pr(|U_c|>s,\ |Y|\le1/4\mid X=0)\le C\Pr(|U_c|>s/2).
\]
Integration proves (2), with the trivial bound at smaller $s$.

In particular the proofs of Potential (2)–(4) apply under the present lower bound on $w$. The old power of $H$ in the conditioning step served only to absorb $\sqrt x e^{-c_1w/2}$. With $\widehat b=\kappa'_3/x^{3/2}$ and $\widehat g=\kappa'_4/x^2$ we have
\[
 \begin{split}
 \mathbb E_0[V^2 e^{C_0|V|}]&\le C(w^{-3}+n^{-2}),\\
 \mathbb E_0\left[(\widehat b-\beta)^2+(\widehat g-\gamma)^2+
                              (x'/x-1)^2\right]&\le C/n^2.         \tag{3}
 \end{split}
\]
For the first use $L=C/(F w^2)$ for $nR'$ and the bound on the unconditioned mean from Potential. For the second the unit differences are at most $C/(nFw^{3/2}), C/(nFw^2), C/(nFw)$, respectively, and the ordinary mean errors are $O(1/n)$ or smaller by the cumulant calculation there.

## 2. Parity after extracting the central level

Use the exact expressions of Third. For a function $g(u)$ write
\[
 \mathcal I(g)=\frac1{2\sqrt{2\pi}}
       \sum_{\epsilon=\pm1}\int_{-\pi\sqrt x}^{\pi\sqrt x}
                                      g(\epsilon+i y)\,dy .
\]
Both lines separately with normalization $1/\sqrt{2\pi}$ give the **same** central coefficient times $\sqrt{2\pi x}$ for transforms of the integer variable $X$. Averaging the lines lets us cancel odd terms without moving individual meromorphic approximations across the origin.

On $|y|\le\delta\sqrt w$ with a sufficiently small fixed $\delta$, [Contour](../logarithmic-traces/Contour.md) gives
\[
  \log f(u)=(1-a)u^2/2+\beta u^3/6+\gamma u^4/24+
                   \delta_5 u^5/120+O(w^{-2}(1+|u|)^6),
          \qquad \delta_5=\kappa_5/x^{5/2},\quad a=1/n .
\]
Use degrees $1,2,2,3$ for $\beta,\gamma,s=1/x,\delta_5$, respectively. A term of degree $j$ has size $O(w^{-j/2})$ before its dependence on $u,v$. Expand exponentials through degree three. In any expression with bounded coefficients in $a$, setting explicit $a$ to zero and replacing $1-a$ in this Gaussian by one costs $O(1/n)$ after integration. Apply this rule **after** removing the negative power of $a$ in Third (4).

For details of the error control, expand also
\[
       J(u)=2/u+s u/6+O(s^2 |u|^3),\qquad
       \frac{2}{J(u)-J(v)}
             =\frac{uv}{v-u}
         \frac{\operatorname{sinhc}(u/(2\sqrt x))\operatorname{sinhc}(v/(2\sqrt x))}
              {\operatorname{sinhc}((v-u)/(2\sqrt x))},
          \qquad \operatorname{sinhc}(z)=\sinh(z)/z .
\]
The analytic factors on the right are even in $1/\sqrt x$. Use $|v|=1/4$ for evaluations at zero. Thus $|u|,|v|,|u-v|$ are bounded below by absolute constants. The expansion of each expression through degree three has an error bounded by
$C E(1+|u|)^C e^{-c y^2}$ when it includes the factor $f(u)$ or its derivatives. Indeed the terms in the exponent beyond $u^2/2$ are bounded by $C+y^2/4$ on a slightly larger segment by reducing $\delta$, so Taylor's exponential remainder and the displayed series give this bound. Cauchy's estimate on fixed small circles gives the corresponding derivative estimates, extending the segment slightly and decreasing the Gaussian constant. This argument applies to products and the finite derivative orders in Third. Outside the segment, Contour (5) on a neighborhood of the integration lines gives exponentially small $f(u)$ and derivatives as in Correction. All hyperbolic coefficients, including the reciprocal difference by its displayed formula, and integration lengths are bounded by fixed powers of $n,F$ there. Choose $A$ large enough to make the total outer error $O(E)$. Extending the resulting Gaussian integrals to infinite lines has the same allowed cost.

Each degree-$j$ term in $f(u)f(v)$ has parity $(-1)^j$ under simultaneous negation of $u,v$. Each differentiation flips parity and each $J$ is odd. Therefore the product formula and all the operators for $\Phi_i$, $i\le3$, preserve this rule, including the explicit splitting off of $G$ in Third. After evaluation at $v=0$, $\mathcal I$ kills every odd degree. The integrated zeroth through third powers of $D/(nx)$ at $X=0$, with mass normalized as above, consequently have the form
\[
              c_0+c_1\beta^2+c_2\gamma+c_3/x+O(E)                  \tag{4}
\]
with absolute constants. Conditional normalization by $\mathcal I(f)=1+O(1/w)$ preserves the form by expansion of its reciprocal. The exact relation
$Y=\frac n{n-2}(2-1/n-D/(nx))$ at $X=0$ gives (4) for $\mathbb E_0 Y^i$, $i\le3$. The terms of degrees zero and two in the first three quantities of (1) are precisely the calculations in Correction, Sections 1–2. There the surviving Gaussian integrals are of polynomials and have the same values on both lines. This proves those formulas with the improved error.

## 3. Signed change of the correction

Expanding the rational expression for $R'$ about $x'/x=1,\widehat b=\beta,\widehat g=\gamma$ and using (3) gives
\[
 \mathbb E_0 V=\mathbb E_0\left[
    n(\widehat g-\gamma)/24-\beta n(\widehat b-\beta)/6+
       Y(-2\gamma/24+1/(24x)+3\beta^2/12)\right]+O(1/n).
\]
All second derivatives are bounded since $x'/x\ge1/2$ and the normalized cumulants are bounded. Write
\[
     W(u,v)=\frac{2}{J(u)-J(v)}
                 (\partial_u-\partial_v)(f(u)f(v)),\qquad
     L_i=\frac{\mathcal I(\partial_v^i W(u,0))}{(1-a)\mathcal I(f)} .
\]
Derivatives precede evaluation. The conditional mean of $X_2$ given a central child is zero. The exact product formula therefore gives
\[
 \begin{split}
 n\mathbb E_0(\widehat b-\beta)&=L_3,\\
 n\mathbb E_0(\widehat g-\gamma)&=L_4-
  3n\left[(1-1/(n-1))^2\mathbb E_0(1+Y/n)^2-(1-1/n)^2\right]\\
                              &=L_4-6\mathbb E_0 Y+O(1/n).
 \end{split}
\]
Here the entire product term cancels in the raw moment difference, leaving exactly the factor $a/(1-a)$ before multiplication by $n$. Thus no approximation error is multiplied by $n$. In $\beta L_3$ the odd derivative is accompanied by an odd-degree factor. In $L_4$ the derivative order is even. The parity argument of Section 2 proves (4) for $\mathbb E_0 V$ as well.

## 4. Determining the remaining coefficients

For both $\mathbb E_0Y^3$ and $\mathbb E_0V$, the absolute estimates already give $O(w^{-3/2}+1/n)$. This forces all four coefficients of (4) to vanish, as can be checked using the following three sequences. Let $n=k^4$ and take $k$ parts $c n$ for each $c$ in the indicated list, then pad with zeros. The mean is integral. With $F=B$, $w\asymp k$ and
\[
\begin{array}{c|ccc}
 \text{list}&\lim k\beta^2&\lim k\gamma&\lim k/x\\ \hline
 (1)&4+1/2&6+1/2&1/2\\
 (2)&4+1/6&6+1/6&1/6\\
 (2,1)&81/32&31/8&1/8
\end{array}
\]
Indeed, writing $U_c=c(c+1)$, the limits of $x/k,\kappa_3/k,\kappa_4/k$ are $\sum U_c,\sum U_c(2c+1),\sum U_c(6U_c+1)$ by the power sums in Potential. To see the leading terms explicitly, replacing the initial staircase entries gives
$\sum_c((c+1/2)^j-2^{-j})$ in $(S_j-S_j^0)/(k n^j)$ for $j=2,3,4$ before centering. Subtraction of the mean contributes $-\sum_c c/4$ for $j=3$ and zero for $j=2,4$ in the limit. In the fourth cumulant the squared second sum term contributes $-2\sum U_c$ after division by $k$, using $S_2^0=n(n^2-1)/12$. This yields the table. Taking limits first forces $c_0=0$. Multiplying by $k$ then gives a homogeneous system with determinant $3/16$. This proves the remaining signed moment estimates.

## 5. Multiplying the two factors

On the full child box,
\[
 (1+Y/n)^{-(n-1)/2}
     =1-Y/2+Y^2/8-Y^3/48+
           O\big(e^{C|Y|}((|Y|+Y^2)/n+|Y|^4)\big).
\]
The conditional expectation of the remainder is $O(E)$. Multiplying by $\exp((1-1/n)V)$ changes the conditional expectation by $O(E)$. Indeed the linear term alone uses the signed estimate, the quadratic remainder uses (3) and the mixed term is bounded by $C w^{-1/2}(w^{-3/2}+1/n)$ by Cauchy–Schwarz with the exponential moments. For the quadratic remainder with the Gaussian factor one may use (2) at fourth order and the first bound of Section 1. Thus the conditional mean of the product is $1-m_1/4+O(E)$. Multiplying by $p\sqrt{2\pi x}$ gives $1+R+O(E)$, and the remaining factor $e^{-R}$ proves the last line of (1).

