# Estimates with at least one secondary letter

Use [Axis](Axis.md), writing $V$ for the alphabet of the secondary letters there called $Y$, with radii $v$. All modes of $H=H_f$ contain a secondary letter. In particular there is no unit mode at the pole $z=1$. The variable $U$ is the axis letter of radius $u$. The scales in log count, axis and secondary coordinates are
\[
                 \sqrt a,\qquad a^{3/2},\qquad s_i=\sqrt{a v_i}.
\]
The count mean of $H$ is $J$. Constants in powers denoted $o(1)$ may depend on the fixed positive distance exponent $\eta$ in Axis.

## 1. Covariance, localization and a count tail

The Hessian of $\log H$ has eigenvalues between $a^{-o(1)}$ and $a^{o(1)}$ after division by the scales on both sides. In fact, for principal phases $(\phi,\psi,\theta)$, put
\[
          D=a\phi^2+a^3\psi^2+\sum_i a v_i\theta_i^2 .
\]
The log loss in modulus satisfies
\[
 \log H(z,u,v)-\log|H(ze^{i\phi},ue^{i\psi},v e^{i\theta})|
                  \ \ge\ a^{-o(1)}\min(a,D).                       \tag{1}
\]
For the lower bound keep the first log power on secondary indices $e_1,2e_1$ and on all $e_i$, with axis indices from zero through $N=\lfloor\min(f/2,1/p)\rfloor=a^{1+o(1)}$. On this interval $zu^j\gtrsim1$, $v_1\ge a^{-o(1)}$. With $\|\cdot\|$ denoting distance to $2\pi\mathbb Z$,
\[
 \frac1{N+1}\sum_{j=0}^N(1-\cos(t+j\psi))
       \ge c_0\min(1,\|t\|^2+N^2\psi^2).
\]
Indeed the uniform transform estimate of [Homogeneous, Section 2](../quadratic-scale/Homogeneous.md) bounds the $\psi$ term, and the triangle inequality for $1-e^{it}$ gives the other term when $N|\psi|$ is small. The two phases $\phi+\theta_1,\phi+2\theta_1$ determine both $\phi,\theta_1$ with bounded loss in circular distance, and $\phi+\theta_i$ then bounds $\theta_i$. This proves (1) by summing with at most a subpower loss. The same proof works after setting some secondary letters to zero provided the first is retained. Taking infinitesimal angles gives the lower Hessian bound.

For the upper bound, each argument has modulus at most $v_1$ at the center, so its variance costs at most a subpower times the argument. The sums of first powers with any fixed moment of $1+|\gamma|$ cost $a^{1+o(1)}$ and gain a factor $v_i$ when $\gamma_i>0$, by [Axis, Section 1](Axis.md). The axis frequencies are at most $f$. This gives the diagonal upper bounds and hence the upper bound for the whole form. Also $\partial_{\log z}^2\log H\le a^{1+o(1)}$ on increasing or decreasing the count log radius by $a^{-\xi}$ for any fixed $\xi>0$. Consequently for fixed $0<e<1/4$,
\[
       \sum_{|j-J|>a^{1/2+e}} z^j[Z^j]H(Z,u,v)
                     \le H(z,u,v)\exp(-a^{e}).                     \tag{2}
\]
Use the two exponential moment bounds with log tilt $\pm a^{-1/2+e/2}$.

## 2. The complex chart and small letters

Fix $0<\tau\le\eta/100$. Split the secondary exponents $l_{i+1}$ at a gap in $[a^\tau,2a^\tau]$ of length at least $a^\tau/(d+1)$ as in [Short](../growing-height/Short.md). Denote the main secondary radii by $x$, the last $s$ radii by $r$, their alphabets by $X,Y$ and their respective shifted exponent lists by $\alpha,\beta$. In particular $v=(x,r)$, $v_1$ belongs to $x$ and $r_j\le a^{-1+\tau+o(1)}$. We move the count, $U$ and $X$ log coordinates by at most $a^{\tau/8}$ in scaled units. The short radii stay fixed.

In this chart the third derivatives of $\log H$ in scaled units cost at most $a^{-\tau/2+o(1)}$. Indeed the moving secondary scales are at least $a^{\tau/2-o(1)}$ by (1) of Axis. All arguments have inverse distance from modulus one at most $a^{o(1)}$. The change of a secondary log modulus is at most $a^{-3\tau/8+o(1)}$, and of the log of the axis letter times $f$ at most $a^{-1/2+\tau/8+o(1)}$. The moment bounds in Section 1 therefore persist at the new moduli. For two scaled factors use Cauchy–Schwarz and the diagonal second-moment bound. The extra frequency after scaling costs at most $a^{-\tau/2+o(1)}(1+|\gamma|)$ times the index of the log power. These additional polynomial weights are absorbed by the same moment bounds, since the log powers sum geometrically at inverse distance $a^{o(1)}$.

Set
\[
   F(U,V)=(1-U)\prod_i(1-V_i)(1-V_i/U),\qquad
   \mathcal B=Z h_{f-1}(1,U,X).
\]
The following amplitude includes all Weyl factors except the main secondary Vandermonde,
\[
 \mathcal A=
  \frac{\prod_i X_i^s}{H(Z,U,X,r)}
  [Y^\beta]\Delta(Y)\prod_{i,j}(1-Y_j/X_i)
                         F(U,(X,Y)) H(Z,U,X,Y).                    \tag{3}
\]
It is symmetric in $X$. Write $\mathcal A_0$ for its central value. We have uniformly
\[
      \mathcal A/\mathcal A_0=1+O(a^{-\tau/5}),\qquad
      \mathcal A_0>0,\qquad |\log(\mathcal A_0 r^\beta)|\le a^{o(1)}. \tag{4}
\]
Here are details of the specialization of the [short coefficient argument](../growing-height/Short.md).

At the center $\mathcal B=a^{1+o(1)}$ by summing just the pure axis for the lower bound and using (1) of Axis for the upper bound. Its relative variation is $O(a^{-1/2+\tau/8+o(1)})$. For the axis this follows by multiplying the log variation by $f$. For the other letters integrate their first derivative bounds, at most $a^{1+o(1)}v_i$, times $a^{\tau/8}/\sqrt{a v_i}$. At a sparse letter $v_i\le a^{-1/2}$,
\[
                l_{i+1}=\mathcal B_0 v_i(1+O(a^{-1/2+o(1)})).
\]
This follows from (7) of [Homogeneous](../quadratic-scale/Homogeneous.md), which uses only first powers of the mass and sparse powers of this letter. Omitting the short letters changes the linear coefficient by relative $O(a^{-1+\tau+o(1)})$. Larger letters have $\mathcal B_0 v_i\ge a^{1/2-o(1)}$. Thus throughout the chart $|\mathcal B X_i-\beta_j|\ge a^{\tau-o(1)}$.

After substituting $Y=L/\mathcal B$ on $|L_j|\le a^{3\tau}$, the log of $H(Z,U,X,Y)/H(Z,U,X,0)$ is
\[
                          \sum_j L_j+O(a^{-1+6\tau+o(1)}).
\]
The first-power coefficient is exactly $\mathcal B$. All terms of larger short degree cost at most $a^{1+o(1)}(\sum|L_j/\mathcal B|)^2$ by geometric summation over the main letters and the axis. Apply the falling factorial calculation in Section 2 of Short, with additional linear factors $1-L_j/\mathcal B$ and $1-L_j/(U\mathcal B)$ from $F$. Their roots have modulus $a^{1+o(1)}$. The argument gives
\[
 \mathcal A=(1+O(a^{-\tau/5})) F(U,X)\prod_i X_i^s
    \frac{\mathcal B^{\sum\beta_j-\binom{s}{2}}\Delta(\beta)}
         {\prod\beta_j!}\,
    e^{-\mathcal B\sum r_j}
    \prod_{i,j}\left(1-\frac{\beta_j}{\mathcal B X_i}\right).
\]
The additional short factors at the evaluation points contribute $1+O(a^{-1+\tau+o(1)})$. The error rate follows from the degree-by-degree bounds in [Coefficient, Section 1](../quadratic-scale/Coefficient.md). Every displayed factor has the required variation. For $1-U$ use $1-u=a^{-1+o(1)}$, for $1-X_i/U$ use $1-v_1/u\ge a^{-o(1)}$. At the center use the factorial cancellation in Section 3 of Short and the sparse expansion above. This proves (4).

## 3. A new layer

When $w\ge c\log a$ with $c>0$ fixed, require also $\tau\le c/100$. Define
\[
 R_{f+1}(Z,U,V)=\prod_{|\gamma|\le f+1}
                    (1-Z U^{f+1-|\gamma|}V^\gamma)^{-1}.
\]
If $R_{f+1}-1$ is included inside the extraction (3), with the denominator left unchanged, the amplitude becomes
\[
                \mathcal A_0\ u^{f+1} C_0(v)(1+O(a^{-\tau/5})),
                   \qquad C_0(v)=\prod_i(1-v_i)^{-1}.              \tag{5}
\]
In fact on the same enlarged short polydisc,
\[
      \frac{R_{f+1}-1}{u^{f+1} C_0(v)}
                           =1+O(a^{-3\tau/8+o(1)}).
\]
The sum of absolute arguments is at most $u^{f+1}a^{o(1)}$ by summing the other indices at moduli divided by $|U|$. The latter geometric product is $C_0(v)(1+O(a^{-3\tau/8+o(1)}))$ by the log variations and (1) of Axis. Its omitted degrees above $f+1$ are negligible by any fixed high moment. The first-power sum therefore gives the claimed formula, since $Z=1+O(a^{-\eta}+a^{-1/2+\tau/8+o(1)})$, $U^{f+1}/u^{f+1}=1+O(a^{-1/2+\tau/8+o(1)})$ and $u^{f+1}\le a^{-c}$. Higher powers are bounded by the square of the sum of absolute arguments times a constant. In applying the falling factorial lemma the normalized factor goes into the analytic remainder, whose constant then changes by $O(a^{-3\tau/8+o(1)})$ and whose positive degrees have the same Cauchy bounds. This proves (5), also when $u^{f+1}$ is smaller than every inverse power.

The count tail bound (2) still holds with $H$ in its sum replaced by $H(R_{f+1}-1)$ and its right hand side multiplied by $u^{f+1}a^{o(1)}$. Indeed the same bound on the sum of arguments holds at the real tilted count radii. For this last assertion it suffices to retain $\exp(-a^e)$ from the stronger Chernoff exponent of order $a^{3e/2}$.

