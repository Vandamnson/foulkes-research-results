# An explicit multiplicity gain at the first legal order

Research draft of 31 December 2026, developed with OpenAI Codex. We work over $\mathbb C$. Independent mathematical review and formal verification are pending.

## 1. A comparison near minimum complement height

Let $a<b$ be positive integers and let $\lambda\vdash ab$ have at most $a$ rows, padded with zeros. Write $h_n$ for the complete symmetric function, $s_\lambda$ for the Schur function and $[s_\lambda]$ for coefficient extraction. Put
$$
  S=[s_\lambda]h_a[h_b],\quad T=[s_\lambda]h_b[h_a],\qquad
  g=b-a,\quad q=\lambda_1=a+s,\quad t=q-b=s-g.
$$
Assume $2\le t\le a$. Here $s$ measures the excess of the **first** row over $a$. Complement the whole partition in rectangles of width $q$ and heights $a,b$ to obtain
$$
 \sigma=(q-\lambda_a,\ldots,q-\lambda_1),\qquad
 \theta=(q^g,\sigma).
$$
Then $|\sigma|=at$, $|\theta|=bs$. Put
$$
 m=\binom{2s-1}{s},\quad m'=\binom{2t-1}{t},\qquad
 B=\sum_{i>s}\theta_i=\sum_{i>t}\sigma_i
   =\sum_{i=1}^{a-t}(q-\lambda_i).
$$

**Theorem (proposed).** Suppose
$$
 s\ge24,\qquad a\ge65536s^4,\qquad
 B\le\min\left\{\frac m{64s},\frac{\sqrt{b(1+b/m)}}{64}\right\}.
 \tag{1}
$$
Then
$$
 \boxed{\displaystyle T\ge (1+b/m)^{0.9999m-m'} S
                  \ge (1+b/m)^{0.744m} S.}                         \tag{2}
$$
All decimal constants are exact. The bound on $B$ includes $B\le\sqrt{\min(a,m)}/64$.

Under (1) the target complement has at least $s$ rows because $bs>(s-1)q$ by $st<q$. The quantity $B$ counts all boxes after these first $s$ rows. We restrict their total size and allow every distribution. Of the first $a-t$ rows of the original diagram at most $B$ can have length less than $q$. We have $m\ge65536s^4$ as checked below, so $B/b\le\sqrt{2/\min(b,m)}/64$. Since $b\le2a$ and $t<s$, we get $a-t-B\ge2$. Thus $\lambda_1=\lambda_2$. For this fixed tail, $b$ is the first legal order, since shortening the first row by $a$ to pass to $b-1$ would violate the partition condition. This is precisely a situation where monotonicity over consecutive legal orders would still require an initial comparison.

For context, [the growing-excess discussion](../growing-excess/Proof.md), §7, explains how the stated results in Mingchang Liu's preprints give $S\le T$ for all sufficiently large $a$ in a wider range of second parts. In particular $s\le a^{1/4}/16$ here. The argument below is independent of those estimates. It provides an explicit onset and a quantitative gain.

### Method

After complementation the two multiplicities have a common tail. In the target, splitting off this tail introduces a signed sum from the Weyl denominator. The terms can be compared because their normalized character integrals are all within constant factors of **one common positive integral**. We prove this by keeping the signs of the cubic terms in the phase and bounding their sum by integration by parts. A second-moment estimate for characters allows the tail size in (1). An insertion count then bounds the total contribution of the terms with a negative sign.

## 2. Separating the common tail

Write $[X]_\nu$ for the multiplicity of the irreducible of highest weight $\nu$ in a representation $X$, and $\mathbf S_\nu$ for the Schur functor. Write $F^n$ for the symmetric power if $q$ is even and the exterior power if $q$ is odd. Put $\epsilon=1,-1$ respectively. We have
$$
     S=[F^a(\operatorname{Sym}^t)]_\sigma,\qquad
     T=[F^b(\operatorname{Sym}^s)]_\theta.                         \tag{3}
$$
Indeed matrix Cauchy realizes the multiplicity space of $\lambda$ in the ordered product of $a$ degree-$b$ factors as the weight $(b^a)$ in $\mathbf S_\lambda\mathbb C^a$. Permutation matrices permute the factors. Dualizing and twisting by $\det^q$ gives $\mathbf S_\sigma\mathbb C^a$ at weight $(t^a)$. The original invariant space is thereby dual to the $\operatorname{sgn}^q$ component, with unchanged dimension. Apply Cauchy in reverse and repeat at $b$ factors for the target.

Split $\theta=(\tau,\beta)$ after $s$ rows and $\sigma=(\tau',\beta)$ after $t$ rows, so $|\beta|=B$. Use $U=\mathbb C^s$, $U'=\mathbb C^t$ and $Z$ of dimension at least $\max(1,\ell(\beta))$. Decompose $\operatorname{Sym}^s(U\oplus Z)=W\oplus A$ and define the auxiliary $GL(U)$-modules by
$$
 \begin{aligned}
 W&=\operatorname{Sym}^s U,\qquad
 A=\bigoplus_{d=1}^s\operatorname{Sym}^{s-d}U\otimes\operatorname{Sym}^d Z,\\
 Y_{p,k}&=\operatorname{Hom}_{GL(Z)}
 \left(\mathbf S_\beta Z,F^p A\otimes\bigwedge^k(U^*\otimes Z)\right),
 \qquad d_{p,k}=\dim Y_{p,k}.
 \end{aligned}
$$
Use primes for $t,U'$ in place of $s,U$. Then $\dim W=m$ and $\dim W'=m'$. Only $p+k\le B$ contributes, since each factor from $A$ has positive degree in $Z$. Scalar matrices in $GL(U)$ act on $Y_{p,k}$ with weight $sp-B$.

The exact signed formula is
$$
 T=\sum_{0\le p\le b,\ k\ge0}(-1)^k
        [F^{b-p}W\otimes Y_{p,k}]_\tau.                           \tag{4}
$$
To see this multiply the character by the Weyl factor $\prod_{i<j}(1-x_j/x_i)$ and extract its dominant monomial $\theta$. This extracts the multiplicity because every nonidentity term of the shifted Weyl alternant fails dominance. The cross factor between $U$ and $Z$ contributes the alternating exterior powers of $U^*\otimes Z$, and the two factors within the blocks extract the indicated multiplicities. The argument also works with rational characters of the first block.

For the source a global highest vector is highest for the second block. Counting the whole space of $GL(Z)$-highest vectors of weight $\beta$ gives
$$
 S\le\sum_{p=0}^a\dim F^{a-p}W'\ d'_{p,0},\qquad d'_{p,0}\le d_{p,0}.
 \tag{5}
$$
Indeed $A'$ embeds in $A$ as a $GL(Z)$-module by multiplying the head monomial by a fixed degree-$g$ monomial under an inclusion $U'\subset U$.

### Parameters for the two signs

Assume $S>0$, since otherwise (2) holds. Put
$$
 \begin{aligned}
 r&=b/m,\quad v=r(1+\epsilon r),\quad L=\sqrt{mv},\quad
 h=\frac r{1+\epsilon r},\quad H=(1-\epsilon h)^{-\epsilon},\\
 M&=\min(b,m),\quad P=s^2,\qquad
 D_k=\sum_{p\ge0}h^p d_{p,k}.
 \end{aligned}
$$
The largest term in $(1+1)^{2s}$ gives $m\ge4^s/(4s+2)$. This lower bound exceeds $65536s^4$ at $s=24$ and grows faster thereafter by successive ratios. Also $m'/m\le s/(4s-2)\le24/94$. In the exterior case (5) forces $a\le m'+B$ because $F^{a-p}W'=0$ for $a-p>m'$. Hence $r\le m'/m+1/(64s)+s/m\le2/5$. In both signs $0<h<1$ and
$$
 L^2\ge .6b,\qquad (1+r)/L\le2/\sqrt M,\qquad
 mv/(1+v)\ge M/3.                                               \tag{6}
$$
For the symmetric case these inequalities follow by splitting at $r=1$. In the exterior case use $M=b$, $1-r\ge.6$ and $v\le1/4$.

In the exterior case $\sqrt{(1+r)/(1-r)}\le\sqrt{7/3}<1.6$, so in either sign
$$
       B\le L/40,\qquad B/b\le\sqrt{2/M}/64,\qquad
       3sB(1/m+1/b)<1/10.
$$
For the last inequality use $B/m\le1/(64s)$ as well. In particular $B<b$. Using the series $\sum_n h^n\dim F^n W'=H^{m'}$ in (5) gives
$$
                           S\le h^{-a}H^{m'}D_0.                \tag{7}
$$

### Cost of the cross factor

Let $m_1=\binom{2s-2}{s-1}\ge m/2$. We claim for $k\ge1$ that
$$
 D_k\le\left(\frac{sB}{h(m_1-B)}\right)^kD_0\le10^{-k}D_0.       \tag{8}
$$
As a $GL(Z)$-module the degree-one part in $Z$ of $A$ consists of $m_1$ individually labelled copies of $Z$. Decompose $F^p A$ by their occupancies, leaving the other degrees together. The exterior factor in $Y_{p,k}$ embeds in $(U^*\otimes Z)^{\otimes k}$, which as a $GL(Z)$-module consists of $s^k$ copies of $Z^{\otimes k}$. Insert the $k$ tensor factors into different empty labels, giving them occupancy one. This works for either sign, since both powers of degree one give a copy of $Z$.

For each occupancy summand there are at least $(m_1-B)^k$ ordered choices, since at most $p$ labels are occupied and $p+k\le B$. Each resulting summand of $F^{p+k}A$ arises at most $B^k$ times, by marking the inserted labels in order. Thus
$$
                (m_1-B)^k d_{p,k}\le(sB)^k d_{p+k,0}.
$$
Multiply by $h^p$ and sum to get the first inequality of (8). For the second use $1/h\le1+m/b$, $m_1-B\ge m/3$ and the bounds just before (7).

## 3. A common positive integral

We will prove there is a single $J\ge L^{-P}s^{-4P}$ such that for every nonzero $Y=Y_{p,k}$,
$$
 \frac12 J\le
 \frac{h^{b-p}H^{-m}\,[F^{b-p}W\otimes Y]_\tau}
      {\dim\mathbf S_\tau U\,\dim Y}
 \le 2J.                                                       \tag{9}
$$
The same $J$ will work for all $p,k$, so (8) can be used to control cancellation in (4).

Let $K$ have probabilities $H^{-1}h^j$ on $j\ge0$ in the symmetric case and on $j=0,1$ in the exterior case. Its mean is $r$ and its variance is $v$. Write $\phi(u)=\mathbb E e^{iuK}$ and $\phi_0(u)=e^{-iru}\phi(u)$. Use $x=(x_1,\ldots,x_{s-1},0)$ and $z$, all free angles in $[-\pi,\pi]$. For each of the $m$ weak compositions $\alpha$ of $s$ into $s$ parts put
$$
 y=z-\sum_i x_i,\qquad \psi_\alpha=y+\alpha\cdot x
                         =z+(\alpha-\mathbf1)\cdot x .
$$
For any nonzero $GL(U)$-module $R$, let $c_R(x)$ denote its character at the diagonal with entries $e^{ix_i}$ divided by $\dim R$. The middle quantity in (9) is the integral of
$$
 e^{-i(b-p)y}\overline{c_{\mathbf S_\tau U}(x)}\,c_Y(x)
                        \prod_\alpha\phi(\psi_\alpha)
 \quad\text{against}\quad
 d\mu=\frac{\prod_{i<j}|e^{ix_i}-e^{ix_j}|^2}{s!(2\pi)^s}
                 \,dz\,dx_1\cdots dx_{s-1}.                       \tag{10}
$$
Indeed with all $s$ angles $x_i$ initially free, the product expands as
$$
 H^{-m}\sum_{n\ge0} h^n e^{iny}\chi_{F^n W}(x).
$$
Integrate the power angle $y$ first, with normalized measure, to select $n=b-p$. The scalar weights match because $s(b-p)+(sp-B)=sb-B=|\tau|$. The unitary character inner product thus has a free common rotation. Setting $x_s=0$ removes one normalized angular integral from Weyl's integration formula. Translating the power angle from $y$ to $z$ gives (10).

### Moments of the phases

Put $w=x-\bar x\mathbf1$, $\bar x=\sum_i x_i/s$, and define a positive definite norm
$$
 Q^2=\mathbb E_\alpha\psi_\alpha^2=z^2+c\|w\|^2,\qquad
 c=2s/(s+1),\qquad \psi_\alpha=z+\alpha\cdot w.
$$
Here $x_s=0$ and $\alpha$ is uniform over weak compositions of $s$ into $s$ parts. For the second moment, $\mathbb E_\alpha\alpha_i=1$ by symmetry, and the coefficient calculation below gives $m\mathbb E_\alpha(\alpha\cdot w)^2=[u^s]u(1-u)^{-s-2}\|w\|^2=mc\|w\|^2$. We have $\|x\|_\infty\le1.1Q$ by $x_i=w_i-w_s$, and $|\psi_\alpha|\le sQ$ by $1+s^2/c\le s^2$.

Write $P_j=\sum_i w_i^j$. Differentiating $\prod_i(1-u e^{y w_i})^{-1}$ at $y=0$ and using $P_1=0$ gives
$$
 \begin{aligned}
 m\mathbb E_\alpha(\alpha\cdot w)^3
  &=[u^s](1-u)^{-s-3}(u+u^2)P_3,\\
 m\mathbb E_\alpha(\alpha\cdot w)^4
  &=[u^s](1-u)^{-s-4}((u+4u^2+u^3)P_4+3u^2P_2^2).
 \end{aligned}
$$
The coefficients of $u^{s-j}$ in $(1-u)^{-s-4}$ divided by $m$ are at most $8,4,2$ for $j=1,2,3$, respectively, by the binomial formula. Since $P_4\le P_2^2$, we get $\mathbb E_\alpha(\alpha\cdot w)^4\le38 P_2^2$. In particular
$$
 \mathbb E_\alpha\psi_\alpha^3=z^3+3czP_2+c_3P_3,\qquad
 c_3=\frac{6s^2}{(s+1)(s+2)}\le6,\qquad
 (\mathbb E_\alpha\psi_\alpha^4)^{1/2}\le4.5 Q^2.              \tag{11}
$$
Indeed the last quantity is at most $(|z|+38^{1/4}\|w\|)^2\le(1+\sqrt{38}/c)Q^2$.

## 4. The absolute mass near the origin

Use the radii
$$
 Q_c=\frac{3s}{2L},\qquad Q_0=\frac1{5s\sqrt{1+v}},\qquad
 Q_1=\frac1{2\sqrt{1+v}}.
$$
By (6) we have $LQ_0\ge256s/(5\sqrt3)>29s$, so $Q_c<Q_0<Q_1$. Let $J$ be the integral of $\Pi=\prod_\alpha|\phi(\psi_\alpha)|$ against the measure $d\mu$ in (10) on $Q\le Q_c$. Write $\langle f\rangle=J^{-1}\int_{Q\le Q_c} f\Pi\,d\mu$.

On $Q\le Q_0$ every $u=\psi_\alpha$ satisfies $|u|\le1/5$, $vu^2\le1/25$. For $d=4v\sin^2(u/2)$, we have $0\le vu^2-d\le vu^4/12$. By the geometric and Bernoulli characteristic functions, the formulas for $-2\log|\phi(u)|$ are $\log(1+d)$ and $-\log(1-d)$, both between $d-d^2/2$ and $d+d^2/(2(1-d))$. Therefore
$$
 e^{-.52vu^2}\le|\phi(u)|\le e^{-.48vu^2},\qquad
 \big|\log|\phi(u)|+vu^2/2\big|\le \tfrac12 v(1+v)u^4 .
$$
On $Q\le Q_c$ the second estimate and (11) give
$$
 |\log\Pi+L^2Q^2/2|\le \tfrac{4.5^2}2 L^2(1+v)Q_c^4
                \le 154 s^4/M <.01.                         \tag{12}
$$

Set $\Delta(w)=\prod_{i<j}(w_i-w_j)$. On $Q\le Q_0$, the ellipsoid lies inside the original cube, and
$$
 \tfrac12\Delta(w)^2\le
 \prod_{i<j}|e^{ix_i}-e^{ix_j}|^2\le\Delta(w)^2.
$$
Indeed $|x_i-x_j|\le.44/s$, hence each distance is at least $(1-1/(10s^2))|w_i-w_j|$ by the sine expansion. After squaring, the product is at least $(1-1/(10s^2))^{s(s-1)}\Delta(w)^2\ge .9\Delta(w)^2$.

We need the estimates
$$
 \langle z^2\rangle\le2/L^2,\qquad
 \langle P_3^2\rangle\le 9 Q_c^4/(L^2c^3).                  \tag{13}
$$
For $z^2$, replace $\Pi$ by the Gaussian in (12). Conditional on $x$, integration by parts gives the second moment of the centered Gaussian in $z$ truncated to a symmetric interval at most $1/L^2$. Changing the density costs at most a factor $e^{.02}<2$.

For $P_3^2$, also replace the squared trigonometric Vandermonde by $\Delta^2$. For an upper bound on normalized expectations of nonnegative functions the total factor is at most $2e^{.02}<3$. The change from $x$ to $w$ has constant Jacobian onto the traceless hyperplane. On that hyperplane take the vector field
$$
 V_i=w_i^2-P_2/s.
$$
It is tangent, has divergence $2(1-1/s)\sum_i w_i=0$ within the hyperplane, and $V\cdot\nabla\Delta^2=2\Delta^2\sum_{i<j}(w_i+w_j)=0$. Also $V\cdot w=P_3$ and $V\cdot\nabla P_3=3(P_4-P_2^2/s)$. At fixed $z$, integrate the divergence of
$$
         P_3 V \Delta^2 e^{-L^2 cP_2/2}
$$
on the ball cut out by $Q\le Q_c$ in this hyperplane. The outward normal is $w/\|w\|$, so the boundary flux is nonnegative by $P_3 V\cdot w=P_3^2$. Consequently the conditional Gaussian expectation with the factor $\Delta^2$ satisfies $L^2 c\,\mathbb E P_3^2\le3\mathbb E(P_4-P_2^2/s)\le3Q_c^4/c^2$. This proves (13).

For a lower bound on $J$ use the box
$$
 \frac{i}{s^2 L}\le x_i\le\frac{i+1/2}{s^2 L}\quad(1\le i<s),\qquad
 0\le z\le1/L .
$$
Here $L^2 Q^2\le1+2(s-1)/s^2\le3$ so the box lies in $Q\le Q_c$. We have $\Pi\ge e^{-3}$ and every Vandermonde distance is at least $1/(4s^2L)$. Thus
$$
 J\ge\frac{e^{-3}}{s!(2\pi)^s}(2s^2L)^{-s}(4s^2L)^{-s(s-1)}
       \ge L^{-P}s^{-4P}.                     \tag{14}
$$

## 5. The signed cubic term

For $u=\psi_\alpha$, choose the continuous argument from zero using
$$
 \log\phi_0(u)=
 \sum_{j\ge1}\epsilon^{j-1}h^j(e^{iju}-1-iju)/j.
$$
The series is absolutely convergent. Since $\sum \epsilon^{j-1}h^jj^2=v(1+2\epsilon r)$, Taylor's theorem through degree four gives
$$
 \left|\arg\phi_0(u)+\frac{v(1+2\epsilon r)}6 u^3\right|
       \le80v(1+r)^3|u|^5 .
$$
Indeed put $\rho=h/(1-h)$, $\nu=\rho(1+\rho)$. The fifth-order bound uses $\sum h^j j^4/120=\nu(1+14\rho+36\rho^2+24\rho^3)/120$. In the symmetric case $\rho=r$, $\nu=v$. In the exterior case $\rho=r/(1-2r)\le2$ and $\nu/v=(1-2r)^{-2}\le25$.

Set $\Phi=\sum_\alpha \arg\phi_0(\psi_\alpha)$. On $Q\le Q_c$, (11) and $|\psi_\alpha|\le sQ$ show the total remainder is at most
$$
 80(1+r)^3L^2 s\,4.5^2 Q_c^5
 \le 80\cdot4.5^2\cdot1.5^5\cdot8/256^3 <.006.
$$
The cubic term is estimated after summation. By (11) and (13),
$$
 \left\langle(\mathbb E_\alpha\psi_\alpha^3)^2\right\rangle^{1/2}
 \le 3Q_c^2\langle z^2\rangle^{1/2}
         +6\langle P_3^2\rangle^{1/2}
 \le 23 Q_c^2/L.
$$
It follows that
$$
 \langle\Phi^2\rangle^{1/2}
  \le \frac{1+r}3 L^2 \frac{23Q_c^2}{L}+.006
  \le \frac{2\cdot23\cdot1.5^2}{3\cdot256}+.006 <.15 .       \tag{15}
$$

## 6. Weight variances and the character phase

If $\eta$ is a random weight of $\mathbf S_\gamma\mathbb C^n$ sampled with multiplicity, $d=|\gamma|$, and $\xi$ is a traceless real diagonal, then for $n\ge2$
$$
 \mathbb E(\eta\cdot\xi)=0,\qquad
 \mathbb E(\eta\cdot\xi)^2=
 \frac{\sum_i\gamma_i(\gamma_i+n+1-2i)-d^2/n}{n^2-1}\|\xi\|^2
 \le 2(d/n+d^2/n^2)\|\xi\|^2.                               \tag{16}
$$
For clarity, the normalized trace pairing of the derived representation on $\mathfrak{sl}_n$ is invariant and therefore a multiple of $\operatorname{tr}(XY)$ by simplicity and Schur's lemma. Contracting against the trace-dual basis gives $n^2-1$ times the multiplier. The contracted operator is $\sum_{i,j}E_{ij}E_{ji}-(\sum_i E_{ii})^2/n$. By invariance it acts by a scalar, read off on a highest vector by commuting the positive roots to the right. This gives the displayed numerator. The bound uses $\sum_i\gamma_i^2\le d^2$. The mean vanishes by permutation symmetry.

For $\omega$ sampled from $\mathbf S_\tau U$, the complement in $(q^s)$ has size $sq-(sb-B)=st+B\le s^2+B$. Duality and the traceless condition permit use of (16) on that complement. Thus
$$
 \mathbb E(\omega\cdot w)^2\le
       (6s^2+2B+4B^2/s^2)\|w\|^2.
$$

For $Y=Y_{p,k}$ keep the factors $E_j=\operatorname{Sym}^j U$ in $A=\bigoplus_{j=0}^{s-1} E_j\otimes\operatorname{Sym}^{s-j}Z$ as independent label spaces. The groups $GL(E_j)$ and a further $GL(U^*)$ acting on the exterior factor commute with $GL(Z)$. Hence $Y$ decomposes under these independent groups as a direct sum of tensor products of Schur functors of the $E_j$ of degrees $p_j$ with $\sum p_j=p$, and one Schur functor of $U^*$ of degree $k$. This follows from complete reducibility and the homogeneous degrees in each summand. Restricting these groups to the original $GL(U)$ recovers its action on $Y$.

For $1\le j\le s-1$, the traceless diagonal $w$ acts on $E_j$ by a traceless diagonal $\xi_j$ with
$$
 N_j=\dim E_j=\binom{s+j-1}{j}\ge sj/2,\qquad
 \|\xi_j\|^2=N_j\frac{j(j+s)}{s(s+1)}\|w\|^2
 \le N_j\frac{2j}s\|w\|^2 .
$$
The identity is (16) for the single row $(j)$, and the dimension bound follows by successive ratios. Therefore (16) for each degree-$p_j$ Schur functor of this space bounds its contribution to the variance by
$$
      (4p_j+8p_j^2/s^2)\|w\|^2.
$$
The $j=0$ space has zero variance and the $U^*$ term satisfies the same bound with $p_j$ replaced by $k$. For tensor products these variances add, since all means vanish. For direct sums one takes a dimension-weighted average. Consequently a random weight $\eta$ of $Y$ has
$$
      \mathbb E(\eta\cdot w)^2\le (4B+8B^2/s^2)\|w\|^2.
$$

Since $\sum_\alpha\psi_\alpha=mz$, the means of the geometric or Bernoulli variables give the phase $e^{ibz}$. In (10), combine it with the power selection and a pair of independent character weights $\eta,\omega$. The angle added to $\Phi$ is
$$
 \Psi=bz-(b-p)y+(\eta-\omega)\cdot x=pz+(\eta-\omega)\cdot w,
$$
since the sums of the two weights are $sp-B$ and $sb-B$. The average over those weights and the central integral satisfies, by (13),
$$
 \begin{aligned}
 \langle\mathbb E\Psi^2\rangle
 &\le 2B^2/L^2+(9s^2+15B^2/s^2)Q_c^2\\
 &\le (2+15\cdot1.5^2)/40^2 +9\cdot1.5^2/(.6\cdot65536)
     <.024.
 \end{aligned}
$$
Here $6B\le3s^2+3B^2/s^2$. As $\cos(\Phi+\Psi)\ge1-\Phi^2-\Psi^2$, (15) shows the real part of the central integral is between $.95J$ and $J$ uniformly in $p,k$.

## 7. Three estimates away from the center

The polynomial $\Delta^2$ has degree $s(s-1)$ and the free dimension is $s$. Its integral against $dz\,dx/(s!(2\pi)^s)$ on $Q\le y$ in real space is $C_s y^P/P$ for a positive constant $C_s$. Use the radial variable $u=LQ$ and put $I(d)=\int_0^\infty u^{P-1}\exp(-du^2)\,du$. The squared trigonometric Vandermonde is bounded above by $\Delta^2$ everywhere, so for upper bounds we may enlarge the radial range beyond the torus cube.

**First shell, $Q_c<Q\le Q_0$.** By §4, the upper bound on $\Pi$ here is $e^{-.48u^2}$ and the lower bound on $Q\le Q_c$ is $e^{-.52u^2}$. The inequality
$$
 \int_{1.5s}^\infty u^{P-1}e^{-.48u^2}\,du
 \le e^{-.54P}I(.24)=e^{-.54P}(13/6)^{P/2}I(.52)
 \le e^{-.15P} I(.52)
$$
shows both that $J\ge\tfrac12 C_sL^{-P}(1-e^{-.15P}) I(.52)$ and that this shell contributes at most $C_s L^{-P} e^{-.15P}I(.52)\le J/100$ in absolute value.

**Second shell, $Q_0\le Q\le Q_1$.** By (11), the contribution of $|\psi_\alpha|>6Q$ to $\mathbb E_\alpha\psi_\alpha^2$ is at most $4.5^2 Q^2/36$. Therefore at least $.4mQ^2$ of the sum of squares is from $|\psi_\alpha|\le6Q\le3<\pi$. In both signs $|\phi(y)|\le(1+4v\sin^2(y/2))^{-1/2}$. Thus on these indices $|\phi(\psi_\alpha)|\le(1+.4v\psi_\alpha^2)^{-1/2}$ by the sine bound on a half circle. Using $\log(1+y)\ge y/(1+y)$ gives
$$
 -\log\Pi\ge\frac{.08mvQ^2}{1+14.4vQ^2}
             \ge .016 L^2 Q^2 .
$$
Since $LQ_0>29s$ the contribution is at most
$$
 C_sL^{-P} e^{-.008\cdot29^2 P} I(.008)\le
 C_sL^{-P} e^{-4P} I(.52)\le J/100.
$$

**Remaining region, $Q\ge Q_1$.** If some $|x_i|\ge Q/(4\sqrt s)$, pair the phases with indices $\gamma+e_i,\gamma+e_s$ for all weak compositions $\gamma$ of $s-1$ into $s$ parts. The phase difference is $x_i\in[-\pi,\pi]$. Each pair has at least one index at circle distance $\ge Q/(8\sqrt s)$ from zero. There are $m_1\ge m/2$ pairs and each index appears at most twice. Otherwise $\mathbb E_\alpha|\psi_\alpha-z|^2=cP_2\le Q^2/8$ and $|z|\ge\sqrt{7/8}Q$. Thus at least half the phases satisfy $|\psi_\alpha-z|\le Q/2$, with circle distance at least $(\sqrt{7/8}-1/2)Q$ from zero. In either case at least $m/4$ indices have circle distance at least $Q/(8\sqrt s)$. Since $4\sin^2(y/2)\ge4y^2/\pi^2$ for $|y|\le\pi$ and $\pi^2<10$, this gives
$$
 \Pi\le (1+vQ^2/(160s))^{-m/8}.
$$
For $Q\ge Q_1$ this gives $-\log\Pi\ge mv/(10240s(1+v))\ge M/(30720s)$ by $\log(1+y)\ge y/2$ at $y=v/(640s(1+v))$.

Bound $\Pi^{1/2}$ by the uniform decay and the other $\Pi^{1/2}$ by the pairing estimate. Since $m\ge16P$, monotonicity of $(1+x/n)^n$ gives
$$
 (1+u^2/(160ms))^{-m/16}\le (1+u^2/(2560s^3))^{-P}.
$$
Integrate by splitting at $\sqrt{2560s^3}$ to see that the whole region contributes at most
$$
 C_s L^{-P}e^{-M/(61440s)}(2/P)(2560s^3)^{P/2}
       \le C_s L^{-P} e^{-P}\le J/100.
$$
Indeed $65536s/61440\ge 1+\tfrac12\log(2560s^3)$ for $s\ge24$, checked at $24$ and then by differentiation. Also $I(.52)\ge1$ by restricting to $[2,3]$.

The normalized characters have absolute value at most one, and (10) is real by the multiplicity formula. Combining the three estimates with §6, the integral in (10) lies between $.92J$ and $1.03J$ by taking real parts. This proves (9), with the common $J$ of (14).

## 8. Comparing the multiplicities

Apply (9) in (4). Keep the $k=0$ contribution, subtract the absolute values of the terms for $k>0$, and use (8). As $\dim\mathbf S_\tau U\ge1$ and $\tfrac12-2\sum_{k\ge1}10^{-k}>1/4$, this gives
$$
 T\ge\tfrac14 J\,h^{-b}H^m D_0 .
$$
In (7), $D_0>0$ since $S>0$. As $0<h<1$ and $H\ge1+r$ in either sign, (7) and (14) give
$$
 \frac TS\ge \tfrac14 J\,h^{-g}H^{m-m'}
       \ge \frac{(1+b/m)^{m-m'}}{4(s^4 L)^P}.                    \tag{17}
$$

Use natural logarithms. Since $L\le2b$ and $b\ge65536s^4$, the logarithm of the denominator is at most $3P\log b$. For $x\ge65536s^4$ we have $\log x\le x^{1/4}$, as follows by writing $y=x^{1/4}\ge384$ and using $e^{y/4}\ge y^2/32>y$.

* If $b\le m$, use $m\log(1+b/m)\ge b/2$ and $\log b\le b^{1/4}$.
* If $b>m$, use $\log b=\log m+\log(b/m)\le3m^{1/4}\log(1+b/m)$ since $\log 2>1/2$.

In both cases
$$
 \frac{\log(4(s^4L)^P)}{m\log(1+b/m)}
       \le \frac{9s^2}{M^{3/4}}\le\frac9{4096s}<10^{-4}.
$$
This proves the first bound of (2) from (17). The second follows from $0.9999-24/94>0.744$. $\square$

## 9. Examples with nonzero source

In each example, recover $\lambda$ by complementing $\sigma$ in the $a$ by $q$ rectangle. Since $\ell(\sigma)<a$, this gives $\lambda_1=q$ as required.

### Symmetric case, including a positive tail

Let $s\ge25$ be odd, $g=1$, $t=s-1$ and $a=tD-1\ge65536s^4$ for an integer $D$. Then $q$ is even and divisible by $t$. Write $C=(q-st)/t$. For any integer $j$ with
$$
      0\le 2j\le C,\qquad jt\le\sqrt{\min(a,m)}/64
$$
take
$$
          \sigma=(q^{t-1},q-st-jt,jt).
$$
This is a partition of $at$ with $B=jt$. In particular both $j=0$ and $j=1$ are available.

For $u=t-1,t,t+1$ take the determinant on $u$ slots in the first $u$ letters and raise it to the even power $t$. It is a nonzero highest vector of weight $(t^u)$ in $\operatorname{Sym}^u(\operatorname{Sym}^t)$, since the even power is symmetric in the slots. In the polynomial algebra on $\operatorname{Sym}^t$ multiply $s+j$ copies of the first such vector, $C-2j$ of the second and $j$ of the third. This product is nonzero. It has outer degree $(s+j)(t-1)+(C-2j)t+j(t+1)=a$ and highest weight $\sigma$. Thus $S>0$.

### Exterior case

Take $t=24$, $s=25$, $g=1$ and $a=m'=16123801841550$. Now $q$ is odd. Take $\sigma=(a^t)$, so $B=0$. In $t$ letters the top exterior power of $\operatorname{Sym}^t\mathbb C^t$ is one-dimensional. Its weight is $(a^t)$ by symmetry and total degree, so $S=1$ by (3).

### Scope

The argument uses the smallness of $B$ in the insertion estimate (8) and in the character phase in §6. It proves a comparison of ordinary multiplicities under (1). It makes no assertion about the injectivity of an individual map. The unrestricted conjecture remains open.

### Checks

[branching.py](branching.py) checks (3) directly on 14 pairs, compares (4) to ordinary character extraction on 144 labels in small ranks and checks the occupancy estimate used in (8) on 92 inputs. These tests include both signs. [moments.py](moments.py) checks the composition moments, the variance identity (16) via semistandard tableaux, numerical inequalities and the parameters of the examples. See the saved [branching](branching.txt) and [moment](moments.txt) transcripts. The numerical checks concern specific constructions and inequalities. Direct plethysm tests are confined to small ranks.
