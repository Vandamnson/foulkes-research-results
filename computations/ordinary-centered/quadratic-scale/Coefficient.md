# Coefficients at a homogeneous saddle

Use the notation of [Homogeneous](Homogeneous.md), in particular $(1-z)^{-1}=a^{o(1)}$, $C=\binom{d+1}{2}$, $\tau=1/500$ and the shifted exponents $l$. For $\lambda\vdash ab$ put $T=[s_\lambda]h_b[h_a]$ and $S=[s_\lambda]h_a[h_b]$. The following facts are used here and in the [comparison](Comparison.md).
\[
 \begin{aligned}
  T&\ge \exp(-a^{o(1)})\,z^{-b}x^{-\lambda} P_a(z,x)>0,             \tag{1}\\
  \frac ST&=(1+O(a^{-\tau/100}))\,
          z^{b-a}\frac{P_b(z,x)}{P_a(z,x)}
                            \qquad(0\le b-a\le a^{\tau/8}).         \tag{2}
 \end{aligned}
\]
In $x^{-\lambda}$ the exponent on index $i$ is $-\lambda_{i+1}$. No separation between the first two rows is assumed. We keep $a$ as the scale, even when using a nearby degree $f=b$.

## 1. Extraction of the small letters

Use the polynomial Vandermonde as in [the preceding alternation lemma](../growing-height/Alternation.md). For either $f=a$ with $n=b$, or $f=b$ with $n=a$, the desired multiplicity is
\[
                 [Z^n W^l]\Delta(W)P_f(Z,W).                       \tag{3}
\]
Split the letters into the main list $X$ starting with index zero and the last $s$ letters $Y$. Use a gap of length $\ge U_0/(d+2)$ in $[U_0,2U_0]$ among the exponents as in [Short](../growing-height/Short.md), with $U_0=a^\tau$. Let $r$ denote the short radii, $x'$ the main radii, $\beta$ the short exponents, $p=\sum\beta_j-\binom{s}{2}$, and $l'$ the main exponents. Below, $P_f(Z,X)$ and $A_f(X)$ omit the short letters. Define
\[
 \begin{aligned}
 B_f&=Z A_{f-1}(X),\\
 C_f(Z,X)&=[Y^\beta]\Delta(Y)\prod_{i,j}(1-Y_j/X_i)
                              \frac{P_f(Z,X,Y)}{P_f(Z,X)},\\
 \mathcal A_f(Z,X)&=\left(\prod_i X_i^s\right) C_f(Z,X)
                           \frac{P_f(Z,X)}{P_f(Z,X,r)} .
 \end{aligned}
\]
These are symmetric in all main letters, including $X_0$. We assert on the chart of Homogeneous, Section 4, for $f=a$ and for $f=b$ when $b-a\le a^{\tau/8}$,
\[
 \begin{aligned}
 C_f&=\big(1+O(a^{-\tau/5})\big)
       \frac{B_f^p\Delta(\beta)}{\prod\beta_j!}
                              \prod_{i,j}(1-\beta_j/(B_f X_i)),\\
 \mathcal A_f(Z,X)&=\big(1+O(a^{-\tau/5})\big)\mathcal A_a(z,x'),
 \qquad \mathcal A_a(z,x')>0,\quad
          |\log(\mathcal A_a(z,x')r^\beta)|\le a^{o(1)} .            \tag{4}
 \end{aligned}
\]
Empty short lists give unit factors.

To verify this, (2) of Homogeneous first gives $r_j\le a^{\tau-1+o(1)}$. The relative contribution of monomials with a short letter in $A_f$ at the center is $O(\sum r_j)$ by (3) there and a union bound. Thus $B_a(z,x')=M(1+O(a^{\tau-1+o(1)}))$, and (7) there gives
$B_a(z,x')r_j=\beta_j(1+O(a^{\tau-1+o(1)}))$. The same first-order formula holds with relative error $a^{-1/2+o(1)}$ for $x_i\le M^{-1/2}$. Larger $x_i$ have $B_a(z,x')x_i\gg U_0$ with diverging ratio. Hence $|B_f X_i-\beta_j|\gtrsim U_0/(d+2)$ throughout the chart. Here $B_f/B_a(z,x')=1+O(a^{-3\tau/8+o(1)})$ by the chart bounds and (3) there. The sharper bound
\[
              B_f/B_a(z,x')=1+O(a^{-1/2+\tau/8+o(1)})              \tag{5}
\]
follows by using $y_i/\sigma_i\le1/\sqrt M$ for the *mean* change. More explicitly, expand the monomial exponential to first order and bound the quadratic remainder by its second moment with the exponential tilt. The conditional geometric laws give second moments $O(y_i(1+y_i))$ also at the perturbed moduli. For $i>0$ condition on the pair $i,0$, whose ratio is $|X_i/X_0|$. When $-\log x_i\ge1/a$ the change in price is $o(\min(1,-\log x_i))$, so the geometric bound persists with a constant factor, using the length for prices below $1/a$. For $i=0$ just use the length. The perturbed total mass is comparable by Section 4 of Homogeneous. The resulting remainder is $O(a^{-1+\tau/4+o(1)})$. The change in $f$ at the unperturbed point costs $O((1+b-a)d/a)$ when using $f=b$.

Substitute $Y=L/B_f$. In the log ratio of the two products in $C_f$ the linear terms give $\sum_j L_j$. On $|L_j|\le U_0^3$ the rest has size $O(a^{-1+6\tau+o(1)})$. Indeed the total short radius is $s_0\le a^{-1+3\tau+o(1)}$. The first power involving $k\ge2$ short letters costs at most $|Z|A_{f-k}(|X|)s_0^k$, with $|Z|A_{f-k}(|X|)\le O(M)|X_0|^{-k}$ by adjoining the zero-index letter. Higher log powers contribute $O(Ms_0^2)$ as well, by the same bound and $\max_i|X_i|^f\le\exp(a^{-1/2+\tau/8+o(1)})$. In the short factors each extra power gains another short radius.

Apply [the falling factorial calculation](../growing-height/Short.md), Section 2, omitting the factors $1-L_j/B_f$ in $R(L)$. Its coefficient sums for the normalized polynomial grow by at most $(U_0^{-9/10}a^{o(1)})^h$ at degree $h$. The centered moments up to twice its degree cost $(U_0^{1/2}a^{o(1)})^h$. For larger degrees the analytic factor supplies at least half the degree at cost $(U_0^{-3}a^{o(1)})$ per degree, against moments $(U_0a^{o(1)})^h$. These give the first error of (4) with room to spare. For the second use (5), the cross-factor separation and
\[
  \log\frac{P_f(Z,X,r)}{P_f(Z,X)}=B_f\sum_j r_j+O(a^{-1+2\tau+o(1)}).
\]
The factorial cancellation for the absolute log in (4) is precisely [Short, Section 3](../growing-height/Short.md).

## 2. Taking the quotient by the common phase

In (3) the joint integrand including $Z^{-n}W^{-l}$ is invariant under
\[
                     (Z,W)\mapsto (Z t^{-f},t W),\quad |t|=1,
\]
since $\sum l_i=n f+C$. After the short extraction the integrand with $\Delta(X)\mathcal A_f P_f(Z,X,r)$ in place of the full numerator is still invariant. Indeed $C_f$ acquires the factor $t^{-p}$ by substitution in the coefficient and $\sum\beta_j=p+\binom s2$. Thus one can set the first phase to zero when integrating, using normalized Haar measure on the other coordinates.

Cluster the main log radii as in [Alternation, Section 1](../growing-height/Alternation.md), using $L=a^{\tau/12}$, $R=a^{\tau/24}$ and scales $\sigma_i$, now including $\sigma_0$. The same comparison of scales applies at the truncation $y_i=a$. In particular all $\sigma_i$ in the cluster $I_0$ of zero are $(1+o(1))\sigma_0$. At the center the main Vandermonde is at least $\exp(-a^{o(1)})$ by the distinct integer slopes. Indeed an interchange across a log distance below $a^{-20}$ lies inside the chart and would change either gradient by $o(1)$ by (4), (6) of Homogeneous and the pure bound on coordinate zero.

Near the identity use the section
\[
               \sum_{i\in I_0}\psi_i=0,\qquad
       |\phi|\le R/\sqrt M,\qquad
       |\psi_i|\le R/\max_{j\in I}\sigma_j\quad(i\in I),
                                                                    \tag{6}
\]
where $\phi$ is the count phase and $\psi$ the main phases. From the chart with $\psi_0'=0$ the change is
\[
  \psi_i=\psi_i'-\bar\psi',\qquad \phi=\phi'+f\bar\psi',
       \qquad \bar\psi'=|I_0|^{-1}\sum_{i\in I_0}\psi_i' .
\]
The inverse is $\psi_i'=\psi_i-\psi_0$, $\phi'=\phi+f\psi_0$. The small box is one-to-one on the quotient since all these inverse angles have modulus $o(1)$. The volume element on (6) with $\psi_0$ eliminated is $|I_0|\,d\phi\prod_{i\ne0}d\psi_i$ from the inverse determinant. It is permutation invariant within clusters and identical for either $f$. The two maps between sections have operator norms at most $a^{o(1)}$ in the scaled units because $\sigma_i\le\sigma_0\asymp a\sqrt M$, with comparable scales on $I_0$. If a point on the torus is outside (6), the principal angles in the zero-fixed chart have scaled norm at least $R a^{-o(1)}$.

The Hessian of $\log P_a(Z,X,r)$ on the section, with short letters fixed, has scaled eigenvalues between $a^{-o(1)}$ and $a^{o(1)}$. The upper bound uses (4) of Homogeneous and the bound on index zero. For the lower bound keep only modes with no short letters. Their $M$ is $(1+o(1))$ times the original. For this smaller product the homogeneous direction is exactly null, so (4) there and the section change give the lower bound. Using the full Hessian here as if it had a null direction with the short radii fixed would be unjustified.

## 3. Two local integrals

For the nearby source we need
\[
 \log\frac{P_b(Z,X,r)}{P_a(Z,X,r)}
       =\log\frac{P_b(z,x)}{P_a(z,x)}+O(a^{-\tau/6})                 \tag{7}
\]
throughout the chart of Section 4 of Homogeneous. Write $q=b-a\le a^{\tau/8}$. Pair each old mode with the mode obtained by adding $q$ to the zero-index exponent. The log change for these paired modes is $O(M a^{o(1)}q|\log X_0|)=O(a^{-1/2+\tau/4+o(1)})$. At the center this change is zero. For the unpaired modes the total first-power mass at the center is $z(A_b(x)-A_a(x))\le q a^{o(1)}$ by (3) of Homogeneous. The frequency cutoff in Section 4 there bounds the real log mass by $q a^{o(1)}$ and the relative variation of each retained term by $a^{-3\tau/8+o(1)}$. The tails cost less than any inverse power, proving (7).

Let $F=\log P_a(Z,X,r)$ and vary the main log radii $w=\log X$ complexly in the disc unions from [Alternation](../growing-height/Alternation.md), with $Z=z$ at the base of each integral. Use the box (6), its volume element divided by $(2\pi)^{\# X}$, and the exponent
\[
 F(\log z+i\phi,w+i\psi)-F(\log z,w)
     -i\nabla F(\log z,w)\cdot(\phi,\psi)+i(n_*-n)\phi .
\]
Here $F$ on log arguments denotes the log of the product on exponentiating those arguments. At the real point this subtracts exactly $(n,l')$. The additional factors inside the integral are the main Vandermonde and $\mathcal A_f$, evaluated on the displaced angles. For the source include also the ratio in (7) there. With $\mathcal G$ the real Gaussian integral on the whole section with the same measure and the target Hessian, we have $|\log\mathcal G|\le a^{o(1)}$ by Section 2.

The integral is alternating in $w$ within each cluster, including $I_0$. Divide by $\Delta(X)$ before using the maximum principle. On the separated boundaries from [Alternation, Section 2](../growing-height/Alternation.md) the relative change of the Vandermonde on including the phases is $O(a^{-\tau/24+o(1)})$. The quadratic approximation to the exponent has error at most
\[
 O\left(a^{-\tau/2+o(1)}(L R^2+R^3)
                       +(q+C/a)R/\sqrt M\right)
\]
by (6) of Homogeneous. Use (4) and (7) above for the other factors. The same real Gaussian dominates this evaluation on every product boundary. Its mass outside the box is smaller than any inverse power relative to its total, by the eigenvalue bounds. After dividing also by the constant normalization
\[
               \mathcal G\,\mathcal A_a(z,x')
                       P_f(z,x)/P_a(z,x)
\]
the quotient differs from one by $O(a^{-\tau/100})$. The maximum principle and exact division in [Alternation, Section 2](../growing-height/Alternation.md) give the same estimate at the center. All displacements stay in the specified chart since $t L+R\ll a^{\tau/8}$ with $t=d+1$. This argument for the target alone uses $q=0$ in its error term and imposes no restriction on $b-a$.

## 4. Complement

Use the zero-fixed section outside (6). Reintroduce the short torus with radii $r$ and bound all modes involving a short letter by their real factors. For the others apply (5) of Homogeneous at degree $f$, since the proof works also for $a\le f\le a+a^{\tau/8}$, the scales are comparable by (3) there and $x_0=1$. The normalized loss is at least $R^2 a^{-o(1)}$ in log, whereas all the Vandermonde, short coefficient, Jacobian and Gaussian costs are bounded by $a^{o(1)}$ in log by (4) here and Section 2. In particular the complement is negligible relative to the corresponding real product for **each** degree.

Restoring the monomial powers, the coefficient is
\[
 (1+O(a^{-\tau/100}))\,z^{-n}(x')^{-l'}P_f(z,x)
                       \Delta(x')\mathcal A_a(z,x')\mathcal G .
\]
Use (4) to restore the short powers and bound the shifts by $O((d+1)^2\log a)$ in log. This proves (1), and taking the ratio proves (2).

