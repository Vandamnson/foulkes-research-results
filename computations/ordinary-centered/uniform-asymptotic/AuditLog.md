# Audit of the logarithmic variation argument

I checked logarithmic-bound/Third, Parity and Tilt, together with conditional-moments/Radial, Two, Correction, Potential §§1–2 and Test-moment. I found no critical error in these arguments. Here are my independent checks and some small clarifications.

## 1. Third moment and parity

At the two-coordinate specialization the mixed Weyl numerator is a constant times
$(\partial_z-\partial_t)(L(z)L(t))$. Its prefactor after replacing $L$ by $Z$ times the power of $2\sinh$ is proportional to $1/(h(z)-h(t))$. Differentiating that power supplies $(n-1)(h(z)-h(t))/2$, and $t\to0$ fixes the constant. This reproduces Third (1) including the sign and factor two.

For the child variance, $(n-1)n\,\mathbb E(X_2^2\mid\mu)=n(n-2)x'+nX^2/(n-1)=c-D+X^2$. This yields Third (2). The second radial operator in Two follows by retaining $t$ as a separate argument throughout the remaining-variable Taylor expansion of $C_0 L_z$. Translation invariance converts the derivative sum over those variables to $-\partial_z-\partial_t$, yielding exactly the mixed term $2h'(z) Z_{zt}$ in $C_0L_z$. The constant Taylor term gives $A(C_0 f)|_0$, while $L_tL_z$ restricts to $BAZ$, explaining the commutator sign. Scaling gives Third (3) without additional rank factors.

The dangerous explicit $n$ in (4) cancels exactly before approximation. The evaluation of $\partial_v^2 f(v)$ at zero is $1-a$, so $a^{-1}(1-\partial_v^2)((Lf)(u)f(v))|_0=(Lf)(u)$. The remainder in $\Phi_2$ is visibly divisible by $a$ as a finite operator expression for fixed $f,J$. Poles at $v=0$ in individual coefficients cause no problem if one extracts Taylor coefficients by integrating the whole expression on $|v|=1/4$ before making further estimates.

On the central contour $u=\pm1+iy$ the circle for $v$ stays separated from every pole of $J(u-v)$ and the reciprocal difference. The latter equals $uv/(v-u)$ times the ratio of three even hyperbolic sinc functions. Through degree three the parity bookkeeping is exact. In particular $A_*,B_*$ preserve simultaneous parity, $J''\partial$ does likewise and the operators $1-\partial_v^2$ and $\partial_u^2-1$ do also. An odd remaining degree integrates to zero on the pair of lines, even when individual summands would have poles preventing a contour shift through zero. The central Taylor remainders after fixed-order Cauchy differentiation are uniformly polynomial times Gaussian by shrinking the initial angular window. The outer lines and their fixed-size neighborhoods in the rescaled variables give $O((nF)^C e^{-cw})$ by Contour and Diameter. This is absorbed at large $A$.

Independently expanding with $J=2/u+u/(6x)+\cdots$ gives
$$
 \mathbb E_0Y=\gamma/3+1/(6x)-\beta^2/2+O(E),\qquad
 \mathbb E_0 Y^2=2\gamma/3+1/(3x)-\beta^2+O(E).
$$
The $\beta^2$ coefficient of the first line comes from $-\beta u$ times $\beta u^3/6$. The sign of the $1/x$ coefficient in the second line follows from $2/3-1/3$. After averaging the Gaussian potential the surviving factor is $1-m_1/4+O(E)$. The normalized central mass contributes $1+\gamma/8-5\beta^2/24+O(E)$. The product has precisely correction $R$.

For $V$, writing $r=x'/x$, the function multiplied by $n$ in its definition is
$$
 \widehat g/(24r^2)-1/(24xr)-\widehat b^2/(12r^3)-R.
$$
Its linearization gives the coefficients of Parity §3, with mean remainder $O(1/n)$. Passing from fourth raw moments to cumulants costs exactly the displayed difference of squared child and parent variance factors. In particular $n$ multiplies no uncontrolled Fourier error. Both signed quantities in §4 admit expansions in $1,\beta^2,\gamma,1/x$ with absolute coefficients. For the proposed three test lists the limiting triples are $(9/2,13/2,1/2),(25/6,37/6,1/6),(81/32,31/8,1/8)$, of determinant $3/16$. The absolute estimates kill the constant and the remaining three coefficients successively.

## 2. Conditioning and the tilt

The estimate on conditional Lipschitz functions follows by propagating through the first $\lfloor\sqrt x\rfloor$ adjacent weight levels. With $|Y|\le1/4$ initially the total drift of $Y$ is $O(1/\sqrt w)$ and the cross traces stay comparable to $nx$. The ratio loss per step is at most $2t/x$ at level $t$, accumulating only a fixed factor. This justifies (2) of Parity uniformly for $w\ge AH$. For $|Y|>1/4$ the old Cauchy–Schwarz proof costs $O(\sqrt x e^{-cw})$, harmless with sufficiently large $A$. The bounds from Potential §1 use the ordinary variance martingale, $\mathbb E c_3'=(1-3/m^2-2/m^3)c_3$, and an $O(x^2/n^2)$ ordinary bias for the fourth cumulant. These suffice for (3) in Parity. The shift of the mean under one deletion is $O(F)$, so all centered power sum changes used in Tilt are $O_j((nF)^j)$, including the dropped entry.

The fifth cumulant formula follows by inserting $h_5=S_5/5+S_2S_3/6$ and subtracting the product of the quadratic and cubic coefficients in the logarithm. The resulting difference of fifth cumulants in the parent normalization is $O(w^{-5/2})$. In the scaled operator commutator the coefficient involving $g$ always occurs in $g(n^{-1}D_u-T)$. The $n e T g$ multiplier has size $O(w^{-3/2})$, but the remaining derivative gives either $1/n$ or $\eta/\sqrt w$. This is precisely why the unweighted $w^{-3/2}$ remainder is absent. All other commutator terms have the stated $1/n+\eta/w$ bound. In the last shift the leading linear term integrates against $u e^{u^2/2}$, giving zero, and its next term gains the extra factor $w^{-1/2}$.

For the change of density, the rank-one flag coupling in Marked §2 bounds $M_\mu/M$ by an absolute constant, after subtracting the same determinant on both parent and child. Inserting $\eta m u_i$ in the child's exponential majorant increases one coefficient by $\eta m$, so the shifted Dirichlet estimate still costs $O(m\eta^2+w/\eta)=O(m\eta^2)$. The child centered moment before insertion is at least one. Jensen gives the desired tilted mean bound on $u_i$, and adding a box changes the common-center log moment by $O(\eta/F)$. Exponentiating on the interval with fixed upper endpoint $\log C$ then gives the claimed $L^2$ estimate using the conditional Lipschitz result. This is compatible with the regime $\eta\sqrt w<1$ as well as its complement.

## 3. Reproduction and external checks

Both logarithmic-bound/reproduce.py and conditional-moments/reproduce.py passed with --numeric, including the manifests (145 and 131 files), the product and third moment test on 1,996 labels, 4,047 radial rows, 1,408 two-coordinate tests and 1,197 cumulant rows. Numerical convergence supports the expansions. The asymptotic uniformity requires proof.

I verified the logarithmic Sobolev input in [Meckes, Theorem 5.16](https://case.edu/artsci/math/mwmeckes/elizabeth/Haar_book.pdf#page=158). The stated constants for the Hilbert–Schmidt metric on SU$(n)$ and U$(n)$ are $2/n$ and $6/n$. The bounded-width end uses [Liu, Theorem A, page 1](https://hexagonmath.org/pdf/2612.05492v3#page=1), which states the required comparison for any fixed bounds on both $(b-a)/\log a$ and $E/(a\log a)$. I checked the statement and hypotheses only. This review does not verify the entirety of Liu's paper.
