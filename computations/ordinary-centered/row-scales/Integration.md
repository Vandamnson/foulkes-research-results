# Fourier integration, including arbitrarily slow rows

Use [Radii](Radii.md) throughout. In this note $u$ denotes the real saddle of (6) there except when explicitly varied in a complex neighborhood. Put
\[
  \mathcal L_{n,d}=\mathcal P_d(z,X)\, z^{-n}
                                    \prod_{i=1}^w X_i^{-b_i},
 \qquad
  \mathcal V_{n,d}=
      d^{-(h-1)}\prod_{i\in M}D_i^{-1}\,
      n^{-w/2}\prod_{i\in P}p_i^{-1/2}.
\]

**Proposition.** Along every subsequence satisfying the hypotheses of Radii,
\[
             [s_\lambda]h_n[h_d]\asymp
               n^{|\beta|}\mathcal L_{n,d}\,
                   \mathcal V_{n,d}\,\Delta(X),                    \tag{1}
\]
where the right hand side is positive. The comparison constants can depend on the limiting data. This is enough to compare the two parameter orders, even when $W/n$ tends to infinity arbitrarily slowly.

## 1. Size of the alternant

Form groups consisting of $H$, each group of $M$, the single group $L$ when nonempty, and each group of $P$, dropping empty sets. Define a positive scalar $a_{ik}$ for $i<k$ as follows.

* If $i,k$ are both in $H$, take $1/d$.
* If $k$ lies in $M$, take $1/D_k$.
* If $k$ lies in $L$, take one.
* If $k$ lies in $P$ and $i$ does not, take one. If both lie in $P$, take $p_i$.

Write $A=\prod_{i<k}a_{ik}$ and $Q_n(t)=\Delta(X)/A$ using (3) of Radii. On a fixed complex neighborhood of the limiting saddle this function is analytic and bounded. Within a group each scaled difference $(X_i-X_k)/a_{ik}$ is $t_i-t_k$ times an analytic function bounded above and bounded away from zero near the real limiting data. Indeed for $H$ and $M$ the quotient tends to one, and for $L$ and $P$ it is a divided difference of the exponential. Across groups the scaled differences have strictly positive real limits at the saddle. For example when $k\in M$ and $i$ is earlier in a different group the limit is $-t_k>0$. When $i,k$ lie in different groups of $P$ the limit is $e^{t_i}>0$. All these properties follow directly from (3) and the scale ratios.

Within a group one has at the real saddle
\[
          t_i-t_k\asymp\frac{b_i-b_k}{n\,d_i e_i},                 \tag{2}
\]
where $d_i=d$ on $H$, $d_i=D_i$ on $M$, $d_i=1$ otherwise, and $e_i=p_i$ on $P$, one otherwise. To see this, transpose the two parameters in the gradient equations (6) of Radii. The function $\Phi$ is permutation invariant within a group. Integrate its Hessian in the direction of the difference along the segment to the transposed point. By (7) of Radii the quadratic form there is comparable to $e_i$ times the squared norm of that difference, since the segment stays in a compact region with the required signs and the two scales agree. The gradient difference paired with the displacement is $2(b_i-b_k)(t_i-t_k)/(n d_i)$, including within $H$ where the constant projection cancels. The difference is nonzero by $b_i>b_k$, so (2) follows with positive sign. In particular
\[
           \Delta(X)\asymp A\prod_{\text{same group }i<k}(t_i-t_k)
                                  \ge n^{-C}.                      \tag{3}
\]
Here $D_i\le C n$, $p_i\ge 1/n$ and there are only a bounded number of rows.

## 2. The integration domain and exterior estimate

In (2) of Radii let $z,X$ acquire angles. We may set the angle of the last member of $H$ to zero, using a simultaneous rotation of $X$ by $\theta$ and of $z$ by $-d\theta$. In fact the two-alphabet product including the contraction factor is invariant under this action if $Y$ is also rotated by $\theta$. Extracting $\beta$ gives the multiplier $e^{-i|\beta|\theta}$, canceled in the full integrand by the requested powers and the alternant. All original angles are integrated with normalized Lebesgue measure.

Write $\omega$ for imaginary displacements in (3) of Radii. For clarity, take the original angles $\theta_i$ in $H$ with $\theta_h=0$, and let $\bar\theta$ be their mean. Use
\[
 \omega_H=d(\theta_H-\bar\theta\mathbf1),\qquad
 \omega_i=d_i(\theta_i-\bar\theta)\ (i\notin H),\qquad
 \omega_v=\theta_z+d\bar\theta.
\]
For the nontop angles take principal representatives **before** multiplying by $d_i$, and take $\omega_v$ modulo $2\pi$. The last transformations for fixed $\theta_H$ preserve circle measure before scaling. As in [Saddle, Section 2](../tilted-rows/Saddle.md), the measure in these coordinates is
\[
         \frac{\sqrt h}{(2\pi)^w}\, d^{-(h-1)}
                         \prod_{i\in M}D_i^{-1}\,d\omega.           \tag{4}
\]
Let $\omega_0$ contain all directions except $P$. Fix a sufficiently small constant $\epsilon_0>0$. The region $\|\omega_0\|\le\epsilon_0$ is a full ball in those coordinates, with all $\omega_i\in[-\pi,\pi]$ on $P$ allowed, for large $n$.

Outside this region,
\[
              |\mathcal P_d(z e^{i\theta_z},X e^{i\theta})|
                   /\mathcal P_d(z,X)\le e^{-c n}.                 \tag{5}
\]
To check this, all terms of the log series except the first can be dropped for an upper bound on the log ratio. The first gives the negative of
\[
                  z\sum_{|k|=d} X^k (1-\cos(\theta_z+k\cdot\theta)).
\]
Keep a rectangular set of compositions. Independently range the first $h-1$ entries through $0,\ldots,\lfloor d/(3h)\rfloor$, the entries in $M$ through $0,\ldots,\lfloor D_i\rfloor$, those in $L$ through zero and one, and put all $P$ entries at zero. The remaining degree fits into the last $H$ entry because $\sum_{M}D_i=o(d)$. There are at least $c W$ choices and each $X^k\ge c'>0$ by the bounded real parameters. Since $z\asymp n/W$, it suffices that the mean of $1-\cos$ on this box be bounded below.

If that mean tends to zero along a sequence, the complex mean of the phases tends to one. Its modulus is a product of the absolute normalized geometric sums on the independent index intervals. By the geometric sum bound in [the centered estimate, Section 2](../rectangular-labels/Local.md), all original principal angles on $H$ multiplied by $d$, those on $M$ multiplied by $D_i$, and those on $L$ must tend to zero. The geometric averages then themselves tend to one, forcing $\theta_z$ to tend to zero modulo $2\pi$. Thus $\omega_0\to0$, a contradiction. This proves (5), including when some index sets are empty. The bounded amplitude of Radii (8) and the crude constant bound on $|\Delta|$ show this whole exterior is negligible by (3).

## 3. Uniform decay on the inner region

On $\|\omega_0\|\le\epsilon_0$, with unrestricted principal phases on $P$, put
\[
   \Psi(u,\omega)=\Phi(u+i\omega)-\Phi(u)
                              -i\langle\nabla\Phi(u),\omega\rangle .
\]
The saddle equations make $e^{n\Psi}$ the varying exponential in the integrand at the actual real saddle. In the following estimates vary $u$ in a fixed small complex neighborhood of the limiting real solution, always using the analytic gradient in this definition. We have
\[
       \operatorname{Re}\Psi\le
            -c\left(\|\omega_0\|^2+\sum_{i\in P}p_i\omega_i^2\right).
                                                                    \tag{6}
\]
Indeed for $\omega_P=0$ this follows from the Hessian estimate of Radii (7) and bounded third derivatives. For $\omega_0=0$ use the analytic power series in the small letters of Radii (4). The terms linear in these letters give
\[
                 \sum_{i\in P}p_i a_i(u)
                            (e^{i\omega_i}-1-i\omega_i)
\]
where $a_i$ tends locally to $F e^{t_i}$. These coefficients stay close to positive real numbers on sufficiently small complex neighborhoods. Use $1-\cos x\ge 2x^2/\pi^2$ for $|x|\le\pi$ and $|e^{ix}-1-ix|\le x^2/2$. All terms of higher total degree in the small letters cost at most $C(\max_{i\in P} p_i)\sum p_i\omega_i^2$. Indeed bound each exponential remainder at integer frequency $\nu$ by $(\nu\cdot\omega_P)^2/2\le |\nu|\sum \nu_i\omega_i^2/2$ and sum the geometric coefficient bounds there. Finally the mixed difference of $\Psi$ from these two slices is bounded by $C\|\omega_0\|\sum p_i|\omega_i|$ by integration of the mixed derivatives. Cauchy–Schwarz gives an extra factor $(\sum p_i)^{1/2}=o(1)$, proving (6). When $P$ is empty only the first estimate is needed.

## 4. Relative control even at equal parts

Use the change of variables $v=\sqrt n C_P\omega$, with $C_P$ from Radii. The measure (4) becomes $\sqrt h\,\mathcal V_{n,d}\,dv/(2\pi)^w$. All directions expand to the whole real line since $n p_i\to\infty$. Extract $\mathcal L_{n,d}$, $n^{|\beta|}$ and $A$ from the integrand. The remaining integral in $v$ is
\[
         I_n(u)=\int e^{n\Psi(u,\omega)}A_n(u+i\omega)
                                      Q_n(t+i\omega_t)\,dv,        \tag{7}
\]
on the indicated transformed inner region. Here $\omega_t$ denotes the nonscalar components. Both amplitudes are bounded uniformly on that region, by Section 1 and Radii (8), including at all phases of the small letters. With $B_n=C_P^{-1}\Phi'' C_P^{-1}$,
\[
           I_n(u)=
            \frac{(2\pi)^{w/2} A_n(u)}{\sqrt{\det B_n(u)}} Q_n(t)
                          +o(1)                                  \tag{8}
\]
uniformly on a fixed complex neighborhood of the limiting solution. Indeed (6) supplies an integrable Gaussian majorant. On bounded sets of $v$ the amplitude changes by $o(1)$ and the exponent differs from $-B_n(u)[v,v]/2$ by $o(1)$. For the latter, the third derivative bound after Radii (5) gives an error bounded by
\[
              C\|v\|^3\left(n^{-1/2}+\sum_{i\in P}(np_i)^{-1/2}\right).
\]
For example, a triple derivative on one small coordinate has a factor $p_i$ against a scaling of $(n p_i)^{-3/2}$ and the outside $n$. Mixed terms have the product over the distinct small indices. This proves (8) by Gaussian integration, with the square root branch positive on the real locus.

The absolute error in (8) need not by itself be small enough. We divide it by the within-group Vandermondes. On each group whose limiting parameters coincide, permutation of the coordinates preserves the integration domain, scalar and analytic factors and transforms $Q_n$ by the sign. More generally partition each scale group into subgroups according to equal limiting parameter values. Work on a complex neighborhood invariant under these subgroup permutations. The error is alternating on every subgroup, hence is holomorphically divisible by
\[
              \prod_{\text{same subgroup }i<k}(t_i-t_k)
\]
by successive division on the hyperplanes. The maximum principle argument of [Saddle, Section 3](../tilted-rows/Saddle.md) applies simultaneously to this finite product. Choose a fixed direction separating all pairs in the product, respecting the sum-zero constraint on $H$, and a circle in that line avoiding all the zeros by a fixed distance. Thus the quotient is $o(1)$ uniformly on a smaller neighborhood. Differences within a group between different limiting parameter values are bounded away from zero. Therefore the error in (8) at the real saddle is $o(Q_n(t))$ by Section 1. All other factors there are bounded above and below by positive constants by Radii (7)–(8).

Restoring the extracted factors proves (1). The full range of the small phases in (6)–(7) is needed because $n p_i$ may grow more slowly than $\log n$. No exponential estimate with that parameter has been used to pay losses from the other groups.

