# First correction to the Gaussian transfer factor

Use [Radial](Radial.md) and assume $d$ integral. Put $F\ge B_n(\lambda)$, $w=x/F^2$, $H\ge\log(2+n+F)$, $w\ge A H$ for a sufficiently large absolute constant. Let $K(z)=\log Z(z)$ near zero and set
\[
    \beta=K^{(3)}(0)/x^{3/2},\quad \gamma=K^{(4)}(0)/x^2,\quad
    R=\frac{\gamma-1/x}{24}-\frac{\beta^2}{12},\quad
    G_n(x)=(2\pi x)^{-n/2}.
\]
The cumulants are those of one weight coordinate. By [Contour](../logarithmic-traces/Contour.md), $|\beta|\le C/\sqrt w$, $|\gamma|\le C/w$ and $R=O(1/w)$. These estimates also hold for a width upper bound by shrinking the disk in the coefficient estimates.

**Proposition.** With $Y=n(x'-x)/x$ and $E=w^{-3/2}+1/n$,
\[
 \begin{split}
  \Pr(X=0)\sqrt{2\pi x}&=1+\gamma/8-5\beta^2/24+O(E),\\
  \mathbb E(Y\mid X=0)&=\gamma/3+1/(6x)-\beta^2/2+O(E),\\
  \mathbb E(Y^2\mid X=0)&=2\gamma/3+1/(3x)-\beta^2+O(E),\\
  \mathbb E\left[\mathbf1_{X=0,\ |Y|\le n/2}
                     G_{n-1}(x')/G_n(x)\right]&=1+R+O(E).           \tag{1}
 \end{split}
\]
In particular the first moment is half the second moment to this precision. Terms of size $1/n$ are left in the error.

## 1. Fourier extraction on a shifted line

Integrate the identities in Radial on the line $z=1/\sqrt x+i\theta$ for $-\pi\le\theta\le\pi$, with normalized angular measure. Since $X$ is integral the integral extracts the coefficient at zero. This line avoids poles in individual terms. Write $u=z\sqrt x$ and $P(u)=K(u/\sqrt x)$. On $|\theta|\le\delta/F$ for sufficiently small fixed $\delta$ the cumulant estimate of Contour gives
\[
 P(u)=\tfrac12(1-1/n)u^2+\beta u^3/6+\gamma u^4/24+
                                 O(w^{-3/2}|u|^5).
\]
The first two derivatives of the error satisfy the same bound with the powers reduced by the order of differentiation. Throughout this interval $|Z(z)|\le C e^{-c|\Im u|^2}$ by reducing $\delta$. Derivatives in $u$ through order four obey that same estimate times a fixed polynomial in $1+|u|$. The integral outside this interval can be discarded in (1). Indeed apply (5) of Contour with half the angular cutoff, also at negative real parts by taking the determinant-twisted dual. On a complex neighborhood of radius $c'/F$ of the outer segment, the bound is $e^{-c'' w}$ for $|Z|$ itself after reducing $c'$ by the real estimate $Z(t)\le e^{Cxt^2}$. Cauchy gives $C_j F^j e^{-c''w}$ for the derivatives of order $j\le4$. The functions $h,h'$ are bounded there by $C F,C F^2$ on the segment. By $x\le C nF^2$ and $w\ge AH$ the total contribution after all normalizations is $O(E)$ for large enough $A$.

For the remaining calculations, replacing $e^P$ by
\[
       e^{u^2/2}\big(1+\beta u^3/6+\gamma u^4/24+
                                              \beta^2u^6/72\big)
\]
costs at most $C E$ after integration in $\Im u$, even with multiplication by any fixed polynomial in $|u|$. This follows from the Taylor remainder for the exponential, since the correction to $u^2/2$ has modulus at most $C+\tfrac14|\Im u|^2$ on a sufficiently small fixed disk in $zF$. Extending the Gaussian integrals to the full vertical line has exponentially small cost. With the normalization $\sqrt{2\pi x}$ the integrals of $e^{u^2/2}u^j$ equal $0$ for odd $j$ and $(-1)^k(2k-1)!!$ for $j=2k$, by shifting the entire Gaussian back to the imaginary axis. This proves the first line of (1).

## 2. The variance increment

At $X=0$ the exact relation is
\[
                Y=\frac{n}{n-2}\left(2-\frac1n-\frac{D}{nx}\right).
\]
For the calculation let $B=2-D/(nx)$ and $J=\partial_z K(z)$. On the central segment the generating functions of $B$ and $B^2$, divided by $Z$, equal respectively
\[
 \begin{split}
      &2-hJ/x+O(n^{-1}(1+|u|)^C),\\
      &(2-hJ/x)^2+
                \frac{h^2\partial_z J+2hh'J-2x h'}{x^2}
                          +O(n^{-1}(1+|u|)^C).
 \end{split}                                                       \tag{2}
\]
To see this substitute (1) of Radial, using $Z''/Z=J^2+\partial_z J$. Terms with an extra $1/n$ are bounded as displayed since $|u|\ge1$, derivatives in $z$ cost at most $\sqrt x$ apiece times a polynomial, $|h|\le C\sqrt x$ and $|h'|\le C x$. The factor $c/n^2$ in the exact last term is $x(1-1/n^2)$.

Use $h=2/z+z/6+O(z^3)$, $h'=-2/z^2+1/6+O(z^2)$ and $J=\sqrt x P'(u)$. The two expressions in (2) simplify, up to $O(E(1+|u|)^C)$, to
\[
 \begin{split}
     &-\beta u-(\gamma/3+1/(6x))u^2,\\
     &\beta^2 u^2+2\gamma/3+1/(3x).
 \end{split}
\]
In the fraction of the second line of (2), the terms in $1/u^2$ and $\beta/u$ cancel up to the allowed $1/n$ error. The constant terms from the expansion of $h$ contribute $(2/3-1/3)/x$. Multiply by the Gaussian expansion in Section 1. For the first moment the cross term $-\beta^2u^4/6$ integrates to $-\beta^2/2$. For the second, $\beta^2 u^2$ integrates to $-\beta^2$. Division by the normalized mass $1+O(1/w)$ changes these answers by $O(E)$, as does replacing $B$ by $Y$ at $X=0$. This proves the two conditional formulas.

## 3. Transfer

The proof of [Transfer, Section 2](../logarithmic-traces/Transfer.md) gives the conditional tail
\[
             \Pr(|Y|>t\mid X=0)\le C e^{-c w\min(t^2,t)}
\]
at all $t\ge0$. It follows by integration that $\mathbb E[|Y|^3e^{C_0|Y|}\mid X=0]\le C w^{-3/2}$ for any fixed $C_0$ and sufficiently large $w$. On $|Y|\le n/2$ the factor $(1+Y/n)^{-(n-1)/2}$ equals $1-Y/2+Y^2/8$ up to $O((|Y|+Y^2)/n+|Y|^3e^{C_0|Y|})$. The tail outside the truncation is harmless for these polynomial moments. Thus its conditional truncated expectation is
\[
           1-\tfrac18(2\gamma/3+1/(3x)-\beta^2)+O(E).
\]
Multiplying by the normalized point mass in (1) gives $1+R+O(E)$.

