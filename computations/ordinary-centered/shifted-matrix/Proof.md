# A tail of order $b/s$ by shifting a matrix integral

Research draft of 31 December 2026, developed with OpenAI Codex. Work over $\mathbb C$. Independent mathematical review and formal verification are pending. We use the notation, the elementary estimates and the character formula of [the square-root tail argument](../first-order-torus/Proof.md) (Q). The argument here replaces its common central estimate by a comparison of neighbouring multiplicities.

## 1. Statement

Take $a<b$, $\lambda\vdash ab$ of length at most $a$, padded with zeros. Write
$$
 \begin{gathered}
    S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],\quad
    q=\lambda_1=a+s,\quad g=b-a,\quad t=q-b=s-g\ge2,\\
    \sigma=(q-\lambda_a,\ldots,q-\lambda_1),\qquad
    \theta=(q^g,\sigma),\\
    \theta=(\tau,\beta),\quad \sigma=(\tau',\beta),\qquad
    \ell(\tau)\le s,\quad \ell(\tau')\le t .
 \end{gathered}
$$
Here $\tau,\tau'$ are exactly the first $s,t$ parts, including zeros if needed. Set
$$
      m=\binom{2s-1}s,\qquad m'=\binom{2t-1}t,\qquad
      B=|\beta|=\sum_{i>t}\sigma_i .
$$

**Theorem (proposed).** If
$$
    s\ge40,\qquad a\ge 2^{40}s^4,\qquad
    B\le\min\left(\frac m{64s},\frac b{2^{20}s}\right),
    \tag{1}
$$
then
$$
                 \boxed{\quad T\ge (1+b/m)^{.9999m-m'} S
                             \ge (1+b/m)^{.746m}S .\quad}          \tag{2}
$$
All decimal constants are exact. The two conditions on $s,a$ are stronger than those in Q. At these parameters the assertion includes the entire range of Q and permits substantially larger tails in both signs, for example when $b\le m$. Indeed $\sqrt{b(1+b/m)}/64\le b/(2^{20}s)$ by $1/b+1/m\le2/(2^{40}s^4)$. As in Q, (1) forces $\lambda_1=\lambda_2$, so this is a comparison at the first legal order. For context on asymptotic positivity see [the discussion of Liu's preprints](../growing-excess/Proof.md), §7. No priority claim is intended. The unrestricted ordinary comparison remains open.

### The approach

After splitting off the tail we bound the cost of imposing the remaining highest vector equations by the dimension of their first target. Adding a single tensor factor lets us compare this target to the original space. A partial trace couples the two distributions of highest weights. The paired weights differ by at most $s$ in Euclidean distance. Their distances from the centre, however, can be much larger than the central limit scale.

For the multiplicities at these weights we turn the torus integral of Q into a Fourier integral over real powers and traceless Hermitian matrices. The two Weyl denominators exactly cancel the squared trigonometric Vandermonde after averaging two matrix orbits. We shift the integration domain to the saddle point of the characteristic function on this real vector space. There is no division by small differences of eigenvalues. The resulting estimate changes slowly as the weight moves by $s$. A variance bound secures enough mass in this range, and a radial shift makes remote terms negligible.

## 2. The two spaces and the scalar parameters

Use $U=\mathbb C^s$ and a space $Z$ of dimension at least $\max(1,\ell(\beta))$. Write $F$ for symmetric powers at even $q$ and exterior powers at odd $q$, with $\epsilon=1,-1$ respectively. As in Q §2 put
$$
 \begin{aligned}
 W&=\operatorname{Sym}^s U,\qquad
 E=\operatorname{Sym}^{s-1}U,\qquad n_1=\dim E=\binom{2s-2}{s-1}\ge m/2,\\
 A&=(E\otimes Z)\oplus A_>,\quad
 A_>=\bigoplus_{j=2}^s\operatorname{Sym}^{s-j} U\otimes\operatorname{Sym}^j Z,\\
 Y_{p,k}&=\operatorname{Hom}_{GL(Z)}
 \left(\mathbf S_\beta Z,F^p A\otimes\bigwedge^k(U^*\otimes Z)\right),
 \quad d_{p,k}=\dim Y_{p,k}.
 \end{aligned}
$$
Write $[X]_\tau$ for a multiplicity on $U$. We need only the first two terms,
$$
 T\ge R_0-R_1,\qquad R_k=\sum_{p=0}^B[F^{b-p}W\otimes Y_{p,k}]_\tau .
 \tag{3}
$$
Indeed the space of highest vectors for the two diagonal blocks at weight $(\tau,\beta)$ has dimension $R_0$. On the whole module collect the actions of the upper off-diagonal matrix units in the equivariant map to the same module tensored with $\operatorname{Hom}(Z,U)^*=U^*\otimes Z$. The highest vectors for the two blocks in this target have dimension $R_1$. On the initial highest space the kernel imposes exactly the remaining highest vector conditions. Complementation as in Q (3) identifies its dimension with $T$. The restriction to $p\le B$ follows from the degree in $Z$.

We may assume $S>0$, since the other case gives (2) immediately. Set
$$
 r=b/m,\quad v=r(1+\epsilon r),\quad L=\sqrt{mv},\quad
 h=\frac r{1+\epsilon r},\quad H=(1-\epsilon h)^{-\epsilon},\quad
 \Lambda=1+r,\quad M=\min(b,m),\quad P=s^2 .
$$
Then $M\ge2^{40}s^4$, since already $4^s/(4s+2)\ge2^{40}s^4$ at $s=40$ and the ratio increases. We have $m'/m\le s/(4s-2)\le40/158$. At odd $q$, the source bound of Q (5) gives $a\le m'+B$ and hence $r\le.26$ using $g\le s$. In particular $0<h<1$ in either sign. Directly, or by Q (6),
$$
 \frac\Lambda L\le\frac2{\sqrt M},\qquad
 \frac{\Lambda}{L^2}\le\frac2b,\qquad
 \frac{L^2}{1+v}\ge M/3,\qquad
 M/2\le b^2/L^2\le 2M .                                      \tag{4}
$$
The source estimate from Q (5)–(7) uses only the embedding of the two spaces of mixed factors as $GL(Z)$-modules and the power series for $F^n$, giving
$$
                0<S\le h^{-a}H^{m'}\sum_{p=0}^B h^p d_{p,0}.
 \tag{5}
$$

## 3. From characters to a matrix integral

Let $V_\xi$ be any irreducible rational $GL(U)$-module with decreasing integer highest weight $\xi$ of sum $sp-B$. For $0\le p\le B$ write
$$
  F_p(\xi)=\frac{h^{b-p} H^{-m}[F^{b-p}W\otimes V_\xi]_\tau}
                   {\dim \mathbf S_\tau U\,\dim V_\xi}.
$$
Thus $F_p(\xi)$ is nonnegative. We give a uniform estimate for it. Use $K$ with distribution $\Pr(K=j)=H^{-1}h^j$ on $j\ge0$ for symmetric powers, $j=0,1$ for exterior powers, and write $\phi(u)=\mathbb E e^{iuK}$. This variable has mean $r$ and variance $v$. As in Q (10), $F_p(\xi)$ is the integral of
$$
 e^{-i(b-p)y}\overline{c_\tau(x)}\,c_\xi(x)
                  \prod_\alpha\phi(\psi_\alpha)
$$
against
$$
  \frac{\prod_{i<j}|e^{ix_i}-e^{ix_j}|^2}{s!(2\pi)^s}
                         \,dz\,dx_1\cdots dx_{s-1}
$$
on $[-\pi,\pi]^s$, with $x_s=0$, $c_\xi$ the character divided by dimension, $y=z-\sum_i x_i$, $w=x-\bar x\mathbf1$, and $\psi_\alpha=z+\alpha\cdot w$ for the $m$ weak compositions of $s$ into $s$ parts. This follows by first extracting the power $b-p$ and then applying character orthogonality, since the scalar weights match. Put
$$
            c=2s/(s+1),\qquad Q^2=z^2+c\|w\|^2 .
$$

### Orbital formula

For a list $\gamma$ identify $\gamma$ with its diagonal matrix and write $\gamma_0$ for its traceless part. Set $\delta=(s-1,\ldots,0)$ and $\Delta(x)=\prod_{i<j}(x_i-x_j)$. For Haar probability on $\mathrm U(s)$ put
$$
   I_\xi(x)=\int_{\mathrm U(s)}
          e^{i\operatorname{tr}(x\,D(\xi+\delta)D^*)}\,dD .
$$
Then
$$
        I_\xi(x)=c_\xi(x) I_0(x),\qquad
        |I_0(x)|^2\Delta(x)^2=\prod_{i<j}|e^{ix_i}-e^{ix_j}|^2 .
 \tag{6}
$$
Here $I_0$ means the zero highest weight. For completeness, expand the exponential of $\operatorname{tr}(X D Y D^*)$ for diagonal $X,Y$ with entries $X_i,Y_i$. At degree $l$, decompose the $l$-fold tensor power by Schur–Weyl duality and average conjugation on each Schur module. The result is
$$
       \sum_{\substack{\nu\vdash l\\\ell(\nu)\le s}}
       \frac{f^\nu}{l!}\frac{s_\nu(X)s_\nu(Y)}{s_\nu(1^s)} ,
$$
where $f^\nu$ is the dimension of the Specht module. The expansion of $\Delta(X)e^{\operatorname{tr}X}$ at $X^{\nu+\delta}$ gives
$$
 \frac{f^\nu}{l!}=\det\!\left[\frac1{(\nu_i-i+j)!}\right]
          =\frac{\Delta(\nu+\delta)}{\prod_i(\nu_i+s-i)!}.
$$
The reciprocal is zero at negative factorials. The second equality follows by clearing row denominators, leaving falling factorial polynomials of decreasing degrees. Divide by $s_\nu(1^s)=\Delta(\nu+\delta)/\Delta(\delta)$ and sum. The alternant formula and Cauchy–Binet give the full average
$$
        \frac{\Delta(\delta)\det[e^{X_iY_j}]}{\Delta(X)\Delta(Y)} .
$$
One can truncate the exponential series first and pass to the limit by absolute convergence. Use $X=ix$, $Y=\xi+\delta$ and the Weyl formula to get (6), including negative parts by a scalar shift. All identities extend by continuity.

### Coordinates and displacements

Use the real Euclidean space
$$
  \mathcal H=\mathbb R\oplus\{A=A^*\in M_s(\mathbb C):\operatorname{tr}A=0\},
  \qquad |(z,A)|^2=z^2+\operatorname{tr}A^2 ,
$$
of dimension $P$. Let $dR_s$ be the differential of the $GL_s(\mathbb C)$ action on $\operatorname{Sym}^s U$. For $X=(z,A)$ put
$$
              \mathcal A(X)=z I_m+c^{-1/2} dR_s(A).
$$
At $A=\sqrt c\, w$ the eigenvalues are the $\psi_\alpha$. In a neighbourhood of zero in the complexification set
$$
 f(u)=\log\mathbb E e^{u(K-r)},\qquad
 G(Y)=\operatorname{tr} f(\mathcal A(Y)).
$$
Take the branch at zero. The product of the centred characteristic functions is $e^{G(iX)}$.

Write
$$
  R_*=\frac1{128s\Lambda},\qquad D_*=\frac b{2^{14}s},\qquad
  T_*=\frac{D_*^2}{L^2},\quad A_*=LR_* .
$$
The small ball $Q\le R_*$ lies strictly inside the angle cube since $|x_i|=|w_i-w_s|\le1.1Q$. By (4),
$$
 A_*\ge2^{12}s,\qquad
  2^{11}s^2\le M/(2^{29}s^2)\le T_*\le M/(2^{27}s^2),
 \qquad \sqrt{T_*}/A_*\le 1/64.                               \tag{7}
$$
On this ball substitute (6). The scalar phases from $\bar x$ cancel since $\sum_i(\xi_i-\tau_i)=-s(b-p)$ and the two occurrences of $\delta$ have equal sum. The means contribute $e^{ibz}$, leaving $e^{ipz}$. The remaining Vandermonde is $\Delta(w)^2$. Consequently the contribution of the ball is
$$
 C_s\int_{\mathrm U(s)}
   \int_{|X|\le R_*} e^{G(iX)+i\langle d,X\rangle}\,dX\,dD,
 \quad
 d=\left(p,\ \frac{(\xi+\delta)_0-D(\tau+\delta)_0D^*}{\sqrt c}\right).
 \tag{8}
$$
Here $C_s>0$ depends only on $s$. It is local to this proof, equalling the radial constant of Q §7 divided by the area of the unit sphere in dimension $P$. To see the measure change, take the two independent orbital rotations in (6), and use their relative rotation $D$ and one independent common rotation. Conjugation by the latter fills the Hermitian matrices with the given eigenvalues. The eigenvalue Jacobian is proportional to $\Delta(w)^2$ because the two real off-diagonal infinitesimal rotation directions at $i,j$ each acquire the factor $w_i-w_j$ up to the common scale $\sqrt c$. The change from $x_s=0$ to $\sum w_i=0$ is linear with constant Jacobian. This also shows that for any integrable radial test function $j$ on the whole real angle space,
$$
 \int_{\mathbb R^s} j(Q)\Delta(w)^2\,
                 \frac{dz\,dx_1\cdots dx_{s-1}}{s!(2\pi)^s}
         =C_s\int_{\mathcal H}j(|X|)\,dX.
 \tag{9}
$$
In particular $C_s\ge s^{-5P}$. Use $j(Q)=\exp(-Q^2/2)$ and the box in Q (14) at scale one. On that box $Q^2\le3$ and the ordinary Vandermonde bounds the trigonometric one from above. Thus the left side is at least $s^{-4P}$ and the integral on the right is $(2\pi)^{P/2}$ before multiplication by $C_s$.

## 4. Uniform estimates off the ball

The part of $F_p(\xi)$ outside $Q\le R_*$ has absolute value at most
$$
                   10^{-3} C_s L^{-P}e^{-2T_*}.                  \tag{10}
$$
Indeed the normalized characters have absolute value at most one. Write $\Pi=\prod_\alpha|\phi(\psi_\alpha)|$ and $Q_1=1/(2\sqrt{1+v})$. The last two estimates in Q §7 give
$$
 \begin{array}{ll}
 \Pi\le e^{-.016L^2 Q^2},& 0\le Q\le Q_1,\\
 \Pi\le(1+vQ^2/(160s))^{-m/8},\qquad
 \Pi\le e^{-M/(30720s)},& Q\ge Q_1.
 \end{array}
$$
The first bound holds all the way to zero because the fourth moment bound in Q (11) leaves at least $.4mQ^2$ of the sum of squares on $|\psi_\alpha|\le6Q\le3$, independently of any lower cutoff. For the last two bounds pair the compositions differing by $e_i-e_s$ when some $|x_i|\ge Q/(4\sqrt s)$. Otherwise use $|\psi_\alpha-z|$ of second moment at most $Q^2/8$ and $|z|\ge\sqrt{7/8}Q$ as in Q §7. These estimates use none of the tail restrictions of Q.

Bound the trigonometric Vandermonde by the ordinary one and apply (9), enlarging the domain in real space. In units of $C_s L^{-P}$ the part $R_*<Q\le Q_1$ contributes at most
$$
                   e^{-.008 A_*^2}(\pi/.008)^{P/2}.
$$
For $Q\ge Q_1$ keep half the uniform decay. With $u=LQ$ and $m\ge16P$, monotonicity of $(1+x/n)^n$ gives
$$
  (1+u^2/(160ms))^{-m/16}\le (1+u^2/(2560s^3))^{-P}.
$$
The sphere area is at most $P2^P$ in dimension $P$, by enclosing the unit ball in a cube. Split the radial integral at $\sqrt{2560s^3}$. This part contributes at most
$$
                 e^{-M/(61440s)}\,2^{P+1}(2560s^3)^{P/2}
                   \le e^{-M/(122880s)}
$$
in the same units. Here $\log(2^{P+1}(2560s^3)^{P/2})\le10Ps$ and $M\ge2^{40}s^4$. The two parts give (10) by (7).

## 5. The tilted integral on the matrix space

The norm on the complexification is the ordinary Hermitian norm, and analytic derivatives and the pairing in (8) use complex bilinear continuation. On $|Y|\le 2R_*$ we have
$$
 G(0)=0,\quad G'(0)=0,\quad G''(0)=L^2 I,\qquad
 \|G'''(Y)\|\le128 L^2\Lambda,\qquad
 \|G''(Y)-L^2 I\|\le .05L^2 .                              \tag{11}
$$
For real $X$, the spectral second and fourth moments of $\mathcal A(X)$ are those of Q (11) and the preceding calculation. They are $|X|^2$ and at most $4.5^2|X|^4$ respectively, and the operator norm is at most $s|X|$. Thus on complex arguments $\|\mathcal A(X)\|_{\rm op}\le\sqrt2s|X|$. The Schatten norms of orders two and four are at most $\sqrt m|X|$ and $3m^{1/4}|X|$, respectively. The first follows by splitting the real and imaginary parts, the second by the triangle inequality and $\sqrt2\sqrt{4.5}=3$. The second moment also gives $G''(0)$.

To verify the third derivative, use
$$
   f(u)=\sum_{j\ge1}\epsilon^{j-1} h^j(e^{ju}-1-ju)/j .
$$
We have $\|\mathcal A(Y)\|_{\rm op}\le1/(16\Lambda)$ on the indicated complex ball. Write $h'=h\exp(1/(16\Lambda))$. Then
$$
                  h'<1,\qquad
 \sum_{j\ge1}j^2(h')^j=\frac{h'(1+h')}{(1-h')^3}\le 14v\Lambda .
$$
For the symmetric sign, $1-h=1/\Lambda$ implies $1-h'\ge(7/8)(1-h)$ and $h'\le1.07h$. For the exterior sign, $r\le.26$ gives $h'\le1.07r/(1-r)\le.4$ and $v\Lambda=r(1-r^2)\ge.93r$. This proves convergence and the displayed bound. Differentiate the trace series term by term. In the power of degree $l$ the three differentiated positions give $l(l-1)(l-2)$ ordered choices. For unit directions the trace of each resulting product has absolute value at most $9m\|\mathcal A(Y)\|_{\rm op}^{l-3}$ by the Schatten bounds with exponents $2,4,4$ and the operator norm elsewhere. Summing gives at most $126mv\Lambda$. Integration of the third derivative along the segment from zero gives the last estimate in (11), since $128\Lambda\cdot2R_*=2/s\le.05$.

One further derivative gives, on the same complex ball,
$$
 \|G^{(4)}(Y)\|\le 3072 L^2\Lambda^2 .
$$
Indeed apply the Schatten bound of order four to the four differentiated factors. This costs $3^4m$ and the remaining series is bounded by
$$
 \sum_{j\ge1}j^3(h')^j=\frac{h'(1+4h'+(h')^2)}{(1-h')^4}\le36 v\Lambda^2.
$$
For the symmetric sign the coefficient multiplying $v\Lambda^2$ is at most $1.07\cdot6\cdot(8/7)^4$. For the exterior sign use $v\Lambda^2\ge r$ since $r\le.26$, and bound the coefficient by $1.07\cdot2.76/(.74\cdot.6^4)$.

### A real shift

For each real displacement $|d|\le D_*$ there is a unique solution $y_d$ within the ball $|y|\le 2D_*/L^2$ to
$$
                        \nabla G(y_d)=-d .
$$
Indeed this ball lies in $|y|\le R_*/32$ by (7). The real map $y\mapsto y-(\nabla G(y)+d)/L^2$ is a contraction there by (11) and preserves the ball. We have $|y_d|\le2|d|/L^2$ and $|y_d-y_{d'}|\le2|d-d'|/L^2$. Put
$$
 S_d=G(y_d)+\langle d,y_d\rangle,\qquad
 J_d=\frac{(2\pi)^{P/2}e^{S_d}}{\sqrt{\det(G''(y_d)/L^2)}} .
$$
Then
$$
          -2|d|^2/L^2\le S_d\le0,\qquad e^{S_d}\le J_d\le e^{P+S_d}.
 \tag{12}
$$
The first bounds use $G(y_d)\ge0$ and minimization, the others use (11). If also $|d'|\le D_*$ and $|d'-d|\le s+1$, then
$$
                        |\log J_d-\log J_{d'}|<.01.              \tag{13}
$$
Indeed the change of $S_d$ is at most $2D_*|d-d'|/L^2$ by evaluating the two minima at each other's minimizers. The log determinant term, including the factor $1/2$, changes by at most
$$
     \frac{P}{2}\frac{128\Lambda}{.95}\frac{2|d-d'|}{L^2}
$$
by integrating the log determinant derivative along the segment of the two shifts. Use (4), $D_*=b/(2^{14}s)$ and (1).

### Relative estimates after shifting

Write
$$
               I(d)=L^P\int_{|X|\le R_*} e^{G(iX)+i\langle d,X\rangle}\,dX.
$$
We claim
$$
 \begin{aligned}
       |I(d)-J_d|&\le .01J_d &&(|d|\le D_*),\\
       |I(d)|&\le e^{-T_*/32} &&(|d|\ge D_*/3).
 \end{aligned}                                                  \tag{14}
$$
For any real shift $|y|\le R_*/32$ with $G(y)+\langle d,y\rangle\le0$, the exponent at $ty+iX$, $0\le t\le1$, has real part at most
$$
               G(ty)+\langle d,ty\rangle-.475 L^2|X|^2
                            \le -.475 L^2|X|^2 .
$$
Indeed the first derivative term in the imaginary direction is purely imaginary and the second is bounded by (11), while convexity controls the real segment. In the exponent the linear term is $\langle d,ty+iX\rangle$. Differentiating the integral as $t$ varies converts its derivative to the integral of the directional derivative in $X$ along $y$, times $1/i$. The divergence theorem therefore bounds the change on shifting by
$$
       L^P |y|\,P(5/s)^P R_*^{P-1}e^{-.475 A_*^2}
                        \le 10^{-3}e^{-2T_*}.
$$
For this bound, integrating $e^{-P|X|^2/2}$ on the unit ball bounds its volume by $(2\pi e/P)^{P/2}\le(5/s)^P$. The sphere area is $P$ times the volume. Now $\log P+P\log(5A_*/s)\le .01 A_*^2$ since $A_*/s\ge4096$ and $\log P\le P$. Use (7) for the final comparison.

First take $y=y_d$ and write $H_d=G''(y_d)$. On $|X|\le4s/L$ the shifted exponent is
$$
 \begin{aligned}
 & S_d-\tfrac12 \langle H_dX,X\rangle
          -\tfrac i6 G'''(y_d)[X,X,X]+\mathcal E,\\
 & |\mathcal E|\le (3072/24)\Lambda^2 L^2(4s/L)^4
                  \le 2^{17}s^4/M\le2^{-23}.
 \end{aligned}
$$
The linear part vanishes by the choice of $y_d$. The cubic term need only be small on average. Rescale by $u=H_d^{1/2}X$ and define the symmetric trilinear form
$$
 \mathcal C[u_1,u_2,u_3]=\tfrac16G'''(y_d)
    [H_d^{-1/2}u_1,H_d^{-1/2}u_2,H_d^{-1/2}u_3].
$$
Its norm on unit vectors is at most $128\Lambda/(6\cdot.95^{3/2}L)\le24\Lambda/L$. With $U_0$ a standard real Gaussian in dimension $P$, we have
$$
 \begin{aligned}
 \mathbb E\mathcal C[U_0,U_0,U_0]^2
    &=6\sum_{i,j,k}\mathcal C_{ijk}^2
          +9\sum_i\left(\sum_j\mathcal C_{ijj}\right)^2\\
    &\le15P^2\|\mathcal C\|^2
      \le34560s^4/M<2^{-24}.
 \end{aligned}
$$
Indeed Gaussian integration by parts pairs each coordinate with each possible remaining coordinate in succession. Of the fifteen pairings, six connect the two triples completely and nine connect just one pair across them. For the first sum fix $i,j$ and bound the squared norm of the remaining vector by $\|\mathcal C\|^2$. For the second use the triangle inequality on the sum of the $P$ vectors indexed by $j$. Integrating $|e^{-i\mathcal C[u,u,u]+\mathcal E}-1|\le|\mathcal C[u,u,u]|+e^{2^{-23}}-1$ against the normalized Gaussian on this region thus costs at most $2^{-12}+e^{2^{-23}}-1<.001$, by bounding the absolute cubic moment using the full Gaussian.

On the remaining region the absolute value of the shifted integrand and the Gaussian approximation are each at most $e^{S_d-.475 L^2 |X|^2}$, including the Gaussian extension to all real $X$. In units of $e^{S_d}$ the rescaled upper bound integrates there to at most $e^{-4P}(\pi/.225)^{P/2}<10^{-3}$. Together with (12) and the shift error, this proves the first line of (14).

For the second line take $y=-D_*d/(4L^2|d|)$, without a bound on $|d|$ from above. Then $G(y)\le.525 L^2|y|^2$ by (11), so
$$
            G(y)+\langle d,y\rangle
                  \le(.525/16-1/12)T_*\le-.05T_* .
$$
After shifting, the Gaussian bound gives an integral of absolute value at most $e^{-.05T_*}(\pi/.475)^{P/2}$ in rescaled units. Add the shift error and use (7) to obtain (14).

## 6. Consequences for normalized multiplicities

Put $J_*=C_s L^{-P}$. For $\xi$ a highest weight of sum $sp-B$, call $(p,\xi)$ near when every displacement $d$ of (8) satisfies $|d|\le D_*/2$. We claim the following.

* For any $(p,\xi)$ with $\sup_D |d|\le D_*$,
$$
 .98 \int J_d\,dD\le F_p(\xi)/J_*
                  \le1.02\int J_d\,dD .                           \tag{15}
$$
In particular, if $p<B$, $(p,\xi)$ is near and $\xi'$ is a decreasing integral highest weight with $\|\xi-\xi'\|\le s$ in Euclidean norm with $\sum_i\xi'_i=s(p+1)-B$, then
$$
                           F_p(\xi)\le 2F_{p+1}(\xi').             \tag{16}
$$
* For every pair outside the near range,
$$
                           F_p(\xi)\le 2J_* e^{-T_*/32}.           \tag{17}
$$
* Define $\mathcal F_p(Y)$ for a nonzero rational $GL(U)$-module $Y$ of scalar weight $sp-B$ as the dimension-weighted average of $F_p(\xi)$ over its irreducible constituents, counted with multiplicities. Then for $Y=Y_{p,0}\ne0$,
$$
                      \mathcal F_p(Y)\ge\tfrac12 J_* e^{-T_*/64}. \tag{18}
$$

To prove (15), combine (8), (10), (12) and (14), noting $J_d\ge e^{-2T_*}$ in this range. The two displacements for the same $D$ in (16) differ by at most $s+1$. Hence the new displacement has length at most $D_*$ and (13) applies pointwise, giving (16).

The complement of $\tau$ in $(q^s)$ has size $st+B$. Therefore
$$
   \|\tau_0\|\le st+B,\quad\|\delta_0\|\le s^{3/2},\quad
   B\le D_*/64,\qquad s^2+2s^{3/2}\le D_*/1024
$$
by (1). Varying $D$ in (8) can change $d$ by at most $2\|(\tau+\delta)_0\|\le D_*/6$. On a pair outside the near range all displacements thus have length at least $D_*/3$. This proves (17) from (10) and (14).

Finally take $\xi$ from $Y_{p,0}$ with probability proportional to dimension including multiplicity. By the character variance estimate in Q §6, a random weight of $Y_{p,0}$ on a traceless diagonal of norm one has variance at most $4B+8B^2/s^2$. That estimate concerns the module itself and uses only $p\le B$. By Q (16) on each constituent this variance is the average of
$$
       \frac{\|\xi_0\|^2+\sum_i(s+1-2i)\xi_i}{s^2-1}.
$$
The linear sum is nonnegative for decreasing $\xi$. Hence
$$
      \mathbb E\|\xi_0\|^2\le 4s^2 B+8 B^2
                                     \le D_*^2/500,
$$
using $D_*\ge 2^{26}s^3$. With probability at least $1-14^2/500>.6$ we thus have $\|\xi_0\|\le D_*/14$. For each such constituent, all rotations give
$$
 \frac{|d|}{D_*}\ \le\
  \frac1{64}+\frac{1/14+1/64+1/1024}{\sqrt{80/41}}<\frac1{12}
$$
by the bounds above, $p\le B$ and $c\ge80/41$. In this range $J_d\ge e^{-T_*/64}$ by (12). Apply (15) to these constituents and use nonnegativity on the others to obtain (18).

## 7. Coupling a single crossing to an added factor

We show for $0\le p<B$ that
$$
 \begin{aligned}
 [F^{b-p}W\otimes Y_{p,1}]_\tau
      \ \le\ \frac{3sB}{h(n_1-B)}
               [F^{b-p-1}W\otimes Y_{p+1,0}]_\tau .
 \end{aligned}                                                   \tag{19}
$$
For a partition $\mu$, let $\bar\mu=\mu$ in the symmetric case and $\bar\mu=\mu'$ in the exterior case, where $\mu'$ denotes transpose. Put
$$
 C_{\nu,l}=\operatorname{Hom}_{GL(Z)}\left(
     \mathbf S_\beta Z,\ \mathbf S_{\bar\nu} Z\otimes F^l A_>\right).
$$
By Cauchy or dual Cauchy and then Pieri, the relevant decompositions are
$$
 \begin{aligned}
    Y_{p+1,0}
       &=\bigoplus_{|\nu|+l=p+1}
                      \mathbf S_\nu E\otimes C_{\nu,l},\\
    Y_{p,1}
       &=\bigoplus_{|\nu|+l=p+1}
                \bigoplus_{\mu\nearrow\nu}
              U^*\otimes\mathbf S_\mu E\otimes C_{\nu,l}.
 \end{aligned}                                                   \tag{20}
$$
The notation $\mu\nearrow\nu$ means addition of one box. For the second line tensor the $GL(Z)$-factor for $\mu$ with $Z$ before extracting the type $\beta$. Transposition preserves the one-box relation. The dimension bound $|\nu|\le B<n_1$ ensures the indicated $\mathbf S_\nu E$ do not vanish. If the $\bar\nu$-type survives on $Z$, so do all its predecessors.

### The coupling

Fix an edge and nonzero $C=C_{\nu,l}$ in (20). Let
$$
   V=\mathbf S_\mu E\otimes C,\qquad
   V^- = U^*\otimes V,\qquad V^+=\mathbf S_\nu E\otimes C .
$$
There is a joint distribution of irreducible highest weights $\xi$ from $V^-$ and $\xi'$ from $V^+$, each with its dimension-weighted distribution, such that $\|\xi-\xi'\|\le s$.

Indeed in $E\otimes V$ project orthogonally to $\mathbf S_\nu E\otimes C$ by $P_\nu$, using the one-box Pieri decomposition for $GL(E)$ on the first two factors. The $U(s)$ action is diagonal throughout, and $P_\nu$ commutes with it. Tracing out $E$ gives
$$
         \operatorname{tr}_E P_\nu
             =\frac{\dim\mathbf S_\nu E}{\dim\mathbf S_\mu E}\, I_V,
$$
since the projection acts trivially on $C$, and the partial trace on $\mathbf S_\mu E$ commutes with the full unitary group of $E$. For an isotypic projection $Q_\alpha$ on $V$ and an isotypic projection $Q'_{\xi'}$ on $E\otimes V$, the numbers
$$
  \frac{\operatorname{tr}\big(P_\nu(I_E\otimes Q_\alpha)Q'_{\xi'}\big)}
       {\dim V^+}
$$
are nonnegative. Indeed $Q'_{\xi'}$ commutes with the other two projections and on its image the trace is that of a product of two positive projections. Summing over either index and using the partial trace shows the marginals are exactly the distributions for $V$ and $V^+$. Nonzero mass implies $\xi'$ occurs in $E\otimes V_\alpha$. Likewise $V^-=U^*\otimes V$ couples to the same law on $V$ by its direct sum decomposition. Take these couplings conditionally independently given $\alpha$. Pieri gives $\xi'$ by adding $s-1$ boxes to $\alpha$, and the dual one-box rule gives $\xi$ by removing a box, allowing a last coordinate of $-1$. Thus the Euclidean distance is at most $s$.

By (16) on near pairs and (17) elsewhere this gives
$$
                 \mathcal F_p(V^-)\le
              2\mathcal F_{p+1}(V^+)+2J_* e^{-T_*/32}.             \tag{21}
$$
The error is absolute, so (18) will be used on the entire positive module.

### Summing the inequalities

For $j=|\nu|\ge1$, the dimension formula and the one-box branching rule give
$$
     \sum_{\mu\nearrow\nu}
          \frac{\dim \mathbf S_\mu E}{\dim \mathbf S_\nu E}
       =\sum_{\mu\nearrow\nu}
          \frac{j f^\mu}{(n_1+\operatorname{ct}(\nu/\mu)) f^\nu}
       \le\frac{B}{n_1-B}.
$$
Here $\operatorname{ct}$ is column minus row. The ratio formula follows by dividing the dimension and factorial formulas in §3 at rank $n_1$, and $\sum_{\mu\nearrow\nu}f^\mu=f^\nu$ by deleting the last entry of a standard tableau. Multiply (21) by $\dim V^-$ and sum (20). Since $\dim U^*=s$, this gives, for $Y_{p+1,0}\ne0$,
$$
 \begin{aligned}
 d_{p,1}\mathcal F_p(Y_{p,1})
 &\le \frac{sB}{n_1-B}\,d_{p+1,0}
          \left(2\mathcal F_{p+1}(Y_{p+1,0})+2J_*e^{-T_*/32}\right)\\
 &\le \frac{3sB}{n_1-B}\,d_{p+1,0}\mathcal F_{p+1}(Y_{p+1,0}).
 \end{aligned}
$$
In the second line use (18) and (7). Interpret a dimension times an average on a zero module as zero. If $Y_{p+1,0}=0$ the negative module also vanishes by (20). Undoing the normalization of $F_p$ gives (19).

## 8. Conclusion

By (1), $n_1-B\ge m/3$ and $1/h\le1+m/b$, so the factor in (19) is at most
$$
                  9sB(1/m+1/b)\le9(1/64+2^{-20})<1/4 .
$$
There is no term at $p=B$ in $Y_{p,1}$. Summation gives $R_1\le R_0/4$. By (3), (18), (5) and $\dim\mathbf S_\tau U\ge1$,
$$
  \begin{aligned}
     T&\ge\tfrac34 R_0
      \ge\tfrac14 J_* e^{-T_*/64}h^{-b}H^m\sum_{p=0}^B h^p d_{p,0},\\
     \frac TS&\ge \frac{(1+b/m)^{m-m'}}{4(s^5 L)^P}\,
                                               e^{-T_*/64} .
  \end{aligned}
$$
We used $J_*\ge(s^5 L)^{-P}$, $h<1$ and $H\ge1+b/m$. The logarithm of the denominator before the exponential is at most $3P\log b$ since $L\le2b$ and $b\ge2^{40}s^4$. As in Q §8,
$$
     \frac{3P\log b}{m\log(1+b/m)}\le \frac{9s^2}{M^{3/4}}
                                                 <10^{-5}.
$$
For the other loss use $m\log(1+b/m)\ge M/2$ and $T_*\le M/(2^{27}s^2)$ by (7). Thus the two losses together are less than $10^{-4}m\log(1+b/m)$. This proves (2), since $.9999-40/158>.746$. $\square$

### Positive families beyond the square-root scale

In both examples recover $\lambda$ by complementing $\sigma$ in $(q^a)$. Since $\ell(\sigma)<a$ the first row is indeed $q$.

For the symmetric sign fix $u\in\{4,5,6\}$. Use the example in Q §9 with $s$ odd and sufficiently large, $t=s-1$, $a=tD-1$ between $2^{40}s^u$ and $2^{41}s^u$, and $j=\lfloor b/(2^{20}st)\rfloor$. Then $m>b$ for large $s$, $q$ is even and $C=(q-st)/t$ is a positive integer with $2j\le C$. Only $2j\le C$ is needed for Q's determinant product, which realizes the type
$$
                      \sigma=(q^{t-1},q-st-jt,jt)
$$
in $\operatorname{Sym}^a(\operatorname{Sym}^t)$. Thus $S>0$, and $B=jt\sim b/(2^{20}s)$ is of order $b^{1-1/u}$ and has $B/\sqrt b\to\infty$. This satisfies (1) while leaving the range of Q.

For the exterior sign let $t$ grow, $s=t+1$ and $g=1$. Choose an integer $j$ at distance at most one from $m'/(2^{21}s)$ so that $q=m'+j+s$ is odd. Set $a=m'+j$. Use the label
$$
                      \sigma=(a^{t-1},m',j).
$$
It has size $at$ and fits the width $q$. Then $B=j$ satisfies (1) eventually since $b>a>m'$ and $m\ge m'$. Here too $B/\sqrt b\to\infty$, and $b/m$ stays bounded.

To see that $S>0$, first note
$$
           [\Lambda^j(\operatorname{Sym}^{t-1}\mathbb C^{t-1})]_{(j^{t-1})}>0 .
$$
Indeed use the integral estimate (15) in dimension $\tilde s=t-1$ with $\tilde b=j$, $\tilde m=\binom{2t-3}{t-1}$, the exterior sign, scalar rectangle $\tilde\tau=(j^{t-1})$, and $p=B=0$, $\xi=0$. The proof of (15) in §§3–6 only needs $\tilde s\ge40$, $\min(\tilde b,\tilde m)\ge 2^{40}\tilde s^4$, $\tilde b/\tilde m\le.26$ and the displacements bounded by $\tilde D_*$. These hold for large $t$ because $\tilde m/m'=t/(4t-2)$, $j$ is exponential in $t$ up to powers of $t$, and the displacements here have norm at most $2\tilde s^{3/2}$. The sign in the integral can be chosen independently of any rectangle complementation.

Take the full exterior product of all $m'$ degree-$t$ monomials on the first $t$ letters. Wedge it with the indicated rectangular highest vector after multiplying each of its $j$ factors by one copy of letter $t+1$. The two spaces of factors are disjoint by their degree in that letter, so this product is nonzero. It is highest on the first $t$ letters. Raising the last letter to any earlier one also kills it since all monomials on those earlier letters are already present in the full exterior product. Its weight is exactly $\sigma$. This proves $S>0$ by Q (3).

The result concerns ordinary multiplicities and does not assert injectivity of a prescribed map.

### Finite checks

[The coupling check](coupling.py) tests (3) at the level of the two-block highest spaces, both decompositions in (20), the dimension bound for all predecessors and the existence of the two required marginal couplings by exact integer flow on the Pieri supports. It uses small characters and both signs. [The tilt checks](tilt.py) compare Taylor expansions of the orbital determinant and the character from interlacing patterns, and check the parameters of the estimates and examples. [The Gaussian check](wick.py) evaluates both sides of the cubic second moment formula by exact rational arithmetic, including direct integration of the degree-six polynomial, and checks the fourth derivative and Taylor error constants. The first two scripts use the character helpers in [branching.py](../first-order-torus/branching.py) from Q. The [coupling](coupling.txt), [tilt](tilt.txt) and [Gaussian](wick.txt) transcripts are finite checks. They do not certify the analytic estimates or test all multiplicities at the onset.
