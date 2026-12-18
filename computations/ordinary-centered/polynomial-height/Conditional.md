# Conditioning on the secondary count

Use the settings of [Axis](Axis.md) and [Secondary](Secondary.md). This note proves
\[
 M_{n,f}\ \ge\ \exp(-a^{o(1)})\,z^{-n}u^{-m}v^{-\nu}P_f(z,1,u,v)>0 .            \tag{1}
\]
If $w\ge c\log a$ with fixed $c>0$, then for some $\delta>0$ depending only on $c,\eta$,
\[
 \begin{aligned}
  \frac{M_{n+1,f}-M_{n,f}}{M_{n,f}}
       &= u^{n+1} C_+(v)(1+O(a^{-\delta})),\\
  \frac{M_{n,f+1}-M_{n,f}}{M_{n,f}}
       &= u^{f+1} C_0(v)(1+O(a^{-\delta})).
 \end{aligned}                                                       \tag{2}
\]
The changes keep $\mu=(m,\nu)$ fixed. The estimates are relative to each increment even when both are exponentially small compared to $M_{n,f}$. The count radius is allowed to approach one at any rate consistent with [Axis, (1)](Axis.md).

## 1. Exact split

With the polynomial Vandermonde on $V$ write $\ell=(l_2,\ldots,l_d)$ and
\[
 \mathcal L(A)=[U^m V^\ell]\,\Delta(V) F(U,V)A,\qquad
              F(U,V)=(1-U)\prod_i (1-V_i)(1-V_i/U).
\]
This accounts for every first-row and second-row cross factor. The fixed first letter is one. The lower exponents are $m$ and $\ell$, since the powers in $\prod_i(1-V_i/U)$ are left inside the series. Let $H_j=[Z^j]H_f(Z,U,V)$. Then
\[
               M_{n,f}=\sum_{j=0}^n\mathcal L(G_f(n-j;U) H_j).
                                                                    \tag{3}
\]
For the site increment, at $0\le j\le n$ put $l=n-j$. The factor $G_f(l)$ becomes
\[
       G_f(l+1)-G_f(l)=G_f(l)\,
                           U^{l+1}\frac{1-U^f}{1-U^{l+1}}.          \tag{4}
\]
There is also the single term $\mathcal L(H_{n+1})$. For the degree increment simply use $[Z^j]H_f(R_{f+1}-1)$ in place of $H_j$ in (3). This marks at least one mode at the new layer, including its pure axis mode. These are identities before any contour estimates.

Choose $\tau=\min(\eta,c)/100$ for (2), or $\tau=\eta/100$ for (1) alone, and $e=\tau/1000$. The central window is $|j-J|\le a^{1/2+e}$. By (1) of Axis it is contained in $[0,n]$ eventually. The integer $h$ and $L=g-J$ are as there.

## 2. Real normalization and tails

Use the scalar
\[
            \mathcal E=z^{-n}z^h G_f(h;u) H_f(z,u,v)
                                      u^{-m}v^{-\ell} .
\]
In the central window the real count and pure factors satisfy
\[
 z^{-j}G_f(l;u)=z^{-n}z^h G_f(h;u)(1+O(a^{-\eta/2}))
\]
by (5) of Axis. The same bound there with loss $\exp(a^{o(1)})$ applies for all $j\le n$.

The absolute sum of terms outside the window in (3) is bounded by $\mathcal E\exp(-a^e/2)$. Use real radii in the coefficient formula, $|G_f(l;U)|\le G_f(l;u)$ by positivity, and the tilted tail estimate (2) of Secondary. All Weyl factors cost at most $\exp(a^{o(1)})$. The same holds for the cap increment after division by $u^{f+1} C_0(v)$ using the last assertion of Secondary. For the count increment divide by $u^{n+1} C_+(v)$, with inverse bounded by $\exp(a^{o(1)})$ since $n p=a^{o(1)}$. The multiplier in (4) has modulus at most $2/(1-u)$ on the torus. For $j=n+1$ the omitted pure power is replaced by one, which divided by $z^h G_f(h;u)$ costs at most a polynomial by (6) of Axis. This index is outside the window. Thus the same tail estimate suffices in each calculation.

Within the central window use the count circle of radius $z$ for extracting $H_j$, not for the pure axis. Taking principal angles $\phi,\psi,\theta$ in the count, axis and secondary directions, use [Secondary, (1)](Secondary.md) with the short letters set to zero, bounding their modes by the real values. Keep only
\[
     |\sqrt a\,\phi|,\ |a^{3/2}\psi|\le R,\qquad
       |\theta_i|\max_{k\in I}s_k\le R\quad (i\in I),\qquad
                         R=a^{\tau/24}.
\]
Here $I$ runs over the main secondary clusters defined below. Outside this box the loss is at least $R^2a^{-o(1)}$ in log, as the scales in each cluster are comparable. Use the real bound on $G_f$ and the same multiplier bounds as above. For the layer the absolute ratio to $u^{f+1}C_0(v)$ is bounded by $a^{o(1)}$ on the full torus by geometric summation. These discarded terms are negligible after summation and division by the main normalizations.

## 3. Central integrals

Use the main and short secondary split from Section 2 of Secondary. The variables to integrate locally are the count, axis and main secondary variables. Write $y=(\phi,\psi,\theta)$ for these angles and $D=\partial_{\log u}$. The real precision matrix is
\[
           \mathcal H=(\log H_f)''_{\rm main}
                    +(D^2\log G_f(h;u))\,e_U e_U^T .               \tag{5}
\]
The first term includes count and axis, taking derivatives with the short letters fixed at $r$. Its scaled eigenvalues are between $a^{-o(1)}$ and $a^{o(1)}$ by Secondary. The added coefficient is nonnegative and at most $a^{3+o(1)}$ by Section 3 of Axis. Define
\[
            \chi=(\mathcal H^{-1})_{ZZ}=a^{-1+o(1)},\qquad
            \mathcal G=(2\pi)^{-\dim(\mathcal H)/2}(\det\mathcal H)^{-1/2}.
\]
In particular $|\log\mathcal G|\le a^{o(1)}$.

For clarity the real exponent with inverse monomials removed has linear phase
\[
    i(J-j)\phi+i\{ D\log G_f(l;u)-D\log D_f(z,u)+d-1\}\psi.
\]
Indeed the main secondary slopes equal the integer exponents $\alpha$ exactly. The $d-1$ compensates for leaving the second-row cross factors in $F$. By (7) of Axis the second part is $O(a^{-\eta/2})$ on the box. Equations (5) and (7) there and the bounds on the third derivatives permit using $G_f(h)$ for the pure quadratic term while retaining $G_f(l;u)$ for the real value. The errors from this quadratic replacement and the pure cubic term are at most
\[
                   a^{-1/2+e+o(1)}R^2+a^{-1/2+o(1)}R^3 .
\]

To handle close secondary rows, apply the complex division of [Alternation, Sections 1–2](../growing-height/Alternation.md) just to the main secondary variables. The scales are $s_i=\sqrt{a x_i}$ here with $x_i$ the corresponding entries of $v$. Group log radii at distance at most $10a^{\tau/12}\max(s_i^{-1},s_j^{-1})$ by connected components. The scales agree to relative $o(1)$ in each group since the minimum main scale is $a^{\tau/2-o(1)}$. Also $\Delta(x)\ge\exp(-a^{o(1)})$ by the distinct integer secondary slopes, using the Hessian bounds of Secondary on any segment interchanging two log radii closer than $a^{-20}$. The short factors are in $\mathcal A$ of (3) there.

More explicitly, extend the local integral after removing the base values of $H_f$ and $G_f(l)$ and the inverse monomials. For the log of $H_f$ subtract its value and its full linear angular term at the displaced main log radii, with $r$ fixed. Retain the displayed real residual phase including $i(J-j)\phi$. For the pure Gaussian polynomial subtract its real log value and its linear angular term. These operations agree with the normalized integrand at the center. They define a holomorphic alternating function of the moving main log radii, using the same cluster box. The upper bounds on the third derivatives from Secondary give a uniform exponent error $O(a^{-\tau/2+o(1)}(a^{\tau/12} R^2+R^3))$ when using the fixed real quadratic form (5).

On the separated product boundaries from the cited division argument, dividing the angular Vandermonde by its value before changing the angles costs a relative error at most $a^{-\tau/24+o(1)}$. The short-extracted amplitude is $\mathcal A_0(1+O(a^{-\tau/5}))$ by (4) of Secondary. For the degree increment it has the additional factor $u^{f+1}C_0(v)$ by (5) there. For the site increment the factor (4) is
\[
                      u^{n+1} C_+(v)(1+O(a^{-10\tau}))
\]
throughout the box. In fact $p j=pJ+O(a^{-1/2+e+o(1)})$, and $pJ=\log C_+(v)+O(a^{-100\tau+o(1)})$ by (8) of Axis. The phase of $U^{l+1}$ is $O(a^{-1/2+o(1)}R)$, and $u^f,u^{l+1}\le a^{-100\tau+o(1)}$ by the price condition and (4) of Axis.

In all three integrals denote the additional factor by $B_*$, using one for (3). After division by the Vandermonde, $\mathcal A_0$ and $B_*$, the remaining integral on the product boundaries equals
\[
         \mathcal G\left(\exp(-\chi(j-J)^2/2)+O(a^{-\tau/50})\right).
                                                                    \tag{6}
\]
Indeed we integrate the real Gaussian from (5) with the single residual Fourier phase $e^{i(J-j)\phi}$. Its absolute value is unchanged. The box tail of the Gaussian is negligible by the scaled eigenvalue bound. The error in parentheses is **additive**, including for the distant indices of the central window. Exact division by the internal linear zeros and the maximum principle as in Alternation give (6) at the original radii. The count angle is real in this procedure even at the displaced secondary points.

## 4. Restoring the sum

The Gaussian sum of the leading terms over the window is $a^{1/2+o(1)}$ because $\chi=a^{-1+o(1)}$ and $e>0$ is fixed. The total additive error is $O(a^{1/2+e-\tau/50})$, which gives a relative power saving. Including all common factors gives for each of the three quantities
\[
 \mathcal E\, \Delta(x)\mathcal A_0 r^\beta\, \mathcal G\, B_*
   \left(\sum_{|j-J|\le a^{1/2+e}}\exp(-\chi(j-J)^2/2)\right)
                    (1+O(a^{-\tau/100})) .
\]
The positive power $r^\beta$ cancels the short inverse monomial included in $\mathcal E$. All common factors other than $\mathcal E$ have absolute logs at most $a^{o(1)}$, by (4) of Secondary and the determinant bounds. This also justifies the earlier tail comparisons. Now (6) of Axis restores $P_f$ in the lower bound, and the difference between the shifted and unshifted powers of $v$ costs at most $\exp(a^{o(1)})$. This proves (1) and (2).

