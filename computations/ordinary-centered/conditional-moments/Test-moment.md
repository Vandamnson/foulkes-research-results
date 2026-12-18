# Transferring the extreme-part test under balanced restrictions

This proves the extra moment bound needed to control width. Use [Two](Two.md), with integral mean $d$, $H\ge\log(2+n+F)$, $w\ge A H^{4/3}$ and $n\eta^3\ge w$. Recall that $x/F^2=w$ and the actual width may be up to $(1+\eta)F$. Put $\mathcal E=w^{-3/2}+1/n+\eta/w$. The corrected potential $P$ is that of [Potential](Potential.md).

**Proposition.** With $Y=n(x'-x)/x$ for the first child $\mu$ after removing $X$,
\[
    \mathbb E\left[\mathbf1_{X=0,\ |Y|\le n/2}
                 \frac{P_{n-1}(\mu)}{P_n(\lambda)}
                                \frac{M_\mu}{M}\right]
                              =1+O(\mathcal E).                    \tag{1}
\]
The test moments $M,M_\mu$ are at the fixed $t$ of Section 2 of Two. The error is uniform for both signs of the test, by duality.

## 1. Reduction to three Fourier coefficients

In the first three lines of (1) of [Correction](Correction.md) replace the joint law of the first child by the law with density $M_\mu/M$. We will show that the same answers hold up to $O(\mathcal E)$. This suffices for the proposition. Indeed the last line of Correction then follows with the same accuracy, since the absolute third-moment bound there still applies up to a constant by (2) of Two. Likewise the absolute cost of inserting $\exp((n-1)(R'-R))$ in Section 2 of Potential is unchanged up to a constant. All those absolute estimates use the unweighted probability of the central level times $\sqrt{2\pi x}$, which is bounded.

Equivalently we need the integrals of $Z(z,t)$ and both quantities in (1) of Two, divided by $M$ and with the latter two divided also by $nx,(nx)^2$ respectively. The integration is on $z=1/\sqrt x+i\theta$ and multiplied by $\sqrt{2\pi x}$ as in Correction. Indeed these are the coefficients at $X=0$ under the density $e^{tX_2}/M$. Since $D$ depends only on the first branching label, the density on the first child is $M_\mu/M$.

## 2. Scaling the operators

Let $u=z\sqrt x$, write $D_u$ for differentiation, and define
\[
    T=\frac{\partial_t}{n\sqrt x},\qquad
    h_0=\frac{h(z)}{\sqrt x},\qquad
    g=\frac{h(z-t)}{\sqrt x},\qquad e=\frac{h(t)}{\sqrt x}.
\]
In differential expressions below $M$ is divided out **after** all differentiations. Put
\[
       \mathcal A=\frac A{nx}=h_0(D_u+T)-gT+
                     n^{-1}(D_u^2+(g-h_0)D_u),\qquad
       \mathcal B=\frac B{n^2 x}=T^2+(1-1/n)eT+n^{-2}eD_u .
\]
The second moment operator in (1) of Two, scaled by $(nx)^2$, is exactly
\[
 \begin{split}
 \mathcal A^2+n[\mathcal A,\mathcal B]
 &-2 h_0'\left(n^{-2}D_u^2+n^{-1}D_uT+
                    1-n^{-2}-\mathcal A/n-\mathcal B\right)\\
 &-(1-2/n)h_0''\big((1-1/n)D_u+T\big) .                             \tag{2}
 \end{split}
\]
Here primes on $h_0$ are $u$ derivatives. These identities follow by direct substitution, including the $n$ in front of the commutator.

The derivatives of the transform admit the representation
\[
    M^{-1}D_u^a T^b Z(z,t)=
       \mathbb E_t\left[R_0^b D_u^a
                  \left(e^{-\frac{n}{n-1}u R_0}\psi_\omega(u)\right)\right],
      \qquad
    \psi_\omega(u)=\mathbb E_\omega
          e^{u(X_1-\text{child mean})/\sqrt x},                     \tag{3}
\]
where $X_1$ inside $\psi_\omega$ denotes the uncentered weight coordinate of the child. This is branching off $X_2$ followed by the remaining coordinate. For $\omega$ the mean differs from the original by $-X_2/(n-1)$. Formula (3) entails no differentiation of the tilted probability itself.

On $|\theta|\le\delta/F$, with $\delta$ fixed sufficiently small, the functions $\psi_\omega$ and their first four $u$ derivatives are bounded by
\[
                C(1+|u|)^C\exp(-c|\Im u|^2)
\]
uniformly by the proof of Correction, since the variance and width estimates hold on all these children. We will call a contribution negligible if it is bounded by $C\mathcal E$ times such an envelope, possibly with changed absolute constants. On the rest of the integration line the bound from Contour (5), applied to the child with a fixed smaller angular cutoff and width bound $3F$, gives exponentially small integrals even with the required derivatives. Indeed the child width may be much less than $F$, but the bound of Diameter at angular distance $\delta/F$ is still $e^{-c_\delta w}$ using the upper bound $3F$, and the rectangle argument uses a side length comparable to $1/F$. The denominators at $z-t$ cost at most $C F$ for $h$ and $C_j F^{j+1}$ for its derivatives since $t\asymp1/F$ and $1/\sqrt x=o(1/F)$. Thus the same outer-segment estimate as in Correction applies to every term.

## 3. Dropping the smaller terms

On the central segment $h_0$ and its first two derivatives are bounded since $|u|\ge1$. For orders $a+b\le2$ we have
\[
 |D_u^a T^b g|\le C n^{-b} w^{-(1+a+b)/2},
                    \qquad |T^b e|\le C n^{-b} w^{-(1+b)/2}.
\]
In (3) a single $T$ on the transform gives a bound $C\eta/\sqrt w$ times the envelope by (3) of Two. Two or more give $C\eta/w$ times the envelope. Consequently with
\[
                           \mathcal A_0=h_0(D_u+T)
\]
we may replace $\mathcal A$ by $\mathcal A_0$ in the first moment and $\mathcal A^2$ by $\mathcal A_0^2$ in (2) with negligible error. Every omitted term has either $1/n$ or a factor from $g$ multiplying a derivative containing $T$, including when a derivative hits a coefficient.

For clarity, in $n[\mathcal A,\mathcal B]$, coefficients of $\mathcal A$ that depend on $t$ involve $g$. When $T^2$ acts on such a coefficient the single-derivative term costs $O(1/w)$ after the factor $n$ and still has a $T$ on the transform. The double derivative costs $O(1/n)$ or less. When $eT$ acts on a coefficient the cost is $O(w^{-3/2})$. When a $T$ in $\mathcal A$ hits $e$ the resulting term with the factor $n$ has coefficient $O(1/w)$ and a remaining $T$, or an extra $n^{-2}$. Interactions with $n^{-2}eD_u$ have at least $1/n$ left. All constant-coefficient derivatives commute. This proves that the commutator contribution is negligible. Also $\mathcal B Z/M$ itself is negligible by the same derivative bounds. Hence the first two operators reduce to
\[
             \mathcal A_0,\qquad
              \mathcal A_0^2-2 h_0'-h_0''(D_u+T).                  \tag{4}
\]

## 4. Removing the shift

In (3) the combination $D_u+T$ differentiates $\psi_\omega$, with one extra term $-R_0/(n-1)$ from differentiating the exponential and including the factor $R_0$ supplied by $T$. The extra term is negligible. In the square of $\mathcal A_0$ it also differentiates $h_0$ in the ordinary way. Therefore (4) acts, up to negligible terms, as the **single-variable** operators
\[
                     h_0D_u,\qquad
                (h_0D_u)^2-2h_0'-h_0''D_u                         \tag{5}
\]
on $\psi_\omega$ alone, with the exponential in (3) left outside. The same operators are the leading terms for the untilted transform by (1) of Radial, as $h_0''=-h_0h_0'$. The zeroth operator is one in both cases.

In each of these three expressions we may now replace $\psi_\omega$ by the original centered transform $Z(z,0)$ inside the tilted expectation. Indeed the two log expansions in the common variable $u$ have quadratic, cubic and quartic coefficients differing by at most a constant times
\[
           |v-1|+1/n+|b_3-\beta|+|b_4-\gamma|
\]
in the notation of Two. Each higher remainder and its first two derivatives cost at most $C w^{-3/2}(1+|u|)^5$. Interpolation of the exponents, which have the same Gaussian envelope, and (3) of Two give the asserted negligible bound, including the two derivatives. The exponential outside has bounded modulus because $\Re u=1$.

It remains to remove this outside exponential. Its quadratic remainder after the linear term is bounded by $C|u|^2 R_0^2$ on this line, with expectation $O(\eta/w)$ times $|u|^2$. The linear term is a constant multiple of $u\mathbb E_t R_0$ with $\mathbb E_t |R_0|\le C\eta/\sqrt w$. At leading order each operator in (5) applied to the original transform gives a constant times $e^{u^2/2}$, with constants $2,4$ respectively. This follows by inserting $h_0=2/u$ and $Z=e^{u^2/2}$. The error in each case, including the zeroth operator, is at most $C w^{-1/2}$ times the Gaussian envelope by the expansion in Correction. The integral of $u e^{u^2/2}$ on the full vertical line vanishes and the omitted tails are exponentially small. Thus the linear term also costs only $O(\eta/w)$ in the integral. This proves the three comparisons of Section 1, hence (1).

